# kandinskylab/KVAE-3D-3.0

## Resumen

KVAE-3D-3.0 es un tokenizador de vídeo causal desarrollado por Kandinsky Lab, publicado como autoencoder variacional (VAE) para su uso como componente de compresión latente en pipelines de difusión vídeo-a-vídeo. Convierte vídeo RGB en latentes continuos de 128 canales aplicando un factor de compresión de 4× en el eje temporal y 32× en cada eje espacial, lo que reduce drásticamente el coste computacional de los modelos de generación que lo consumen.

El modelo forma parte de la familia KVAE 3.0, junto con KVAE-Image 3.0 y KVAE-Audio-Stereo, y sustituye a las versiones 2.0 (t4s8 y t4s16) y 1.0. Su innovación principal frente a la generación anterior es el aumento de la compresión espacial de f16 a f32, manteniendo una arquitectura totalmente convolucional y alineando los latentes con características de V-JEPA durante el entrenamiento.

Es relevante ahora porque los pipelines de difusión para vídeo necesitan tokenizadores que reduzcan la dimensionalidad sin degradar la reconstrucción, y KVAE-3D-3.0 ofrece resultados competitivos en MCL-JCV (PSNR 32,26 dB, SSIM 0,878, LPIPS 0,161) frente a alternativas como FLUX.3-Action y MiniMax-H3, con licencia MIT y 1.124.851.587 parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Autoencoder variacional convolucional causal (video tokenizer) |
| Parámetros totales | 1.124.851.587 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa segmentos con `seg_len`, p. ej. 16) |
| Tipos de cuantización | No disponible (referencia en bfloat16) |
| Idiomas soportados | No disponible (modelo multimodal de vídeo, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch, `model_hub_mixin`) |

## Arquitectura y entrenamiento

KVAE-3D-3.0 es un VAE causal completamente convolucional. El codificador transforma vídeo RGB en una distribución latente con 128 canales y compresión 4×32×32 (tiempo × alto × ancho). Respecto a KVAE-3D-2.0 (f16t4), el codificador incorpora una etapa adicional de downsampling, el decodificador una etapa simétrica de upsampling y ambos añaden bloques residuales. La naturaleza convolucional permite inferencia a fotograma completo y procesamiento por segmentos temporales mediante cachés de bloques internas.

El entrenamiento alinea las representaciones latentes con características de V-JEPA. El decodificador se afina con imágenes y clips de vídeo, con una etapa de refinamiento a mayor resolución que mejora los resultados. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset. El modelo incluye normalización por canal de los latentes (`latent_mean` y `latent_std` cargados desde el checkpoint), activada por defecto en `config.json`.

## Capacidades

- Codificación de vídeo RGB a latentes continuos de 128 canales con compresión 4×32×32.
- Decodificación de latentes a vídeo reconstruido en el rango [-1, 1].
- Procesamiento causal por segmentos temporales con cachés internas (`seg_len`).
- Inferencia a fotograma completo gracias a su diseño convolucional.
- Normalización por canal de latentes conmutable (`use_latent_norm`).
- Alineación de latentes con características de V-JEPA para generación downstream.
- No soporta tool calling, agentes ni capacidades lingüísticas: es un componente de tokenización, no un modelo generativo de texto.

## Casos de uso

- Compresión latente en pipelines de difusión vídeo-a-vídeo: el modelo codifica el vídeo de entrada en latentes de 128 canales que el modelo de difusión procesa, reduciendo el coste de atención al operar sobre una rejilla 32× más pequeña espacialmente.
- Reconstrucción de vídeo 720p: con PSNR de 32,26 dB y SSIM de 0,878 en MCL-JCV, es adecuado para tareas de restauración, superresolución o transcodificación donde se requiere fidelidad perceptual alta.
- Preprocesamiento para entrenamiento de generadores de vídeo: sirve como tokenizador congelado que produce latentes alineados con V-JEPA, útiles para etapas de entrenamiento imagen-luego-vídeo.
- Edición de vídeo asistida por difusión: al trabajar en espacio latente comprimido, permite aplicar transformaciones sobre latentes y decodificar el resultado sin recomputar píxeles completos.
- Investigación en representaciones latentes de vídeo: su compresión 4×32×32 y 128 canales lo hacen útil para estudiar el equilibrio entre compresión y calidad de reconstrucción.
- Integración en sistemas de streaming por segmentos: el procesamiento causal con `seg_len` permite codificar flujos por bloques, usando una instancia de `KVAEVideo` por flujo concurrente.

