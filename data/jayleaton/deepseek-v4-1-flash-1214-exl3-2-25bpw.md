# jayleaton/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw es una cuantización mixta en formato EXL3 del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214` (release del 14 de diciembre de 2026), realizada por el usuario jayleaton con la librería `exllamav3` (v1.5.4). El pack reduce el modelo original de 510,30 GB (48 shards, 96.085 tensores) a 165,98 GB con una precisión media de 2,2503 bits por peso, empleando anchuras de medio bit por experto enrutado (`{1.5, 2, 2.5, 3, 3.5, 4, 5}`) con codebook `mul1` y `out_scales: always`.

El modelo base es un MoE multimodal (pipeline `image-text-to-text`) con 40 capas transformer, visión, soporte de tool calling paralelo y una arquitectura propietaria DeepSeek-V4.1 que incluye tablas Engram externas en las capas 1 y 14. La cuantización está dimensionada para servir con tensor parallelism TP = 2 en dos RTX PRO 6000 (192 GB) o dos NVIDIA DGX Spark, dejando entre 25,8 y 27,25 GiB de margen para la caché KV.

Su relevancia es práctica: permite ejecutar un modelo multimodal de gran tamaño en hardware de estación de trabajo o clúster pequeño, algo inviable con los pesos en precisión original. La contrapartida es que requiere un motor específico (TensorFold DeepSeek-V4.1 Zig engine, `e1e2`), no es cargable en `exllamav3` estándar ni en `vLLM`, y necesita descargar aparte los shards Engram del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (DeepSeek-V4.1), 40 capas, con tablas Engram en capas 1 y 14 |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano a partir de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona pools KV de 1,2M y 4,19M tokens para configuraciones de servicio) |
| Tipos de cuantizacion | EXL3 mixta a 2,2503 bpw; anchuras por experto enrutado `{1.5, 2, 2.5, 3, 3.5, 4, 5}` bits; por clase: head 6.0, shared 6.0, csa2 5.013, attn 5.0018, engram_wkv 5.0, mtp 4.0, routed 2.213 (lectura esperada ponderada por routing 2.767 bpw) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (51 objetos: 40 shards `layer-00` a `layer-39`, `head-mtp.safetensors`, `native.safetensors`, mas `headers.json`, `SHA256SUMS`, `SIZES`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con arquitectura DeepSeek-V4.1, que integra capas de atención con atención CSA (`csa2`, cuantizada a 5,013 bpw), cabezales MTP (multi-token prediction, 4,0 bpw), tablas de embedding Engram externas en las capas 1 y 14 (de ~101,5 GB cada una en el modelo original) y un módulo de visión con 266 tensores (`259` `vision.*`, `4` `aligner.*`, `3` tokens especiales de imagen) más 43 sesgos `bias_vl` de enrutamiento de imagen, todos preservados sin modificar en `native.safetensors`.

En cuanto a la cuantización, el pack se generó con `quantize_exl3` de `turboderp-org/exllamav3` (commit `16a49792`, v1.5.4) usando un plan de precisión (`plans/flash1214-q225.json`) resuelto a partir de estadísticas de routing específicas de la release `1214` (`kept_w2_by_domain`, con correlación de routing frente a las releases de septiembre y `1017` de mínimo 0,8517, mediana 0,9235 y máximo 0,9740 en 40 capas). El conjunto de calibración fue `calib-v4` (1.239 secuencias, 1.215.188 tokens). De las 46.080 matrices de expertos enrutados (40 × 384 × 3), el 66,3% usa anchuras de medio bit: 36,7% a 1,5 bits, 18,5% a 2,0, 23,7% a 2,5, 11,9% a 3,0, 5,9% a 3,5, 2,8% a 4,0 y 0,5% a 5,0. La verificación estructural con `packcheck.py` reporta 0 errores y 0 avisos, con 120 proyecciones ragged y un máximo de 7 lanzamientos por tipo (`w1`, `w2`, `w3`).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Razonamiento multimodal: entrada de imagen y texto, con 266 tensores de visión y 43 sesgos de enrutamiento de imagen preservados.
- Tool calling y function calling, incluido soporte de llamadas paralelas según la plantilla de chat `chat_template.jinja` copiada del modelo base.
- Capacidades de agente y razonamiento multi-paso (por la arquitectura MoE y el soporte de tool calling).
- Predicción multi-token (MTP) con cabezal cuantizado a 4,0 bits, orientada a decodificación especulativa.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas, fotos de producto, documentos escaneados) gracias a los tensores de visión y al soporte de tool calling paralelo de la plantilla de chat.
- Asistente de código en producción: la plantilla de chat incluye soporte de tool calling paralelo, lo que permite integrarlo en pipelines de CI/CD para revisión de código, generación de parches y consulta de herramientas externas.
- Análisis de documentos con imágenes: extracción de información de facturas, formularios o informes escaneados combinando entrada visual y razonamiento textual en un único modelo.
- Despliegue en hardware de estación de trabajo: el pack está dimensionado para 2× RTX PRO 6000 (192 GB) con ~27,25 GiB de margen KV, lo que permite servir el modelo en un clúster local sin GPUs de centro de datos.
- Despliegue en clústeres compactos: la configuración `gb10x2` (2× NVIDIA DGX Spark) deja entre 25,8 y 26,4 GiB de margen con un pool KV de 1,2M, o 19,83/21,46 GiB con pool de 4,19M para 8 hilos concurrentes de 512K con el sidecar de visión activo.
- Agentes de razonamiento multi-paso con herramientas: el cabezal MTP y el soporte de tool calling permiten construir agentes que planifican, invocan funciones y verifican resultados en varios pasos.
- Evaluación e investigación de cuantización extrema: el pack sirve como referencia reproducible (plan de precisión, calibración y checksums publicados) para estudiar el impacto de cuantizaciones por debajo de 2,5 bpw en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 165,98 GB (154,58 GiB) para el pack principal, más los shards Engram externos del modelo original (dos tablas de ~101,5 GB cada una, repartidas por rango).
- GPU recomendadas: 2× RTX PRO 6000 (192 GB) con TP = 2 y ~27,25 GiB de margen KV; 2× NVIDIA DGX Spark (`gb10x2`) con ~25,8–26,4 GiB de margen en pool KV de 1,2M.
- No cabe en GPU de consumo: el pack por sí solo supera los 150 GiB y requiere TP = 2 en hardware profesional.
- Opciones de despliegue: TensorFold DeepSeek-V4.1 Zig engine (`e1e2`) con soporte TP = 2 y anchuras EXL3 de medio bit por experto. No es cargable en `exllamav3` estándar ni en `vLLM`. Para servir `image_url` por CUDA se necesita una build de TensorFold con visión y sidecar de visión; las builds solo texto devuelven HTTP 400 en peticiones `image_url`.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw (este pack) | No disponible | No disponible | EXL3 2,2503 bpw, 165,98 GB | MIT | Hugging Face, motor TensorFold `e1e2` |
| DeepSeek-V4.1-Flash-1017-EXL3-2.8bpw (mismo autor) | No disponible | No disponible | EXL3 2,8 bpw | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | No disponible | No disponible | Precisión original, 510,30 GB | MIT | Hugging Face |

