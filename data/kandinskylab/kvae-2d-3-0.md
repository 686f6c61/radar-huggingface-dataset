# kandinskylab/KVAE-2D-3.0

## Resumen

KVAE-2D-3.0 es un tokenizador de imagen (autoencoder variacional, VAE) desarrollado por Kandinsky Lab para su uso como primera etapa en pipelines de difusion latente. Comprime imagenes RGB a una representacion continua compacta con un factor de submuestreo espacial de 8x y 32 canales latentes, de modo que una imagen de 512x512 se reduce a un tensor de 64x64x32. Con 85,6 millones de parametros, es aproximadamente un 61% mas pequeno que su predecesor KVAE-2D-2.1 (218,4M), manteniendo e incluso mejorando las metricas de reconstruccion.

El modelo resuelve el problema de disponer de un espacio latente que sea simultaneamente fiel en reconstruccion y adecuado para la generacion con transformadores de difusion. Para ello combina un objetivo de reconstruccion clasico con una alineacion semantica: durante el entrenamiento, una sonda basada en SiT-XL/2 predice caracteristicas de un DINOv2 ViT-B/14 congelado a partir de los latentes ruidosos, y la perdida de alineacion entrena conjuntamente la sonda y el encoder. Esta innovacion moldea el espacio latente para que resulte mas util aguas abajo en la generacion.

Es relevante ahora porque sustituye a tokenizadores de referencia como los de FLUX.1-dev y FLUX.2-dev con un coste computacional y de memoria notablemente menor, y porque su licencia MIT permite uso comercial sin restricciones. El modelo forma parte de una familia multimodal (imagen, video y audio estereo) y esta pensado para integrarse en el entrenamiento de difusores de texto a imagen, no como generador autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder variacional convolucional con atencion en los cuellos del encoder y decoder; etapa residual mas profunda de 512 canales |
| Parametros totales | 85.568.323 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada de imagen con H y W divisibles por 8 |
| Tipos de cuantizacion | no disponible (inferencia de referencia en bfloat16) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria kvae, PyTorch) |

## Arquitectura y entrenamiento

KVAE-2D-3.0 es un VAE convolucional para imagenes. Comprime altura y anchura por un factor de 8 y produce 32 canales latentes. Frente a KVAE-2D-2.1, reduce la etapa residual mas profunda de 1.024 a 512 canales y anade self-attention en los cuellos del encoder y del decoder. La entrada tiene forma `[B, 3, H, W]` con H y W divisibles por 8, y el rango de pixeles es `[-1, 1]`.

El entrenamiento tiene dos fases. En la primera, el tokenizador y una sonda de ocho bloques basada en SiT-XL/2 se entrenan de forma conjunta durante 600.000 pasos sobre recortes de 256x256 de un dataset interno. La sonda recibe los latentes ruidosos del VAE, esta condicionada por el nivel de ruido y predice caracteristicas extraidas de imagenes limpias por un DINOv2 ViT-B/14 congelado; la perdida de alineacion entrena simultaneamente sonda y encoder. En la segunda fase, el encoder se congela y el decoder se refina sobre recortes aleatorios de 512x512 con perdidas de pixel, perceptual y adversarial, preservando la representacion latente aprendida. El informe tecnico esta disponible en arXiv:2611.36545.

## Capacidades

- Codificacion de imagenes RGB a latentes continuos con submuestreo 8x y 32 canales.
- Decodificacion de latentes a imagenes reconstruidas, con salida en rango `[-1, 1]`.
- Reconstruccion de alta fidelidad medida en PSNR, SSIM y LPIPS sobre COCO val2017.
- Espacio latente alineado semanticamente con caracteristicas DINOv2, pensado para generacion con difusion.
- Uso como componente de un pipeline image-to-image (etiqueta de pipeline del repositorio).
- Integracion como primera etapa de difusores de texto a imagen (probado con un DiT de 2B parametros).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un tokenizador de vision, no un modelo de lenguaje.
- No dispone de modo thinking, vision de alto nivel, audio ni otras capacidades especiales mas alla de la codificacion y decodificacion de imagen.

## Casos de uso

- Entrenamiento de difusores de texto a imagen: el modelo actua como VAE del pipeline, codificando las imagenes de entrenamiento a latentes de 32 canales y decodificando las muestras generadas; su menor tamano frente a KVAE-2D-2.1 reduce el coste de memoria y computo en cada paso.
- Compresion de imagenes para almacenamiento intermedio: codificar un dataset de imagenes a latentes 8x mas pequenos en cada dimension espacial permite almacenar representaciones compactas y reconstruirlas bajo demanda, util en pipelines de datos a gran escala.
- Investigacion en espacios latentes: la alineacion con DINOv2 hace que el latente sea adecuado para estudiar como la estructura semantica afecta a la generacion, comparando tokenizadores bajo un mismo setup de entrenamiento.
- Prototipado de modelos generativos con recursos limitados: al tener solo 85,6M parametros y pesos en safetensors, se puede cargar en una sola GPU consumer para experimentar con codificacion y decodificacion antes de escalar a un difusor completo.
- Evaluacion comparativa de tokenizadores: sirve como referencia para medir PSNR, SSIM y LPIPS frente a FLUX.1-dev, FLUX.2-dev y KVAE-2D-2.1 sobre COCO val2017 con el mismo protocolo.
- Integracion en herramientas de edicion image-to-image: el par encode/decode permite transformar una imagen a su latente, aplicar modificaciones en ese espacio y reconstruir el resultado, encajando en la etiqueta de pipeline image-to-image del repositorio.
- Uso comercial en productos: la licencia MIT permite incorporar el tokenizador en aplicaciones propietarias sin obligaciones de atribucion mas alla de conservar el aviso de copyright.

