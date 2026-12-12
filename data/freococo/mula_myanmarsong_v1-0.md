# freococo/Mula_MyanmarSong_v1.0

## Resumen

Mula_MyanmarSong_v1.0 es un modelo de generación de música y canto en birmano (myanmar) desarrollado por el creador independiente freococo. Se trata de un ajuste fino de parámetros completos del modelo HeartMuLa-oss-3B-happy-new-year, un transformer de 3.940 millones de parámetros que genera audio estéreo a 48 kHz a partir de texto. El modelo produce voces cantadas nativas en escritura Unicode birmana, voces en inglés y pistas puramente instrumentales, cubriendo estilos como jazz, rock, pop y baladas acústicas.

El modelo resuelve un problema concreto: la escasez de herramientas de generación musical de código abierto que funcionen con idiomas de bajos recursos como el birmano. Al estar construido sobre una base Apache-2.0 y publicarse con la misma licencia, permite uso comercial sin restricciones ni solicitudes de permiso, algo poco habitual en el ecosistema de generación de audio.

La relevancia actual radica en su accesibilidad de hardware: el autor documenta ejecución en una GPU gratuita de Google Colab T4 con 15 GB de VRAM, alcanzando entre 17 y 20 frames por segundo en estado estacionario con `torch.compile`. El repositorio ocupa 7,9 GB en total, con pesos en bf16 safetensors de 7,34 GB, y se apoya en el códec HeartCodec-oss-20260123 para la síntesis de audio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de generación texto-a-audio (HeartMuLa-oss-3B), ajuste fino de parámetros completos |
| Parámetros totales | 3,94 mil millones (3.94B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bf16; el autor menciona conversión de formatos para móvil como posibilidad, sin detallar métodos) |
| Idiomas soportados | birmano (my, Unicode) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, 7,34 GB) |

## Arquitectura y entrenamiento

El modelo parte de HeartMuLa-oss-3B-happy-new-year, un transformer de 3.940 millones de parámetros que opera como generador de audio condicionado por texto. La generación se completa con el códec neuronal HeartCodec-oss-20260123, que sintetiza audio estéreo a 48 kHz. El ajuste fino fue de parámetros completos (full-parameter fine-tuning), no un adaptador LoRA, lo que implica que todos los pesos del transformer base fueron actualizados durante el entrenamiento.

El entrenamiento se apoyó en el dataset freococo/tayawlay_myanmar_songs_lyrics, compuesto por letras de canciones birmanas. La model card no especifica el número de tokens de entrenamiento, la composición exacta del corpus ni si se aplicaron técnicas de RLHF o DPO. El autor indica que los pipelines de entrenamiento, optimización e inferencia se construyeron con asistencia de codificación de GEMINI NEON. La innovación principal es la adaptación de un modelo base multilingüe al canto nativo en birmano con marcado de secciones líricas (`[verse]`, `[chorus]`, etc.) y control de estilo mediante etiquetas.

## Capacidades

