# GaussianDiT/GaussianDiT-B

## Resumen

GaussianDiT-B es un modelo de generacion de escenas 3D completas representadas como Gaussian splatting (3DGS). Lo desarrolla el equipo GaussianDiT (Runyi Yang, Mengjiao Ma, Letian Shi, Deheng Zhang, Kanzhi Wu, Lei Sun, Luc Van Gool, Ajad Chhatkuli y Danda Pani Paudel) y se presenta en el articulo *GaussianDiT: 3D Gaussian Scene Generation with Spatial Latent Diffusion* (arXiv:2612.02454, 2026). El modelo genera la rejilla latente de un VAE especifico (GaussianVAE), que posteriormente se decodifica a Gaussianas 3D; el resultado se exporta como un PLY estandar de 3DGS.

Arquitectonicamente es un Transformer de flow matching con anchura 1024 y profundidad 16, con 314 millones de parametros. Opera sobre tokens espaciales de 64 cm de lado, cada uno compuesto por 8 celdas de 512 dimensiones latentes mas 8 indicadores de presencia. El mismo modelo sirve tanto para generacion incondicional como para completado de escenas (scene completion), manteniendo fijos los tokens conocidos durante el muestreo.

Su relevancia radica en que genera escenas interiores completas en aproximadamente dos segundos sobre una unica GPU, con resultados competitivos frente a GaussianGPT en FID, cobertura y distancia Chamfer, y con una mejora notable en tareas de completado de escena. Existe una variante mayor, GaussianDiT-L.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flow matching (width 1024, depth 16) sobre latentes espaciales de GaussianVAE |
| Parametros totales | 314.093.576 (314M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre escenas de hasta 4.096 tokens en entrenamiento; rejilla espacial de 64 cm por token) |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no disponible (modelo generativo 3D, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32, `model.safetensors`) |

## Arquitectura y entrenamiento

GaussianDiT-B es un Transformer de flow matching que modela la distribucion de rejillas latentes producidas por GaussianVAE. Cada token de la rejilla representa un bloque espacial de 64 cm y contiene 8 celdas de 512 dimensiones latentes junto con 8 flags de presencia. El Transformer tiene anchura 1024 y profundidad 16, lo que da lugar a los 314M de parametros. La generacion se realiza muestreando en el espacio latente y decodificando despues con GaussianVAE, que produce las Gaussianas 3D finales exportables a PLY.

El entrenamiento consistio en 220.000 actualizaciones con 8 GPUs y 20.480 tokens por actualizacion, empaquetados a partir de recortes de escena de hasta 4.096 tokens. Se uso AdamW con learning rate 2e-4, betas (0.9, 0.95), sin weight decay, warmup de 2.000 actualizaciones seguido de schedule constante y EMA con factor 0.9999. Los datos son los latentes de las 6.367 escenas de entrenamiento del split full_A, codificados con el GaussianVAE congelado. Las mascaras de contexto se distribuyen asi: 25 % de escenas conocen una mitad (separada por un plano vertical), 15 % conocen todo lo que queda fuera de una caja xy, y el resto son incondicionales. Los pesos publicados son los pesos EMA en la actualizacion 220K.

## Capacidades

- Generacion incondicional de escenas interiores completas como Gaussianas 3D.
- Completado de escenas (scene completion): fija los tokens conocidos y muestrea el resto, con contextos de media escena o de regiones exteriores a una caja xy.
- Generacion condicionada por tamano de escena (por ejemplo, habitaciones de 6,4 m x 4,8 m x 2,88 m).
- Exportacion a PLY estandar de 3DGS con color de grado 0, en metros y con eje z hacia arriba.
- Control mediante semilla para reproducibilidad.
- No es un modelo linguistico: no tiene capacidades de texto, codigo, matematicas, vision 2D ni tool calling.

## Casos de uso

- Generacion rapida de prototipos de interiores: crear una habitacion completa en aproximadamente dos segundos en una GPU para iterar disenos o demos interactivas.
- Completado de escenas a partir de capturas parciales: dado un escaneo con media escena conocida, el modelo rellena la mitad faltante manteniendo los tokens fijos, util en reconstruccion 3D asistida.
- Aumento de datos sinteticos para vision 3D: generar escenas Gaussianas etiquetadas como ground truth para entrenar o evaluar pipelines de reconstruccion y novedosa vista.
- Investigacion en generacion 3D generativa: linea base reproducible (licencia MIT, pesos publicados) para comparar metodos de difusion y flow matching sobre latentes 3DGS.
- Previsualizacion en herramientas de diseno de interiores: generar variantes de distribucion espacial de una habitacion antes de un renderizado o simulacion fisica.
- Relleno de huecos en escaneos incompletos: usar el modo de scene completion con mascaras de caja xy para completar regiones no capturadas por el sensor.
- Evaluacion de metricas de generacion 3D: el repositorio incluye `scripts/eval_generation.py` para reproducir FID, KID, COV y MMD bajo el protocolo del articulo.

