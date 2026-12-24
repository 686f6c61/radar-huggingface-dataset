# inspiredlabs/DepthPro2-S-g5

## Resumen

DepthPro2-S-g5 es un modelo de estimación de profundidad monocular derivado de Depth Pro 2 S (Apple) mediante cinco rondas de destilación recursiva, publicado por el usuario inspiredlabs en Hugging Face. Toma un único fotograma RGB y estima qué regiones de la escena están más cerca o más lejos, produciendo un mapa de profundidad inversa. Su particularidad es que está empaquetado para ejecutarse íntegramente en navegador con WebGPU, sin enviar las imágenes fuera del dispositivo.

El modelo tiene 21.067.193 parámetros y ocupa 42,25 MB en su exportación web (42.249.168 bytes en `model.bin`), con matrices y kernels convolucionales en float16 y vectores y tokens de prefijo en float32. Frente al modelo profesor usa un 22,6 % menos de operaciones multiply-accumulate por fotograma de 384 × 288 (11,69 GMAC frente a 15,11 GMAC). Está publicado bajo la Apple Machine Learning Research Model License, restringida a investigación científica no comercial y desarrollo académico.

Su relevancia actual reside en la combinación de tamaño reducido, inferencia en cliente vía WebGPU y una interfaz de integración concreta para componentes Svelte. No obstante, la licencia no permite uso comercial, el repositorio declara 0,0 GB (los archivos se enlazan en la model card pero no constan en el tamaño listado) y la propia documentación advierte de que las métricas de error alcanzadas no equivalen a distancia física calibrada. Es, por tanto, un modelo orientado a experimentación y demostraciones académicas, no a producción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de estimación de profundidad monocular (derivada de Depth Pro 2 S); incluye cabeza de profundidad, capas de reensamblado, decodificador y un MLP final de transformer. Detalles de arquitectura interna no disponibles |
| Parametros totales | 21.067.193 (exportación navegador); el profesor original: 24.310.497 |
| Parametros activos | no disponible (no es Mixture of Experts según la información) |
| Longitud de contexto | no disponible (modelo de visión, entrada por fotograma de 384 × 288 o 288 × 384) |
| Tipos de cuantizacion | float16 para matrices y kernels convolucionales; float32 para vectores y tokens de prefijo |
| Idiomas soportados | no disponibles (la tarea es de visión; no depende de idioma textual) |
| Licencia | apple-amlr (Apple Machine Learning Research Model License Agreement), solo investigación científica no comercial y desarrollo académico |
| Formato de pesos | `model.bin` binario personalizado (42.249.168 bytes) con `model.json` de manifiesto (configuración, offsets, formas, normalización y métricas); no es safetensors, GGUF ni ONNX estándar |

## Arquitectura y entrenamiento

La arquitectura subyacente pertenece a la familia Depth Pro 2 S, orientada a estimación de profundidad monocular en una sola pasada sobre un fotograma RGB. La derivación publicada aquí no modifica el esquema de inferencia sino que reduce la red: cada ronda de destilación estrecha una parte del modelo previo (cabeza de profundidad, capas de reensamblado, decodificador y MLP final del transformer) y aprende simultáneamente del predecesor y del profesor original. Mantener al profesor original como referencia durante todo el proceso es lo que limita el desplazamiento de la función aprendida. Se aceptaron cinco rondas; una sexta no superó las comprobaciones sobre el conjunto reservado y fue descartada.

El resultado se exporta con un diseño WebGPU propio: el motor `DepthProGpu` consume un manifiesto JSON y un búfer de pesos y ejecuta kernels WGSL específicos. Por ese motivo el modelo no se puede cargar directamente con LiteRT, ONNX Runtime ni Transformers. Los pesos destilados se preservan byte a byte frente al modelo profesor. El proceso de destilación es de tipo knowledge distillation supervisada por la salida del profesor (no se documenta RLHF ni DPO, y no tiene sentido en una tarea de regresión densa).

