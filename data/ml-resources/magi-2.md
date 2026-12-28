# ml-resources/MAGI-2

## Resumen

MAGI-2 es un modelo generativo de audio y video desarrollado por SandAI (repositorio alternativo `ml-resources/MAGI-2` en Hugging Face) que produce video y sonido en una sola pasada. Con 482.259.460.480 parámetros totales y unos 27.000 millones activos por token, emplea una arquitectura de transformer de difusión con capas de mezcla de expertos (MoE) y es capaz de generar a partir de texto (T2V), de texto más imagen inicial (I2V) y de texto más imágenes, videos y audio de referencia (R2V).

El modelo genera salida directamente a 540p o 720p, a 25 o 12,5 fps, con audio estéreo a 44,1 kHz, mediante 16 pasos de eliminación de ruido sin guía libre de clasificador (classifier-free guidance). Su relevancia técnica reside en la unificación de tokens de video, audio y texto en una única secuencia situada sobre un eje temporal común, lo que permite coherencia audiovisual sin módulos de sincronización externos.

El repositorio contiene únicamente los pesos del transformer de difusión (unos 965 GB en bf16); la inferencia se realiza con el código de SandAI-org/MAGI-2 y requiere encoders y VAE de terceros (Qwen3.5-27B, Wan2.2 VAE, EAR_VAE y un decodificador de video propio). El despliegue exige 8 GPU de aproximadamente 240 GB de memoria cada una, por lo que queda fuera del alcance de hardware de consumo.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión con 40 capas, tamaño oculto 6144; capas 2 a 37 con mezcla de expertos (256 expertos por cabeza, 8 activos por token), primeras dos y últimas dos densas; tokens de video, audio y texto en una única secuencia sobre un eje temporal común |
| Parámetros totales | 482.259.460.480 (~482B) |
| Parámetros activos | ~27B por token (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los pesos se publican en bf16) |
| Idiomas soportados | no disponible |
| Licencia | MAGI Model Community License Agreement v1.0 (licencia propia, no comercial gratuita; uso comercial con licencia escrita aparte) |
| Formato de pesos | safetensors (41 shards, ~965 GB en bf16) más `model.safetensors.index.json` y `audio_latent_stats.safetensors` |

Otros datos técnicos: precisión de publicación bf16; resolución de salida 540p o 720p; 25 o 12,5 fps; audio estéreo a 44,1 kHz; 16 pasos de muestreo sin classifier-free guidance.

## Arquitectura y entrenamiento

MAGI-2 es un transformer de difusión de 40 capas con tamaño oculto de 6144. Las capas 2 a 37 son capas de mezcla de expertos con 256 expertos por cabeza y 8 activos por token, mientras que las dos primeras y las dos últimas son densas. La innovación principal es que los tokens de video, audio y texto comparten una única secuencia colocada sobre un eje temporal común, de modo que el modelo modela conjuntamente la generación visual y sonora en lugar de utilizar dos redes acopladas por un sincronizador.

El modelo se compone de varios módulos externos: el transformer de difusión (este repositorio), un decodificador de video propio (sand-ai/MAGI-2-TurboVAED, 0,4 GB), el encoder de texto Qwen/Qwen3.5-27B (56 GB), el VAE de video Wan2.2_VAE.pth de Wan-AI/Wan2.2-TI2V-5B (2,8 GB, usado para codificar el primer fotograma y las referencias) y el VAE de audio earlab/EAR_VAE (`ear_vae_44k.pyt`, 0,6 GB). La generación directa a la resolución y frecuencia de salida indicadas evita etapas de superresolución o interpolación temporal.

No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se describen mecanismos de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de video a partir de texto (T2V), con audio acompañante generado en la misma pasada.
- Generación de video a partir de una imagen inicial más texto (I2V).
- Generación de video a partir de texto más imágenes, videos y audio de referencia (R2V).
- Generación de audio estéreo a 44,1 kHz conjuntamente con el video, con sincronización implícita en la secuencia compartida.
- Salida directa a 540p o 720p, a 25 o 12,5 fps, sin reescalado posterior.
- Muestreo eficiente: 16 pasos de denoising sin classifier-free guidance, lo que reduce el número de evaluaciones de red por muestra frente a configuraciones que sí usan CFG.
- Soporte de referencia audiovisual múltiple (imágenes, videos y audio) para condicionar el contenido generado.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, visión para comprensión de imágenes ni capacidades multilingües declaradas.

## Casos de uso

