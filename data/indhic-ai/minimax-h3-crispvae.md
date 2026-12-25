# indhic-ai/MiniMax-H3-CrispVAE

## Resumen

MiniMax-H3-CrispVAE es un decodificador VAE de vídeo derivado de Sol-H3-VAE, el VAE de 24 capas de NVIDIA, y afinado por el usuario indhic-ai para reconstruir los latentes normalizados del VAE de vídeo de MiniMax-H3. No es un modelo generativo: es la pieza que convierte latentes en fotogramas (y, en los ficheros todo-en-uno, también los codifica), y su objetivo es acelerar la descodificación y añadir microdetalle fino en piel, poros, pelo y superficies respecto al VAE estándar de 36 capas de H3.

La propuesta técnica es concreta: parte del Sol-H3-VAE de 24 capas, le añade un anclaje de contenido a nivel de clip y una pequeña cabeza de detalle, y lo entrena contra el VAE de 36 capas de H3. En una RTX 5090 con ComfyUI y la ruta nativa INT8 decodifica 5 s a 1280×736 en 2,08 s y 15 s en 6,02 s, frente a 15,03 s del VAE de H3 en INT8 y unos 29 s en FP16, es decir, unas 2,5 y 4,8 veces más rápido respectivamente.

Su relevancia ahora es práctica: llega como nodo de ComfyUI sin dependencias extra de `pip` (sin Triton, FlashAttention-4 ni QuACK), en ficheros de 2,23 GiB en INT8 y 3,73 GiB en BF16 que incluyen codificador y decodificador, y mantiene compatibilidad exacta de latentes con el codificador estándar de H3. La contrapartida es que la licencia es comunitaria y no abierta estándar, y que el "crisp" añade detalle sintético que no equivale al VAE original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE convolucional de vídeo (24 capas, derivado de NVIDIA Sol-H3-VAE) con anclaje de contenido por clip y cabeza de detalle |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (VAE de vídeo; latentes `[B, 24, T, H, W]`) |
| Tipos de cuantizacion | INT8 (ConvRot-256) y BF16 |
| Idiomas soportados | no disponibles (modelo de vídeo, no de texto) |
| Licencia | minimax-h3-community-license-agreement (license: other) |
| Formato de pesos | safetensors |

Datos adicionales: repositorio de 11,5 GB, pipeline `image-to-video`, 16.382 descargas y 34 likes en el momento de la consulta; modelos base MiniMaxAI/MiniMax-H3 y Efficient-Large-Model/Sol-H3-VAE (relación `finetune`).

## Arquitectura y entrenamiento

El componente es un VAE de vídeo que hereda la estructura de 24 capas de Sol-H3-VAE y la amplía con dos módulos: un anclaje de contenido a escala de clip, que mantiene la coherencia global entre fotogramas, y una cabeza de detalle pequeña que añade microdetalle a la salida. El entrenamiento se hace como fine-tune contra el VAE de 36 capas de H3, de modo que los latentes de entrada y la disposición de fotogramas coinciden con los de H3: la entrada es `[B, 24, T, H, W]` normalizada y la salida es `[B, F, 16H, 16W, 3]` en `float32` dentro de `[0,1]`. El VAE de audio de H3 no se modifica.

La innovación relevante es de inferencia: el decodificador procesa en streaming bloque a bloque (por eso se ignoran los ajustes de decodificación por tiles) y expone una ruta INT8 `ConvRot-256`. Dentro de ComfyUI v0.3.0 ejecuta directamente el decodificador INT8 de 1,56 GiB con las operaciones nativas `comfy_kitchen` INT8 ConvRot-256 y la gestión de memoria de `ModelPatcher`; en Python fuera de ComfyUI los pesos INT8 se expanden a BF16 al cargar. Según el autor, la decodificación INT8 en ComfyUI v0.3.0 coincide con la decodificación BF16 en PyTorch plano con un PSNR de 55,4–56,6 dB, y la codificación es la del propio codificador H3 de ComfyUI (diferencia máxima 0.0 respecto al nodo `Load VAE` estándar en un fotograma de 1280×736 y en secuencias de 17 y 22 fotogramas). No se documentan en la información disponible ni la composición del dataset de fine-tune ni el uso de RLHF o DPO, que no aplican a un VAE.

## Capacidades

- Decodificación de latentes de vídeo normalizados de MiniMax-H3 a fotogramas RGB, con el mismo diseño de salida que el VAE de H3.
- Codificación de fotogramas a latentes H3 en los ficheros `enc` (todo-en-uno), compatible bit a bit con el codificador estándar.
- Integración nativa en ComfyUI mediante el nodo "Load MiniMax-H3 CrispVAE", con soporte para flujos I2V, FL2V y Ref2V.
- Ruta INT8 acelerada (ConvRot-256) y alternativa BF16, con paridad medida de 55,4–56,6 dB PSNR frente a BF16 en PyTorch.
- Decodificación en streaming bloque a bloque, sin necesidad de configurar tiles.
- API de Python independiente (`load_crispvae`, `decode_latent`) desde el repositorio del nodo.
- Añadido de microdetalle (poros, grano de piel, pelo) sobre latentes de difusión en bruto.
- No soporta texto, código, razonamiento, tool calling ni agentes: es un componente de vídeo.