- Generación de canto en birmano con escritura Unicode nativa (မြန်မာစာ).
- Generación de voces cantadas en inglés.
- Producción de pistas puramente instrumentales (piano, guitarra acústica, etc.).
- Control de género y estilo musical mediante etiquetas de texto (jazz, rock, pop, baladas acústicas, pop rock).
- Control de adherencia al estilo e instrumentos mediante `cfg_scale` (recomendado 3.0).
- Estructuración de letras por secciones: `[intro]`, `[verse]`, `[chorus]`, `[bridge]`, `[outro]`.
- Generación de audio estéreo a 48 kHz.
- Control de duración máxima mediante el parámetro `max_sec`.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Producción musical independiente: un artista puede generar maquetas completas con voz birmana y acompañamiento instrumental a partir de una letra y una etiqueta de género, usando `cfg_scale=3.0` para asegurar la adherencia al estilo.
- Localización musical para el mercado birmano: estudios que necesiten adaptar canciones o crear jingles en birmano pueden generar voces nativas sin depender de cantantes disponibles, con audio a 48 kHz apto para mezcla.
- Creación de contenido para redes y vídeo: generación de fragmentos de 30 a 60 segundos con estructura `[verse]`/`[chorus]` para bandas sonoras de vídeos cortos, gracias a la baja latencia en GPU de consumo.
- Educación musical y experimentación: estudiantes pueden explorar cómo suenan distintas progresiones de género con letras propias en birmano, iterando rápidamente con semillas fijas (`seed=42`) para reproducibilidad.
- Investigación en generación de audio multilingüe: el modelo sirve como caso de estudio de ajuste fino de un modelo base de 3.94B a un idioma de bajos recursos, con dataset y pesos publicados bajo Apache-2.0.
- Prototipado en dispositivos de gama media: el autor contempla la conversión de formatos para builds móviles y cuantizadas, lo que permite integrar generación musical en aplicaciones móviles tras el proceso de conversión.
- Generación de música instrumental de fondo: usando `instrumental, acoustic guitar, piano` con `[intro]`/`[outro]`, se pueden producir pistas sin voz para podcasts, tiendas o presentaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor únicamente reporta métricas de rendimiento de inferencia: entre 17 y 20 frames por segundo en estado estacionario con `torch.compile` sobre una GPU T4 de 15 GB de VRAM en Google Colab.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15 GB en bf16, según la ejecución documentada en una T4 de 15 GB.
- GPU recomendadas: Google Colab T4 (gratuita), NVIDIA L4, RTX 3090, RTX 4090 y A100.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 (24 GB de VRAM); también en T4 de 15 GB.
- Opciones de despliegue: CLI mediante `infer.py` del repositorio heartlib, notebook de Google Colab (`Mula_MyanmarSong_v1_0.ipynb`) y scripts de inferencia propios. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 17 a 20 frames por segundo en estado estacionario con `torch.compile` en T4. No se especifican tiempos totales de generación por segundo de audio.
- Dependencias: transformers 4.57.6, tokenizers 0.22.1, huggingface-hub 0.36.2, torchtune 0.4.0, torchao 0.9.0, además de omegaconf, tiktoken, blobfile, vector-quantize-pytorch, einops, soundfile y safetensors.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mula_MyanmarSong_v1.0 | 3,94B | no disponible | birmano, inglés | Apache-2.0 | Hugging Face (0 descargas) |
| HeartMuLa-oss-3B-happy-new-year (base) | 3,94B | no disponible | no disponible en la información | Apache-2.0 | Hugging Face |
| Otras alternativas de generación musical | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de generación musical texto-a-audio en la documentación proporcionada, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- El autor declara explícitamente que no es especialista ni institución y que el modelo "no es perfecto y cometerá errores".
- El modelo se entrega "AS IS" sin garantía de ningún tipo; el autor no asume responsabilidad por resultados derivados, incluidos usos médicos, legales o de seguridad crítica.
- Riesgo de alucinación y de pronunciación incorrecta en letras birmanas o inglesas no vistas durante el entrenamiento; no se documentan evaluaciones de calidad objetivas.
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre un dataset específico de letras birmanas, puede reflejar los sesgos de ese corpus.
- Limitaciones de idioma: solo se documentan birmano e inglés; no se garantiza calidad en otros idiomas.
- Longitud de contexto no especificada, lo que dificulta planificar generaciones de larga duración.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; el autor solicita crédito a esta página y al proyecto HeartMuLa, aunque no lo impone como condición legal.
- El autor pide no usar el modelo para autolesión, acoso, odio, fraude o abuso malicioso.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni reportes de uso en producción.
- Dependencia del códec HeartCodec-oss-20260123 para la síntesis de audio, lo que añade un componente externo al despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/freococo/Mula_MyanmarSong_v1.0
- Modelo base: https://huggingface.co/HeartMuLa/HeartMuLa-oss-3B-happy-new-year
- Dataset de entrenamiento: https://huggingface.co/datasets/freococo/tayawlay_myanmar_songs_lyrics
- Repositorio heartlib: https://github.com/HeartMuLa/heartlib
- Paper de referencia (arXiv): https://arxiv.org/abs/2601.10547
- Muestra de audio: https://huggingface.co/freococo/Mula_MyanmarSong_v1.0/resolve/main/sample/ba_tway_lae_jazz.mp3
