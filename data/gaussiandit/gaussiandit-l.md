# GaussianDiT/GaussianDiT-L

## Resumen

GaussianDiT-L es un modelo de difusion basado en flow matching que genera escenas 3D completas de interiores representadas como 3D Gaussian Splatting. Lo desarrolla el grupo GaussianDiT, vinculado al articulo *GaussianDiT: 3D Gaussian Scene Generation with Spatial Latent Diffusion* (arXiv:2612.02454), y se publica bajo licencia MIT. A diferencia de los modelos de difusion de imagenes, opera sobre una rejilla latente espacial: cada token representa un bloque de 64 cm de escena, compuesto por 8 celdas de 512 dimensiones latentes mas 8 flags de presencia, que un VAE especifico (GaussianVAE) decodifica a gaussianas 3D.

El modelo es un Transformer de 606 millones de parametros (anchura 1280, profundidad 20) entrenado con flow matching. Genera una escena interior completa en aproximadamente dos segundos en una sola GPU. Ademas de generacion incondicional, soporta completado de escena (*scene completion*): los tokens conocidos se mantienen fijos durante el muestreo, lo que permite reconstruir o rellenar geometria a partir de observaciones parciales.

Es relevante porque aborda la generacion de escenas 3D directamente en el espacio de gaussianas, sin pasar por imagenes o mallas intermedias, lo que simplifica el pipeline hacia aplicaciones de realidad virtual, robotica o diseno de interiores. El modelo hermano GaussianDiT-B (314M) es el modelo principal del articulo y obtiene mejores metricas de KID y de completado con la mitad de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con flow matching (width 1280, depth 20) |
| Parametros totales | 606.012.424 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (operacion sobre rejilla latente empaquetada; crops de hasta 4.096 tokens en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no aplica (modelo 3D, sin capacidad de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32, `model.safetensors`) |

## Arquitectura y entrenamiento

GaussianDiT-L es un Transformer de difusion que aplica flow matching sobre los latentes de GaussianVAE. La salida del modelo es la rejilla latente que GaussianVAE decodifica a gaussianas 3D; cada token corresponde a un bloque de 64 cm con 8 celdas de 512 dimensiones latentes y 8 flags de presencia. El modelo se entrena con un esquema de enmascaramiento de contexto: el 25 % de las escenas conocen una mitad (dividida por un plano vertical), el 15 % conocen todo lo que queda fuera de una caja en el plano xy, y el resto son incondicionales. Esta mezcla permite usar el mismo modelo tanto para generacion incondicional como para completado de escena, manteniendo fijos los tokens conocidos durante el muestreo.

El entrenamiento consistio en 200.000 actualizaciones con 4 GPUs, 2 pasos de acumulacion y 20.480 tokens por actualizacion, empaquetados a partir de crops de escena de hasta 4.096 tokens. Se uso AdamW con learning rate 2e-4, betas (0.9, 0.95), sin weight decay, warmup de 2.000 actualizaciones seguido de schedule constante y EMA de 0.9999. Los datos de entrenamiento son los latentes de las 6.367 escenas del split full_A, codificados con el GaussianVAE congelado. Los pesos publicados son los pesos EMA en la actualizacion 200.000.

## Capacidades

- Generacion incondicional de escenas 3D de interiores completas como 3D Gaussian Splatting.
- Completado de escena: reconstruccion de geometria a partir de una mitad conocida o de todo lo que queda fuera de una caja en el plano xy.
- Salida en PLY estandar de 3DGS (color de grado 0, unidades en metros, eje z hacia arriba).
- Generacion rapida: aproximadamente dos segundos por escena en una sola GPU.
- Control de tamano de escena mediante el parametro `size` (por ejemplo, 6,4 m x 4,8 m x 2,88 m) y de semilla.
- Sin soporte de tool calling, agentes, texto, vision ni audio: es un modelo puramente generativo 3D.

## Casos de uso

- Diseno de interiores asistido: generar variantes completas de una habitacion a partir de su volumen y una semilla, para explorar distribuciones de mobiliario y geometria antes de modelar en detalle.
- Completado de escaneos parciales: dado un escaneo 3D con una mitad o una region conocida, el modelo rellena la parte faltante manteniendo fijos los tokens observados, util para reconstruccion de espacios reales.
- Poblar entornos para simulacion robotica: generar escenas interiores sinteticas en PLY que se cargan directamente en simuladores con soporte de 3DGS, reduciendo el coste de crear entornos a mano.
- Previsualizacion en realidad virtual y aumentada: producir escenas de interior en segundos para prototipado rapido de experiencias inmersivas.
- Aumento de datos para entrenamiento 3D: generar escenas sinteticas diversas que complementen datasets reales de interiores para tareas de vision 3D o navegacion.
- Investigacion en generacion 3D: servir como linea base reproducible (pesos, codigo y protocolo de evaluacion publicados) para comparar metodos de difusion latente sobre gaussianas.
- Relleno de huecos en pipelines de captura: integrar el completado de escena tras un escaneo incompleto para obtener una representacion cerrada y coherente.

## Benchmarks y rendimiento

Resultados sobre 64 crops de test, segun la model card. FID y KID usan Inception-v3 de torchvision y solo son comparables dentro de este protocolo.

Generacion incondicional:

| Modelo | Parametros | FID ↓ | KID ×10³ ↓ |
|---|---|---|---|
| GaussianDiT-B | 314M | 187,9 | **99,4** |
| GaussianDiT-L | 606M | **182,6** | 100,9 |

Completado de escena (con una mitad conocida):

| Modelo | FID ↓ | KID ×10³ ↓ | PSNR ↑ |
|---|---|---|---|
| GaussianDiT-B | **154,0** | **64,7** | **14,87** |
| GaussianDiT-L | 154,8 | 66,1 | 14,79 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 2,4 GB y los pesos son float32 (606M parametros, aproximadamente 2,4 GB solo para el Transformer), mas el GaussianVAE que debe cargarse aparte.
- GPU recomendadas: el entrenamiento uso 4 GPUs; la generacion se ejecuta en una sola GPU CUDA. No se especifican modelos concretos.
- Cabe en GPU de consumo: probable por el tamano de los pesos, aunque no confirmado en la informacion disponible.
- Opciones de despliegue: pipeline propio `GaussianDiTPipeline` de la libreria `gaussiandit`, con dependencia del checkout de Chorus en el commit `ba0cee2c`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia: aproximadamente dos segundos por escena en una sola GPU, segun la model card.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | FID (incond.) | KID ×10³ (incond.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GaussianDiT-L | 606M | Generacion y completado de escenas 3D como gaussianas | 182,6 | 100,9 | MIT | Hugging Face |
| GaussianDiT-B | 314M | Generacion y completado de escenas 3D como gaussianas | 187,9 | 99,4 | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo genera exclusivamente escenas de interiores; no esta entrenado para exteriores ni para otros dominios 3D.
- GaussianDiT-B, con la mitad de parametros, obtiene mejores KID en generacion incondicional y mejores metricas en completado (FID, KID y PSNR), por lo que GaussianDiT-L no es la mejor opcion por defecto segun el propio articulo.
- Las metricas FID y KID usan Inception-v3 de torchvision y solo son comparables dentro del protocolo del articulo; no son equiparables a las de otros trabajos.
- Requiere instalar el repositorio y un checkout especifico de Chorus (commit `ba0cee2c`), lo que anade complejidad de dependencias.
- Los pesos se publican en float32; no se documentan cuantizaciones, lo que limita el despliegue en hardware con poca memoria.
- Riesgo de alucinacion geometrica: en el completado de escena, la parte no observada se genera de forma plausible pero no fiel a la realidad.
- Sin capacidades de texto, vision ni audio; no soporta instrucciones en lenguaje natural.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de las dependencias (Chorus, GaussianVAE) antes de desplegar en produccion.
- No se documentan sesgos ni limitaciones por idioma (no aplican), pero si una dependencia fuerte de la distribucion del dataset de entrenamiento (6.367 escenas del split full_A).

## Enlaces

- Hugging Face: https://huggingface.co/GaussianDiT/GaussianDiT-L
- Modelo hermano: https://huggingface.co/GaussianDiT/GaussianDiT-B
- VAE: https://huggingface.co/GaussianDiT/GaussianVAE
- Pagina del proyecto: https://gaussiandit.github.io/
- Articulo: https://arxiv.org/abs/2612.02454
- Codigo: https://github.com/RunyiYang/GaussianDiT
- Video: https://www.youtube.com/watch?v=bdCAz1tl5cI