## Casos de uso

- Aceleración de flujos de imagen a vídeo en ComfyUI: sustituir el VAE de H3 por el fichero `minimax_h3_crispvae_enc_int8_convrot.safetensors` en los nodos MiniMax-H3 de imagen y primer/último fotograma reduce la decodificación de 15 s a 6,02 s en clips de 15 s a 1280×736 en RTX 5090.
- Edición y retoque de vídeo generado: la cabeza de detalle añade poros, grano y pelo sobre latentes de difusión en bruto, útil en tomas de primer plano de rostro antes de cualquier compresión con pérdida.
- Iteración rápida de prompts en producción: al decodificar 5 s en 2,08 s, el cuello de botella pasa a ser el modelo de difusión y no la reconstrucción de fotogramas, lo que permite más ciclos de prueba por hora.
- Despliegue con VRAM limitada: el decodificador INT8 de 1,56 GiB (o 2,23 GiB con codificador) cabe en GPU de consumo y permite ejecutar flujos I2V en tarjetas donde el VAE FP16 de H3 no entra con holgura.
- Vacío completo por lotes (FL2V y Ref2V): el nodo codifica y decodifica con el mismo cargador, de modo que los pipelines de primer/último fotograma y referencia con varias imágenes comparten latentes exactos con el VAE original y su resultado es intercambiable.
- Integración personalizada en Python: `load_crispvae` + `decode_latent` permiten insertar el decodificador en un servicio o script fuera de ComfyUI, expandiendo INT8 a BF16 en carga, para renderizar latentes almacenados en disco.
- Cadenas de postprocesado de vídeo que necesiten reconstrucción fiel: los latentes codificados coinciden exactamente con los del VAE de H3, por lo que la salida de este módulo puede sustituir a la del VAE estándar sin recalibrar pipelines.

## Benchmarks y rendimiento

| Metrica | CrispVAE INT8 | VAE H3 36 capas INT8 | VAE H3 36 capas FP16 |
|---|---|---|---|
| Decodificacion 5 s a 1280x736 | 2,08 s | no disponible | no disponible |
| Decodificacion 15 s a 1280x736 | 6,02 s | 15,03 s | ~29 s |
| Velocidad relativa (15 s) | 2,5x vs INT8 / 4,8x vs FP16 | 1x | ~0,52x |
| PSNR INT8 vs BF16 PyTorch | 55,4-56,6 dB | no disponible | no disponible |
| Diferencia de latentes en codificacion | 0.0 respecto a Load VAE | referencia | - |
| Peso decodificador | 1,56 GiB (INT8) / 3,05 GiB (BF16) | no disponible | no disponible |
| Peso codificador+decodificador | 2,23 GiB (INT8) / 3,73 GiB (BF16) | no disponible | no disponible |

