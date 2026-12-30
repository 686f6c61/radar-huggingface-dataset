# AmaLS367/Sana-600M-1024px-AmaFloat

## Resumen

AmaFloat es un formato de compresion sin perdida para pesos de modelos en BF16, y este repositorio publica una version cuantizada/empaquetada del modelo de difusion SANA 600M en resolucion 1024 px. El modelo original, SANA_600M_1024px_diffusers, lo desarrolla Efficient-Large-Model (NVIDIA), y esta variante la publica el usuario AmaLS367 el 24 de diciembre de 2026. El problema que resuelve es reducir el peso en disco y el uso de VRAM del transformer de difusion un 31,2 % frente a BF16 (de 1.124 MiB a 835 MiB en VRAM, y de 1,7 GB a 0,814 GB en disco) sin alterar ni un bit la salida del pipeline BF16: las cuatro imagenes de ejemplo coinciden pixel a pixel con la ejecucion BF16.

La relevancia practica es que permite ejecutar generacion texto-a-imagen en 1024x1024 en GPUs consumer modestas, como una RTX 3050 Laptop de 4 GB, con decodificacion perezosa de cada capa en la GPU. La arquitectura base es el transformer de difusion de SANA (arquitectura DiT con atencion lineal), con unos 600 millones de parametros, condicionada por un text encoder Gemma 2 (unos 5 GB) que debe descargarse antes de la denoising en GPUs pequenas. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (SANA, DiT con atencion lineal) con text encoder Gemma 2 |
| Parametros totales | 600 M (modelo base); el transformer en BF16 ocupa 1.124 MiB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion, sin ventana de contexto textual propia; depende del text encoder) |
| Tipos de cuantizacion | Formato propietario AmaFloat (transformer.amaf.safetensors) sobre BF16; base en fp16/bf16 en diffusers |
| Idiomas soportados | No disponible (prompts en ingles en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con extension .amaf.safetensors (formato AmaFloat, requiere amafloat.load); no compatible con el cargador estandar de diffusers ni con ComfyUI |

## Arquitectura y entrenamiento

El modelo base SANA 600M 1024px es un transformer de difusion para generacion de imagenes texto-a-imagen a 1024x1024, con una arquitectura DiT de atencion lineal que reduce el coste cuadratico frente a la atencion softmax estandar. La variante AmaFloat no reentrena el modelo: toma el archivo FP16 de upstream, lo convierte a BF16 (la misma conversion que `torch_dtype=torch.bfloat16` en diffusers) y aplica despues una compresion sin perdida sobre esa representacion BF16. El autor verifica que 548 tensores coinciden bit a bit con la version BF16, aunque no con el archivo FP16 original, porque la conversion previa es la que introduce el redondeo.

La innovacion tecnica es el propio formato AmaFloat: el runtime decodifica cada capa en la GPU justo antes de ejecutarla (decodificacion perezosa), lo que permite mantener el transformer en VRAM con un pico menor que el modelo BF16 descomprimido. Los tiempos de denoising medidos en una RTX 3050 Laptop de 4 GB (20 pasos, seed 42, guidance por defecto) son de 7,50 s con AmaFloat frente a 7,19 s con BF16, un 4,3 % mas lento. El repositorio pesa 0,8 GB frente a los 1,7 GB aproximados del transformer BF16.

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024x1024 (pipeline text-to-image de diffusers).
- Sintesis fotorrealista y artistica: los ejemplos incluyen fotografia de fauna, paisajes nocturnos, macrofotografia y acuarela.
- Reproducibilidad determinista: misma seed y ajustes producen imagenes identicas a la ejecucion BF16 pixel a pixel.
- Independencia del prompt: cambio de sujeto y medio sin reajustar seed ni parametros de generacion.
- Soporte de classifier-free guidance.
- Compatibilidad con el pipeline `SanaPipeline` de diffusers, sustituyendo el transformer por el cargado con `amafloat.load`.
- Sin soporte de tool calling, agentes, vision de entrada, audio ni modo razonamiento: es un modelo de difusion puro.

## Casos de uso

- Generacion de imagenes en portatiles con GPU de 4 GB: el transformer cabe en VRAM con un pico de 3.136 MiB en decodificacion VAE sin tilizar (frente a 3.416 MiB en BF16), lo que permite generar a 1024x1024 en equipos como una RTX 3050 Laptop.
- Prototipado de pipelines de difusion: se mantiene la API de diffusers y la salida es bit a bit identica a BF16, por lo que es valido como sustituto en pruebas sin cambiar resultados.
- Despliegues con restricciones de disco: el repositorio de 0,814 GB reduce un 31,2 % el espacio frente al transformer BF16, util en contenedores e imagenes de despliegue con cuotas de almacenamiento.
- Aplicaciones de generacion de arte y contenido editorial: los ejemplos cubren fotografia, paisajes y acuarela con prompts en ingles y 20 pasos, un uso directo para bancos de imagenes o creatividades.
- Demos y entornos academicos: instalacion sencilla via wheel de `amafloat_torch` en Linux x86-64 y Windows, con soporte para PyTorch CUDA y accelerate.
- Investigacion sobre compresion de pesos: el repositorio documenta la verificacion de 548 tensores y los hashes de origen, lo que sirve como caso de estudio para compresion sin perdida de modelos de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (FID, CLIP score, etc.) en la informacion disponible. Los unicos datos medidos son de memoria y tiempo en una RTX 3050 Laptop de 4 GB con 20 pasos, seed 42 y classifier-free guidance:

| Metrica | BF16 | AmaFloat |
|---|---:|---:|
| Pesos del transformer en VRAM | 1.124 MiB | 835 MiB |
| Asignado tras carga, con VAE | 1.735 MiB | 1.453 MiB |
| Pico con decodificacion VAE sin tilizar | 3.416 MiB | 3.136 MiB |
| Tiempo de denoising por imagen | 7,19 s | 7,50 s (+4,3 %) |
| Tamano en disco | ~1,7 GB | 0,814 GB (-31,2 %) |

## Requisitos de hardware

- VRAM: 835 MiB para los pesos del transformer en VRAM; 1.453 MiB asignados tras carga con el VAE; pico de 3.136 MiB con decodificacion VAE sin tilizar.
- GPU recomendadas: NVIDIA con driver 550 o superior. Probado en RTX 3050 Laptop de 4 GB; funcionaria en cualquier GPU consumer NVIDIA con 4 GB o mas si se gestiona la memoria del text encoder.
- Consumer GPU: si cabe en GPUs de 4 GB, siempre que se codifiquen los prompts por separado y se descargue el text encoder Gemma 2 (unos 5 GB) antes de la denoising.
- Text encoder: el pipeline completo requiere Gemma 2, de aproximadamente 5 GB, que debe residir en memoria durante la codificacion del prompt.
- Despliegue: diffusers con el wheel `amafloat_torch` (0.2.0) para Linux x86-64 o Windows; no es compatible con ComfyUI ni con el cargador estandar de diffusers. No consta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica, es un modelo de difusion).
- Latencia: 7,50 s de denoising por imagen a 1024x1024, 20 pasos, en RTX 3050 Laptop de 4 GB.
- Sistema operativo: Linux x86-64 y Windows, con PyTorch compilado para CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Formato de pesos | Licencia | Reduce peso | Notas |
|---|---|---|---|---|---|---|
| SANA 600M 1024px (upstream) | 600 M | 1024x1024 | safetensors BF16/FP16 | Apache 2.0 | No | Referencia; transformer en 1.124 MiB VRAM |
| Sana-600M-1024px-AmaFloat | 600 M | 1024x1024 | .amaf.safetensors | Apache 2.0 | Si (-31,2 %) | Requiere runtime AmaFloat; salida identica a BF16 |
| SDXL 1.0 | ~2.600 M (UNet) | 1024x1024 | safetensors FP16 | CreativeML OpenRAIL++-M | No | Mas pesado; requisitos de VRAM mayores |

