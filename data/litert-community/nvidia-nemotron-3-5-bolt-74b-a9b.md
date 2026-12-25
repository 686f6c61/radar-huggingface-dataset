# litert-community/NVIDIA-Nemotron-3.5-Bolt-74B-A9B

## Resumen

NVIDIA-Nemotron-3.5-Bolt-74B-A9B en formato LiteRT-LM es una cuantizacion mixta a int4 del modelo vision-language Nemotron 3.5 Bolt 74B-A9B de NVIDIA, publicada por la comunidad litert-community para el runtime LiteRT-LM de Google. Se trata de un modelo imagen-texto-a-texto (pipeline `image-text-to-text`) que acepta texto e imagenes como entrada y genera respuestas en texto, con modo de razonamiento ("thinking") activado por defecto y desactivable.

El modelo es de tipo MoE segun el nombrado (74B parametros totales y A9B, es decir, 9B activos), pensado para ejecutarse en hardware de Apple silicon. Esta ficha concreta es un paquete `.litertlm` de 44,4 GB, cuantizado a int4 mixto con una ventana de contexto de 4.096 tokens, frente a los 256K que ofrece la version original en BF16. La propia model card advierte que esta variante es para preguntas cortas y no para tareas de muchos pasos.

Su relevancia ahora es practica: permite ejecutar un modelo NVIDIA de 74B parametros en local sobre un Mac de Apple silicon sin depender de GPU empaquetadas o servicios en la nube, con vision, razonamiento y seis idiomas declarados (en, es, fr, de, it, ja). El modelo se actualizo el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixed int4, segun nombre A9B con 9B activos) |
| Parametros totales | 74B |
| Parametros activos | 9B (segun nomenclatura A9B) |
| Longitud de contexto | 4096 tokens en esta variante (original: hasta 256K) |
| Tipos de cuantizacion | Int4 mixta (`mixed_int4_ekv4096`) |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | openmdw-1.1 |
| Formato de pesos | `.litertlm` (LiteRT-LM, 44,4 GB) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron 3.5 Bolt 74B-A9B (referencia `nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16`), una arquitectura Mixture of Experts de 74B parametros totales con 9B activos, segun el sufijo A9B del nombre. Es multimodal: procesa imagenes y texto (encoder de imagen separado del backbone de lenguaje) y produce texto.

Esta publicacion no es un modelo entrenado de nuevo, sino una cuantizacion int4 mixta con clave-valor de contexto limitada a 4096 tokens (`ekv4096`), empaquetada para el runtime LiteRT-LM de Google AI Edge. Segun la model card, el archivo se probo unicamente en un Apple M4 Max con 128 GB, con LiteRT-LM 0.21.0 (macOS 27.0, Python 3.14.6) y el backend de GPU para el modelo con el encoder de imagen en CPU. El manifest del paquete declara capacidades de vision, razonamiento con `control: switch` (etiquetas think activables y desactivables) y `audio: false`. No se han proporcionado detalles sobre la composicion del dataset de entrenamiento, RLHF/DPO ni tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno y respuestas directas.
- Razonamiento con modo "thinking" activado por defecto, desactivable con la opcion `--no-think` o via `ThinkingConfig(enable_thinking=False)`.
- Vision: entrada imagen-texto-a-texto, admite JPEG y PNG.
- Capacidades multilingues en ingles, espanol, frances, aleman, italiano y japones.
- Aritmetica basica y problemas de razonamiento (ver ejemplo de la model card: calculo de duracion de un viaje).
- Compatible con el stack LiteRT-LM para inferencia local en macOS sobre GPU de Apple silicon.
- Streaming de tokens separando el canal de pensamiento ("thought") de la respuesta final.
- No incluye soporte de audio (`audio: false`).
- No se documenta soporte explicitamente de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistentes locales de escritorio en Mac: el modelo se ejecuta en GPU de Apple silicon, por lo que puedes integrarlo como asistente offline en una app macOS sin enviar datos a la nube y manteniendo privacidad en el dispositivo.
- Analisis de imagenes en local: clasificacion, descripcion y VQA sobre capturas o fotografias con prompts de un turno, aprovechando la entrada `image-text-to-text` con el encoder de imagen en CPU.
- Demos y prototipado de modelos de 74B en portatil: util para evaluar el comportamiento de un MoE de 74B real en una Apple M4 Max antes de decidir sobre despliegues mayores o en servidor.
- Resolucion de problemas matematicos cortos y cuentas simples: con modo thinking, sigue cadenas de razonamiento cortas para ejercicios de aritmetica o conversion de unidades paso a paso.
- Asistencia a programadores en tareas acotadas: explicacion de fragmentos concretos, generacion de funciones pequenas o conversion de snippets dentro de 4.096 tokens.
- Soporte multilingue offline en seis idiomas: traducciones y respuestas en en, es, fr, de, it o ja para aplicaciones que operan en local y necesitan cobertura europea y japonera sin conexion.
- Prototipos de razonamiento visual: responder consultas sobre diagramas o graficos simples con cadena de pensamiento activada y truncado controlado (por ejemplo, con presupuesto de 1.024 tokens segun el ejemplo de la model card).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta rendimiento de inferencia en Apple M4 Max con 128 GB: 38,1 tokens por segundo tras un prompt de 1.024 tokens, con hasta 42,1 GB de memoria en uso para texto y 47,7 GB cuando se anade una imagen, con LiteRT-LM 0.21.0 sobre macOS 27.0.

