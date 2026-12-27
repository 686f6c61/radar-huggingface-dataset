# Ambarella/RTMPose

## Resumen

RTMPose es un modelo de estimacion de pose humana en tiempo real desarrollado dentro del ecosistema MMPose (OpenMMLab) y redistribuido por Ambarella en versiones optimizadas para sus propios SoC de vision (N1-655, CV7, CV72, CV75 y X7). El repositorio corresponde concretamente a la variante RTMPose-M, que equilibra precision y velocidad de inferencia mediante un backbone eficiente y cabezas de keypoints optimizadas.

El modelo resuelve la deteccion de keypoints humanos en imagen (top-down, un individuo por recorte) bajo restricciones estrictas de latencia, lo que lo hace util en interaccion persona-computadora, analitica deportiva, videovigilancia y sistemas de IA en el borde. Se ha entrenado sobre COCO con resolucion de entrada 256x192 (3 canales) y usa SimCC como formulacion de la cabeza.

Su relevancia actual es sobre todo practica: no es un modelo de lenguaje, sino un blob de vision ya compilado para hardware Ambarella con Cooper SDK 3.0.0, lo que permite desplegarlo directamente en camaras y dispositivos edge sin pasar por un pipeline de exportacion propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN top-down de estimacion de pose con cabeza SimCC (RTMPose-M) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 3x256x192) |
| Tipos de cuantizacion | variantes precompiladas "Amba_optimized" y "Activation_fp16"; detalles numericos no disponibles |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | pesos originales .pth (OpenMMLab) y blobs .bin optimizados para SoC Ambarella |
| Framework / libreria | MMPose (referenciado como `library_name: mmpose`), Cooper SDK 3.0.0 / Cooper Foundry 3.0 |
| Tamano del repositorio | ~0,1 GB |
| Entrada | imagen RGB, 3x256x192 |
| Dataset de entrenamiento | COCO (configuracion AIC+COCO, 420 epocas) |

## Arquitectura y entrenamiento

RTMPose es un framework top-down: primero se detecta el recorte de cada persona y despues el modelo estima sus keypoints. La variante M emplea un backbone convolucional ligero junto con una cabeza SimCC (SimCC: clasificacion de coordenadas por separado en los ejes x e y en lugar de mapas de calor). El diseno conjunto de arquitectura y estrategia de entrenamiento busca maximizar precision bajo presupuestos de latencia muy ajustados.

El modelo original se entreno sobre COCO (con la configuracion AIC+COCO indicada en los enlaces) durante 420 epocas a resolucion 256x192. Ambarella redistribuye pesos derivados de `rtmpose-m_simcc-aic-coco_pt-aic-coco_420e-256x192`, compilados para distintos chips de su familia de SoC y con dos modos de compresion: "Amba_optimized" y "Activation_fp16". No se documentan en la informacion disponible detalles de RLHF, ajuste fino adicional ni composicion exacta del dataset mas alla de COCO.

## Capacidades

- Estimacion de pose humana por individuo (top-down) con salida de keypoints corporales.
- Inferencia en tiempo real sobre hardware Ambarella (N1-655, X7, CV7, CV72, CV75) mediante blobs precompilados.
- Integracion con el ecosistema MMPose para ejecucion en GPU/CPU con pesos `.pth`.
- Soporte en Cooper SDK 3.0.0 y Cooper Foundry 3.0.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni vision generalista; es un modelo especifico de vision para pose.
- Capacidades multilingues: no aplica.

## Casos de uso

- Videovigilancia y analitica de afluencia: deteccion y seguimiento de posturas de personas en camaras Ambarella, aprovechando las variantes `amba_optimized` para ejecucion a baja latencia en el propio dispositivo.
- Interaccion persona-computadora (HCI): control gestual o seguimiento corporal para interfaces, donde la resolucion 256x192 y la cabeza SimCC ofrecen un compromiso entre precision y coste computacional.
- Analitica deportiva: extraccion de keypoints por fotograma para calcular angulos articulares, velocidad de movimiento o tecnica de ejecucion en video.
- Seguridad laboral y ergonomia: deteccion de posturas de riesgo o caidas en entornos industriales con inferencia en el borde, sin enviar video a la nube.
- Robots y sistemas autonomos: percepcion de personas para navegacion social o seguimiento de operarios en lineas de produccion.
- Investigacion y prototipado en vision: punto de partida reproducible en MMPose (configuracion oficial RTMPose-M) para experimentar con keypoints antes de portar a hardware Ambarella.
- Rehabilitacion y telemedicina: seguimiento de rangos de movimiento articulares en dispositivos empotrados con Cooper SDK.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Dispositivos objetivo documentados: SoC Ambarella N1-655, X7, CV7, CV72 y CV75, con blobs especificos por chip.
- VRAM estimada: no disponible en la informacion proporcionada. El tamano del repositorio es de ~0,1 GB, pero no se detalla el consumo en memoria de cada variante.
- GPU recomendadas: no disponible. En el ecosistema MMPose la variante M se ejecuta en GPU convencionales, pero no se aportan cifras concretas.
- Consumer GPU: no disponible; el modelo esta pensado para NPU/SoC Ambarella mas que para GPU de consumo.
- Opciones de despliegue: Cooper SDK 3.0.0 / Cooper Foundry 3.0 (blobs `.bin` por dispositivo) y MMPose (pesos `.pth`).
- Latencia y throughput: no disponible; el autor describe el modelo como apto para tiempo real, pero no se publican cifras de FPS ni milisegundos.