Los tres comparten arquitectura y licencia; el pack de 2,25 bpw reduce el tamaño un 67,5% respecto al modelo base (165,98 GB frente a 510,30 GB) a cambio de exigir un motor de inferencia específico y la descarga separada de los shards Engram. No se dispone de datos de benchmarks para comparar el rendimiento frente a las alternativas.

## Limitaciones y advertencias

- El pack no puede cargarse en `exllamav3` estándar ni en `vLLM`: requiere el motor Zig de TensorFold (`e1e2`) con soporte de anchuras EXL3 de medio bit por experto dentro de lanzamientos fusionados (`x3gm2`/`x3gm3`).
- Los shards Engram externos (`model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors`, ~101,5 GB cada uno) no están incluidos y deben descargarse de `deepseek-ai/DeepSeek-V4.1-Flash-1214` en la revisión `8108c1f477ea07125394e8be834696f6f9b13cfe` y dividirse por rango. No deben reutilizarse shards de septiembre ni de `1017`.
- Ambos rangos TP = 2 necesitan una copia idéntica byte a byte del repositorio; hay que usar directorios de caché y de estado nuevos, sin reutilizar cachés ni ficheros de calibración de `1017`.
- La cuantización a 2,25 bpw con anchuras de 1,5 bits en el 36,7% de las matrices de expertos implica una pérdida de precisión no cuantificada en la información disponible; no se han publicado benchmarks que validen la degradación.
- El servicio de imágenes por CUDA exige una build de TensorFold con visión y sidecar; las builds solo texto fallan con HTTP 400.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- La licencia MIT del pack no exime de verificar las condiciones del modelo base y de los shards Engram descargados por separado.

## Enlaces

- Repositorio del pack: https://huggingface.co/jayleaton/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Receta, configuraciones de servicio e instrucciones de compilación: https://github.com/jayleaton/deepseek-v41-tensorfold-spark
- Pack hermano de referencia: https://huggingface.co/jayleaton/DeepSeek-V4.1-Flash-1017-EXL3-2.8bpw
- Cuantizador: `turboderp-org/exllamav3` (commit `16a49792`, v1.5.4)