## Benchmarks y rendimiento

Resultados sobre 64 recortes de test, segun la model card.

Generacion incondicional:

| Modelo | FID ↓ | KID ×10³ ↓ | COV-CD % ↑ | MMD-CD ×10³ ↓ |
|---|---|---|---|---|
| GaussianGPT | 188.3 | **91.9** | 40.6 | 1926 |
| **GaussianDiT-B** | **187.9** | 99.4 | **64.1** | **1104** |

Completado de escena con una mitad conocida:

| Modelo | FID ↓ | KID ×10³ ↓ | PSNR ↑ | SSIM ↑ | LPIPS ↓ | CD ×10³ ↓ |
|---|---|---|---|---|---|---|
| GaussianGPT | 182.2 | 94.0 | 11.97 | 0.396 | 0.654 | 5737 |
| **GaussianDiT-B** | **154.0** | **64.7** | **14.87** | **0.540** | **0.579** | **163** |

FID, KID, COV y MMD siguen el protocolo del articulo (`scripts/eval_generation.py`). FID y KID usan Inception-v3 de torchvision, por lo que solo son comparables dentro de este protocolo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; los pesos son float32 (314M parametros, aproximadamente 1,3 GB en disco) mas el GaussianVAE, por lo que el consumo cabe holgadamente en GPUs consumer.
- GPU recomendadas: no se especifican modelos concretos; la model card indica que la generacion tarda aproximadamente dos segundos en una unica GPU con `device="cuda"`.
- Cabe en GPU consumer: si, dado el tamano de pesos (314M en float32) y el uso de una unica GPU; no se detallan modelos concretos.
- Opciones de despliegue: libreria propia `gaussiandit` (`GaussianDiTPipeline.from_pretrained`), con dependencia del checkout de Chorus en el commit `ba0cee2c`; script de linea de comandos `scripts/sample.py` para scene completion.
- Latencia y throughput estimados: aproximadamente dos segundos por escena completa en una GPU (dato de la model card); no se detalla el modelo de GPU empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FID (incond.) | FID (completado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GaussianDiT-B | 314M | no disponible | 187.9 | 154.0 | MIT | Hugging Face (`GaussianDiT/GaussianDiT-B`) |
| GaussianDiT-L | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face (`GaussianDiT/GaussianDiT-L`) |
| GaussianGPT | no disponible | no disponible | 188.3 | 182.2 | no disponible | referencia en el articulo |

GaussianDiT-B supera a GaussianGPT en FID, cobertura y MMD en generacion incondicional, y de forma mas marcada en completado de escena (FID 154.0 frente a 182.2; CD 163 frente a 5737). GaussianDiT-L es la variante mayor del mismo equipo, pero no se dispone de sus cifras en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico de escenas interiores: no se documenta soporte para escenas exteriores ni para otros dominios.
- Resolucion espacial fija de 64 cm por token: la granularidad de la escena generada esta limitada por el tamano de bloque del GaussianVAE.
- Color de grado 0 en la exportacion PLY: la representacion exportada no incluye armonicos esfericos de grado superior.
- Dependencia de un checkout concreto de Chorus (`ba0cee2c`): puede complicar la reproducibilidad a medio plazo.
- Metricas FID/KID dependientes del protocolo del articulo (Inception-v3 de torchvision): no son comparables con cifras obtenidas con otros protocolos.
- Licencia MIT: permite uso comercial, pero no se detallan condiciones adicionales sobre los datos de entrenamiento (split full_A de 6.367 escenas).
- No es un modelo linguistico ni multimodal: no admite prompts de texto ni tareas de vision 2D.
- Riesgo de artefactos en escenas generadas: no se documentan tasas de fallo ni evaluaciones cualitativas sistematicas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/GaussianDiT/GaussianDiT-B
- GaussianVAE: https://huggingface.co/GaussianDiT/GaussianVAE
- GaussianDiT-L: https://huggingface.co/GaussianDiT/GaussianDiT-L
- Pagina del proyecto: https://gaussiandit.github.io/
- Articulo: https://arxiv.org/abs/2612.02454
- Codigo: https://github.com/GaussianDiT/GaussianDiT
- Video: https://www.youtube.com/watch?v=bdCAz1tl5cI
