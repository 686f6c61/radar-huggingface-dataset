# GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit

## Resumen

Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit es una version cuantizada a 6 bits en formato MLX del modelo multimodal Qwen3.8-Flash-Next, publicada por GCSA-AiLab como derivada no oficial del checkpoint FP8 de Qwen. El modelo base es una mezcla de expertos (MoE) de 48 capas con una columna vertebral de 125B parametros que activa 6B por token, ademas de 51B adicionales en embeddings de n-gramas y 4B en un modulo de prediccion multi-token (MTP). Su funcion principal es el procesamiento conjunto de texto, imagenes y video para producir texto, codigo o peticiones de llamadas a herramientas.

Lo relevante ahora es que esta variante combina dos cosas: por un lado, una reduccion de precision orientada a ejecucion en Apple Silicon y a un peso en disco de aproximadamente 191 GiB repartidos en 275 ficheros de pesos; por otro, la modificacion con Abliterix, que ajusta el comportamiento de rechazo del modelo. El modelo base esta etiquetado como experimental y anticipa la arquitectura de Qwen4, con atencion dispersa que selecciona pasajes relevantes en bloques pequenos para abaratar el coste de entradas largas. La ventana de contexto declarada es de 262,144 tokens de forma nativa y hasta 1,000,000 con YaRN, aunque su uso efectivo depende del runtime y de la memoria disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de 48 capas con atencion dispersa; modulo de prediccion multi-token (MTP); backbone de vision |
| Parametros totales | 125B en el backbone de lenguaje, mas 51B en embeddings de n-gramas y 4B en MTP |
| Parametros activos | 6B por token |
| Longitud de contexto | 262,144 tokens nativos; hasta 1,000,000 con YaRN |
| Tipos de cuantizacion | 6 bits (MLX, cuantizacion del autor); el checkpoint fuente es FP8 |
| Idiomas soportados | Multilingue (la model card no enumera los idiomas concretos) |
| Licencia | qwen-community-license-1.0 (etiqueta del repo: other) |
| Formato de pesos | MLX safetensors (275 ficheros, aproximadamente 191.401 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE de 48 capas con atencion dispersa: en lugar de atender sobre toda la secuencia, selecciona pasajes relevantes en bloques pequenos, lo que reduce el coste computacional en entradas largas. El backbone de lenguaje tiene 125B parametros y activa 6B por token. A estos se suman dos componentes separados: 51B parametros en embeddings de n-gramas y 4B en un modulo de prediccion multi-token (MTP) pensado para decodificacion especulativa. El modelo es multimodal, con entrada de texto, imagen y video, y salida de texto, codigo o peticiones de tool calling.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF o DPO. Esta variante concreta es un derivado comunitario: aplica cuantizacion MLX de 6 bits al checkpoint FP8 y modificaciones de Abliterix sobre el comportamiento de rechazo. El componente MTP se distribuye por separado y conserva su precision original, pero el cargador MLX `qwen4_exp` todavia no lo utiliza, por lo que la decodificacion especulativa no esta disponible en esta ruta.

## Capacidades

- Generacion de texto y codigo, con capacidad declarada de analizar codigo distribuido en varios documentos.
- Razonamiento con esfuerzo ajustable (reasoning effort configurable), segun la documentacion del modelo base.
- Comprension de imagenes y video como entrada, con salida de texto y codigo.
- Interpretacion de graficos y tablas, ademas de analisis visual general.
- Solicitud de llamadas a herramientas (tool calling) y peticiones de function calling.
- Capacidad multilingue declarada en los metadatos, sin listado de idiomas en la informacion disponible.
- Procesamiento de entradas largas gracias a la atencion dispersa y a la ventana de 262,144 tokens.
- Modelo derivado con comportamiento de rechazo ajustado mediante Abliterix, orientado a investigacion de comportamiento.

## Casos de uso

- Revision de codigo entre documentos: el modelo puede recibir varios ficheros y documentacion de API y devolver un listado de parametros obsoletos, sus reemplazos y los tests necesarios, apoyandose en la ventana de contexto larga y en la atencion dispersa.
- Analisis de graficos y tablas tecnicas: se le pueden pasar capturas de paneles o informes en imagen y pedir la extraccion de valores y tendencias como texto estructurado.
- Comprension de video para resumenes operativos: el modelo acepta video como entrada, util para generar resumenes de grabaciones de producto o incidencias.
- Asistentes con acceso a herramientas: al soportar tool calling, puede integrarse en flujos donde solicite datos externos o ejecute llamadas a API definidas por el desarrollador.
- Entornos de investigacion en seguridad y comportamiento: el ajuste de rechazo de Abliterix hace de esta variante un objeto de estudio para medir como cambian las respuestas tras la modificacion.
- Evaluacion de despliegues en Apple Silicon: la cuantizacion MLX de 6 bits permite probar un modelo de esta categoria en equipos con memoria unificada, algo inviable con el checkpoint FP8 original.
- Procesamiento de documentacion extensa con preguntas sobre pasajes concretos, aprovechando la atencion dispersa para entradas de cientos de miles de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las puntuaciones oficiales se aplican solo al modelo sin modificar y que esta variante no reporta tasas de rechazo ni puntuaciones generales de capacidad comparables.

## Requisitos de hardware

- Almacenamiento: aproximadamente 191.401 GiB en disco para los 275 ficheros de pesos de la variante 6 bits.
- VRAM o memoria unificada: no disponible de forma exacta; depende del runtime, de la longitud de contexto y de la precision efectiva. Con una activacion de 6B parametros el coste por token es bajo, pero el backdrop de 125B mas 51B de embeddings debe residir en memoria.
- GPU o plataformas recomendadas: el formato es MLX, orientado a Apple Silicon (chips de la serie M). No se proporcionan GPU recomendadas de NVIDIA para esta variante.
- Equipos de consumo: no se dispone de confirmacion de que quepa en equipos de gama de usuario; el tamano de pesos exige configuraciones de memoria unificada muy altas.
- Opciones de despliegue: libreria `mlx` con soporte `qwen4_exp`, y `mlx-vlm` por la naturaleza multimodal. Para el checkpoint base en FP8 existen rutas GGUF y MLX documentadas por el autor, pero no se aportan detalles de otros motores.
- Latencia y throughput: no disponibles. La decodificacion especulativa via MTP no puede activarse con el cargador MLX actual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit | MoE 125B totales, 6B activos, mas 51B de embeddings y 4B de MTP | 262,144 nativos; 1,000,000 con YaRN | qwen-community-license-1.0 | Publico en Hugging Face, derivado no oficial | Variante 6 bits MLX con ajuste de rechazo |
| Qwen/Qwen3.8-Flash-Next-FP8 | Mismas especificaciones que la variante derivada | 262,144 nativos; 1,000,000 con YaRN | qwen-community-license-1.0 | Publico en Hugging Face | Checkpoint fuente oficial en FP8 |
| Variantes GGUF de GCSA-AiLab | Mismas especificaciones del modelo base | 262,144 nativos | qwen-community-license-1.0 | Publicas en Hugging Face | La release GGUF no incluye proyector de vision separado |

No se dispone en la informacion proporcionada de modelos comparables alternativos de terceros con datos verificables.

## Limitaciones y advertencias

- El ajuste de Abliterix altera las salvaguardas del modelo base; no implica mejor precision ni capacidades sin cambios. Hay que validar las salidas y las medidas de seguridad en el entorno de uso.
- Riesgo de alucinacion: la propia model card advierte de que las salidas pueden ser inexactas.
- La licencia Qwen Community License 1.0 exige leer los terminos originales y conservar avisos de copyright y atribucion en la redistribucion.
- El componente MTP no es utilizable todavia con el cargador MLX `qwen4_exp`, por lo que no hay aceleracion por decodificacion especulativa.
- La release GGUF asociada no incluye proyector de vision separado; para multimodalidad hay que usar la ruta MLX.
- Requiere soporte `qwen4_exp` en el runtime; no es una arquitectura compatible con cargadores genericos sin ese soporte.
- Es un derivado comunitario no oficial, sin garantias del proveedor del modelo base; los pesos se entregan tal cual.
- El listado concreto de idiomas y la calidad por idioma no estan documentados, mas alla de la etiqueta multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Configuracion oficial del base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/main/config.json
- Licencia Qwen Community License 1.0: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Componente MTP: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-MTP
- Archivo MLX original: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive
- Archivo GGUF original: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Original-Archive
- Guia original: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/blob/966cd241b5db68d9a8c6e1a47cdb6e49b81c3c58/README.md
- Ficheros fuente: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/tree/966cd241b5db68d9a8c6e1a47cdb6e49b81c3c58
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit/blob/main/docs/en.md
