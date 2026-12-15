# butterfly-ai-labs/Dreamlet-1.0

## Resumen
Dreamlet 1.0 es un modelo experimental de generacion de imagenes a partir de texto (text-to-image) desarrollado por Butterfly AI Labs. Se trata de un Diffusion Transformer (DiT-B/2) de aproximadamente 150 millones de parametros, entrenado con Flow Matching, que utiliza Flan-T5-base como codificador de texto y el VAE `vae-ft-mse` de Stable Diffusion 1.5 para decodificar latentes a pixeles. Es un lanzamiento publico experimental, no una version de produccion, y la propia model card lo enmarca como punto de partida de la serie Dreamlet.

Su relevancia radica en su tamano reducido: con unos 150M de parametros y checkpoints de entre 1,18 GB y 1,48 GB, es un modelo que puede ejecutarse en hardware de consumo y sirve como base para experimentacion en arquitecturas DiT y Flow Matching. El entrenamiento se realizo sobre aproximadamente 215.000 imagenes (COCO 2017, Flickr, FFHQ y otros subconjuntos) y el repositorio incluye tres checkpoints con distintos estados de entrenamiento.

La resolucion de trabajo es de 256x256 y 512x512 segun el checkpoint, con prompts recomendados en ingles de 20 a 40 palabras. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT-B/2, `CustomDiT`) con Flow Matching |
| Parametros totales | ~150M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento de texto con `max_length=40` tokens) |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch `.pt`; no se documentan versiones GGUF/ONNX) |
| Idiomas soportados | no disponible (prompts recomendados en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch checkpoint (`.pt`), diccionario con claves `step`, `model`, `model_ema`; 203 tensores por state dict |

## Arquitectura y entrenamiento
El modelo emplea un backbone `CustomDiT` de tipo DiT-B/2 con `TimestepEmbedder` y bloques `DiTBlock`, entrenado mediante Flow Matching. La condicionamiento textual se realiza con `google/flan-t5-base` (tokenizador T5 y `T5EncoderModel`), y la decodificacion latente a imagen usa `stabilityai/sd-vae-ft-mse` (`AutoencoderKL`), el VAE de Stable Diffusion 1.5 afinado con perdida MSE. La inferencia recomendada usa un solver de Heun de segundo orden (Euler en el paso final), 35 pasos, un esquema temporal desplazado con `t_shift = 1.75`, CFG de 3,5 y rescale de 0,7.

El entrenamiento se estructuro en cuatro fases: (1) preentrenamiento a 512x512 sobre 100.000 imagenes de COCO 2017 sin recaptioning durante 85.000 pasos; (2) continuacion a 256x256 sobre una mezcla ampliada de ~215.000 imagenes (COCO 2017 100.000, Flickr 30.000, FFHQ 3.000 y ~82.000 de otros subconjuntos); (3) recaptioning con BLIP-Large generando descripciones de 20 a 40 palabras; y (4) vuelta a 512x512. No se documenta uso de RLHF ni DPO.

## Capacidades
- Generacion de imagenes a partir de texto en resoluciones de 256x256 y 512x512 segun el checkpoint.
- Condicionamiento textual mediante Flan-T5-base, con prompts en ingles de 20 a 40 palabras.
- Soporte de prompt negativo (CFG con contexto negativo anulado cuando `neg_prompt` esta vacio).
- Inferencia reproducible mediante semillas; la model card advierte que se requieren varias semillas/intentos para obtener resultados coherentes.
- Interfaz Gradio incluida en el repositorio para pruebas locales.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento.

## Casos de uso
- Experimentacion academica con arquitecturas DiT y Flow Matching: el modelo sirve como banco de pruebas a escala reducida (150M de parametros) para estudiar schedules de ruido, solvers y recaptioning sin requerir grandes clusters.
- Prototipado de pipelines text-to-image en local: con checkpoints de 1,18-1,48 GB y un VAE y text encoder estandar, se puede montar un flujo completo en una estacion de trabajo con GPU de consumo.
- Generacion de imagenes de baja resolucion para maquetas y placeholders: util para poblar interfaces o documentos con imagenes sinteticas a 256x256 sin coste de API.
- Investigacion sobre recaptioning sintetico: el uso de BLIP-Large para generar descripciones de 20-40 palabras permite estudiar el impacto del recaptioning en modelos pequenos.
- Educacion y formacion: el codigo de inferencia (`model.py`, `inference.py`) y el script `run_windows.bat` facilitan demostraciones reproducibles en Python 3.11 con dependencias fijadas.
- Evaluacion comparativa de VAEs y text encoders: al usar Flan-T5-base y `sd-vae-ft-mse`, permite aislar el efecto del backbone DiT frente a componentes ya conocidos.
- Generacion de variaciones controladas por semilla: para tareas de aumento de datos o exploracion creativa donde se acepta variabilidad entre intentos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los checkpoints (1,18-1,48 GB) y los componentes auxiliares (Flan-T5-base y VAE SD 1.5), es razonable esperar un consumo moderado, aunque la model card no publica cifras.
- GPU recomendadas: no disponible; el repositorio se probo en Windows con Python 3.11.9 y `torch==2.14.1+cu126`, lo que indica soporte CUDA.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: inferencia PyTorch propia (`model.py`, `inference.py`) con interfaz Gradio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a difusion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto de texto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dreamlet 1.0 | ~150M | 256x256 / 512x512 | `max_length=40` tokens (Flan-T5-base) | Apache 2.0 | Hugging Face (repo butterfly-ai-labs/Dreamlet-1.0) |
| Stable Diffusion 1.5 | ~860M (UNet) | 512x512 | 77 tokens (CLIP) | CreativeML OpenRAIL-M | Ampliamente disponible |
| PixArt-alpha | ~600M (DiT) | 512x512-1024x1024 | 120 tokens (T5) | OpenRAIL++ | Disponible en Hugging Face |
| DiT-XL/2 (referencia) | ~675M | 256x256 / 512x512 | CLIP | Codigo y pesos de investigacion | Repositorio de investigacion |

Nota: los datos de los modelos comparables provienen de conocimiento general y no de la informacion proporcionada en esta busqueda; deben verificarse antes de usarse en decisiones tecnicas.

## Limitaciones y advertencias
- Modelo experimental: la model card lo declara explicitamente como lanzamiento publico experimental, no apto para produccion sin evaluacion previa.
- Calidad limitada por tamano: con ~150M de parametros, la anatomia, los rostros pequenos, los detalles finos y el texto renderizado pueden ser inconsistentes entre semillas.
- Necesidad de multiples intentos: la propia documentacion advierte que es normal generar varias semillas para obtener una imagen coherente.
- Idiomas: los prompts recomendados son en ingles; no se documenta soporte multilingue.
- Sesgos: no se documentan sesgos conocidos, pero el entrenamiento sobre COCO 2017, Flickr, FFHQ y otros subconjuntos puede heredar sesgos de esos datasets.
- Riesgo de alucinacion visual: al ser un modelo generativo de baja capacidad, puede producir contenido incoherente o no solicitado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card no detalla obligaciones adicionales sobre los datasets de entrenamiento (COCO, Flickr, FFHQ tienen sus propias condiciones).
- Dependencias fijadas a versiones concretas: `torch==2.14.1+cu126`, `diffusers==0.43.0`, `transformers==5.24.1`, `pillow==13.0.0`, `sentencepiece==0.2.3`; cambios de version pueden romper la inferencia.
- Formato de pesos no estandar: los checkpoints son diccionarios PyTorch (`.pt`) con 203 tensores, no safetensors ni GGUF, lo que limita su uso directo con herramientas estandar de difusion.

## Enlaces
- Hugging Face: https://huggingface.co/butterfly-ai-labs/Dreamlet-1.0
- Flan-T5-base (text encoder): https://huggingface.co/google/flan-t5-base
- SD VAE ft-mse (VAE): https://huggingface.co/stabilityai/sd-vae-ft-mse
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
