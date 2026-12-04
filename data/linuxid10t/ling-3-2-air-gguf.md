# linuxid10t/Ling-3.2-air-GGUF

## Resumen

Ling-3.2-air es un modelo de lenguaje multimodal desarrollado por InclusionAI (Ant Group) que combina una arquitectura MoE híbrida con atención lineal y un torre de visión nativa. Con 124.400 millones de parámetros totales y solo 5.500 millones activos por token, está diseñado para ofrecer capacidad de razonamiento y comprensión de imagen y vídeo con un coste computacional por token muy contenido. Esta ficha cubre la conversión a GGUF publicada por el usuario linuxid10t, pensada para su uso en llama.cpp.

La arquitectura es especialmente relevante por su mezcla de capas: 35 capas de atención lineal KDA y 7 capas de atención MLA con compuerta, sobre un total de 512 expertos enrutados con top-8 más un experto compartido. El modelo soporta una ventana de contexto de 262.144 tokens, lo que lo sitúa en la categoría de contexto largo, y añade una torre de visión ViT de 27 capas que procesa tanto imágenes como vídeo.

La conversión a GGUF permite ejecutar el modelo en hardware de consumo y en entornos de servidor con llama.cpp, algo relevante dado el tamaño del checkpoint original. La licencia MIT del modelo base facilita su adopción comercial, y la disponibilidad de cuantizaciones Q4_K_M y Q8_0, junto con una matriz de importancia, simplifica el despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 35 capas de atención lineal KDA + 7 capas gated-MLA; torre de visión ViT de 27 capas |
| Parametros totales | 124.414.211.552 (124,4 mil millones) |
| Parametros activos | 5.500 millones por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4_K_M (4,87 BPW), Q8_0 (8,56 BPW), mmproj F16; IQ1–IQ2_K disponibles en el repo de bartowski |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); checkpoint original en FP8 e4m3 con escalas de bloque 128×128 |
| Expertos | 512 enrutados, top-8 + 1 compartido |
| Cabecera MTP/NextN | Excluida en esta conversión (capa 42, ~3B parámetros) |
| Tamaño del repo | 210,7 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de mezcla de expertos con un diseño híbrido de atención. De las 42 capas del tronco, 35 usan atención lineal KDA (Kimi Delta Attention u operador similar de atención lineal) y 7 usan gated-MLA (Multi-head Latent Attention con compuerta), una combinación que reduce el coste de atención en contextos largos manteniendo la calidad de las capas de atención completa. El MoE cuenta con 512 expertos enrutados con top-8 más un experto compartido, lo que explica los 124.400 millones de parámetros totales frente a los 5.500 millones activos. La torre de visión es un ViT de 27 capas que procesa imágenes y vídeo, integrado mediante un proyector multimodal de tipo `ling3vl`.