No se dispone de datos de benchmarks comparativos de calidad entre SANA 600M y SDXL en la informacion proporcionada.

## Limitaciones y advertencias

- El formato .amaf.safetensors no lo lee el cargador estandar de diffusers, ComfyUI ni otras herramientas que esperen safetensors convencionales; requiere el wheel de AmaFloat y llamar a `amafloat.load`.
- La compresion es sin perdida respecto a la conversion BF16, no respecto al archivo FP16 original: el redondeo FP16 a BF16 se introduce antes de comprimir.
- Requiere NVIDIA con driver 550 o superior; no consta soporte para AMD, Apple Silicon ni CPU.
- El uso en GPUs de 4 GB exige gestion de memoria especial (codificar prompts aparte y descargar el text encoder de unos 5 GB), lo que no es un flujo inmediato.
- El text encoder Gemma 2 consume unos 5 GB, muy por encima del modelo de difusion, lo que puede ser el cuello de botella real en memoria.
- La penalizacion de velocidad es del 4,3 % en denoising.
- Repositorio con 182 descargas y 0 likes, publicado por un autor individual; comunidad de soporte limitada.
- No se indican idiomas soportados ni datos de sesgos o alucinacion; los prompts de ejemplo son en ingles.
- Licencia Apache 2.0: permite uso comercial sin restricciones especiales, aunque conviene revisar la licencia del modelo base upstream.

## Enlaces

- Hugging Face: https://huggingface.co/AmaLS367/Sana-600M-1024px-AmaFloat
- Pesos del transformer: https://huggingface.co/AmaLS367/Sana-600M-1024px-AmaFloat/resolve/main/transformer.amaf.safetensors
- Modelo base upstream: https://huggingface.co/Efficient-Large-Model/Sana_600M_1024px_diffusers
- Repositorio AmaFloat: https://github.com/AmaLS367/AmaFloat
- Script de benchmark en bajo consumo: https://github.com/AmaLS367/AmaFloat/blob/master/scripts/diffusion_bench.py
- Ejemplos de imagenes: https://huggingface.co/AmaLS367/Sana-600M-1024px-AmaFloat/tree/main/examples
- Release wheel Linux: https://github.com/AmaLS367/AmaFloat/releases/download/torch-v0.2.0/amafloat_torch-0.2.0-cp39-abi3-manylinux_2_28_x86_64.whl
- Release wheel Windows: https://github.com/AmaLS367/AmaFloat/releases/download/torch-v0.2.0/amafloat_torch-0.2.0-cp39-abi3-win_amd64.whl