Mediciones del autor en RTX 5090 con ComfyUI y ruta INT8 nativa. La ganancia depende de resolución y duración: en tamaños pequeños (en torno a 0,2 MP) la decodificación pesa poco en el tiempo total y la mejora puede ser nula. El autor cita además que las cifras de 5,0 s (Sol) y 12,5 s (36 capas FP16) de su comparativa proceden de la model card de NVIDIA, medidas a 768p. No se han publicado resultados de benchmarks estándar (PSNR/LPIPS sobre conjuntos públicos, VBench, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el decodificador INT8 ocupa 1,56 GiB y el BF16 3,05 GiB; con codificador incluido, 2,23 GiB (INT8) o 3,73 GiB (BF16). A ello hay que sumar latentes y fotogramas de salida en memoria.
- GPU de referencia: RTX 5090, plataforma donde se midieron 2,08 s (5 s de vídeo) y 6,02 s (15 s) a 1280×736. No se publican tiempos para A100, H100 u otras.
- GPU de consumo: los 1,56–3,05 GiB del decodificador permiten ejecutarlo en tarjetas con 8 GB o más; con el modelo de difusión H3 en marcha la memoria disponible real será el factor limitante.
- Despliegue: nodo de ComfyUI (`github.com/dheeai/ComfyUI-H3-CrispVAE`) con soporte nativo de INT8 ConvRot-256; fuera de ComfyUI, Python con los ficheros safetensors y expansión a BF16. No se menciona soporte de vLLM, llama.cpp ni TGI, que no aplican a un VAE.
- Dependencias: ninguna adicional de `pip` (sin Triton, FlashAttention-4 ni QuACK).
- Porción decodificador: los ficheros `decoder only` no pueden codificar y no los carga el nodo estándar `Load VAE`.
- Latencia y rendimiento: véase la tabla de benchmarks; no hay datos de throughput en clips por segundo ni de latencia p99.

## Comparativa con modelos similares

| Modelo | Tipo | Capas / tamano | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-CrispVAE (este) | VAE de vídeo con cabeza de detalle | 24 capas + anclaje + cabeza de detalle; 1,56 GiB INT8 | 16H×16W, latentes 24 canales | minimax-h3-community-license-agreement | Hugging Face y nodo ComfyUI |
| VAE de MiniMax-H3 | VAE de vídeo de referencia | 36 capas; peso no disponible | mismo diseño y canales | licencia de MiniMax-H3 | vía MiniMaxAI/MiniMax-H3 |
| Sol-H3-VAE (NVIDIA) | VAE base | 24 capas; peso no disponible | compatible con H3 | no disponible | Efficient-Large-Model/Sol-H3-VAE |

En rendimiento, el VAE de 36 capas tarda 15,03 s (INT8) y unos 29 s (FP16) en decodificar 15 s a 1280×736, frente a 6,02 s de CrispVAE. En calidad no hay tablas de PSNR/LPIPS frente al VAE original en la información disponible; el único dato objetivo es el PSNR de 55,4–56,6 dB de la ruta INT8 de CrispVAE frente a su propia decodificación BF16. Las cifras de 5,0 s del Sol original y 12,5 s del VAE de 36 capas en FP16 que cita el autor provienen de la model card de NVIDIA a 768p.

## Limitaciones y advertencias

- Licencia comunitaria `minimax-h3-community-license-agreement`: no es una licencia abierta estándar; revisar el archivo LICENSE antes de cualquier uso comercial.
- El decodificador no es equivalente al VAE original: el autor advierte explícitamente de que "crisp" añade microdetalle en latentes de difusión en bruto y no debe asumirse que produce la misma salida que el VAE de H3.
- La ganancia de velocidad es dependiente de la resolución: en tamaños pequeños (en torno a 0,2 MP) el ahorro puede ser nulo en el tiempo total de generación.
- Los ficheros `decoder only` no pueden codificar y el nodo estándar `Load VAE` los ignora; solo los ficheros `enc` sirven para el flujo completo.
- En ComfyUI debe usarse el nodo "Load MiniMax-H3 CrispVAE": el nodo estándar carga los archivos `enc`, codifica bien, pero decodifica en silencio sin las cabezas de anclaje y detalle, por lo que la salida no es CrispVAE.
- Las configuraciones de decodificación por tiles se ignoran, ya que el decodificador hace streaming bloque a bloque; no se pueden aplicar ese tipo de ajustes finos.
- Fuera de ComfyUI, la carga INT8 expande a BF16, por lo que se pierde la ventaja de memoria de la ruta nativa `comfy_kitchen`.
- No hay información sobre sesgos, sesgo demográfico ni comportamiento en dominios específicos; es un decodificador, no un modelo generativo.
- Riesgo de alucinación de detalle: al añadir microdetalle sobre latentes, puede introducir texturas plausibles no presentes en los datos originales (poros, pelo, grano).
- No se documentan idiomas, límites de duración/resolución máximos ni resultados en conjuntos de evaluación públicos.
- Los tiempos publicados proceden de una sola configuración (RTX 5090, ComfyUI, INT8 nativo); la reproducibilidad en otras GPU no está verificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/indhic-ai/MiniMax-H3-CrispVAE
- Fichero recomendado (INT8, codificador+decodificador): https://huggingface.co/indhic-ai/MiniMax-H3-CrispVAE/resolve/main/minimax_h3_crispvae_enc_int8_convrot.safetensors
- Fichero BF16 (codificador+decodificador): https://huggingface.co/indhic-ai/MiniMax-H3-CrispVAE/resolve/main/minimax_h3_crispvae_enc_bf16.safetensors
- Nodo de ComfyUI: https://github.com/dheeai/ComfyUI-H3-CrispVAE
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- VAE base Sol-H3-VAE: https://huggingface.co/Efficient-Large-Model/Sol-H3-VAE
- Licencia: https://huggingface.co/indhic-ai/MiniMax-H3-CrispVAE/blob/main/LICENSE
- Integración nativa (layout de tensores): https://huggingface.co/indhic-ai/MiniMax-H3-CrispVAE/blob/main/NATIVE_INTEGRATION.md
- Exportador de checkpoints: https://huggingface.co/indhic-ai/MiniMax-H3-CrispVAE/blob/main/export_fast_vae_safetensors.py
- Vídeo comparativo de ejemplo: https://huggingface.co/indhic-ai/MiniMax-H3-CrispVAE/resolve/main/examples/p001_skin_sol_vs_crispvae.mp4?download=true
