# GaussianDiT/GaussianVAE

## Resumen

GaussianVAE es el autoencoder de escenas del sistema GaussianDiT, un trabajo de investigacion sobre generacion de escenas 3D mediante difusion latente espacial presentado en el preprint arXiv:2612.02454. Lo desarrolla el grupo GaussianDiT (Runyi Yang y colaboradores, con afiliaciones que incluyen Luc Van Gool y Danda Pani Paudel). No es un modelo de lenguaje: es un componente de compresion y reconstruccion de escenas de 3D Gaussian Splatting (3DGS) de interiores.

El modelo resuelve el problema de representar una escena 3DGS completa como un mapa latente denso y manejable. Codifica una escena en un vector latente de 512 dimensiones por cada celda de 32 cm de una rejilla espacial, y lo decodifica de vuelta a gaussianas 3D (medias, escalas, cuaterniones, colores y opacidades). Esta representacion latente es la que consumen los generadores GaussianDiT-B y GaussianDiT-L para sintetizar escenas nuevas mediante difusion.

Su relevancia es doble: por un lado ofrece una tasa de reconstruccion muy superior a la alternativa previa (GaussianGPT con VQ-VAE), y por otro habilita el paradigma de difusion latente en el dominio 3D. El checkpoint publicado tiene 249.615.705 parametros y un repositorio de 1,0 GB en safetensors float32. La longitud de contexto no aplica: no es un modelo autoregresivo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder 3D: encoder Chorus (backbone PTv3, fine-tuned) + decoder jerarquico de ocupacion y gaussianas |
| Parametros totales | 249.615.705 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision/3D, no autoregresivo) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no aplica |
| Licencia | MIT |
| Formato de pesos | safetensors (float32, `model.safetensors` + `config.json`) |

## Arquitectura y entrenamiento

El encoder parte del modelo fundacional 3DGS Chorus, con backbone Point Transformer V3 (PTv3) y fine-tuned durante el entrenamiento, y combina sus caracteristicas con todas las gaussianas crudas de la escena, agrupadas en una rejilla densa de 32 cm. Cada celda produce un latente de 512 dimensiones. El decoder es jerarquico: primero predice ocupacion a 8 cm, luego a 4 cm y finalmente hasta 16 gaussianas por celda de 4 cm, de modo que cada region recibe tantas primitivas como su contenido requiere (asignacion adaptativa de capacidad).

El entrenamiento uso 6.367 escenas 3DGS de interiores procedentes de ARKitScenes, Hypersim, InteriorGS, Matterport3D, Replica, ScanNet y ScanNet++ (split full_A). Se realizaron 350K actualizaciones en 4 GPUs, con una escena por GPU y actualizacion, lo que supone unas 640 horas-GPU H200. Chorus permanece congelado las primeras 20K actualizaciones y despues se fine-tunea a 0,1x del learning rate. Todos los learning rates se reducen x0,1 en las ultimas 60K actualizaciones. Optimizador AdamW con lr 2e-4, betas (0,9, 0,999), weight decay 0,01 y EMA 0,999. Los pesos publicados son los EMA en la actualizacion 350K.

## Capacidades

- Codificacion de escenas 3DGS de interiores a un mapa latente espacial de 512 dimensiones por celda de 32 cm.
- Decodificacion de latentes a gaussianas 3D completas (medias, escalas, cuaterniones, colores y opacidades).
- Reconstruccion de escenas con asignacion adaptativa de primitivas segun el contenido de cada region.
- Exportacion de latentes de un dataset completo para entrenamiento de los modelos DiT (`scripts/export_latents.py`).
- Evaluacion reproducible de reconstruccion (`scripts/eval_vae.py`).
- Integracion como VAE de referencia para los generadores GaussianDiT-B y GaussianDiT-L.
- No soporta tool calling, agentes, razonamiento multi-paso, vision 2D general ni capacidades multilingues.

## Casos de uso