En la evaluación, la media de la diferencia absoluta frente al profesor en 320 imágenes reservadas es del 2,86 % del rango de profundidad inversa por imagen. En 287 fotogramas LiDAR de iPhone, el estudiante mejora tras alineación por mediana (0,0835 frente a 0,0912), pero empeora ligeramente sin escalado (0,3696 frente a 0,3636).

## Capacidades

- Estimación de profundidad inversa monocular a partir de un único fotograma RGB, resolución de trabajo 384 × 288 (y 288 × 384 en vertical).
- Inferencia en navegador mediante WebGPU, con los fotogramas procesados localmente en el dispositivo.
- Visualización relativa: cerca en verde y lejos en morado en la demo Svelte incluida.
- Verificación de reproducción frente a PyTorch mediante ficheros de prueba con un crop del retrato de Eileen Collins (NASA) y su predicción de profundidad inversa en float32.
- Ratio de eficiencia de cómputo: 11,69 GMAC por fotograma de 384 × 288, un 22,6 % menos que el profesor (15,11 GMAC).
- Velocidad de referencia: 10,42 ms de mediana en PyTorch MPS por fotograma (20 mediciones sincronizadas tras 3 calentamientos), frente a 11,94 ms del profesor.
- No dispone de capacidad textual, de tool calling, de razonamiento multi-paso, de visión general (clasificación, detección, OCR) ni multilingüe: es un estimador de profundidad especializado.

## Casos de uso

- Demostraciones web de profundidad en cliente: la integración con Svelte consume `model.json` y `model.bin` y ejecuta los kernels WGSL; adecuado para prototipos académicos donde no se quiere subir vídeo a un servidor.
- Investigación en destilación recursiva: el binario de 42,25 MB y la documentación del proceso de cinco rondas sirven como caso de estudio reproducible con métricas frente al profesor.
- Evaluación de privacidad en visión por computador: al procesar los fotogramas íntegramente en el navegador, es un banco de pruebas para arquitecturas de inferencia sin retorno de datos.
- Pruebas de despliegue WebGPU en dispositivos de borde: permite medir latencia y compatibilidad de shaders en distintos navegadores y GPU sin infraestructura de backend.
- Reconstrucción relativa de escenas para experimentos académicos: el mapa de profundidad inversa cualitativa puede alimentar estudios de orden relativo de objetos en imágenes.
- Validación de una tubería de conversión a formato personalizado: el par manifiesto-binario y los ficheros de prueba con salida de PyTorch permiten comprobar paridad numérica antes de integrar la inferencia en el navegador.

## Benchmarks y rendimiento

Datos de la model card frente al profesor original (apple/DepthPro2-S):

| Metrica | Profesor | Destilado (S-g5) |
|---|---:|---:|
| Parametros | 24.310.497 | 21.067.193 |
| Exportacion web (MB decimales) | 48,74 | 42,25 |
| GMAC por fotograma 384 × 288 | 15,11 | 11,69 |
| Mediana PyTorch MPS forward pass | 11,94 ms | 10,42 ms |
| Error relativo absoluto LiDAR, sin escalado | 0,3636 | 0,3696 |
| Error relativo absoluto LiDAR, escalado por mediana | 0,0912 | 0,0835 |
| Diferencia media absoluta vs. profesor (320 imagenes reservadas) | — | 2,86 % del rango por imagen |

No se han publicado resultados de benchmarks con MMLU, HumanEval, GSM8K ni otras tareas estándar, ya que el modelo no las cubre. Las métricas LiDAR se miden sobre 287 fotogramas de iPhone; el error sin escalado representa el error mediano por fotograma y el escalado promedia errores por fotograma con tope de 1.

## Requisitos de hardware

- Huella de memoria en pesos: 42,25 MB en float16/float32 mixto; el búfer de pesos es de 42.249.168 bytes.
- Inferencia en cliente: requiere WebGPU en el navegador y los kernels WGSL del componente `DepthProGpu`; no hay soporte para LiteRT, ONNX Runtime ni Transformers.
- GPU de escritorio discretas y Apple silicon son el objetivo; no hay listado oficial de GPU validadas ni requisitos mínimos de VRAM declarados (no disponible).
- Cabida en GPU consumer: el tamaño del modelo (poco más de 42 MB) no es el factor limitante, sino la disponibilidad de WebGPU en el navegador y el soporte de shaders.
- Despliegue posible en navegador (WebGPU); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI por no ser formatos compatibles.
- Latencia de referencia en escritorio: 10,42 ms medianos en PyTorch MPS por fotograma de 384 × 288; las latencias en navegador dependen de GPU, navegador e implementación del shader (no medidas en la model card).

