# AnosVoldigoad1/Face-Restore

## Resumen

Face-Restore es un repositorio de pesos preentrenados para restauracion de rostros en imagenes y video, mantenido por el usuario AnosVoldigoad1 dentro del proyecto PAI Video Studio. No es un modelo de lenguaje ni un modelo generativo de nueva factura: agrupa dos restauradores de rostro ampliamente conocidos, GFPGAN v1.4 y CodeFormer, junto con dos pesos auxiliares (RetinaFace ResNet50 para deteccion facial y ParseNet para parsing semantico) que normalmente se descargan de GitHub en tiempo de ejecucion.

El valor practico del paquete es que permite ejecutar ambos restauradores en modo completamente offline: al incluir los pesos auxiliares en el propio repositorio se evita que GFPGAN o CodeFormer se bloqueen intentando recuperar `detection_Resnet50_Final.pth` o `parsing_parsenet.pth` desde la red en el primer arranque. El repositorio ocupa 0,9 GB en total y los pesos estan en formato PyTorch (`.pth`).

Es relevante para desarrolladores que integran pipelines de mejora de video (entrevistas, material de archivo, contenido de baja resolucion) y necesitan un conjunto autocontenido y reproducible. El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y su licencia se declara como `other` con la etiqueta `upstream-model-licenses`, es decir, heredada de los modelos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GFPGAN v1.4 (generador StyleGAN2 con modulo de restauracion facial) y CodeFormer (transformer con codebook de prior facial); auxiliares RetinaFace ResNet50 y ParseNet |
| Parametros totales | no disponible (se publican tamanos de fichero, no recuento de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos PyTorch sin versiones cuantizadas publicadas) |
| Idiomas soportados | no aplica (procesamiento de imagen/video; no depende de idioma) |
| Licencia | other (`upstream-model-licenses`, heredada de GFPGAN y CodeFormer) |
| Formato de pesos | PyTorch `.pth` |

## Arquitectura y entrenamiento

El paquete contiene cuatro ficheros de pesos. `models/GFPGANv1.4.pth` (332,48 MB) corresponde a GFPGAN v1.4, un generador basado en StyleGAN2 con un modulo de restauracion facial que prioriza resultados naturales y rapidos, pensado para video cotidiano y entrevistas. `models/codeformer.pth` (359,19 MB) corresponde a CodeFormer, un modelo basado en transformer que emplea un codebook de priors faciales y permite ajustar el compromiso entre fidelidad y calidad mediante un parametro de peso; esta orientado a rostros muy degradados.

Los dos pesos auxiliares son `aux/detection_Resnet50_Final.pth` (104,43 MB), backbone RetinaFace ResNet50 necesario para la deteccion de rostros, y `aux/parsing_parsenet.pth` (81,38 MB), mascara de parsing semantico facial usada para mezclar la cara restaurada con el resto de la imagen. La model card no proporciona informacion sobre datasets de entrenamiento, numero de imagenes, composicion, ni procesos de ajuste fino o RLHF; en ambos casos se trata de pesos publicados por los autores originales de GFPGAN y CodeFormer. La innovacion destacable de este repositorio es operativa, no arquitectonica: el empaquetado offline de los auxiliares.

## Capacidades

- Restauracion de rostros en imagenes fijas y fotogramas de video con GFPGAN v1.4 (rapida, orientada a resultados naturales).
- Restauracion de alta fidelidad en rostros severamente degradados con CodeFormer, con control del equilibrio fidelidad/calidad.
- Deteccion facial integrada mediante RetinaFace ResNet50, sin descargas en tiempo de ejecucion.
- Segmentacion semantica facial con ParseNet para fusionar la cara restaurada con la imagen original.
- Ejecucion completamente offline una vez descargado el repositorio.
- Integracion en pipelines de PyTorch (inferencia directa sobre tensores o lotes de fotogramas).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un conjunto de modelos de vision para una tarea concreta.

## Casos de uso

