# ahoybrotherbear/MiniCPM-o-5_5-MLX-bf16

## Resumen
MiniCPM-o 5.5 es un modelo "any-to-any" desarrollado por OpenBMB que acepta texto, imagen y audio como entrada y puede generar texto y voz como salida. Esta ficha corresponde a la conversión a formato MLX en precisión completa (BF16) realizada por el usuario ahoybrotherbear para su ejecución en Apple silicon mediante mlx-vlm.

El modelo original consta de 35.944.819.504 parámetros (aproximadamente 35,9 mil millones) con arquitectura de mezcla de expertos (MoE) y unos 3.000 millones de parámetros activos por token, según indica la model card. La conversión mantiene los pesos originales sin cuantizar, renombrados y reordenados para MLX, y está pensada como base para crear cuantizaciones propias.

Su relevancia radica en ser una alternativa de código abierto (licencia Apache-2.0) a los modelos omnicanales cerrados, con soporte de conversación en vivo según el proyecto original. No obstante, esta conversión MLX está en desarrollo y requiere una versión de mlx-vlm aún no publicada para poder cargar los pesos.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer multimodal any-to-any (familia MiniCPM-o) |
| Parametros totales | 35.944.819.504 (35,9 B) |
| Parametros activos | Aproximadamente 3 B (según la model card del autor) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 sin cuantizar (la model card indica que sirve para crear cuantizaciones propias) |
| Idiomas soportados | inglés y chino (en, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
Según la información disponible, el modelo es un MiniCPM-o 5.5 de 35,9 mil millones de parámetros totales con arquitectura MoE y aproximadamente 3.000 millones de parámetros activos. Es un modelo omnicanal "any-to-any": procesa texto, imágenes y audio, y genera tanto texto como voz. La arquitectura concreta de los módulos de visión y de audio, el número de expertos, el mecanismo de enrutamiento y la atención empleada no están documentados en la información disponible.

Esta conversión no implica entrenamiento ni cuantización: se trata de los pesos BF16 originales de openbmb/MiniCPM-o-5_5 con los nombres y el diseño que requiere MLX. El autor indica que, siguiendo la convención de mlx-vlm para esta familia, a los pesos de normalización se les suma 1. No se dispone de información sobre tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones técnicas del modelo original.

## Capacidades
- Entrada de texto, imagen y audio; salida de texto y voz (síntesis de voz con clonación mediante audio de referencia).
- Transcripción exacta de grabaciones de audio.
- Descripción y comprensión de imágenes a partir de una pregunta en lenguaje natural.
- Generación de voz con un decodificador de voz descargado aparte (unos 0,8 GB la primera vez; el autor menciona además un archivo adicional de 83 MB para la conversación en vivo).
- Idiomas: inglés y chino.
- Funcionamiento de un turno cada vez en la compilación de prueba del autor; la conversación en vivo (escucha simultánea e interrupción) está en desarrollo para esta conversión.
- Soporte de tool calling, agentes, razonamiento de múltiples pasos y modo thinking: no disponible en la información proporcionada.

## Casos de uso
- Traducción entre inglés y chino con audio: se graba una frase en un idioma, el modelo la transcribe y puede responder con voz en el otro, aprovechando la entrada de audio y la salida de voz en un único modelo.
- Accesibilidad para personas con discapacidad visual: el usuario fotografía un documento o entorno y el modelo describe el contenido en inglés o chino, y opcionalmente lo lee en voz alta.
- Asistente de voz local en un Mac con Apple silicon: procesando localmente en MLX, sin dependencia de la nube, con entrada de micrófono y salida de voz.
- Atención al cliente bilingüe: como modelo any-to-any puede gestionar turnos con imagen y audio en inglés y chino; la conversación en vivo dependerá de la versión final de mlx-vlm.
- Creación de cuantizaciones: al ser los pesos BF16 originales, este repositorio sirve de base para generar variantes de 4 o 8 bits con MLX.
- Automatización de correos de voz: el usuario envía una nota de voz, el modelo la transcribe y redacta una respuesta textual disponible para reenviar o escuchar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Tamaño del repositorio: 71,9 GB en disco, lo que exige una máquina con al menos aproximadamente 72 GB de memoria unificada para cargar los pesos BF16.
- Requiere Apple silicon; no está documentado el mínimo de GPU, aunque por el tamaño son necesarios equipos con 64 GB o más de memoria unificada (los modelos M2 Ultra y M3 Ultra son los candidatos naturales).
- No cabe en GPUs de consumo aisladas (RTX 4090 de 24 GB) en BF16; se necesitaría cuantizar.
- Opciones de despliegue: mlx-vlm (pendiente de la versión que soporte MiniCPM-o 5.5) y, para conversación en vivo en Mac, los GGUF oficiales openbmb/MiniCPM-o-5_5-gguf con llama.cpp-omni.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM-o-5_5-MLX-bf16 (este) | 35,9 B MoE (≈3 B activos) | no disponible | Apache-2.0 | Hugging Face, mlx-vlm en desarrollo | BF16 para Apple silicon |
| openbmb/MiniCPM-o-5_5 (original) | 35,9 B MoE (≈3 B activos) | no disponible | Apache-2.0 | Hugging Face | Modelo base oficial |
| openbmb/MiniCPM-o-5_5-gguf | 35,9 B MoE (≈3 B activos) | no disponible | Apache-2.0 | Hugging Face | Cuantizado, compatible con llama.cpp-omni |
| Otras alternativas omnicanales | no disponible | no disponible | no disponible | no disponible | No hay datos en la información proporcionada |

## Limitaciones y advertencias
- Esta conversión está en desarrollo: la model card indica que los archivos no se pueden cargar hasta que se publique el soporte de MiniCPM-o 5.5 en mlx-vlm.
- El autor afirma no haber ejecutado esta versión concreta; sí la variante de 4 bits generada a partir de los mismos pesos.
- La conversación en vivo (escucha simultánea, interrupción) no está disponible todavía en esta vía MLX.
- Solo inglés y chino; el español no está listado como idioma soportado.
- Riesgo de alucinación, sesgos y comportamiento en producción sin evaluar: no hay datos disponibles.
- Licencia Apache-2.0 con crédito a OpenBMB; las restricciones concretas de atribución comercial no se detallan en la información disponible.
- El audio de referencia para la síntesis de voz debe ser de uso permitido por el usuario.
- El repositorio pesa 71,9 GB, lo que limita su despliegue a equipos con memoria unificada muy alta.

## Enlaces
- Repositorio Hugging Face de la conversión: https://huggingface.co/ahoybrotherbear/MiniCPM-o-5_5-MLX-bf16
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Versión GGUF oficial: https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf
- mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- llama.cpp-omni: https://github.com/OpenBMB/llama.cpp-omni
- Perfil de OpenBMB en Hugging Face: https://huggingface.co/openbmb
