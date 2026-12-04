# Chungulus/Qwen4-35B-A3B-Uncensored-MLX-MXFP4

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-MXFP4 es una conversión cuantizada a formato MLX-MXFP4 de 4 bits del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante sin censura de la familia Qwen4 con arquitectura Mixture of Experts (MoE). Lo publica el usuario Chungulus en Hugging Face y está pensado para su ejecución en hardware Apple Silicon mediante la librería MLX y el paquete MLX-VLM, que aporta soporte para la variante Qwen4. El modelo conserva el codificador de visión del checkpoint original, por lo que mantiene la capacidad image-text-to-text, e incluye además el drafter MTP nativo en el directorio `mtp-drafter/`.

El checkpoint original declara una nomenclatura de 35B-A3B (35 mil millones de parámetros totales y 3 mil millones activos por token), aunque el inventario real de safetensors del repositorio cuantizado asciende a 55.964.637.075 parámetros, un dato que conviene tener en cuenta al planificar memoria. El repositorio ocupa 32,1 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia es doble: por un lado, permite ejecutar un modelo MoE multimodal de gran tamaño en equipos Apple Silicon con cuantización de 4 bits; por otro, ofrece una variante "uncensored" que elimina parte de los filtros de rechazo del modelo base, lo que interesa a investigadores que necesitan respuestas sin sesgos de alineamiento, pero que exige precauciones adicionales en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con codificador de visión y drafter MTP |
| Parametros totales | 55.964.637.075 (según safetensors del repo cuantizado); nomenclatura del modelo base: 35B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 de 4 bits (MLX); el ajuste de tensores cuantizados se registra en `config.json` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (cuantización MXFP4), librería `mlx` |

## Arquitectura y entrenamiento

El modelo es una conversión de pesos, no un entrenamiento nuevo. La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con aproximadamente 3 mil millones de parámetros activos por token sobre un total nominal de 35B. Incorpora un codificador de visión que se conserva en la conversión, lo que habilita la modalidad image-text-to-text, y un drafter MTP (multi-token prediction) nativo incluido en el subdirectorio `mtp-drafter/`, que puede emplearse para decodificación especulativa y acelerar la generación.

La cuantización aplicada es MXFP4 (formato de coma flotante de 4 bits con escala compartida por bloques), implementada con las herramientas de MLX. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni sobre procesos de RLHF o DPO, ni en la model card del repositorio cuantizado ni en los metadatos disponibles. Tampoco se detalla el proceso de "descensura" aplicado por OpenUncensored al modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y respuesta en texto (pipeline image-text-to-text).
- Razonamiento y generación de código, heredados del modelo Qwen4 base (no verificado en esta conversión).
- Decodificación especulativa mediante el drafter MTP incluido.
- Ejecución en Apple Silicon a través de MLX y MLX-VLM.
- Respuestas sin los filtros de rechazo habituales del modelo alineado (variante uncensored).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX-MXFP4 de 4 bits y el tamaño de repo de 32,1 GB permiten ejecutar el modelo en equipos con memoria unificada alta (por ejemplo, Mac Studio o MacBook Pro con 64 GB o más), usando `mlx_vlm.generate`.
- Investigación sobre alineamiento y censura: la variante uncensored sirve para estudiar cómo cambian las respuestas al eliminar los filtros de rechazo, comparando con el Qwen4 original en tareas de análisis de sesgos.
- Prototipado multimodal en local: al conservar el codificador de visión, permite experimentar con tareas de imagen-texto (descripción de imágenes, extracción de información de capturas o documentos escaneados) sin depender de la nube.
- Aceleración con decodificación especulativa: el drafter MTP incluido permite medir el impacto del multi-token prediction en latencia y throughput sobre hardware Apple, un caso de estudio útil para optimización de inferencia.
- Generación de código asistida en entornos aislados: para equipos que trabajan con código sensible y prefieren no enviar datos a APIs externas, el modelo puede desplegarse localmente con MLX.
- Evaluación comparativa de cuantizaciones: el repositorio permite contrastar la calidad de MXFP4 frente a otros formatos (GGUF, bnb) del mismo modelo base en tareas de razonamiento y visión.
- Docencia y demostraciones: al ser ejecutable en portátiles Apple de gama alta, facilita talleres sobre MoE y modelos multimodales sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 32,1 GB en MXFP4, por lo que se recomienda un mínimo de 36-40 GB de memoria unificada para cargar pesos y dejar margen para el contexto y el codificador de visión; 64 GB o más es lo aconsejable para contextos largos.
- Hardware objetivo: Apple Silicon (series M1/M2/M3/M4, especialmente Max y Ultra) mediante MLX. No es un formato pensado para GPU NVIDIA o AMD.
- GPU consumer: no aplica en el sentido habitual; el equivalente es memoria unificada de Mac. En GPUs NVIDIA habría que reconvertir los pesos a otro formato (GGUF, AWQ, etc.), lo que no está cubierto por este repositorio.
- Opciones de despliegue: MLX y MLX-VLM (versión con soporte Qwen4, según la model card); el comando de ejemplo es `python -m mlx_vlm.generate --model Chungulus/Qwen4-35B-A3B-Uncensored-MLX-MXFP4 --trust-remote-code --prompt "..."`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato/plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-MXFP4 (este) | 55,96B reales (35B nominales, 3B activos) | no disponible | Texto + imagen | Apache 2.0 | MLX MXFP4, Apple Silicon |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 35B nominales (3B activos) | no disponible | Texto + imagen | no disponible en la información | Pesos originales (presumiblemente bf16/fp16) |
| Qwen4-35B-A3B (modelo original de Alibaba) | 35B nominales (3B activos) | no disponible | Texto + imagen | no disponible en la información | Múltiples formatos |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la eliminación de filtros de rechazo implica mayor probabilidad de generar contenido dañino, sesgado o legalmente problemático; requiere moderación adicional si se usa en producción.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluaciones publicadas para esta conversión que cuantifiquen la tasa de alucinación.
- La cuantización MXFP4 de 4 bits puede degradar la calidad respecto al checkpoint original en tareas sensibles (matemáticas, código, razonamiento largo); no se han publicado comparativas.
- Discrepancia entre la nomenclatura (35B) y el recuento real de safetensors (55,96B): conviene verificar el uso de memoria antes de desplegar.
- Solo ejecutable con MLX/MLX-VLM; no es portable directamente a vLLM, llama.cpp, Ollama o TGI sin reconversión.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado.
- Longitud de contexto no documentada; planificar truncamiento conservador.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado por una variante uncensored puede incumplir normativas locales o términos de servicio de plataformas.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; usar con cautela en entornos críticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-MLX-MXFP4
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Revisión concreta del base referenciada: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff
- MLX-VLM con soporte Qwen4: https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
- Paper, blog o demo oficial: no disponible en la información proporcionada.