## Requisitos de hardware

- VRAM/memoria: hasta 42,1 GB para texto y 47,7 GB con imagen en Apple M4 Max 128 GB (medido por el autor); con 64 GB no se probo.
- GPU recomendadas: Apple M4 Max con 128 GB (unica plataforma verificada); Linux, Windows y Mac con 64 GB no se probaron.
- Tamano del archivo: 44,4 GB de descarga.
- Despliegue: LiteRT-LM 0.21.0 o superior, Python 3.11+, runtime `litert-lm` y `huggingface_hub` para descarga; el backend de imagen debe ejecutarse en CPU (`vision_backend=lm.Backend.CPU()`) porque el encoder tiene pasos no soportados por el backend GPU actual.
- Latencia y throughput: 38,1 tokens/s con prompt de 1.024 tokens en M4 Max 128 GB; velocidad segun la model card aun en optimizacion.
- Nota de produccion: la model card recomienda `cache_dir=":nocache"` porque reutilizar la cache compilada de GPU de ejecuciones previas puede producir respuestas incorrectas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B (LiteRT-LM int4) | 74B | 9B | 4096 | Si | openmdw-1.1 | LiteRT-LM, macOS Apple silicon |
| NVIDIA/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 (original) | 74B | 9B | Hasta 256K | Si | no disponible en la informacion | Hugging Face, formato BF16 |
| Otras comparativas (Llama, Qwen, Gemma equivalentes de 70B) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La ventaja clave de la variante LiteRT-LM frente al original BF16 es la huella de memoria (44,4 GB de archivo y ~42-48 GB en ejecucion frente a lso cientos de GB del BF16), a costa de reducir el contexto de 256K a 4.096 tokens.

## Limitaciones y advertencias

- Contexto reducido a 4096 tokens compartido entre pregunta, imagen, razonamiento y respuesta: inapropiado para tareas largas o agentes multi-paso.
- El razonamiento consume parte de los 4096 tokens; la model card recomienda presupuestarlo (por ejemplo, 1.024 tokens con truncado) para dejar espacio a la respuesta.
- Verificado solo en Apple M4 Max 128 GB con macOS 27.0; comportamiento en otros equipos, Windows o Linux no esta comprobado.
- Bug conocido en el runtime: reutilizar la cache compilada de GPU puede dar respuestas incorrectas; se recomienda `cache_dir=":nocache"`.
- El encoder de imagen no puede correr completamente en GPU en esta version, lo que puede reducir velocidad con imagenes.
- Riesgo de alucinacion no cuantificado en la informacion disponible (no se publican benchmarks de hallucination).
- Sesgos conocidos: no disponibles; al estar entrenado sobre datos web y multilingues, puede reflejar sesgos de esos corpus.
- Licencia openmdw-1.1: revisa los terminos completos en https://openmdw.ai/license/1-1/ antes de uso comercial; la licencia HF figura como `other`.
- Modelo recien creado (24/12/2026) y sin likes ni descargas registradas: sin senales de validacion comunitaria.
- El codigo de ejemplo de la model card se corta al final del README; consulta el repositorio LiteRT-LM para la version completa de `run.py`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/NVIDIA-Nemotron-3.5-Bolt-74B-A9B
- Modelo base en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Imagen de ejemplo usada en la model card: https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/pipeline-cat-chonk.jpeg