## Benchmarks y rendimiento

Reconstruccion sobre las 5.000 imagenes de COCO val2017 a escala nativa, recorte central a multiplo de 32 y decodificacion de la media posterior en bfloat16:

| Tokenizador | Canales latentes | Parametros | PSNR (dB) | SSIM | LPIPS (AlexNet) |
|---|---:|---:|---:|---:|---:|
| FLUX.1-dev | 16 | 83,8M | 29,89 | 0,8662 | 0,0234 |
| FLUX.2-dev | 32 | 84,0M | 31,37 | 0,8924 | 0,0167 |
| KVAE-2D-2.1 | 32 | 218,4M | 32,15 | 0,9057 | 0,0264 |
| KVAE-2D-3.0 | 32 | 85,6M | 32,18 | 0,9070 | 0,0258 |

Calidad de generacion medida con FD-CLIP (distancia de Frechet en el espacio de caracteristicas de CLIP ViT-L/14) tras entrenar difusores de texto a imagen de 2B parametros con cada tokenizador, sobre 3.000 prompts en ingles, imagenes de 256x256, 50 pasos de muestreo, escala de guia 5 y shift 5:

| Tokenizador | FD-CLIP a 100K pasos del DiT | FD-CLIP a 200K pasos del DiT |
|---|---:|---:|
| KVAE-2D-3.0 | 13,66 | 12,72 |
| KVAE-2D-2.1 | no disponible | 13,30 |
| FLUX.2 VAE | 13,63 | 13,05 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 85,6M parametros en bfloat16, los pesos ocupan aproximadamente 0,17 GB; sumando activaciones para imagenes de 512x512 el consumo es del orden de pocos GB, aunque no se publica una cifra oficial.
- GPU recomendadas: cualquier GPU con soporte CUDA 12.8 y PyTorch 2.8.0; el entorno de referencia usa CUDA. Una RTX 4090 o superior es mas que suficiente para codificar y decodificar lotes pequenos.
- Cabe en GPU consumer: si, dado el reducido numero de parametros; cualquier GPU con al menos 4-8 GB de VRAM deberia poder ejecutar el modelo en bfloat16.
- Opciones de despliegue: la model card solo documenta el uso mediante la libreria `kvae` desde el repositorio fuente de GitHub, con `KVAEImage.from_pretrained`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un tokenizador de vision.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Canales latentes | Submuestreo | PSNR (COCO) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| KVAE-2D-3.0 | 85,6M | 32 | 8x | 32,18 | MIT | Hugging Face |
| KVAE-2D-2.1 | 218,4M | 32 | 8x | 32,15 | no disponible | Hugging Face |
| FLUX.1-dev VAE | 83,8M | 16 | no disponible | 29,89 | no disponible | Hugging Face |
| FLUX.2-dev VAE | 84,0M | 32 | no disponible | 31,37 | no disponible | Hugging Face |

KVAE-2D-3.0 iguala o supera en PSNR y SSIM a los VAE de FLUX.1-dev y FLUX.2-dev con un numero de parametros comparable, y obtiene el mejor FD-CLIP a 200K pasos del DiT entre los tres tokenizadores evaluados. Frente a KVAE-2D-2.1 logra mejores metricas de reconstruccion con un 61% menos de parametros.

## Limitaciones y advertencias

- No es un modelo generativo autonomo: solo codifica y decodifica imagenes; requiere un difusor externo para generar.
- La reconstruccion perfecta no esta garantizada; el LPIPS de 0,0258 es peor que el de FLUX.2-dev (0,0167), por lo que en tareas sensibles a la fidelidad perceptual puede haber alternativas mejores.
- La entrada debe tener altura y anchura divisibles por 8; el protocolo de evaluacion recorta ademas a multiplos de 32.
- El dataset de entrenamiento es interno y no se detalla su composicion, por lo que no se pueden evaluar sesgos de representacion de forma independiente.
- No se documentan sesgos conocidos ni tasas de alucinacion (no aplica al no generar texto), pero al ser un VAE puede introducir artefactos o perdida de detalle fino en zonas de alta frecuencia.
- La licencia MIT permite uso comercial, pero conviene verificar las dependencias del codigo (PyTorch, DINOv2 usado solo en entrenamiento) y conservar el aviso de copyright.
- Solo se documenta inferencia en bfloat16 con CUDA 12.8 y PyTorch 2.8.0; no hay soporte oficial declarado para otras precisiones ni para CPU.
- El modelo se publico en noviembre de 2026 y cuenta con 232 descargas y 15 likes, por lo que la validacion por parte de la comunidad es todavia limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kandinskylab/KVAE-2D-3.0
- Pagina del proyecto: https://kandinskylab.ai/open-source-kvae-3-en.html
- Repositorio GitHub: https://github.com/kandinskylab/kvae
- Informe tecnico (arXiv:2611.36545): https://huggingface.co/papers/2611.36545
- KVAE-Video 3.0: https://huggingface.co/kandinskylab/KVAE-3D-3.0
- KVAE-Audio-Stereo: https://huggingface.co/kandinskylab/KVAE-Audio-Stereo
- KVAE-Image 2.0: https://huggingface.co/kandinskylab/KVAE-2D-2.0
- KVAE-Image 1.0: https://huggingface.co/kandinskylab/KVAE-2D-1.0
