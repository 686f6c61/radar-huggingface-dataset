# indhic-ai/MiniMax-H3-CrispVAE

## Resumen

MiniMax-H3 CrispVAE es un decodificador de vídeo (VAE decoder) publicado por el usuario indhic-ai para los latentes del modelo MiniMax-H3. No es un modelo generativo completo: recibe latentes normalizados con el mismo formato que el VAE de vídeo de H3 y devuelve fotogramas en el mismo layout, por lo que se usa como sustituto del decodificador original en pipelines de image-to-video. La codificación sigue dependiendo del VAE de H3 y el VAE de audio no se modifica.

Técnicamente parte de Sol-H3-VAE de NVIDIA (24 capas, backbone NonCausalViT3D) y le añade un ancla de contenido a escala de clip y una pequeña cabeza de detalle, entrenadas contra el VAE de 36 capas de H3. El resultado es un decodificador más rápido (1,66 s para 5 s de vídeo 1280x736 y 4,70 s para 15 s en una RTX 5090 con implementación tela en INT8, entre 2,2 y 2,4 veces más rápido que la build tiled INT8 del VAE de 36 capas) y con más microdetalle en latentes de difusión crudos (poros, suciedad, pelo).

Su relevancia es práctica: reduce el cuello de botella de decodificación en flujos de generación de vídeo y se distribuye con un nodo de ComfyUI en PyTorch puro, sin dependencias de Triton, FlashAttention-4 ni QuACK. El repositorio ocupa 5,1 GB e incluye pesos en INT8 (1,557 GiB) y BF16 (3,055 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE decoder basado en NonCausalViT3D (24 capas) con ancla de contenido por clip y cabeza de detalle |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana espacial de 16x16 tokens sobre ventanas temporales de 5 latentes) |
| Tipos de cuantizacion | INT8 (convrot) y BF16 |
| Idiomas soportados | no disponible (modelo de vídeo, sin entrada de texto) |
| Licencia | minimax-h3-community-license-agreement (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (`minimax_h3_crispvae_int8_convrot.safetensors`, `minimax_h3_crispvae_bf16.safetensors`) |

## Arquitectura y entrenamiento

El backbone es el layout de Sol-H3-VAE de NVIDIA: un NonCausalViT3D de 24 capas que opera sobre ventanas espaciales de 16x16 tokens y ventanas temporales de 5 latentes. Sobre esa base, CrispVAE incorpora dos componentes nuevos: un ancla de contenido a escala de clip y una cabeza de detalle de pequeño tamaño. El modelo se entrena como fine-tuning de Sol-H3-VAE (relación `base_model_relation: finetune` en los metadatos) tomando como referencia el VAE de 36 capas de MiniMax-H3.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, algo esperable en un decodificador de VAE. La innovación destacable es de eficiencia: el decodificador ya transmite por bloques (streaming block by block), de modo que los ajustes de decodificación por tiles se ignoran, y la cuantización INT8 con convrot reduce el fichero a 1,557 GiB. En PyTorch el fichero INT8 se expande a BF16 al cargar, por lo que el ahorro es de descarga y disco, no de VRAM ni de tiempo.

## Capacidades

- Decodificación de latentes de vídeo de MiniMax-H3 a fotogramas, con el mismo layout de salida que el VAE de vídeo de H3.
- Entrada esperada: tensor de latentes normalizados con forma `[B, 24, T, H, W]`; salida: `[B, F, 16H, 16W, 3]` en float32 en rango [0, 1], en CPU.
- Decodificación rápida con streaming por bloques, sin necesidad de tiling manual.
- Mayor microdetalle sobre latentes de difusión crudos: poros de piel, suciedad y pelo.
- Integración con ComfyUI mediante nodo propio ("Load MiniMax-H3 CrispVAE" y "MiniMax-H3 CrispVAE Decode") en PyTorch puro, sin Triton, FlashAttention-4 ni QuACK.
- Integración con la herramienta tela mediante detección automática del decodificador a partir del fichero (`--video-vae-decode`).
- No incluye codificador: la codificación debe hacerse con el VAE de H3. El VAE de audio no se modifica.
- No es un modelo de texto: no hay generación de lenguaje, tool calling, razonamiento ni capacidades multilingües.

## Casos de uso

- Aceleración de pipelines de image-to-video en producción: sustituir el decodificador de 36 capas por CrispVAE reduce el tiempo de decodificación entre 2,2 y 2,4 veces (1,66 s para 5 s de vídeo 1280x736 en RTX 5090 con INT8), lo que permite más generaciones por hora en el mismo hardware.
- Flujos de trabajo en ComfyUI: el nodo en PyTorch puro evita instalar kernels especializados (Triton, FlashAttention-4, QuACK), simplificando el despliegue en entornos de usuario final y en máquinas con drivers problemáticos.
- Renderizado de planos con primeros planos de piel y cabello: la cabeza de detalle añade poros, suciedad y pelo sobre latentes de difusión crudos, útil en publicidad, moda o retrato donde el microdetalle es el criterio de calidad.
- Vídeos largos de hasta 15 s: la decodificación en 4,70 s para 15 s a 1280x736 hace viable la generación de clips largos en una sola pasada sin trocear la decodificación.
- Evaluación comparativa de VAE: el repositorio incluye clips lado a lado (Sol vs CrispVAE y VAE de 36 capas FP16 vs CrispVAE) sobre prompts retenidos, útiles como referencia para decidir qué decodificador usar en un pipeline concreto.
- Investigación sobre decodificadores de vídeo: al ser un fine-tuning documentado de Sol-H3-VAE con ancla de contenido y cabeza de detalle, sirve como base para experimentos de post-entrenamiento de decodificadores sobre latentes de H3.
- Despliegue con tela: la detección automática del decodificador permite cambiar de VAE sin reescribir la configuración del pipeline, siempre que se use una build de desarrollo de tela (la implementación C++/CUDA no está aún en una release pública).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos son tiempos de decodificación medidos por el autor:

| Escenario | Tiempo | Hardware / configuración |
|---|---|---|
| 5 s de vídeo 1280x736 | 1,66 s | RTX 5090, tela, INT8 |
| 15 s de vídeo 1280x736 | 4,70 s | RTX 5090, tela, INT8 |
| Comparación con VAE de 36 capas tiled INT8 | 2,2-2,4x más rápido | RTX 5090, tela, INT8 |

La model card cita además tiempos de NVIDIA para Sol (5,0 s) y para el VAE de 36 capas FP16 (12,5 s), medidos por NVIDIA a 768p; no son mediciones del autor.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El fichero INT8 ocupa 1,557 GiB y el BF16 3,055 GiB; en PyTorch el INT8 se expande a BF16 al cargar, por lo que la huella en VRAM se acerca a la del BF16 más las activaciones de decodificación.
- GPU recomendadas: RTX 5090 para las cifras publicadas (1,66 s / 4,70 s). No se han publicado mediciones en A100, H100 ni otras GPU.
- GPU de consumo: el tamaño de pesos (3,055 GiB en BF16) sugiere que cabe en GPUs de consumo con 8 GB o más, aunque no hay datos de rendimiento publicados para esas tarjetas.
- Opciones de despliegue: ComfyUI (nodo propio), Python con el módulo `crispvae` (`load_crispvae`, `decode_latent`) y tela (con build de desarrollo, no en release pública). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un decoder de vídeo.
- Latencia y throughput: 1,66 s para 5 s de vídeo y 4,70 s para 15 s a 1280x736 en RTX 5090 con tela INT8.

## Comparativa con modelos similares

| Modelo | Tipo | Capas / tamaño | Velocidad decodificación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3 CrispVAE | Decoder de vídeo (fine-tuning de Sol-H3-VAE) | 24 capas; 1,557 GiB INT8 / 3,055 GiB BF16 | 1,66 s (5 s) y 4,70 s (15 s) en RTX 5090, tela INT8 | minimax-h3-community-license-agreement | Hugging Face, ComfyUI, tela (build dev) |
| Sol-H3-VAE (NVIDIA) | VAE de vídeo base | 24 capas | 5,0 s (5 s) según NVIDIA a 768p | no disponible | Hugging Face (Efficient-Large-Model/Sol-H3-VAE) |
| VAE de 36 capas de MiniMax-H3 | VAE de vídeo original | 36 capas | 12,5 s (12,5 s de vídeo) según NVIDIA a 768p; build tiled INT8 2,2-2,4x más lenta que CrispVAE | minimax-h3-community-license-agreement | Incluido con MiniMax-H3 |

## Limitaciones y advertencias

- Solo decodifica: no incluye codificador. Hay que mantener el VAE de H3 para codificar latentes. El VAE de audio no se modifica.
- "Crisp" no equivale al VAE original: añade microdetalle sobre latentes de difusión crudos, lo que puede no ser deseable si se busca fidelidad al VAE de referencia.
- Los clips de comparación son H.264 sin audio y con detalle más blando que la decodificación cruda, por lo que no sirven para juzgar calidad final al píxel.
- La implementación C++/CUDA para tela no está en ninguna release ni rama pública; las cifras de tela se midieron en una build de desarrollo.
- En PyTorch el fichero INT8 se expande a BF16 al cargar: no ahorra VRAM ni tiempo, solo descarga y disco.
- Los ajustes de decodificación por tiles se ignoran, ya que el decoder hace streaming por bloques.
- La licencia es la MiniMax-H3 Community License Agreement, no una licencia open source estándar; hay que revisar sus términos antes de uso comercial.
- No hay información sobre sesgos, idiomas ni alucinación, al no ser un modelo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo se creó el 22 de diciembre de 2026: es un artefacto muy reciente y poco validado por la comunidad.
- No se han publicado benchmarks de calidad (PSNR, SSIM, FVD) ni mediciones en GPU distintas de la RTX 5090.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/indhic-ai/MiniMax-H3-CrispVAE
- Modelo base Sol-H3-VAE: https://huggingface.co/Efficient-Large-Model/Sol-H3-VAE
- MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- tela (repositorio): https://github.com/sfumato-ai/tela
- Ejemplo de comparación (piel, Sol vs CrispVAE): https://huggingface.co/indhic-ai/MiniMax-H3-CrispVAE/resolve/main/examples/p001_skin_sol_vs_crispvae.mp4?download=true
- Ejemplo de comparación (acción 15 s, stock 36L vs CrispVAE): https://huggingface.co/indhic-ai/MiniMax-H3-CrispVAE/resolve/main/examples/kuno_15s_stock36l_vs_crispvae.mp4?download=true
- Ejemplo de comparación (multishot, stock 36L vs CrispVAE): https://huggingface.co/indhic-ai/MiniMax-H3-CrispVAE/resolve/main/examples/p034_multishot_stock36l_vs_crispvae.mp4?download=true
