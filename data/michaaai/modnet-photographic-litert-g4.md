# MichaaAI/modnet-photographic-litert-g4

## Resumen

MODNet Photographic for Tensor G4 es una exportación LiteRT (anteriormente TensorFlow Lite) del modelo MODNet, una red neuronal diseñada especificamente para la extracción de mattes alfa de retratos humanos (portrait matting). El modelo original fue desarrollado por el equipo de investigación de ZHKKKe y esta exportación concreta la publica el usuario MichaaAI en Hugging Face, orientada a la aceleración por hardware en dispositivos Pixel con el chip Google Tensor G4.

El modelo resuelve el problema de la segmentación fina de primer plano en imagenes de personas, produciendo una mascara alfa de alta calidad que permite sustituir el fondo en tiempo real. A diferencia de una segmentación binaria convencional, el matting preserva detalles finos como el cabello, los bordes de la ropa y las transiciones semitransparentes, lo que lo hace adecuado para videollamadas, edición fotográfica y efectos en tiempo real.

La relevancia de esta exportación radica en su compilación ahead-of-time (AOT) para la TPU del Tensor G4, con la totalidad del grafo ejecutandose en la unidad de procesamiento tensorial sin operaciones de fallback a CPU y una latencia media de 5,90 ms en un Pixel 9 Pro. Se distribuye bajo licencia Apache 2.0 e incluye un grafo portable adicional para CPU y GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MODNet (red de matting para retratos, encoder-decoder con ramas de semantica, detalle y fusión) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de 256x256) |
| Tipos de cuantizacion | no disponible (los grafos publicados operan en FP32) |
| Idiomas soportados | no aplica (modelo de imagen, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (LiteRT): `artist-portrait-g4.tflite` (TPU Tensor G4) y `modnet-photographic-portable.tflite` (CPU/GPU) |

## Arquitectura y entrenamiento

MODNet es una arquitectura de matting para retratos que combina un backbone convolucional con tres ramas especializadas: una rama semantica que estima la silueta gruesa de la persona, una rama de detalle de bajo nivel que refina los bordes, y una rama de fusión que combina ambas para producir el matte alfa final. Esta exportación utiliza los pesos "photographic" del port a PyTorch de yakhyo, derivados del modelo original de ZHKKKe.

La información disponible no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de refinamiento como RLHF (no aplicable aquí) o ajuste fino supervisado. La innovación técnica destacable de esta publicación no reside en el entrenamiento, sino en la compilación AOT para la TPU del Tensor G4: el grafo se ejecuta integramente en TPU sin operaciones de fallback a CPU, lo que reduce la latencia a 5,90 ms por inferencia. El modelo espera una entrada RGB en formato NHWC de forma `[1, 256, 256, 3]` normalizada al rango [−1, 1] y devuelve un matte alfa FP32 de forma `[1, 256, 256, 1]`. Se incluye además un grafo portable con los mismos tensores de entrada y salida, pensado para el delegado CPU o el delegado GPU OpenCL de LiteRT.

## Capacidades

- Extracción de matte alfa de retratos humanos con preservación de detalles finos (cabello, bordes de ropa, transiciones semitransparentes).
- Segmentación de primer plano en imagenes RGB de 256x256 píxeles.
- Inferencia acelerada en TPU del Google Tensor G4 (Pixel 9 Pro) con cero operaciones en CPU.
- Ejecución alternativa en CPU o GPU mediante el grafo portable y el delegado OpenCL de LiteRT.
- No soporta tool calling ni function calling (no es un modelo linguistico).
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingues (no procesa texto).
- Sin modo de razonamiento extendido, visión general, audio ni otras modalidades más alla del matting de imagen.

## Casos de uso

- **Sustitución de fondo en videollamadas**: el modelo genera un matte alfa por fotograma que permite componer un fondo virtual en tiempo real; la latencia de 5,90 ms en TPU del Tensor G4 hace viable su uso en videollamadas a 30 fps sin degradar la experiencia.
- **Edición fotográfica en dispositivos móviles**: aplicaciones de retoque pueden usar el matte para aislar al sujeto y aplicar ajustes selectivos de color, desenfoque de fondo o reemplazo, ejecutandose localmente en el Pixel sin enviar imagenes a la nube.
- **Efectos de cámara en tiempo real**: filtros y efectos que requieren separar al sujeto del fondo en la previsualización de la cámara, aprovechando la aceleración TPU para mantener la fluidez.
- **Generación de retratos para avatares y perfiles**: extracción del sujeto para componer avatares o imágenes de perfil con fondos personalizados en pipelines de procesamiento por lotes.
- **Preprocesamiento en pipelines de visión por computador**: el matte alfa puede alimentar etapas posteriores de segmentación, composición o análisis de escenas en aplicaciones de edición y publicidad.
- **Videoconferencia y streaming en dispositivos Pixel**: integración en aplicaciones de reuniones o emisión en directo que necesiten desenfocar o sustituir el fondo con bajo consumo energetico gracias a la TPU.
- **Prototipado de aplicaciones de matting en Android**: desarrolladores que quieran validar flujos de segmentación de retratos en hardware Tensor G4 usando LiteRT antes de desplegar en producción.

## Benchmarks y rendimiento

| Metrica | Valor | Dispositivo |
|---|---|---|
| Latencia media (grafo TPU, 12 invocaciones) | 5,90 ms | Pixel 9 Pro (Tensor G4) |
| Operaciones en CPU (grafo TPU) | 0 (cero fallback) | Pixel 9 Pro (Tensor G4) |
| Latencia media (grafo portable GPU, 2 invocaciones) | 37,29 ms | Pixel 9 Pro (Tensor G4) |
| Operaciones delegadas a GPU (grafo portable) | 393 de 393 | Pixel 9 Pro (Tensor G4) |

No se han publicado resultados de benchmarks de calidad de matting (por ejemplo, MAD, MSE o SAD sobre datasets como Portrait Matting) en la informacion disponible.

## Requisitos de hardware

- **Aceleracion objetivo**: TPU del Google Tensor G4 (Pixel 9 Pro y dispositivos Pixel con ese SoC). El grafo `artist-portrait-g4.tflite` esta compilado AOT para esta TPU.
- **VRAM estimada**: no aplica en el sentido de GPU de escritorio; el modelo esta pensado para ejecutarse en el acelerador integrado del movil. No se dispone de cifras de memoria del dispositivo.
- **GPU de escritorio**: no se proporcionan requisitos para A100, H100 o RTX 4090; el formato TFLite/LiteRT y la compilación AOT estan orientados a movil.
- **Consumer GPU**: no aplica directamente; el grafo portable puede ejecutarse en CPU o en GPU mediante el delegado OpenCL de LiteRT, pero no se documentan requisitos de VRAM.
- **Opciones de despliegue**: LiteRT (runtime de TFLite) con delegado TPU para Tensor G4, o con delegado CPU/OpenCL GPU para el grafo portable. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- **Latencia y throughput**: 5,90 ms por inferencia en TPU (aproximadamente 169 inferencias por segundo en teoria) y 37,29 ms en GPU delegada (aproximadamente 27 inferencias por segundo), medidos en Pixel 9 Pro.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Enfoque de despliegue | Notas |
|---|---|---|---|---|---|
| MODNet Photographic (esta ficha) | Matting de retratos | 256x256 RGB | Apache 2.0 | LiteRT AOT para Tensor G4 | 5,90 ms en TPU de Pixel 9 Pro |
| MODNet original (ZHKKKe) | Matting de retratos | Variable (entrenado a 512x512) | Apache 2.0 | PyTorch | Referencia de investigación; sin exportación AOT documentada |
| Port PyTorch de yakhyo | Matting de retratos | Variable | Apache 2.0 (heredada) | PyTorch | Origen de los pesos photographic usados en esta exportación |

No se dispone de datos de benchmarks comparativos de calidad de matting entre estas variantes en la informacion proporcionada. Otras alternativas del mismo ambito (por ejemplo, RVM, BackgroundMattingV2 o modelos de segmentación como MediaPipe Selfie Segmentation) no se detallan aquí por falta de datos verificables en la fuente.

## Limitaciones y advertencias

- **Especifico de hardware**: el grafo `artist-portrait-g4.tflite` esta compilado AOT para la TPU del Tensor G4; no funcionara correctamente en otros SoC o requerira el grafo portable.
- **Resolución fija**: la entrada esta limitada a 256x256 píxeles; imagenes de mayor resolución deben redimensionarse, lo que puede perder detalle en el matte.
- **Solo retratos fotograficos**: los pesos "photographic" estan orientados a personas en fotografias; el rendimiento en otros sujetos (animales, objetos, ilustraciones) no esta documentado.
- **Riesgo de artefactos en bordes**: como todo modelo de matting, puede producir halos o imprecisiones en cabello muy fino, movimiento o desenfoque de fondo.
- **Sin datos de sesgo**: no se documentan sesgos demograficos, de tono de piel o de iluminación; conviene evaluar en poblaciones diversas antes de producción.
- **Sin benchmarks de calidad**: no se publican metricas de calidad del matte (MAD, MSE, SAD), solo latencia.
- **Licencia Apache 2.0**: permite uso comercial con atribución, pero conviene revisar las condiciones del modelo MODNet original y del port de yakhyo de los que derivan los pesos.
- **Madurez**: el repositorio tiene 19 descargas y 0 likes en el momento de la consulta; es una exportación reciente y poco validada por la comunidad.
- **Sin soporte linguistico ni de texto**: no es un modelo de lenguaje; no debe evaluarse con criterios de LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MichaaAI/modnet-photographic-litert-g4
- Repositorio original de MODNet: https://github.com/ZHKKKe/MODNet
- Port a PyTorch de yakhyo: https://github.com/yakhyo/modnet/tree/35198d10c55804c519b2a7a182a3050228018735
