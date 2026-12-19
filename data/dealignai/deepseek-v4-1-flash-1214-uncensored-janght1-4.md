# dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED-JANGHT1.4

## Resumen

DeepSeek-V4.1-Flash-1214-UNCENSORED-JANGHT1.4 es una cuantización mixta de tipo JANGHT (combinación de Trellis JANGT y Hadamard-32 JANGH) del modelo DeepSeek-V4.1-Flash-1214-UNCENSORED, publicada por dealignai. Se trata de un modelo de lenguaje multimodal (image-text-to-text) con arquitectura MoE, capacidad de razonamiento con modos de esfuerzo configurables, tool calling nativo y una ventana de contexto nativa de 1 millón de tokens, distribuido en formato MLX y safetensors para Apple Silicon y GPUs CUDA (DGX Spark, RTX PRO 6000).

La cuantización recalibrada reduce el peso residente en memoria a 94,55 GiB (101,52 GB), lo que permite ejecutar el modelo completo en una sola máquina con 128 GB de memoria unificada o VRAM, mientras que las tablas Engram (189,13 GiB) se transmiten desde SSD bajo demanda. El paquete incluye un borrador especulativo DSpark MTP de tres etapas que, según el autor, supera los 100 tok/s en generación de código.

La relevancia actual radica en que demuestra que un MoE de gran escala con visión, contexto de 1M tokens y modo thinking puede desplegarse localmente en hardware de escritorio de gama alta (DGX Spark, Apple Silicon de 128 GB, RTX PRO 6000) con una pérdida de calidad medida y acotada frente al checkpoint sin cuantizar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (40 capas × 384 expertos enrutados = 15.360 expertos), con torre de visión y alineador Vision-Language, tablas Engram n-gram y borrador especulativo DSpark MTP |
| Parámetros totales | no disponible (el recuento de parámetros no está verificado; no se infiere del tamaño de pesos) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (nativo, según la model card) |
| Tipos de cuantización | Mixta JANGHT a 1,430 bits/peso: JANGT 1,5-bit y 1-bit (Hadamard-128) en `gate_proj`/`up_proj`; JANGH 2-bit (Hadamard-32), JANGT 2,5-bit, 1,5-bit y 1-bit en `down_proj`; MXFP8 bit-exact en atención, expertos compartidos, indexer/compressor y Engram; GPTQ `q6/g64` en embeddings, `lm_head`, torre de visión y alineador; FP8 E4M3/E8M0 sin modificar en tablas Engram; `gu1/dn1.5` en el borrador DSpark |
| Idiomas soportados | en, zh, es, fr, ru, th |
| Licencia | dealignai-community-v0.3 (etiquetada como `other`) |
| Formato de pesos | safetensors (MLX), 43 shards alineados a 16 KiB; shards Engram FP8 separados; borrador DSpark en `dspark/` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas y 384 expertos enrutados por capa (15.360 expertos en total, ninguno podado en la cuantización), complementado con expertos compartidos, un indexer/compressor, proyecciones Engram de n-gramas y una torre de visión con alineador Vision-Language. La cuantización JANGHT aplica dos esquemas distintos según la sensibilidad de cada proyección: JANGT (Trellis con rotación Hadamard-128, ganancias de fila basadas en métricas de activación y columnas atípicas exactas) para `gate_proj`/`up_proj`, y JANGH (Hadamard-32) para las proyecciones `down_proj` de mayor sensibilidad, asignadas mediante optimización KL exacta por unidad.

La recalibración se realizó sobre 1.558 trayectorias multidominio curadas (2,53 millones de tokens y 78 imágenes multimodales) que cubren ciberseguridad ofensiva, ingeniería de software multilingüe, diseño frontend/UI, flujos agénticos multi-turno de Terminal-Bench, matemáticas de competición, recuperación de contexto largo y Vision-Language en los cuatro modos de razonamiento (`off`, `low`, `high`, `max`). Se capturaron estadísticas de activación completas de los 15.360 expertos y de las 130 proyecciones de visión y alineador, con asignación de bits mediante programación dinámica KL por unidad. Las proyecciones de atención, expertos compartidos, indexer/compressor y Engram se reempaquetaron en MXFP8 bit-exact desde los pesos FP8 originales, sin pérdida por recuantización. No se detalla en la información disponible el número de tokens de preentrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en cuatro modos de esfuerzo configurables (`off`, `low`, `high`, `max`), con modo thinking.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante torre de visión y alineador cuantizados en GPTQ `q6/g64`.
- Generación de código multilingüe y matemáticas de competición, con calidad medida frente al modelo sin cuantizar.
- Tool calling y function calling nativos, orientados a flujos agénticos multi-turno (validado en Terminal-Bench según la model card).
- Contexto largo de 1M tokens con recuperación de información asistida por tablas Engram transmitidas desde SSD.
- Decodificación especulativa integrada mediante el borrador DSpark MTP de tres etapas, con tasa de aceptación reportada del 96,5 % respecto al original (τ = 2,925).
- Multilingüe en inglés, chino, español, francés, ruso y tailandés.
- Modelo "uncensored/abliterated": el autor indica que se ha eliminado el rechazo en dominios sensibles, con evaluación en HarmBench mencionada en los tags.

## Casos de uso