## Benchmarks y rendimiento

Reconstrucción sobre MCL-JCV (720p). PSNR y SSIM: mayor es mejor; LPIPS: menor es mejor.

| Tokenizador | PSNR (dB) | SSIM | LPIPS |
|---|---:|---:|---:|
| FLUX.3-Action | 32,79 | 0,878 | 0,181 |
| MiniMax-H3 | 32,44 | 0,877 | 0,176 |
| KVAE-3D-3.0 | 32,26 | 0,878 | 0,161 |

La model card menciona una comparación de preferencia humana en generación frente a MiniMax, pero el contenido está truncado en la información disponible, por lo que no se incluyen esos datos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.124.851.587 parámetros en bfloat16, los pesos ocupan aproximadamente 2,25 GB, más el coste de activaciones para vídeo a resolución completa.
- GPU recomendadas: no disponibles en la información proporcionada; el entorno de referencia usa CUDA 12.8 y PyTorch 2.8.0.
- GPU de consumo: probablemente viable en GPUs con suficiente VRAM para los pesos y las activaciones de vídeo, pero no se confirma en la model card.
- Opciones de despliegue: repositorio oficial `kandinskylab/kvae` con la librería `kvae`, Python 3.11, PyTorch 2.8.0 y CUDA 12.8. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Compresión | Canales latentes | PSNR (MCL-JCV) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KVAE-3D-3.0 | VAE vídeo causal | 4×32×32 | 128 | 32,26 | MIT | Hugging Face |
| KVAE-3D-2.0 t4s16 | VAE vídeo causal | 4×16×16 | 64 | No disponible | No disponible | Hugging Face |
| FLUX.3-Action | Tokenizador vídeo | No disponible | No disponible | 32,79 | No disponible | No disponible |
| MiniMax-H3 | Tokenizador vídeo | No disponible | No disponible | 32,44 | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo generativo de texto ni un asistente: no soporta tool calling, razonamiento ni conversación.
- No se puede procesar vídeos independientes de forma concurrente ni intercalar sus fragmentos en la misma instancia del modelo; requiere una instancia `KVAEVideo` por flujo.
- El procesamiento por segmentos exige recortar altura y anchura a múltiplos de 32 y mantener 4n+1 fotogramas (`TruncVideo(32, 4)`).
- La normalización por canal está activada por defecto; mezclar `use_latent_norm` entre `encode` y `decode` produce reconstrucciones incorrectas.
- No hay datos publicados sobre sesgos, tasas de alucinación ni cobertura idiomática, al no ser un modelo lingüístico.
- La licencia MIT permite uso comercial, pero conviene verificar las dependencias del repositorio `kvae` y los pesos de terceros (V-JEPA) empleados en el entrenamiento.
- Los benchmarks de generación están incompletos en la información disponible; no se deben extrapolar conclusiones sobre calidad generativa a partir solo de la reconstrucción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kandinskylab/KVAE-3D-3.0
- Página del proyecto: https://kandinskylab.ai/open-source-kvae-3-en.html
- Repositorio GitHub: https://github.com/kandinskylab/kvae
- Informe técnico: https://huggingface.co/papers/2611.36545
- KVAE-Image 3.0: https://huggingface.co/kandinskylab/KVAE-2D-3.0
- KVAE-Audio-Stereo: https://huggingface.co/kandinskylab/KVAE-Audio-Stereo
- KVAE-Video 2.0 t4s8: https://huggingface.co/kandinskylab/KVAE-3D-2.0-t4s8
- KVAE-Video 2.0 t4s16: https://huggingface.co/kandinskylab/KVAE-3D-2.0-t4s16
- KVAE-Video 1.0: https://huggingface.co/kandinskylab/KVAE-3D-1.0
- Dataset MCL-JCV: https://mcl.usc.edu/mcl-jcv-dataset/