## Comparativa con modelos similares

| Modelo | Enfoque | Resolucion de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| RTMPose-M (Ambarella) | Top-down, SimCC, compilado para SoC Ambarella | 3x256x192 | no disponible | Hugging Face (Ambarella/RTMPose) |
| RTMPose-M oficial (OpenMMLab) | Top-down, SimCC, pesos `.pth` | 256x192 | no disponible en esta ficha | GitHub open-mmlab/mmpose y download.openmmlab.com |
| Otras variantes RTMPose (S/T/L) | Misma familia, distinto tamano y compromiso precision-latencia | 256x192 (segun variante) | no disponible | Proyecto RTMPose en MMPose |

No se dispone en la informacion proporcionada de comparativas con otros modelos de estimacion de pose (por ejemplo, YOLO-Pose o ViTPose); no disponible.

## Limitaciones y advertencias

- Es un modelo de vision especializado en keypoints; no sirve para tareas de texto, generacion ni razonamiento.
- El enfoque top-down requiere un detector de personas previo; los errores de deteccion se propagan a la estimacion.
- La resolucion de entrada fija (256x192) limita la precision en personas muy pequenas o con oclusiones severas.
- No se especifica la licencia del repositorio de Ambarella; verificar antes de uso comercial. Los pesos originales de RTMPose/MMPose tienen sus propias condiciones.
- Los blobs `.bin` estan atados a chips Ambarella concretos y a Cooper SDK 3.0.0 / Foundry 3.0; no son portables a otra plataforma sin recompilar.
- El repositorio tiene muy poca traccion (31 descargas, 0 likes) y su contenido se limita basicamente a los blobs y la model card; no hay documentacion adicional de rendimiento ni de sesgos.
- No hay informacion sobre sesgos demograficos ni sobre el reparto de COCO en el entrenamiento; en produccion conviene validar el modelo en el dominio objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ambarella/RTMPose
- Paper RTMPose: https://arxiv.org/abs/2303.07399
- Implementacion oficial en MMPose: https://github.com/open-mmlab/mmpose/tree/main/projects/rtmpose
- Pesos originales RTMPose-M: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/rtmpose-m_simcc-aic-coco_pt-aic-coco_420e-256x192-63eb25f7_20230126.pth
- Dataset COCO: https://cocodataset.org/#home
- Blobs Ambarella (N1-655, X7, CV7, CV72, CV75):
  - https://huggingface.co/Ambarella/RTMPose/blob/main/n1-655_rtmpose_m_amba_optimized.bin
  - https://huggingface.co/Ambarella/RTMPose/blob/main/n1-655_rtmpose_m_act16.bin
  - https://huggingface.co/Ambarella/RTMPose/blob/main/x7_rtmpose_m_amba_optimized.bin
  - https://huggingface.co/Ambarella/RTMPose/blob/main/x7_rtmpose_m_act16.bin
  - https://huggingface.co/Ambarella/RTMPose/blob/main/cv7_rtmpose_m_amba_optimized.bin
  - https://huggingface.co/Ambarella/RTMPose/blob/main/cv7_rtmpose_m_act16.bin
  - https://huggingface.co/Ambarella/RTMPose/blob/main/cv72_rtmpose_m_amba_optimized.bin
  - https://huggingface.co/Ambarella/RTMPose/blob/main/cv72_rtmpose_m_act16.bin
  - https://huggingface.co/Ambarella/RTMPose/blob/main/cv75_rtmpose_m_amba_optimized.bin
  - https://huggingface.co/Ambarella/RTMPose/blob/main/cv75_rtmpose_m_act16.bin
