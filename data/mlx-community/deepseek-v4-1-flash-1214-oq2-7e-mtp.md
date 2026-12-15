# mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.7e-mtp

## Resumen

DeepSeek-V4.1-Flash-1214-oQ2.7e-mtp es una cuantización mixta en formato MLX del modelo multimodal DeepSeek-V4.1-Flash-1214, publicada por la comunidad mlx-community para su ejecución en Apple Silicon. El modelo base es un mixture-of-experts (MoE) multimodal con 552B parámetros de backbone, arquitectura Causal Encoder-Decoder, Compressed Sparse Attention 2 (CSA2), memoria condicional Engram y decodificación especulativa DSpark. Esta variante aplica cuantización mixta oQ2.7e con precisión asignada según la sensibilidad medida de cada capa, logrando un promedio efectivo de 3,711 bits por peso en el checkpoint completo (3,264 bits/peso excluyendo las tablas Engram).

El checkpoint incluye el modelo de lenguaje, las tablas Engram, el codificador de visión, el alineador multimodal y los pesos MTP de DSpark. El repositorio ocupa 354,0 GB y contiene 763,2B pesos lógicos distribuidos en formatos que van de 2 bits afines a FP32. Es relevante porque permite ejecutar un modelo de escala frontera (552B de backbone) en hardware Apple con memoria unificada mediante cuantización agresiva y descarga de las tablas Engram a SSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Encoder-Decoder MoE con CSA2 (Compressed Sparse Attention 2), memoria condicional Engram y decodificación especulativa DSpark |
| Parametros totales | 763,205B lógicos en el checkpoint cuantizado (552B de backbone según la model card; 105.264.523.058 según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta oQ2.7e: affine 2-bit (grupo 64), affine 3-bit (grupo 64), MXFP4 (grupo 32), affine 8-bit (grupo 64), MXFP8 (grupo 32), BF16, FP32 y Engram affine 4-bit (grupo 32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 552B parámetros de backbone y disposición Causal Encoder-Decoder. Incorpora Compressed Sparse Attention 2 (CSA2), memoria condicional Engram (tablas de 196,6B parámetros lógicos) y decodificación especulativa DSpark con una cabeza MTP de 14,2B parámetros. El checkpoint incluye además un codificador de visión de 0,485B parámetros y un alineador multimodal, lo que habilita la entrada image-text-to-text.

La cuantización oQ2.7e asigna bits según la sensibilidad medida de cada capa, redondea cada grupo con una matriz de importancia (512 muestras × 512 tokens) y aplica un refit de mínimos cuadrados ponderados sobre escala y sesgo. Por debajo de oQ4, las tablas Engram permanecen a 4 bits y quedan fuera del presupuesto de bits, ya que oMLX puede servirlas desde SSD en lugar de memoria. La distribución resultante: 28,489% de los pesos en affine 2-bit (63,281 GiB), 42,734% en affine 3-bit (132,891 GiB), 25,762% en Engram affine 4-bit (114,444 GiB) y el resto en formatos de mayor precisión. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multilingüe (idiomas concretos no disponibles).
- Capacidades de agente de código y tareas de horizonte largo, según la model card del modelo base.
- Razonamiento matemático de investigación ("research-math") mejorado respecto a versiones anteriores.
- Llamada a herramientas en paralelo (parallel tool calling), que reduce el tiempo de tarea de extremo a extremo.
- Entrada multimodal image-text-to-text mediante codificador de visión y alineador.
- Decodificación especulativa DSpark mediante cabeza MTP para acelerar la inferencia.
- Memoria condicional Engram para recuperación de conocimiento a largo plazo.
- No se mencionan capacidades de audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Agentes de código autónomos: el modelo base está optimizado para coding-agent y tareas de horizonte largo; el soporte de tool calling en paralelo permite orquestar múltiples herramientas en un solo turno y reducir la latencia total de tareas complejas.
- Automatización de investigación matemática: los resultados mejorados en research-math lo hacen adecuado para asistencia en demostraciones y exploración de problemas abiertos, con verificación humana posterior.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto a texto para extracción estructurada y resumen.
- Asistentes de desarrollo en local para Apple Silicon: la cuantización MLX permite ejecutar el modelo en Mac con memoria unificada, útil para entornos con requisitos de privacidad donde no se puede enviar código a la nube.
- Pipelines de razonamiento multi-paso con herramientas: la combinación de parallel tool calling y decodificación especulativa DSpark reduce el tiempo de extremo a extremo en flujos agénticos.
- Servicio de inferencia con descarga de Engram a SSD: oMLX puede servir las tablas Engram desde disco, lo que permite desplegar el modelo en equipos con memoria unificada inferior al tamaño completo del checkpoint.
- Evaluación comparativa de cuantizaciones: útil como referencia para medir la degradación de calidad de oQ2.7e frente al modelo base en tareas de código y matemáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint completo ocupa 329,722 GiB en almacenamiento; con descarga de las tablas Engram (114,444 GiB) a SSD, la parte residente en memoria ronda los 215 GiB.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (la librería es MLX); no se especifican modelos concretos de Apple en la información disponible.
- No cabe en GPU consumer convencionales (RTX 4090 de 24 GB, etc.) ni en configuraciones de 48-80 GB sin descarga agresiva a disco.
- Opciones de despliegue: MLX y oMLX (con soporte de descarga de Engram a SSD). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-oQ2.7e-mtp (este) | 552B backbone / 763,2B lógicos cuantizados | no disponible | MIT | safetensors MLX | Hugging Face (mlx-community) |
| DeepSeek-V4.1-Flash-1214 (base) | 552B backbone | no disponible | MIT | safetensors | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash | no disponible | no disponible | no disponible | no disponible | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | no disponible | no disponible | Hugging Face (deepseek-ai) |

La comparativa se limita a las variantes de la misma familia DeepSeek-V4.1-Flash referenciadas en la model card; no se dispone de datos de benchmarks ni de contexto para comparar con modelos de otras familias.

## Limitaciones y advertencias

- La cuantización a 2-3 bits en el 71% de los pesos lógicos (affine 2-bit y 3-bit) puede degradar la calidad respecto al modelo base; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- El checkpoint requiere hardware Apple Silicon con MLX; no es portable a CUDA sin reconversión.
- El tamaño de 354 GB y la dependencia de descarga de Engram a SSD implican requisitos de almacenamiento y latencia de E/S considerables.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación específica de este checkpoint.
- Aunque la licencia es MIT, el uso comercial debe verificar el cumplimiento de la licencia del modelo base DeepSeek-V4.1-Flash-1214.
- Los metadatos del Hub indican 105.264.523.058 parámetros, en contradicción con los 763,2B lógicos de la model card; conviene validar el recuento real antes de planificar el despliegue.
- No se especifica la longitud de contexto, lo que impide planificar casos de uso que dependan de ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.7e-mtp
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versión previa: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Versión 1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio oQ/oMLX: https://github.com/jundot/omlx
- Commit oMLX referenciado: https://github.com/jundot/omlx/commit/d1fe085c
- PR Improved oQe Quantization: https://github.com/jundot/omlx/pull/4385
- PR oQe rounding refinement: https://github.com/jundot/omlx/pull/5292
