# lingxin07/QualityScaler-Go_models

## Resumen

QualityScaler-Go_models es un repositorio de modelos ONNX para restauracion de imagen, superresolucion y restauracion de rostros, publicado por el usuario lingxin07 en Hugging Face. No es un modelo de lenguaje: agrupa 31 modelos de vision por computador en 93 ficheros de precision (FP32, FP16 y BF16), con un total de 5,36 GB en el repositorio. Los modelos cubren tareas como superresolucion x2/x3/x4, eliminacion de desenfoque, reduccion de ruido y mejora de caras, y estan pensados para integrarse en la aplicacion QualityScaler-Go.

El repositorio destaca por su enfoque de despliegue: todos los modelos se distribuyen en formato ONNX con tres niveles de precision, lo que permite ejecutar inferencia en CPU con ONNX Runtime o en GPU con TensorRT. 25 de los modelos se reexportaron desde checkpoints originales de PyTorch y 6 se convirtieron desde ONNX existentes con autorizacion del usuario. La mayoria admite dimensiones dinamicas de entrada (N/H/W) y se han verificado con batch=2 y resoluciones variables, salvo los dos modelos CodeFormer, que mantienen batch=1 y 512x512 fijos.

Su relevancia actual radica en que ofrece un catalogo unificado y listo para produccion de modelos de restauracion de imagen en un unico formato, evitando al desarrollador tener que localizar, convertir y validar checkpoints dispersos de BSRGAN, Real-ESRGAN, Real-CUGAN, Restormer, NAFNet, CodeFormer, DeblurGANv2 o IRCNN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (catalogo de 31 modelos de vision: GAN, transformer, CNN y redes de restauracion) |
| Parametros totales | No disponible (no se indica el numero de parametros por modelo) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelos de imagen, no de texto) |
| Tipos de cuantizacion | FP32, FP16 y BF16 (no se han publicado versiones INT8 ni FP8) |
| Idiomas soportados | zh, en (etiquetas del repositorio; los modelos procesan imagenes, no texto) |
| Licencia | No disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio no contiene un unico modelo, sino un catalogo de 31 redes de restauracion de imagen agrupadas por nombre de modelo en directorios independientes. Cada directorio incluye un fichero `manifest.json` que documenta la procedencia (`source.kind`), las restricciones de dimension y los detalles de exportacion. Las arquitecturas subyacentes corresponden a familias conocidas de restauracion de imagen: BSRGAN (x2 y x4), Real-ESRGAN (x4, x4plus, anime x4 y variantes G), Real-CUGAN v3 (x2, x3 y x4), Restormer (variantes Defocus y Motion), NAFNet-GoPro-width32, DeblurGANv2 (FPNInception-GoPro), IRCNN (L y M), CodeFormer (restauracion facial y colorizacion), LVAx2, MSharpx4, face_enhance_x4 y RealESR_Gx4_WDN.

El proceso de exportacion es el elemento tecnico mas relevante. Para los 25 modelos con checkpoint original de PyTorch, la version FP32 se exporto desde los pesos completos originales y las versiones FP16 y BF16 se generaron a partir del grafo recien exportado. Para los 6 modelos convertidos desde ONNX existente (Deblurgan_v2, face_enhance_x4, LVAx2, MSharpx4 y otros), la fuente es el grafo ONNX previo. El repositorio advierte explicitamente de que en LVAx2 y MSharpx4 los ficheros de origen ya estaban en FP16, por lo que su version FP32 solo eleva el tipo de operacion y no recupera los pesos de precision completa originales. Los operadores sensibles pueden permanecer en FP32 y las entradas y salidas externas de las tres precisiones son siempre FP32, mientras que FP16 y BF16 representan precision mixta interna. No se han publicado datos sobre el entrenamiento de los modelos originales (tokens, datasets, tecnicas de RLHF o similares), ya que estos provienen de proyectos de terceros.

## Capacidades

- Superresolucion de imagen con factores x2, x3 y x4 segun el modelo (BSRGAN, Real-ESRGAN, Real-CUGAN, RealESR, LVAx2, MSharpx4).
- Restauracion de rostros y colorizacion facial mediante los dos modelos CodeFormer (restauracion y colorizacion).
- Eliminacion de desenfoque de movimiento y de desenfoque por desenfoque optico (Restormer-Motion, Restormer-Defocus, DeblurGANv2-FPNInception-GoPro, Deblurgan_v2).
- Reduccion de ruido y restauracion general de imagen (IRCNN_Lx1, IRCNN_Mx1, NAFNet-GoPro-width32).
- Mejora facial especifica con face_enhance_x4.
- Superresolucion orientada a anime con RealESR_Animex4 y RealESR_Animex4_v2.
- Inferencia en CPU mediante ONNX Runtime y en GPU mediante TensorRT.
- Dimensiones dinamicas de entrada (N/H/W) en la mayoria de modelos, verificadas con batch=2 y alturas y anchuras variables.
- Tres niveles de precision seleccionables (FP32, FP16, BF16) con entradas y salidas externas en FP32.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades conversacionales: es un catalogo de vision por computador.

## Casos de uso

