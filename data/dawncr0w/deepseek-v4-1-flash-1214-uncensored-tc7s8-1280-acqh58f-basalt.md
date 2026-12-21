# dawncr0w/DeepSeek-V4.1-Flash-1214-Uncensored-TC7S8-1280-ACQH58F-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-TC7S8-1280-ACQH58F-Basalt es una build cuantizada y "uncensored" del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario dawncr0w en Hugging Face. Se trata de un modelo multimodal (texto e imagen) de arquitectura MoE, con 15.360 identidades de expertos enrutados, derivado del release 1214 de OpenUncensored y, en ultima instancia, del DeepSeek-V4.1-Flash-1214 original de deepseek-ai.

El modelo se distribuye en un formato propietario denominado Basalt (ficheros `.basalt`, `.basalt.experts` y `.prof`, mas un proyector multimodal BF16 en GGUF), con un tamano total de repositorio de 120,6 GB (119,60 GB para el par de texto y 972 MB para el proyector). No es compatible con cargadores GGUF ni Transformers estandar: requiere el motor Basalt especifico del autor, disponible para Windows x64.

Su relevancia radica en que combina contexto largo (configuracion por defecto de tres slots de 262.144 tokens), capacidad de vision, soporte multilingue (coreano e ingles, con etiqueta multilingual) y una politica de contenido sin censura, todo con licencia MIT. El modelo esta pensado para despliegue local con presupuesto de memoria controlado, intercambiando ancho de feed-forward y precision por menor almacenamiento y trafico entre SSD, RAM y GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con 15.360 expertos enrutados |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens por slot (3 slots configurados por defecto) |
| Tipos de cuantizacion | Cuantizacion propietaria Basalt (TC7S8-1280 / ACQH58F); FP8 KV cache; proyector BF16 |
| Idiomas soportados | Multilingue, con soporte explicito de coreano (ko) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | Basalt (`.basalt`, `.basalt.experts`, `.prof`) + proyector multimodal en GGUF (BF16) |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada de un MoE de DeepSeek (familia V4.1-Flash), con 15.360 identidades de expertos enrutados que se conservan integras en esta build. La cuantizacion Basalt reduce el ancho de la capa feed-forward y la precision de los pesos para disminuir el almacenamiento y el trafico de datos entre SSD, RAM y GPU, manteniendo el enrutamiento de expertos. El motor Basalt lee directamente el par de texto (119,60 GB) y el proyector multimodal BF16 (972 MB) por separado.

La build incorpora un proyector de vision BF16 verificado por SHA-256 al arranque, que se carga en GPU cuando llega una imagen y libera sus pesos y buffers temporales tras la codificacion. Cada imagen consume hasta 1.024 tokens de contexto. El modelo base es el release 1214 de OpenUncensored (una version sin censura de DeepSeek-V4.1-Flash-1214), por lo que el entrenamiento original corresponde al de DeepSeek; no se dispone de detalles sobre numero de tokens, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

El motor incluye mecanismos de recuperacion de respuestas (v0.8.0-ds1214.3): deteccion de ciclos en llamadas a herramientas, filtrado de lecturas redundantes, vigilancia de razonamiento estancado y frases casi duplicadas, reintento con mayor penalizacion de repeticion, y comprobaciones de cambio de idioma y rachas de emojis. Tambien soporta decodificacion especulativa (spec 3).

## Capacidades

- Generacion de texto y razonamiento en contexto largo (hasta 262.144 tokens por slot).
- Entrada de imagen (image-text-to-text) mediante proyector de vision BF16; hasta 1.024 tokens de contexto por imagen.
- Soporte de tool calling / function calling con deteccion de ciclos y filtrado de llamadas redundantes.
- Razonamiento multi-paso y modo de razonamiento con vigilancia de estancamiento y reintentos de correccion.
- Capacidades multilingues, con enfasis en coreano e ingles.
- Modo "uncensored": sin las restricciones de contenido habituales del modelo original.
- Compatibilidad con APIs Chat Completions, Responses y Messages, incluyendo streaming.
- Decodificacion especulativa (spec 3) para acelerar la generacion.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (262.144 tokens por slot) gracias a su ventana extendida, manteniendo el historial completo de la interaccion sin truncar.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para invocar herramientas, leer resultados y corregir ciclos en llamadas redundantes.
- Analisis de documentos extensos: con 262.144 tokens de contexto, es adecuado para resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de codigo completas.
- Procesamiento de imagenes con texto: el proyector de vision permite tareas como lectura de capturas, clasificacion visual basica o descripcion de imagenes combinadas con instrucciones textuales (hasta 1.024 tokens por imagen).
- Asistentes agenticos multi-paso: el modo de razonamiento con deteccion de bucles y reintentos de correccion lo hace util para agentes que encadenan varias llamadas a herramientas.
- Despliegue local con presupuesto de memoria controlado: el diseno Basalt intercambia precision por menor trafico SSD/RAM/GPU, permitiendo ejecutar un MoE grande en una maquina con GPU consumer de gama alta (por ejemplo, RTX 5090) con un presupuesto residente de 41 GiB.
- Traduccion y generacion multilingue: soporta coreano e ingles de forma explicita, con comprobaciones de cambio de idioma en el motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica datos de throughput del release de texto anterior (v0.8.0-ds1214.1) sobre RTX 5090, Ryzen 9 9950X3D, 3 slots x 262.144 tokens, FP8 KV y spec 3:

| Tokens de entrada | Tokens generados | PP (tokens/s) | TG (tokens/s) |
|---:|---:|---:|---:|
| 178 | 1.004 | — | 62,8 |
| 10.786 | 396 | 2.400 | 30,9 |
| 61.064 | 266 | 8.889 | 54,5 |
| 61.224 | 1.791 | 8.164 | 114,9 |

El autor indica que las tasas en vivo de bucles, deriva de idioma y PP/TG no se han medido para la version actual (v0.8.0-ds1214.3), y que los resultados de rendimiento y calidad corresponden a builds anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el motor usa por defecto un presupuesto residente de 41 GiB y descarga expertos desde SSD/RAM.
- GPU recomendadas: RTX 5090 (medida por el autor); no se especifican A100, H100 ni otras.
- Cabe en GPU consumer: si, en RTX 5090 segun las mediciones del autor; no se confirma en otras consumer.
- Opciones de despliegue: motor Basalt propietario (Windows x64, release v0.8.0-ds1214.3); no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: PP de 2.400 a 8.889 tokens/s y TG de 30,9 a 114,9 tokens/s en los cuatro casos medidos (ver tabla de benchmarks).
- Almacenamiento: 120,57 GB en disco (119,60 GB de texto + 972 MB de proyector).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-TC7S8-1280-ACQH58F-Basalt | MoE, 15.360 expertos enrutados (totales no disponibles) | 262.144 tokens/slot | MIT | Hugging Face, motor Basalt Windows x64 | Build cuantizada multimodal |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | no disponible | Hugging Face | Modelo base sin cuantizar |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | Hugging Face | Modelo original de DeepSeek |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas de la misma categoria; la informacion proporcionada solo cubre esta build y sus modelos base.

## Limitaciones y advertencias

- Formato propietario Basalt: no es compatible con GGUF ni Transformers estandar; requiere el motor especifico del autor y, en la version publicada, Windows x64.
- La build es "uncensored": no aplica las restricciones de contenido del modelo original, lo que implica riesgos de generar contenido inapropiado o danino en produccion.
- Riesgo de alucinacion no cuantificado; el motor incluye deteccion de bucles y reintentos, pero el autor advierte que la deteccion puede fallar o marcar patrones legitimos, y que un reintento puede anadir latencia.
- Deriva de idioma: el autor senala que confirmaciones cortas y logs pegados pueden heredar preferencia por el coreano; las comprobaciones de prosa pueden marcar cambios inesperados de idioma.
- La calidad de OCR y el razonamiento visual detallado no se han medido; las pruebas de vision son basicas (lectura de colores).
- Las tasas en vivo de bucles, deriva de idioma y PP/TG no se han medido para la version actual.
- El texto ya publicado no se puede retractar: las correcciones del motor solo aplican antes de la transmision.
- La cuantizacion Basalt reduce precision y ancho de feed-forward, lo que puede afectar la calidad frente al modelo base sin cuantizar.
- No se dispone de datos de sesgos conocidos ni de evaluaciones de seguridad en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dawncr0w/DeepSeek-V4.1-Flash-1214-Uncensored-TC7S8-1280-ACQH58F-Basalt
- Modelo base (OpenUncensored): https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo original (DeepSeek): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor Basalt: https://github.com/DAWNCR0W/basalt-deepseek-1214
- Release Windows x64: https://github.com/DAWNCR0W/basalt-deepseek-1214/releases/tag/v0.8.0-ds1214.3
- Datos de benchmarks: https://huggingface.co/dawncr0w/DeepSeek-V4.1-Flash-1214-Uncensored-TC7S8-1280-ACQH58F-Basalt/blob/main/benchmarks.json
- Proyector multimodal BF16: https://huggingface.co/dawncr0w/DeepSeek-V4.1-Flash-1214-Uncensored-TC7S8-1280-ACQH58F-Basalt/resolve/main/DeepSeek-V4.1-Flash-1214-Uncensored-TC7S8-1280-3bebb5f2e-ACQH58F.basalt.mmproj.gguf
- Proyector Unsloth BF16: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF/blob/d84dcdef7b153330554f89c54070152486b12b8f/mmproj-BF16.gguf
- Codigo de vision del motor: https://github.com/DAWNCR0W/basalt-deepseek-1214/blob/v0.8.0-ds1214.3/src/models/deepseek41/vision_companion.hpp