- Compresion de escenas 3DGS para almacenamiento y transmision: convertir una escena de millones de gaussianas en un latente denso de 512 dimensiones por celda de 32 cm reduce drasticamente el volumen de datos y facilita su envio o cache.
- Generacion de interiores sinteticos: usar el VAE como decodificador de los latentes producidos por GaussianDiT-B o GaussianDiT-L para obtener escenas 3DGS nuevas a partir de ruido o de condicionamiento.
- Preprocesado de datasets para investigacion en difusion 3D: el script `export_latents.py` permite codificar un corpus completo de escenas y entrenar modelos generativos sobre el espacio latente.
- Evaluacion comparativa de autoencoders 3DGS: el script `eval_vae.py` reproduce la tabla de reconstruccion y sirve de baseline frente a alternativas como GaussianGPT (VQ-VAE).
- Reconstruccion de escenas capturadas con ARKit o escaneres de interior: el modelo esta entrenado sobre ARKitScenes, ScanNet y Replica, por lo que es adecuado para reconstruir interiores capturados con esas pipelines.
- Investigacion en representaciones latentes de 3DGS: el latente por celda espacial es un sustrato util para estudiar edicion, interpolacion o condicionamiento de escenas en el espacio latente.
- Simulacion y robotica de interior: reconstruir entornos domesticos como gaussianas 3D para planificacion o renderizado novel-view en entornos simulados.

## Benchmarks y rendimiento

Reconstruccion sobre 934 escenas de test, renderizadas en 8 vistas fijas a altura de ojo (384 x 288) contra las gaussianas de origen. CD es la distancia de Chamfer entre centros de gaussianas (m²).

| Metodo | PSNR ↑ | SSIM ↑ | LPIPS ↓ | CD x10³ ↓ |
|---|---|---|---|---|
| GaussianGPT (VQ-VAE) | 16,86 | 0,562 | 0,481 | 13,85 |
| GaussianVAE | 19,55 | 0,635 | 0,452 | 0,39 |

La mejora en Chamfer distance es especialmente marcada (unas 35 veces menor), lo que indica una localizacion geometrica de las gaussianas mucho mas fiel. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 249,6 M de parametros en float32, los pesos ocupan aproximadamente 1,0 GB; el consumo real depende del tamano de la escena y de la rejilla latente.
- GPU recomendadas: el entrenamiento se realizo en NVIDIA H200; para inferencia se espera que una GPU con al menos 8-16 GB de VRAM sea suficiente, aunque no se especifica.
- Cabe en GPU consumer: probablemente si en tarjetas con 8 GB o mas (RTX 3060/4060 en adelante), aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: la libreria propia `gaussiandit` (funciones `load_vae`, `reconstruct_source`, `decode_latents`) con el checkout de Chorus en el commit `ba0cee2c`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Representacion | Licencia | Reconstruccion (PSNR / CD x10³) |
|---|---|---|---|---|---|
| GaussianVAE | Autoencoder 3DGS | 249,6 M | Latente 512-d por celda de 32 cm | MIT | 19,55 / 0,39 |
| GaussianGPT | VQ-VAE 3DGS | no disponible | Tokens discretos | no disponible | 16,86 / 13,85 |
| Chorus | Modelo fundacional 3DGS | no disponible | Features por punto | no disponible | no aplica (no es autoencoder) |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros autoencoders 3DGS en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido a escenas de interiores: el entrenamiento usa exclusivamente datasets de interior (ARKitScenes, Hypersim, InteriorGS, Matterport3D, Replica, ScanNet, ScanNet++), por lo que el rendimiento en exteriores o escenas a gran escala no esta validado.
- Dependencia de Chorus: requiere instalar el repositorio GaussianDiT y un checkout concreto de Chorus (commit `ba0cee2c`), lo que anade friccion de despliegue y riesgo de incompatibilidades.
- No es un modelo de lenguaje ni de vision 2D: no admite prompts de texto, tool calling ni agentes; cualquier uso de ese tipo es inadecuado.
- Riesgo de artefactos en regiones con contenido denso o poco representado: el decoder asigna hasta 16 gaussianas por celda de 4 cm, lo que puede limitar la fidelidad en geometrias muy detalladas.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (ScanNet, Matterport3D, etc.) si se redistribuyen derivados.
- Pesos en float32 sin cuantizaciones publicadas: no hay versiones GGUF u otras optimizadas para despliegue ligero.
- Comunidad muy reducida (41 descargas, 1 like en el momento de la consulta): menor soporte y validacion externa.
- No se han publicado datos de sesgos, robustez ni evaluacion fuera de la tabla de reconstruccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GaussianDiT/GaussianVAE
- Generador GaussianDiT-B: https://huggingface.co/GaussianDiT/GaussianDiT-B
- Generador GaussianDiT-L: https://huggingface.co/GaussianDiT/GaussianDiT-L
- Pagina del proyecto: https://gaussiandit.github.io/
- Paper (arXiv:2612.02454): https://arxiv.org/abs/2612.02454
- Codigo: https://github.com/RunyiYang/GaussianDiT
- Video: https://www.youtube.com/watch?v=bdCAz1tl5cI
- Chorus (modelo fundacional 3DGS): https://github.com/GaussianWorld/Chorus