- Restauracion de fotografia antigua o danada: aplicar BSRGANx4 o Real_ESRGAN_x4plus sobre escaneos de baja resolucion para recuperar detalle y reducir artefactos de compresion, con la opcion de ejecutar en CPU via ONNX Runtime si no hay GPU disponible.
- Mejora de retratos y fotos de caras: usar codeformer o face_enhance_x4 para reconstruir rasgos faciales en imagenes de baja calidad, con la restriccion conocida de batch=1 y 512x512 en CodeFormer.
- Colorizacion de fotografias en blanco y negro: emplear codeformer_colorization para anadir color a imagenes monocromas dentro de un pipeline de digitalizacion de archivo.
- Reescalado de contenido anime y manga: aplicar RealESR_Animex4 o RealESR_Animex4_v2, entrenados especificamente para dominios de ilustracion, para ampliar paneles o frames sin introducir artefactos tipicos de modelos fotograficos.
- Estabilizacion y limpieza de video: procesar frame a frame con RealESR_Gx4_WDN o Real-CUGAN_v3_2x para reducir ruido y mejorar resolucion en pipelines de postproduccion, aprovechando las dimensiones dinamicas para adaptarse a distintas resoluciones de video.
- Recuperacion de imagenes desenfocadas de vigilancia o movil: usar Restormer-Motion o DeblurGANv2-FPNInception-GoPro para mitigar desenfoque de movimiento en capturas de camaras de baja calidad.
- Despliegue en dispositivos sin GPU: ejecutar las versiones FP32 o FP16 con ONNX Runtime CPU en equipos de escritorio o servidores sin acelerador, ya que el repositorio verifica la inferencia en CPU para FP32 y FP16.
- Integracion en aplicaciones de escritorio: el formato ONNX y los manifests por modelo facilitan la carga dinamica de variantes en herramientas como QualityScaler-Go, seleccionando precision y modelo segun el hardware del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo documenta verificaciones funcionales de inferencia (FP32 y FP16 en ONNX Runtime CPU, 19 modelos BF16 en TensorRT GPU y dos modelos de cara de tamano fijo con muestras recortadas reales), sin metricas de calidad como PSNR, SSIM o LPIPS.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; el repositorio pesa 5,36 GB en total para 93 ficheros, por lo que cada fichero individual es de decenas o cientos de megabytes segun el modelo y la precision. Los modelos FP16 y BF16 reducen aproximadamente a la mitad el peso respecto a FP32.
- GPU recomendadas: no se especifican modelos concretos. El repositorio menciona validacion en TensorRT GPU para 19 modelos BF16, sin detallar la GPU empleada.
- Cabe en GPU consumer: no disponible como dato explicito; por el tamano individual de los ficheros, los modelos de superresolucion ligeros son candidatos razonables para GPU consumer, pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: ONNX Runtime (CPU, verificado para FP32 y FP16) y TensorRT (GPU, verificado para BF16 en 19 modelos). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QualityScaler-Go_models | Catalogo ONNX de restauracion de imagen (31 modelos) | No disponible | No aplica | Sin benchmarks publicados | No disponible | Hugging Face, 5,36 GB, 93 ficheros |
| Real-ESRGAN (repositorio oficial) | Modelo individual de superresolucion | No disponible | No aplica | Sin datos en esta ficha | No disponible | Repositorio propio del proyecto |
| BSRGAN (repositorio oficial) | Modelo individual de superresolucion | No disponible | No aplica | Sin datos en esta ficha | No disponible | Repositorio propio del proyecto |
| CodeFormer (repositorio oficial) | Modelo de restauracion facial | No disponible | No aplica | Sin datos en esta ficha | No disponible | Repositorio propio del proyecto |

La comparativa se limita a senalar que QualityScaler-Go_models empaqueta en un unico repositorio y formato ONNX variantes de proyectos como Real-ESRGAN, BSRGAN y CodeFormer, mientras que los proyectos originales distribuyen sus propios checkpoints en PyTorch. No se dispone de datos de parametros, rendimiento ni licencia de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se indica la licencia del repositorio ni de los modelos subyacentes, lo que impide confirmar si el uso comercial esta permitido. Es un riesgo relevante antes de integrar estos modelos en produccion.
- Procedencia mixta: 6 de los 31 modelos provienen de conversiones de ONNX existentes con autorizacion del usuario, no de checkpoints originales, lo que puede implicar diferencias de fidelidad respecto al modelo original.
- Precision no recuperable: en LVAx2 y MSharpx4 los ficheros de origen ya estaban en FP16, por lo que la version FP32 solo eleva el tipo de operacion y no restaura los pesos de precision completa originales.
- Restricciones de dimension: algunos modelos tienen limitaciones en los multiplos de tamano de entrada que deben consultarse en cada `manifest.json`. CodeFormer mantiene batch=1 y 512x512 fijos.
- Sin cuantizacion INT8 ni FP8: no se han publicado versiones de baja precision para los modelos ligeros, lo que limita el despliegue en hardware muy restringido.
- Sin benchmarks de calidad: no hay metricas PSNR, SSIM o LPIPS publicadas, por lo que no se puede evaluar objetivamente la calidad de restauracion frente a alternativas.
- Verificacion parcial: 12 de los 31 modelos BF16 figuran como "GPU 待验证" (pendiente de verificacion en GPU), por lo que su comportamiento en TensorRT no esta confirmado.
- Riesgo de artefactos: al tratarse de modelos generativos de superresolucion, pueden introducir detalles inventados o artefactos en imagenes muy degradadas, especialmente en rostros.
- Etiquetas de idioma zh y en: el repositorio declara esos idiomas, pero los modelos procesan imagenes y no texto, por lo que la relevancia de esa etiqueta es limitada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopcion ni de soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/lingxin07/QualityScaler-Go_models
- Sitio oficial de QualityScaler-Go: https://qualityscaler-go.lingxin.org/
