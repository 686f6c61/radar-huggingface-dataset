# mlx-community/BuzzASR-slovenian-mlx-8bit

## Resumen

BuzzASR-slovenian-mlx-8bit es una conversión al formato MLX con cuantización de 8 bits del modelo BuzzASR/slovenian, un sistema de reconocimiento automático del habla (ASR) especializado en esloveno. La conversión la mantiene la organización mlx-community, que adapta modelos de pesos abiertos para su ejecución eficiente en el framework MLX de Apple, orientado a chips Apple Silicon (series M). El modelo base es un Whisper, según indican las etiquetas del repositorio, por lo que hereda su arquitectura encoder-decoder transformer.

El modelo resuelve la transcripción de audio a texto en esloveno, un idioma de bajos recursos en el ecosistema ASR, y su empaquetado en MLX con cuantización de 8 bits reduce el peso y facilita la inferencia local en equipos Apple. Con 1.541.570.560 parámetros y un repositorio de 1,6 GB, es un modelo de tamaño medio que puede ejecutarse en hardware de consumo con memoria unificada suficiente.

Es relevante para desarrolladores que necesitan transcripción en esloveno en local, sin depender de servicios en la nube, y que trabajan en el ecosistema Apple. Al estar publicado bajo licencia MIT, su uso comercial está permitido sin restricciones significativas, lo que lo hace atractivo para integraciones en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 1.541.570.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | esloveno (sl) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base BuzzASR/slovenian se etiqueta como Whisper, lo que implica una arquitectura transformer encoder-decoder con atención estándar, diseñada originalmente para ASR multilingüe. La conversión de mlx-community aplica cuantización de 8 bits sobre los pesos y los empaqueta en safetensors para su uso con MLX. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino supervisado o preferencias en la información proporcionada.

La innovación principal de esta ficha es el propio proceso de conversión y cuantización: reducir la huella de memoria del modelo para permitir inferencia local en Apple Silicon, manteniendo la calidad del reconocimiento en esloveno. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla en esloveno: transcripción de audio a texto.
- Procesamiento de audio de entrada con la arquitectura encoder de Whisper.
- Generación de transcripciones mediante decodificación autoregresiva del decoder.
- Ejecución local en Apple Silicon mediante el framework MLX.
- Cuantización de 8 bits para reducir requisitos de memoria.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción de reuniones en esloveno: el modelo convierte grabaciones de audio en actas de texto, ejecutándose localmente en un Mac con chip M para preservar la privacidad de las conversaciones.
- Subtitulado de vídeo en esloveno: integración en un pipeline que procesa pistas de audio y genera archivos de subtítulos, aprovechando la licencia MIT para uso comercial.
- Asistentes de voz para aplicaciones eslovenas: transcripción en tiempo casi real de comandos de voz en un producto local, sin enviar audio a servidores externos.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenido en esloveno, desplegable en equipos de consumo.
- Investigación lingüística: creación de corpus transcritos de esloveno para estudios de fonética o análisis de habla, con control total sobre los datos.
- Prototipado rápido en macOS: validación de ideas de producto de voz en esloveno usando MLX, sin necesidad de infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: con cuantización de 8 bits y 1,54 mil millones de parámetros, el peso ronda los 1,6 GB; se recomienda al menos 4 GB de memoria unificada libre para inferencia con margen.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el uso de MLX; no aplica a GPU NVIDIA de forma nativa.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada suficiente; no está pensado para GPU discretas NVIDIA o AMD.
- Opciones de despliegue: MLX (mlx-lm/mlx-audio según el caso), con posible conversión a otros formatos si se requiere, aunque el repositorio está orientado a MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BuzzASR-slovenian-mlx-8bit | 1,54 B | no disponible | esloveno | MIT | Hugging Face (MLX, 8 bits) |
| BuzzASR/slovenian (base) | no disponible | no disponible | esloveno | MIT (según repo derivado) | Hugging Face |
| Whisper large-v3 | 1,55 B | 30 s de audio (ventana típica) | multilingüe | MIT | Hugging Face, múltiples formatos |

La comparación con Whisper large-v3 es aproximada en tamaño; el modelo base de BuzzASR no documenta sus especificaciones completas en la información disponible. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Especializado únicamente en esloveno; no debe esperarse buen rendimiento en otros idiomas.
- No se documentan evaluaciones de sesgo ni de robustez ante acentos o ruido de fondo.
- Riesgo de alucinación en transcripciones, especialmente con audio de baja calidad o solapamiento de hablantes.
- La cuantización de 8 bits puede degradar ligeramente la precisión frente al modelo base en algunos casos.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base BuzzASR/slovenian por si hubiera requisitos adicionales.
- Dependencia del ecosistema MLX y Apple Silicon; no es directamente portable a otros backends sin conversión.
- No se dispone de información sobre longitud máxima de audio procesable ni sobre el contexto efectivo.

## Enlaces

- [Hugging Face: mlx-community/BuzzASR-slovenian-mlx-8bit](https://huggingface.co/mlx-community/BuzzASR-slovenian-mlx-8bit)
- [Modelo base: BuzzASR/slovenian](https://huggingface.co/BuzzASR/slovenian)
- [Framework MLX](https://github.com/ml-explore/mlx)
