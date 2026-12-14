# mlx-community/FastFrames-L-bf16-mlx

## Resumen

FastFrames-L (14B) es un modelo de generación de vídeo a partir de texto (text-to-video) desarrollado originalmente por Apple, aquí distribuido como port no oficial de la comunidad `mlx-community` al framework MLX para su ejecución en Macs con Apple Silicon. A partir de un prompt textual genera clips de 5 segundos: 81 fotogramas a 832x480 y 16 fps. El modelo combina tres componentes —un generador DiT, una red de refinamiento de KV y un decodificador de píxeles— y se apoya en un codificador de texto umT5-XXL.

Este repositorio concreto contiene el código del port, no los pesos: en la primera ejecución descarga los archivos originales de Apple (`dit`, `kv_refiner`, `pixel_decoder`, 30,6 GB) y el codificador umT5-XXL (11,4 GB) desde el repositorio de FastFrames-S. Es relevante ahora porque permite ejecutar localmente un modelo de generación de vídeo de 14B en hardware Apple Silicon sin depender de servicios en la nube, aunque con requisitos de memoria muy elevados (96 GB o más para los pesos bf16 por defecto).

La licencia es la Apple Machine Learning Research Model License (apple-amlr), que restringe el uso a investigación científica no comercial, lo que limita seriamente su adopción en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (generador) + red de refinamiento de KV + decodificador de píxeles; codificador de texto umT5-XXL |
| Parámetros totales | 14B (según nombre del modelo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (por defecto), 8-bit (`--q8`, solo matrices de proyección del DiT) |
| Idiomas soportados | no disponible |
| Licencia | apple-amlr (Apple Machine Learning Research Model License), solo investigación no comercial |
| Formato de pesos | safetensors (descargados de apple/FastFrames-L y mlx-community/FastFrames-S-bf16-mlx) |

## Arquitectura y entrenamiento

El modelo se compone de tres redes: un generador DiT (Diffusion Transformer), una red de refinamiento de KV y un decodificador de píxeles. La generación parte de embeddings de texto producidos por umT5-XXL (11,4 GB), que se cachean para evitar recalcularlos en prompts repetidos. El port MLX incluye una ruta rápida (`run.py`) y una ruta de referencia (`ff_ref.py`) que reproduce el comportamiento base; además, el código generaliza el port de FastFrames-S y ejecuta FastFrames-S de forma bit-idéntica con `--model S`.

No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo fases de RLHF o DPO. El port introduce una opción `--opts xcollapse=0 --decoder-dtype bf16` para reproducir los ajustes originales de Apple en los puntos donde el port se desvía. La cuantización `--q8` aplica 8 bits solo a las matrices de proyección del DiT, reduciendo el pico de memoria de 60 GiB a 48 GiB con un pequeño coste de precisión.

## Capacidades

- Generación de vídeo a partir de texto: clips de 5 segundos (81 fotogramas a 832x480, 16 fps).
- Control del número de fotogramas latentes mediante `--frames N` (N fotogramas latentes producen 4N-3 fotogramas de vídeo; por ejemplo, `--frames 5` genera 17 fotogramas en unos 15 s y 41 GiB).
- Generación por lotes con `python ffmlx/batch.py` para producir varios clips con una sola carga del modelo.
- Caché de embeddings de texto para acelerar prompts repetidos.
- Compatibilidad con FastFrames-S dentro del mismo código (`--model S`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Investigación en generación de vídeo: el modelo permite experimentar con prompts y semillas en local sobre Apple Silicon, útil para estudios académicos de difusión de vídeo sin depender de APIs externas.
- Prototipado de clips cortos para previsualización creativa: generar clips de 5 segundos a 832x480 para validar ideas de guion o storyboard antes de una producción mayor.
- Evaluación comparativa de ports MLX: el repositorio permite comparar FastFrames-S y FastFrames-L con el mismo prompt y semilla, lo que facilita estudios de escalado de calidad frente a coste computacional.
- Generación por lotes de material de demostración: con `batch.py` se pueden producir varios clips con una sola carga del modelo, adecuado para construir datasets de ejemplo o demos internas.
- Reproducción de resultados de Apple: la opción `--opts xcollapse=0 --decoder-dtype bf16` permite replicar los ajustes publicados por Apple para validar resultados de investigación.
- Pruebas de cuantización y eficiencia: la opción `--q8` permite medir el impacto de la cuantización de 8 bits en memoria y calidad, relevante para investigación sobre despliegue eficiente de modelos de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Sí se incluyen mediciones de rendimiento en un Apple M5 Max con 128 GB y mlx 0.32.4 para un clip de 81 fotogramas:

| Métrica | FastFrames-S | FastFrames-L |
|---|---|---|
| Rollout | 10,6–13,5 s | 81,5 s (80–86 s en cinco clips) |
| Por fotograma latente (4 fotogramas de vídeo) | 0,3–0,7 s | 2,65 s, subiendo a 4,8 s al llenarse la caché |
| Memoria pico durante el rollout | 10,6 GiB | 60,0 GiB |
| Memoria pico con 5 / 9 fotogramas latentes | no disponible | 40,7 / 45,5 GiB (1,21 GiB por fotograma latente) |
| Decodificación de 81 fotogramas | no disponible | no disponible |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 60 GiB de pico con pesos bf16 por defecto; 48 GiB con `--q8`; 40,7 GiB con 5 fotogramas latentes y 45,5 GiB con 9.
- Se requiere un Mac con 96 GB de memoria o más para los pesos bf16 por defecto. Con `--q8` el pico baja a 48 GiB, lo que debería caber en un Mac de 64 GB, aunque solo se ha probado en una máquina de 128 GB.
- GPU recomendadas: Apple Silicon (medido en M5 Max con 128 GB). No se documenta soporte para GPU NVIDIA ni CUDA.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) por el requisito de memoria y la dependencia de MLX/Apple Silicon.
- Opciones de despliegue: MLX (librería `mlx`, Python 3.10 o superior, `ffmpeg` en el PATH, unos 45 GB de disco para los pesos). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: rollout de 81,5 s por clip de 81 fotogramas en M5 Max; 2,65 s por fotograma latente subiendo a 4,8 s al llenarse la caché; un clip de prueba de 17 fotogramas tarda unos 15 s.
- Primera ejecución: descarga de 42 GB (30,6 GB de Apple más 11,4 GB de umT5-XXL). Se recomienda `hf auth login` porque una descarga anónima se ralentizó por debajo de 1 MB/s tras los primeros 10 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución / duración | Memoria pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastFrames-L (este port) | 14B | 832x480, 81 fotogramas (5 s, 16 fps) | 60 GiB bf16 / 48 GiB q8 | apple-amlr (no comercial) | MLX, Apple Silicon |
| FastFrames-S | no disponible | misma configuración de salida | 10,6 GiB | apple-amlr (no comercial) | MLX, Apple Silicon |
| Wan2.1-T2V-1.3B | 1,3B | no disponible | no disponible | no disponible | usado aquí solo como fuente del tokenizer umT5 |

No se dispone de datos suficientes para comparar con otros modelos de generación de vídeo de la misma categoría.

## Limitaciones y advertencias

- Licencia restrictiva: la Apple Machine Learning Research Model License permite uso, modificación y redistribución solo para investigación científica no comercial. No es apta para producción comercial.
- Port no oficial: no está hecho, revisado ni respaldado por Apple, y no tiene relación con Apple.
- Requisitos de memoria muy altos: 96 GB o más para bf16; la configuración `--q8` para 64 GB solo se ha probado en una máquina de 128 GB.
- Dependencia de Apple Silicon y MLX: no hay soporte documentado para CUDA ni para otras plataformas.
- Los clips generados no coinciden con los de Apple para los mismos prompts porque el ruido proviene del generador de MLX.
- La primera ejecución requiere una descarga de 42 GB; una descarga interrumpida reinicia el archivo actual.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible.
- Idiomas soportados: no disponibles; el comportamiento multilingüe no está documentado.
- El repositorio contiene código, no pesos; los pesos se descargan de repositorios de terceros y se verifica su SHA-256 contra la versión validada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/FastFrames-L-bf16-mlx
- Modelo base: https://huggingface.co/apple/FastFrames-L
- Port de FastFrames-S: https://huggingface.co/mlx-community/FastFrames-S-bf16-mlx
- Tokenizer umT5: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- MLX: https://github.com/ml-explore/mlx
- Licencia: https://huggingface.co/mlx-community/FastFrames-L-bf16-mlx/blob/main/LICENSE-APPLE-AMLR
- arXiv: 2611.23226
