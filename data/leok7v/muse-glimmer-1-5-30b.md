# leok7v/Muse-Glimmer-1.5-30B

## Resumen

Muse-Glimmer-1.5-30B es un modelo multimodal denso de Meta Superintelligence Labs (base `meta-models/Muse-Glimmer-1.5-30B`) que procesa texto e imagen/video, con 30.000 millones de parametros y una ventana de contexto entrenada de 1.048.576 tokens. Esta ficha corresponde a un re-host no oficial publicado por el usuario `leok7v` en formato `.ggxf`, una extension propietaria de GGUF que empaqueta en un unico archivo la red cuantizada por Unsloth (`UD-Q4_K_XL`), la cabeza de borrador DFlash y el codificador de vision, todo bajo licencia Apache 2.0.

El modelo es relevante porque combina contexto de un millon de tokens con vision y decodificacion especulativa integrada (cabeza DFlash de 5 bloques y tamano de bloque 16), lo que permite inferencia acelerada en hardware Apple Silicon mediante Metal. El archivo ocupa 19.231.358.976 bytes (1622 tensores) y esta pensado para la aplicacion ChatOKF en macOS e iOS; el propio autor advierte de que excede la memoria de cualquier iPhone o iPad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas, hidden size 6656, 32 cabezas de consulta y 2 cabezas clave-valor de 128; 39 capas con ventana deslizante de 2048 tokens y 13 capas de contexto completo |
| Parametros totales | 30B (aproximadamente 30.000 millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (entrenado) |
| Tipos de cuantizacion | Red: Q4_K + F32; cabeza DFlash: Q4_K + BF16 + F32; vision: Q4_1 + Q8_0 + BF16 + F32 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (con politica de uso adicional de Meta) |
| Formato de pesos | `.ggxf` (GGUF extendido con alineacion de 16384 bytes) |
| Vocabulario | 202.048 tokens |
| Tamano del archivo | 19.231.358.976 bytes, 1622 tensores |
| Parametros de muestreo | temperature 1.0, top_p 0.95, top_k 64 |
| Codificador de vision | 50 capas, ancho 1536, parches de 14 px fusionados 2x2 y proyectados a 6656 |

## Arquitectura y entrenamiento

La red es un transformer denso de 52 capas con atencion hibrida: 39 capas aplican una ventana deslizante de 2048 tokens y 13 capas atienden el contexto completo, lo que reduce el coste computacional en secuencias muy largas manteniendo acceso global en una fraccion de las capas. El vocabulario es de 202.048 tokens y el contexto entrenado alcanza 1.048.576 tokens. Meta entreno los pesos de 4 bits mediante destilacion con conciencia de cuantizacion (quantization-aware distillation), de modo que la version cuantizada forma parte del diseno y no es un post-procesado posterior.

La cabeza de borrador DFlash-2 es un drafter por bloques de 5 bloques que lee el flujo residual en 5 capas de la red, con tamano de bloque 16 y sin tabla de tokens ni matriz de salida propias (reutiliza las de la red). El codificador de vision tiene 50 capas de ancho 1536, parches de 14 pixeles fusionados 2x2 y proyeccion a 6656; sus tensores son identicos byte a byte al archivo INT4 de Meta. El re-host no convierte ningun tensor: los 1622 tensores se copiaron literalmente y se verificaron por sha256 el 2026-12-21. La unica clave anadida es `general.alignment = 16384` para alinear a la pagina de 16 KB de Apple silicon.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat incluida en el archivo.
- Procesamiento de imagen y video mediante el codificador de vision incluido (pipeline `image-text-to-text`).
- Razonamiento de contexto largo: hasta 1.048.576 tokens entrenados, con atencion completa en 13 de las 52 capas.
- Decodificacion especulativa nativa gracias a la cabeza DFlash-2 incluida en el mismo archivo.
- Generacion de codigo y matematicas: capacidad esperable por el entrenamiento de la familia, aunque no hay evaluaciones publicadas en este re-host.
- Soporte de tool calling y function calling: no disponible como dato explicito en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible como dato explicito.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de escritorio en macOS con vision: ChatOKF ejecuta el archivo en Metal y permite conversar sobre capturas de pantalla o documentos escaneados, aprovechando el codificador de vision integrado y la ventana de 1M tokens para mantener el historial completo de la sesion.
- Analisis de documentos extensos con imagenes: informes anuales, expedientes o manuales de cientos de paginas con figuras intercaladas pueden cargarse en una sola pasada gracias al contexto de 1.048.576 tokens y a las 13 capas de atencion global.
- Revision de codigo en repositorios grandes: el modelo puede recibir varios archivos de un proyecto en un unico prompt y razonar sobre dependencias entre ellos; la decodificacion especulativa con DFlash reduce la latencia en salidas largas.
- Extraccion estructurada de informacion de capturas y formularios: el pipeline `image-text-to-text` permite transcribir y normalizar datos de imagenes a JSON o tabla, util en flujos de digitalizacion.
- Prototipado de agentes locales sin conexion: al ser un archivo GGUF unico con licencia Apache 2.0, puede distribuirse dentro de una aplicacion de escritorio y ejecutarse sin depender de APIs externas.
- Resumen y preguntas sobre video: el codificador admite entradas de video segun la model card, util para generar actas o indices de contenido de grabaciones.
- Evaluacion comparativa de cuantizaciones: investigadores pueden medir el impacto de `UD-Q4_K_XL` frente a los GGUF oficiales de Meta usando el mismo snapshot fijado por hash.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor del re-host indica explicitamente que no mide velocidad, memoria ni respuestas, y que la model card solo cita el tamano y el hash del archivo. Para evaluaciones hay que consultar los repositorios originales de Meta y de Unsloth.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo pesa 19,2 GB; con overhead de contexto KV y buffers de ejecucion, se necesitan aproximadamente 22-26 GB de memoria unificada o VRAM para el contexto completo, y menos con ventanas reducidas.
- GPU recomendadas: Apple Silicon con al menos 32 GB de memoria unificada (Mac Studio, MacBook Pro de gama alta); en el ecosistema CUDA, GPU de 24 GB o mas quedan justas y se recomienda A100 40 GB, H100 o RTX 6000 Ada para contexto largo.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con contextos moderados; no cabe en iPhones ni iPads, segun advierte el autor.
- Opciones de despliegue: el formato `.ggxf` solo carga en ChatOKF; para llama.cpp, Ollama, vLLM o TGI hay que usar los archivos GGUF originales de Meta o Unsloth, ya que un archivo con tensores extra no carga en llama.cpp.
- Latencia y throughput: no disponible; no se han publicado mediciones para este archivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (este re-host) | 30B denso | 1.048.576 | Si | Apache 2.0 | GGUF/`.ggxf` en HF |
| Muse-Glimmer-1.5-30B-GGUF (Meta) | 30B denso | 1.048.576 | Si (archivo mmproj separado) | Apache 2.0 | GGUF oficial en HF |
| Muse-Glimmer-1.5-30B-GGUF (Unsloth) | 30B denso | 1.048.576 | Si (archivo mmproj separado) | Apache 2.0 | GGUF en HF |
| Modelos comparables de 30B multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia practica entre este re-host y los archivos oficiales es el empaquetado: un solo archivo con red, drafter y vision, alineado a 16 KB y con hash fijado, frente a tres archivos separados compatibles con llama.cpp.

## Limitaciones y advertencias

- El archivo `.ggxf` no es compatible con llama.cpp ni con el resto del ecosistema GGUF estandar; solo ChatOKF lo carga.
- Es un re-host no autoritativo: si los repositorios originales cambian, este snapshot queda congelado y puede divergir de futuras revisiones.
- Solo ingles: la etiqueta de idioma es `en`, sin soporte multilingue declarado.
- Riesgo de alucinacion: no hay evaluaciones publicadas en este archivo que cuantifiquen la tasa de errores; el autor remite a la model card de Meta.
- Licencia Apache 2.0 con politica de uso adicional de Meta (Muse Glimmer Usage Policy) que enumera usos prohibidos y colectivos no previstos; hay que leer ambos documentos antes de uso comercial.
- Los sesgos conocidos del modelo base no se documentan en la informacion disponible.
- El contexto de 1M tokens exige memoria considerable; en equipos de 24 GB habra que limitar la ventana practica.
- No hay mediciones de velocidad, memoria ni calidad para este archivo concreto.
- El autor advierte de que el modelo no cabe en ningun iPhone ni iPad.

## Enlaces

- Repositorio de este re-host: https://huggingface.co/leok7v/Muse-Glimmer-1.5-30B
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF oficiales de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Cuantizacion de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Licencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/blob/main/LICENSE
- Politica de uso: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Aplicacion ChatOKF: https://github.com/leok7v/ChatOKF
