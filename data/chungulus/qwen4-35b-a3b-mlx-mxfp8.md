# Chungulus/Qwen4-35B-A3B-MLX-MXFP8

## Resumen

Qwen4-35B-A3B-MLX-MXFP8 es una conversión cuantizada a formato MLX-MXFP8 del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba. La conversión la firma el usuario Chungulus y está pensada para ejecutar el modelo en hardware Apple Silicon mediante el framework MLX, en concreto con la librería MLX-VLM, que aporta soporte para entrada de imagen y texto. El paquete conserva el codificador de visión del modelo original y añade el drafter MTP nativo en el directorio `mtp-drafter/`.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros activos sobre un total que, según los pesos safetensors publicados, asciende a 55.964.637.075 parámetros. La nomenclatura "A3B" indica aproximadamente 3.000 millones de parámetros activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño total. La cuantización MXFP8 (8 bits en formato microscaling) busca mantener la fidelidad numérica del original reduciendo el peso del repositorio a unos 59,9 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de gran tamaño en equipos Mac con memoria unificada, sin depender de GPUs de centro de datos. La licencia Apache 2.0 facilita el uso comercial, aunque la información publicada por el autor es mínima y no incluye detalles sobre datos de entrenamiento, idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal con codificador de vision; familia Qwen4 |
| Parametros totales | 55.964.637.075 (segun safetensors) |
| Parametros activos | aproximadamente 3.000 millones (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (8 bits, microscaling) en formato MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con drafter MTP incluido en `mtp-drafter/` |
| Tamano del repositorio | 59,9 GB |
| Pipeline | image-text-to-text |
| Libreria | mlx (MLX-VLM) |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con enrutamiento por token, en la que solo una fracción de los parámetros totales se activa en cada paso de inferencia. La conversión mantiene esa estructura y añade un codificador de visión para tareas image-text-to-text, además de un drafter MTP (multi-token prediction) nativo que permite decodificación especulativa y por tanto acelerar la generación. Los pesos se han convertido a MXFP8, un formato de 8 bits con escalado microscópico por bloques que reduce el uso de memoria manteniendo la precisión relativa del modelo original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base utilizó RLHF, DPO u otras técnicas de alineación. La model card de esta conversión solo indica que los ajustes de cuantización están registrados en `config.json`, que el inventario de parámetros y las sumas de verificación de los ficheros fueron verificados, y que el tokenizer original proviene del checkpoint fuente fijado.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entradas de imagen y texto (pipeline image-text-to-text).
- Comprensión de imágenes: el paquete conserva el codificador de visión del modelo original.
- Decodificación especulativa mediante el drafter MTP incluido, orientada a mejorar el throughput en MLX.
- Conversación multi-turno: la model card etiqueta el modelo como conversational.
- Capacidades de código y matemáticas: no documentadas explícitamente en la información disponible, aunque plausibles en la familia Qwen4.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX-MXFP8 permite cargar el modelo en equipos con memoria unificada suficiente (entorno a 60 GB o más) y ejecutarlo con MLX-VLM, sin GPU dedicada.
- Análisis de documentos con imágenes: al aceptar image-text-to-text, puede extraer información de capturas, diagramas o documentos escaneados combinando visión y generación de texto.
- Asistentes conversacionales multimodales: la etiqueta conversational y el pipeline image-text-to-text lo hacen adecuado para prototipos de chat que reciben imágenes del usuario.
- Aceleración de generación con decodificación especulativa: el drafter MTP incluido permite experimentar con decodificación especulativa en MLX para reducir latencia en tareas de generación larga.
- Investigación y evaluación de cuantización: sirve como referencia para estudiar el impacto de MXFP8 frente al modelo original en tareas de visión y lenguaje.
- Desarrollo de prototipos sin infraestructura cloud: al ser Apache 2.0 y ejecutable en local, facilita pruebas de concepto en entornos de investigación con hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 59,9 GB en MXFP8, por lo que se necesita un equipo con al menos 64 GB de memoria unificada para cargar los pesos, y más para el contexto y el codificador de visión.
- GPU recomendadas: no aplica GPU dedicada; el formato MLX está diseñado para Apple Silicon (series M1, M2, M3, M4 y posteriores con memoria unificada amplia).
- Cabe en consumer GPU: no en el sentido habitual; requiere Mac con memoria unificada de gama alta (M2/M3/M4 Max o Ultra).
- Opciones de despliegue: MLX-VLM (con soporte Qwen4), mediante `python -m mlx_vlm.generate --model Chungulus/Qwen4-35B-A3B-MLX-MXFP8 --trust-remote-code`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-MXFP8 (esta ficha) | 55.964.637.075 | ~3.000 millones | no disponible | Apache 2.0 | MLX safetensors MXFP8 |
| Qwen/Qwen4-35B-A3B (original) | no disponible en la informacion | ~3.000 millones | no disponible | Apache 2.0 | safetensors (BF16 presumiblemente) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado ni de otras conversiones MLX del mismo modelo en la información proporcionada.

## Limitaciones y advertencias

- La información publicada por el autor es mínima: no hay datos de benchmarks, idiomas ni contexto, lo que dificulta evaluar su calidad frente al original.
- Al ser una cuantización a 8 bits, puede existir una degradación ligera de precisión respecto al modelo base en tareas sensibles (matemáticas, código, visión fina).
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluación publicada que lo cuantifique.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar el fichero `LICENSE` del repositorio y la licencia del modelo base.
- Requiere `--trust-remote-code` y la versión de MLX-VLM con soporte Qwen4 (commit específico indicado en la model card); versiones sin ese soporte pueden fallar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento.
- El tamaño de 59,9 GB limita su uso a equipos con memoria unificada muy alta; no es viable en Mac de gama media.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-MLX-MXFP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- MLX-VLM con soporte Qwen4: https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