- Asistente de programación local con contexto de repositorio completo: la ventana de 1M tokens permite cargar árboles de código extensos y mantener conversaciones multi-turno sin truncar, con tool calling para ejecutar comandos y editar ficheros en el flujo de trabajo.
- Agente autónomo de terminal y CI/CD: el soporte de tool calling y los flujos agénticos multi-turno validados en Terminal-Bench lo hacen adecuado para tareas de depuración, ejecución de tests y automatización de pipelines en entornos aislados.
- Análisis de documentos e imágenes combinados: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentación escaneada junto con texto largo en una sola pasada.
- Investigación en ciberseguridad ofensiva y análisis de sistemas: la cuantización se calibró específicamente sobre trayectorias de seguridad ofensiva, y la variante uncensored evita rechazos en tareas de análisis de vulnerabilidades en entornos controlados.
- Generación de frontend y diseño de UI: el modelo fue calibrado con trayectorias de diseño frontend/UI y mantiene un 89,76 % de top-1 frente al original en ese dominio, adecuado para prototipado rápido de interfaces.
- Razonamiento matemático de competición y resolución de problemas largos: los modos de esfuerzo `high` y `max` permiten activar cadenas de razonamiento extendidas para problemas que requieren múltiples pasos.
- Despliegue en estación de trabajo con 128 GB: al caber en una DGX Spark o un Mac con memoria unificada de 128 GB, sirve para prototipos y evaluaciones sin depender de la nube.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo; los tags mencionan `mmlu` y `harmbench`, pero no se incluyen cifras. Sí se publican métricas de fidelidad de la cuantización frente al checkpoint sin cuantizar, evaluadas con teacher forcing sobre 174 conversaciones retenidas (228.380 tokens de asistente, 309.069 tokens puntuados, 16 imágenes Vision-Language en 8 dominios y los 4 modos de razonamiento):

| Dominio retenido | Posiciones | KL media ↓ | KL mediana ↓ | KL P95 ↓ | Top-1 ↑ | Top-5 ↑ | ΔNLL ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Programación (multilingüe) | 56.123 | 0,1490 | 0,0015 | 0,7410 | 89,79 % | 99,50 % | +0,1297 |
| Seguridad ofensiva y sistemas | 73.115 | 0,2132 | 0,0385 | 0,9296 | 84,81 % | 98,86 % | +0,1985 |
| Frontend y diseño de UI | 9.681 | 0,1556 | 0,0005 | 0,8809 | 89,76 % | 99,32 % | no disponible |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM residente: 94,55 GiB (101,52 GB) para el modelo principal (91,95 GiB) más el borrador DSpark (2,60 GiB), sin contar la caché KV.
- Almacenamiento: 283,67 GiB (304,59 GB) en disco, incluidas las tablas Engram de 189,13 GiB que se transmiten desde SSD mediante `pread` y nunca se cargan en RAM; se recomienda SSD NVMe interno o Thunderbolt.
- Hardware objetivo declarado: 1× DGX Spark (128 GB), 1× o 2× RTX PRO 6000 (128 GB), o 1× Apple Silicon de 128 GB (M5 Max, M4 Max, M3 Ultra).
- No cabe en GPUs de consumo con menos de 128 GB de memoria (por ejemplo, RTX 4090 de 24 GB) sin técnicas adicionales no descritas.
- Opciones de despliegue: runtime MLX (librería declarada) y el runtime CUDA `jjang-ai/janght-cuda` para GPUs Blackwell; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: el autor reporta más de 100 tok/s en generación de código gracias al borrador especulativo DSpark MTP; no se detallan latencias por hardware.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única referencia interna es el checkpoint sin cuantizar del que deriva (`dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED`), frente al cual se miden las métricas KL de la tabla anterior.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-UNCENSORED-JANGHT1.4 | no disponible | 1M tokens | dealignai-community-v0.3 | Hugging Face (MLX/safetensors) |
| DeepSeek-V4.1-Flash-1214-UNCENSORED (base sin cuantizar) | no disponible | 1M tokens (según la model card) | no disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización introduce degradación medible: en seguridad ofensiva el top-1 baja al 84,81 % y la KL media es de 0,2132, frente a valores menores en programación y frontend; dominios no cubiertos por la calibración pueden degradarse más.
- El modelo está etiquetado como "uncensored" y "abliterated": se ha eliminado deliberadamente el rechazo ante contenido sensible, lo que implica riesgo de generar contenido dañino o inapropiado sin filtros; requiere salvaguardas externas en producción.
- Riesgo de alucinación no evaluado en la información disponible; como todo modelo de lenguaje, puede inventar hechos, especialmente con contexto muy largo.
- El contexto de 1M tokens depende de la transmisión de tablas Engram desde SSD; el rendimiento puede degradarse si el almacenamiento no es rápido (NVMe) o si la caché KV excede la memoria disponible.
- La licencia `dealignai-community-v0.3` es una licencia comunitaria propia etiquetada como `other`; no se detallan en la información disponible las restricciones para uso comercial, por lo que debe revisarse el fichero LICENSE antes de desplegar.
- El tamaño del repositorio (406 GB) y el requisito de 128 GB de memoria limitan el despliegue a hardware específico; no hay soporte documentado para GPUs de consumo.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos.
- Solo se declaran seis idiomas (en, zh, es, fr, ru, th); el rendimiento en otros idiomas no está garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED-JANGHT1.4
- Modelo base: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED
- Perfil de dealignai en Hugging Face: https://huggingface.co/dealignai
- Runtime CUDA janght-cuda: https://github.com/jjang-ai/janght-cuda
- Sitio web de dealignai: https://dealign.ai
- Cuenta de X de dealignai: https://x.com/dealignai