- Restauracion de video de archivo: aplicar GFPGAN v1.4 fotograma a fotograma sobre material historico con caras borrosas, usando RetinaFace para detectar y ParseNet para mezclar, sin depender de red en produccion.
- Mejora de entrevistas y videollamadas grabadas: CodeFormer con peso de fidelidad ajustado para reconstruir rostros con compresion fuerte, manteniendo rasgos reconocibles.
- Pipelines de postproduccion en local: empaquetar los cuatro `.pth` en un contenedor o entorno air-gapped donde la descarga desde GitHub estaria bloqueada.
- Restauracion de fotos antiguas o escaneadas: deteccion con RetinaFace, restauracion con CodeFormer y fusion con ParseNet para no alterar el fondo.
- Preprocesado para reconocimiento facial: mejorar la calidad de los rostros antes de pasarlos a un sistema de identificacion o indexado, reduciendo falsos negativos por baja resolucion.
- Generacion de material para doblaje o reescalado de contenido: combinar GFPGAN con los upscalers del repositorio hermano Video-Upscalers para flujos de mejora 2x/4x con restauracion facial.
- Prototipado e investigacion en vision por computador: comparar GFPGAN y CodeFormer sobre el mismo conjunto de imagenes con pesos fijos y reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas (PSNR, SSIM, FID, LPIPS) ni comparativas cuantitativas entre GFPGAN v1.4 y CodeFormer.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano de los pesos (332-359 MB por restaurador, 185 MB de auxiliares), la inferencia cabe holgadamente en GPUs de consumo, aunque el consumo real depende de la resolucion de entrada y del tamano de lote.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA y al menos 4-6 GB de VRAM para resoluciones tipicas de fotograma; A100/H100 solo tienen sentido para procesado por lotes a gran escala.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; no hay datos oficiales de minimos.
- Opciones de despliegue: inferencia directa con PyTorch; no se publican conversiones a ONNX, TensorRT, NCNN Vulkan ni pesos GGUF. El repositorio hermano Video-Engines menciona motores NCNN Vulkan, pero no se detalla si incluye estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Face-Restore (este repo) | Paquete GFPGAN v1.4 + CodeFormer + auxiliares | 0,9 GB total | Imagen/video, resolucion variable | other (upstream-model-licenses) | Hugging Face, 0 descargas |
| GFPGAN (repositorio original TencentARC) | Restaurador facial StyleGAN2 | Similar al incluido | Imagen/video | Apache 2.0 en el codigo; pesos con condiciones propias | GitHub y Hugging Face |
| CodeFormer (repositorio original sczhou) | Restaurador facial transformer | Similar al incluido | Imagen/video | S-Lab License 1.0 (uso no comercial sin acuerdo) | GitHub y Hugging Face |
| RestoreFormer++ | Restaurador facial con prior | no disponible | Imagen/video | no disponible | GitHub |

La diferencia principal frente a los repositorios originales es el empaquetado offline de los pesos auxiliares; en capacidades y pesos, el contenido es el de los modelos upstream.

## Limitaciones y advertencias

- Licencia ambigua: se declara `other` con `upstream-model-licenses`; CodeFormer usa S-Lab License 1.0, que restringe el uso comercial sin acuerdo previo, y GFPGAN tiene condiciones propias. Verificar antes de usar en produccion.
- Riesgo de alucinacion visual: los restauradores generan detalle facial plausible que puede no corresponder a la persona real; no deben usarse en contextos forenses o de identificacion sin validacion humana.
- Sin datos de entrenamiento ni de sesgo: la model card no documenta la composicion del dataset, por lo que no se puede evaluar el sesgo por etnia, edad o genero.
- Sin cuantizaciones ni formatos alternativos: solo `.pth` de PyTorch; no hay ONNX, TensorRT ni GGUF, lo que limita el despliegue en entornos sin PyTorch.
- Sin benchmarks publicados: no hay metricas objetivas que respalden las afirmaciones cualitativas de la model card.
- Repositorio con muy poca traccion (0 descargas, 1 like) y actualizado recientemente; no hay garantia de mantenimiento.
- El rendimiento en video depende del coste por fotograma de cada restaurador; no se publican cifras de latencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AnosVoldigoad1/Face-Restore
- Pesos GFPGAN v1.4: https://huggingface.co/AnosVoldigoad1/Face-Restore/resolve/main/models/GFPGANv1.4.pth
- Pesos CodeFormer: https://huggingface.co/AnosVoldigoad1/Face-Restore/resolve/main/models/codeformer.pth
- RetinaFace ResNet50 (auxiliar): https://huggingface.co/AnosVoldigoad1/Face-Restore/resolve/main/aux/detection_Resnet50_Final.pth
- ParseNet (auxiliar): https://huggingface.co/AnosVoldigoad1/Face-Restore/resolve/main/aux/parsing_parsenet.pth
- Repositorio hermano Video-Upscalers: https://huggingface.co/AnosVoldigoad1/Video-Upscalers
- Repositorio hermano Video-Restoration: https://huggingface.co/AnosVoldigoad1/Video-Restoration
- Repositorio hermano Video-Diffusion: https://huggingface.co/AnosVoldigoad1/Video-Diffusion
- Repositorio hermano Video-Engines: https://huggingface.co/AnosVoldigoad1/Video-Engines