## Comparativa con modelos similares

| Aspecto | DepthPro2-S-g5 (este) | apple/DepthPro2-S (profesor) | Otros estimadores de profundidad monocular |
|---|---|---|---|
| Parametros | 21,06 M | 24,31 M | no disponible en la información proporcionada |
| Tamano de exportacion web | 42,25 MB | 48,74 MB | no disponible |
| Coste por fotograma 384 × 288 | 11,69 GMAC | 15,11 GMAC | no disponible |
| Latencia MPS (mediana) | 10,42 ms | 11,94 ms | no disponible |
| Error LiDAR escalado por mediana | 0,0835 | 0,0912 | no disponible |
| Error LiDAR sin escalado | 0,3696 | 0,3636 | no disponible |
| Licencia | Apple ML Research (no comercial) | Apple ML Research (no comercial) | no disponible |
| Formato de ejecucion | WebGPU + WGSL personalizado | no disponible | no disponible |

La comparación con otras familias de estimación de profundidad monocular (por ejemplo modelos basados en MiDaS o DA v2, o alternativas de Apple como Depth Pro original) no se puede establecer con datos, ya que la model card no aporta referencias ni cifras de terceros.

## Limitaciones y advertencias

- Licencia: Apple Machine Learning Research Model License Agreement. Uso exclusivamente en investigación científica no comercial y desarrollo académico; no permite uso comercial ni redistribución comercial.
- Aviso de la propia model card: la demo visualiza profundidad relativa y los colores no deben interpretarse como metros calibrados.
- En 287 fotogramas LiDAR de iPhone, el error sin escalado empeora respecto al profesor (0,3696 frente a 0,3636): el modelo no está calibrado de forma absoluta y sufre deriva en escala.
- Formato propietario: el binario necesita los kernels WGSL y el manifiesto `model.json`; no es cargable por ONNX Runtime, LiteRT, Transformers ni otras runtimes estándar.
- Sin soporte multilingüe relevante ni tareas textuales; cualquier uso fuera de visión por computador está fuera de su ámbito.
- El repositorio figura con tamaño 0,0 GB en Hugging Face, mientras que la model card enlaza a archivos concretos: conviene verificar antes de integrar que los ficheros referenciados estén realmente accesibles en el repositorio.
- La model card enlaza a `inspiredlabs/DepthPro2-S`, no a `inspiredlabs/DepthPro2-S-g5`, en la URL del código de carga: riesgo de descargar otro artefacto distinto al descrito.
- La diferencia frente al profesor es de un 2,86 % de media en 320 imágenes reservadas: en escenas complejas o con objetos finos es esperable una degradación mayor no cuantificada.
- Sin datos de sesgo demográfico, robustez ante condiciones de iluminación adversas ni pruebas en interiores/outdoors más allá del conjunto LiDAR de iPhone.
- Apple no respalda ni avala esta derivación, según la propia model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/inspiredlabs/DepthPro2-S-g5
- Modelo base (profesor): https://huggingface.co/apple/DepthPro2-S
- Imagen de prueba (retrato de Eileen Collins, NASA/Flickr): https://flic.kr/p/r9qvLn
- Ficheros referenciados en la model card: `model.bin`, `model.json`, `test.bin`, `test-portrait.bin`, `LICENSE.txt`, `NOTICE.txt` (dentro del repositorio)
- SHA-256 de `model.bin`: `4cd2ad44c79309e28222fb39c3eb3a5e40898f2ad3b0963d2242aa8dd2e5d455`
- Demo Svelte/WebGPU: no disponible como URL pública en la información proporcionada
- Paper: no disponible en la información proporcionada