El checkpoint original se distribuye en FP8 e4m3 con escalas de bloque de 128×128, aunque su configuración declara `torch_dtype: bfloat16`, lo que puede inducir a error. La conversión a GGUF dequantiza esos bloques y escribe los tensores de origen FP8 como Q8_0, dejando el resto en F16/F32. La cabecera MTP/NextN (capa 42, ~3B parámetros) queda excluida del grafo del tronco y puede exportarse por separado para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset o el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional con formato de chat basado en etiquetas de rol y etiquetas think para el modo de razonamiento.
- Comprensión de imágenes: descripción, análisis y respuesta a preguntas sobre imágenes, con un proyector multimodal F16.
- Comprensión de vídeo, según la torre de visión ViT de 27 capas que procesa imagen y vídeo.
- Razonamiento multi-paso con modo de pensamiento habilitable mediante `enable_thinking` en la plantilla Jinja.
- Generación de código y matemáticas, con corpus de calibración que incluye fuentes C++/Vulkan/Python y GSM8K renderizado.
- Soporte de tool calling y function calling, con plantilla de chat que incluye trayectorias de llamadas a herramientas.
- Contexto largo de hasta 262.144 tokens para conversaciones y documentos extensos.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens de ventana, manteniendo el historial completo de la interacción sin truncar.
- Análisis de documentos extensos: informes, contratos o expedientes que superen las decenas de miles de tokens pueden procesarse en una sola pasada, con razonamiento sobre el contenido completo.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de parches y explicación de errores a partir de trazas.
- Procesamiento de imágenes y vídeo: descripción automática de contenido visual, moderación de imágenes o extracción de información de capturas y fotogramas, usando el proyector mmproj F16.
- Asistentes con razonamiento multi-paso: el modo de pensamiento permite descomponer tareas complejas en pasos intermedios antes de responder, útil en agentes autónomos.
- Despliegue en hardware de consumo: con solo 5.500 millones de parámetros activos y cuantización Q4_K_M de 75,75 GB, puede ejecutarse en configuraciones con GPU de consumo y expertos en RAM mediante `--n-cpu-moe`.
- Investigación y evaluación de modelos MoE híbridos: la disponibilidad de la matriz de importancia y del corpus de calibración permite reproducir cuantizaciones y estudiar el comportamiento del enrutado de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ocupa 75,75 GB en disco; Q8_0 ocupa 133,1 GB; el proyector mmproj F16 añade 875 MB.
- GPU recomendadas: para Q8_0 se requiere una GPU con al menos 140 GB de VRAM (H100 80 GB en par o A100 80 GB en par); para Q4_K_M, una GPU de 80 GB (A100, H100) o configuraciones multi-GPU.
- GPU de consumo: el modelo completo no cabe en una RTX 4090 de 24 GB; es posible mantener los expertos en RAM con `--n-cpu-moe 28` o `-ot "exps=CPU"` y las capas no-expertas en GPU, a costa de latencia.
- Opciones de despliegue: llama.cpp con arquitectura `bailingmoe3` y proyector `ling3vl` (upstream desde el 17 de agosto de 2026, PR #26608); cualquier build master posterior. El servidor se lanza con `llama-server -hf linuxid10t/Ling-3.2-air-GGUF:Q4_K_M --jinja`.
- Muestreo recomendado: temperature 1.0, top_p 0.95, top_k 20, con pensamiento habilitado.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Ling-3.2-air (esta ficha) | 124,4B | 5,5B | 262.144 | MIT | GGUF, FP8 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La conversión excluye la cabecera MTP/NextN (capa 42, ~3B parámetros), por lo que no se dispone de decodificación especulativa en este GGUF salvo que se exporte por separado con `--mtp`.
- El checkpoint original está en FP8 e4m3 con escalas de bloque, y su configuración declara `torch_dtype: bfloat16`, lo que puede inducir a error a quien intente reconvertirlo.
- La cuantización Q4_K_M deja el `lm_head` en F16 y aplica Q5_1 a los tensores `attn_k_b` de 128 de ancho de las 7 capas MLA, lo que puede introducir diferencias frente al modelo original.
- La matriz de importancia cubre 262.144 tokens y el enrutado de expertos raramente activados recibe ponderación uniforme, lo que puede afectar a la calidad en dominios poco representados en el corpus.
- Riesgo de alucinación inherente a los modelos generativos, sin datos específicos de evaluación en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados no especificados, lo que limita la evaluación de su cobertura multilingüe.
- Licencia MIT del modelo base, que permite uso comercial; conviene verificar los términos del checkpoint original de InclusionAI.
- Requiere una build de llama.cpp posterior al 17 de agosto de 2026 con soporte de `bailingmoe3` y `ling3vl`; versiones anteriores no cargarán el modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/linuxid10t/Ling-3.2-air-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- PR de llama.cpp con soporte `bailingmoe3` y `ling3vl`: https://github.com/ggml-org/llama.cpp/pull/26608
- Repositorio de cuantizaciones IQ de bartowski: no disponible en la información proporcionada.
