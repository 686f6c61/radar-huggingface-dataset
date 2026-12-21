# davcha/qwen21-sigma-latent-upscaler

## Resumen

Qwen Image 2.1 Sigma Latent Upscaler es una red neuronal residual convolucional de 29 millones de parametros desarrollada por davcha que corrige el reescalado de latentes del modelo de generacion de imagen Qwen Image 2.1. En lugar de realizar un ciclo completo por el VAE (decodificar, redimensionar en pixeles y volver a codificar), el modelo actua directamente en el espacio latente normalizado de Qwen Image 2.1, que tiene 64 canales y un factor de reduccion de 16. El problema que resuelve es que los latentes de Qwen Image 2.1 almacenan detalle subcelula en sus canales, por lo que una interpolacion directa duplica bordes y texto; esta red aplica una correccion sobre un reescalado de Fourier (espectro con relleno de ceros).

El modelo esta condicionado por el valor de sigma y por el factor de escala, y permite reescalar latentes en cualquier ratio entre 1 y 4. Esta pensado para integrarse en ComfyUI mediante el nodo personalizado comfyui_davcha_samplingtricks, y se distribuye en formato safetensors con licencia MIT. Su relevancia practica radica en que evita el coste computacional y la perdida de fidelidad del ciclo VAE, manteniendo la coherencia del latente en tareas de upscaling de imagen y en pasadas de muestreo adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional residual con 16 bloques condicionados por FiLM, 256 canales |
| Parametros totales | 29 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`qwen21_sigma_upscaler_v1px.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional residual con 256 canales y 16 bloques condicionados mediante FiLM. La entrada es el latente reescalado por Fourier mas 4 canales de fase subcelula, y la salida es la correccion que se suma a ese latente. El condicionamiento se realiza sobre el valor de sigma y sobre el factor de escala, de modo que la correccion se adapta al nivel de ruido y al ratio de ampliacion.

El entrenamiento consta de dos fases: primero 60.000 pasos sobre latentes limpios (sigma 0) usando como objetivo el latente de la imagen redimensionada con Lanczos; despues, un ajuste fino de 8.000 pasos con una perdida L1 adicional sobre recortes decodificados a traves del decodificador VAE congelado. Las imagenes de entrenamiento son fotografias y retratos de 1 a 2 megapixeles con factores de escala aleatorios. Esta version concreta se entreno unicamente con latentes limpios (sigma 0).

## Capacidades

- Upscaling de latentes de Qwen Image 2.1 en ratios de 1 a 4 sin ciclo VAE.
- Correccion de un reescalado de Fourier (espectro con relleno de ceros) en el espacio latente normalizado.
- Condicionamiento por sigma y por factor de escala.
- Integracion con ComfyUI mediante los nodos Load Sigma Latent Upscaler, Upscale Latent With Sigma Upscaler y Sampler Fourier Upscale.
- Uso antes de una segunda pasada de muestreo o antes de decodificar.
- No dispone de capacidades de generacion de texto, codigo, razonamiento, tool calling ni multilingues.

## Casos de uso

- Upscaling de imagenes en flujos de ComfyUI: el modelo amplia un latente limpio por un factor de hasta 4 sin decodificar y recodificar, lo que reduce el coste computacional frente al ciclo VAE.
- Segunda pasada de muestreo con detalle fino: aplicar el upscaler antes de una segunda pasada de muestreo permite generar detalle adicional en la imagen final.
- Ampliacion de imagenes con texto: segun la model card, reduce el error latente relativo frente al camino por pixeles en tarjetas de texto (0,035 frente a 0,432), lo que resulta util en carteles y rotulos.
- Ampliacion de imagenes con globos de dialogo: mejora la fidelidad en bocadillos densos (0,072 frente a 0,513) y manuscritos (0,043 frente a 0,470), adecuado para comics y material ilustrado.
- Generacion de retratos y fotografias de alta resolucion: el modelo se entreno con fotografias y retratos de 1 a 2 Mpx, por lo que es adecuado para ampliar ese tipo de contenido.
- Integracion en pipelines de generacion de imagen por lotes: al operar en el espacio latente y con solo 29M de parametros, el coste adicional de aplicar la correccion es bajo frente a un reescalado por pixeles.
- Upscaling dentro del bucle de muestreo: el nodo Sampler Fourier Upscale permite usar el modelo para ampliar la estimacion denoised durante el propio muestreo.

## Benchmarks y rendimiento

La model card publica el error latente relativo frente al camino por pixeles (decodificar, Lanczos x2, codificar) con factor x2 y sigma 0:

| Imagen | Fourier | Este modelo |
|---|---|---|
| Tarjeta de texto | 0,432 | 0,035 |
| Globo de dialogo denso | 0,513 | 0,072 |
| Globo manuscrito | 0,470 | 0,043 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 29M de parametros en safetensors el peso del modelo es de aproximadamente 0,1 GB, por lo que la huella de memoria es muy reducida frente al modelo base Qwen Image 2.1.
- GPU recomendadas: no disponible; al ser una red convolucional pequena, cabe en GPU de consumo, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: si, por el tamano del modelo (29M de parametros), aunque el requisito real vendra marcado por el modelo Qwen Image 2.1 que acompana el flujo.
- Opciones de despliegue: ComfyUI con el nodo personalizado comfyui_davcha_samplingtricks; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion disponible. Se trata de un upscaler de latentes especifico para Qwen Image 2.1 y no se proporcionan alternativas de la misma categoria.

## Limitaciones y advertencias

- Entrenado unicamente con latentes limpios (sigma 0); su comportamiento con latentes ruidosos no esta documentado en la informacion disponible.
- Especifico de Qwen Image 2.1: no es compatible con latentes de otros modelos de imagen.
- Depende del nodo personalizado comfyui_davcha_samplingtricks para su uso en ComfyUI.
- El entrenamiento se realizo con fotografias y retratos de 1 a 2 Mpx; el rendimiento en otros dominios (ilustracion, arte, escenas complejas) no esta documentado.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni evaluaciones cualitativas fuera de las tres imagenes de prueba.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de Qwen Image 2.1, sobre el que opera.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/davcha/qwen21-sigma-latent-upscaler
- Repositorio del nodo ComfyUI: https://github.com/dchatel/comfyui_davcha_samplingtricks