- Generación de clips publicitarios con sonido sincronizado: a partir de un guion y una imagen de producto (I2V) se obtiene un clip de hasta 720p a 25 fps con audio estéreo, evitando la fase de doblaje o efectos sonoros posterior.
- Prototipado de escenas para cine y animación: el modo R2V permite introducir como referencia fotogramas, clips y pistas de audio de un storyboard para que el modelo respete estilo, personajes y ambiente sonoro.
- Creación de contenido para redes sociales: la salida nativa a 540p y 12,5/25 fps con audio integrado cubre directamente los formatos verticales y horizontales habituales sin herramientas de postproducción.
- Investigación académica en generación multimodal audiovisual: la licencia permite uso académico y no lucrativo gratuito, y la arquitectura con tokens compartidos sobre un eje temporal común es una base para estudiar sincronización video-audio.
- Demostraciones y proyectos de código abierto sin ánimo de lucro: la licencia autoriza ejecutar, modificar y compartir tanto el modelo como sus salidas, lo que permite construir demos interactivas y conjuntos de datos de evaluación non-comerciales.
- Ampliación mediante fine-tuning y LoRA no comercial: la licencia permite derivados (fine-tunes, LoRAs, cuantizaciones) para fines no comerciales, útil para investigar adaptación de estilo o dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia: 8 GPU con aproximadamente 240 GB de memoria cada una. Cada GPU aloja unos 146 GB del transformer en bf16 y el pico de memoria es de aproximadamente 195 GB por GPU.
- GPU con 80 GB (A100, H100) o 141 GB (H200) no pueden alojar los pesos del transformer en bf16.
- No cabe en GPU de consumo: ni RTX 4090 (24 GB) ni hardware de gama alta consumer son viables para los pesos completos del transformer.
- Además del transformer hay que contabilizar los componentes auxiliares: encoder de texto Qwen3.5-27B (56 GB), VAE de video Wan2.2 (2,8 GB), VAE de audio EAR_VAE (0,6 GB) y decodificador TurboVAED (0,4 GB).
- Despliegue: la inferencia se ejecuta con `torchrun --nproc_per_node=8` sobre el repositorio SandAI-org/MAGI-2; existe imagen Docker y guía de memoria en el repositorio de código. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2 | 482B totales, ~27B activos (MoE) | no disponible | no disponible | MAGI Model Community License v1.0 (no comercial gratuita; comercial con licencia escrita) | Hugging Face (`ml-resources/MAGI-2`), código en SandAI-org/MAGI-2 |
| Wan2.2-TI2V-5B | ~5B | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face (Wan-AI/Wan2.2-TI2V-5B), usado aquí solo como proveedor de VAE |
| Qwen3.5-27B | ~27B | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face (Qwen/Qwen3.5-27B), usado aquí como encoder de texto |

No se dispone de benchmarks ni de comparativas de rendimiento frente a otros modelos de generación video-audio en la información proporcionada. Los dos modelos listados no son comparables en tarea: MAGI-2 los integra como componentes.

## Limitaciones y advertencias

- Licencia no comercial: todo uso por parte de una organización con ánimo de lucro, incluso la evaluación interna, requiere una licencia escrita separada (opensource@sand.ai). Ofrecer MAGI-2 como servicio alojado también requiere licencia escrita.
- Prohibición de entrenar otros modelos: no se pueden usar MAGI-2 ni sus salidas para entrenar, hacer fine-tuning o destilar otros modelos sin permiso escrito. Los derivados del propio MAGI-2 (fine-tunes, LoRAs, cuantizaciones) sí están permitidos con fines no comerciales.
- Redistribución: obligatorio conservar LICENSE y NOTICE, marcar los archivos modificados y nombrar los derivados como basados en MAGI; los receptores deben quedar sujetos a las mismas restricciones.
- Política de uso aceptable: todos los usos quedan sujetos al Anexo 1 de la licencia.
- Componentes de terceros: el encoder de texto, el VAE de Wan2.2 y ear-VAE no forman parte de este repositorio y se rigen por las licencias de sus autores respectivos.
- Requisitos de recursos muy altos: inferencia sobre 8 GPU de ~240 GB con pico de ~195 GB por GPU, lo que limita su uso a entornos de centro de datos.
- Riesgo de alucinación y sesgos: no se dispone de información publicada sobre sesgos, tasas de alucinación ni evaluación de seguridad en la documentación proporcionada.
- Idiomas y contexto: no se declaran idiomas soportados ni longitud de contexto, y no hay datos sobre el comportamiento del modelo con prompts en español.
- Al ser un modelo de generación audiovisual, no ofrece capacidades de comprensión de texto, razonamiento ni tool calling, y su uso en entornos de producción está condicionado por la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/ml-resources/MAGI-2
- Repositorio de código: https://github.com/SandAI-org/MAGI-2
- Decodificador de video: https://huggingface.co/sand-ai/MAGI-2-TurboVAED
- Text encoder: https://huggingface.co/Qwen/Qwen3.5-27B
- Video VAE: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Audio VAE: https://huggingface.co/earlab/EAR_VAE
- Descarga del repositorio oficial: `hf download sand-ai/MAGI-2 --local-dir ckpt/base`
- Contacto de licencia comercial: opensource@sand.ai
