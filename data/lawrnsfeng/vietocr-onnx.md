# lawrnsfeng/vietocr-onnx

## Resumen

`lawrnsfeng/vietocr-onnx` es una exportación a ONNX del reconocedor de líneas de texto vietnamita `vgg_transformer` del proyecto VietOCR (`pbcquoc/vietocr`), publicado bajo licencia Apache 2.0. El repositorio contiene tres artefactos: `encoder.onnx` (red CNN más encoder transformer), `decoder.onnx` (un paso de decodificación) y `vocab.json` (mapa de caracteres a índices), con un tamaño total de repositorio de 0,2 GB.

El modelo resuelve la tarea OCR de líneas de texto en vietnamita mediante inferencia con ONNX Runtime, lo que permite ejecutarlo en dispositivos con recursos limitados sin depender de PyTorch. No se trata de un modelo generativo de propósito general, sino de un reconocedor especializado de texto impreso en vietnamita.

Su relevancia es acotada: no tiene descargas ni likes, la model card solo documenta la interfaz de entrada y salida y la paridad numérica con PyTorch, y no aporta datos sobre entrenamiento, benchmarks ni idiomas más allá del vietnamita. Es relevante únicamente para quien necesite una implementación ONNX ligera de VietOCR y pueda fijar una revisión concreta del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (VGG) + encoder transformer con decoder autorregresivo (VGG-Transformer de VietOCR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona paridad comprobada con longitudes de prefijo de 1, 5, 20 y 120 tokens) |
| Tipos de cuantizacion | no disponible (pesos ONNX en float32 para la entrada; no se documentan variantes cuantizadas) |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`) más `vocab.json` |
| Tamano del repositorio | 0,2 GB |
| Entrada del encoder | `img [1,3,32,W]` float32 en rango 0..1 |
| Salida del encoder | `memory [S,1,256]` |
| Entrada del decoder | `tgt [L,1]` int64 más `memory` |
| Salida del decoder | `logits [1,V]` |
| Vocabulario | caracteres con índice `4 + i`; 0 pad, 1 go, 2 end, 3 mask |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `vgg_transformer` de VietOCR: un backbone CNN de tipo VGG que procesa la imagen de la línea de texto (altura fija de 32 píxeles, anchura variable `W`) y produce una secuencia de características, seguido de un encoder transformer que genera la representación `memory` de dimensión 256. La decodificación se expone como un paso independiente (`decoder.onnx`) que recibe el prefijo de tokens generado y la memoria del encoder y devuelve los logits sobre el vocabulario.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni el uso de técnicas de ajuste como RLHF o DPO. La model card únicamente indica que la exportación mantiene paridad numérica con la implementación en PyTorch, verificada en anchuras de imagen de 160, 320 y 512 píxeles y en longitudes de prefijo de 1, 5, 20 y 120 tokens. También indica que los consumidores deben fijar un commit concreto del repositorio y no la rama `main`, y que los tamaños y hashes SHA-256 de cada fichero están en `PINS.md`.

## Capacidades

- Reconocimiento de líneas de texto impreso en vietnamita a partir de imágenes RGB de altura 32 píxeles y anchura variable.
- Inferencia con ONNX Runtime, sin dependencia de PyTorch en tiempo de ejecución.
- Decodificación autorregresiva paso a paso mediante `decoder.onnx`, lo que permite implementar búsqueda greedy o beam search en el código del consumidor.
- Control del vocabulario mediante `vocab.json`, con tokens especiales de pad, go, end y mask.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.
- Capacidad multilingüe: solo vietnamita según la model card.

## Casos de uso

- Digitalización de documentos vietnamitas en dispositivos locales: el modelo reconoce líneas de texto y puede integrarse en una aplicación de escritorio o móvil con ONNX Runtime, sin necesidad de GPU ni de PyTorch.
- Extracción de texto en pipelines de OCR de facturas y formularios en vietnamita: se detectan las líneas con un detector externo y cada recorte se pasa al encoder y al decoder para obtener la transcripción.
- Procesamiento por lotes en servidores sin GPU: al ser ONNX, puede ejecutarse en CPU con ONNX Runtime y paralelizarse entre hilos, lo que resulta adecuado para volúmenes moderados de documentos.
- Digitalización de archivos históricos o administrativos en vietnamita: el modelo está especializado en ese idioma y evita los errores de modelos multilingües genéricos en diacríticos vietnamitas.
- Integración en sistemas de búsqueda documental: el texto reconocido se indexa para búsqueda posterior, con la ventaja de que el modelo cabe en un repositorio de 0,2 GB.
- Prototipado de aplicaciones de accesibilidad: lectura de texto impreso en vietnamita para usuarios con discapacidad visual, ejecutando la inferencia en el propio dispositivo.
- Validación de paridad en migraciones: el repositorio sirve como referencia para verificar que una exportación ONNX reproduce los resultados de PyTorch antes de sustituir la implementación original en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona la paridad numérica con PyTorch en anchuras de 160, 320 y 512 píxeles y longitudes de prefijo de 1, 5, 20 y 120 tokens, sin cifras de precisión, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,2 GB, por lo que la huella en memoria es reducida y puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; al ser ONNX, es compatible con cualquier GPU soportada por ONNX Runtime (CUDA o TensorRT).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con unos pocos cientos de MB de VRAM libres, aunque no se publican requisitos exactos.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT), integración en aplicaciones Python, C++, C# o Java mediante las bindings de ONNX Runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lawrnsfeng/vietocr-onnx` | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| `pbcquoc/vietocr` (original PyTorch) | no disponible | no disponible | no disponible | Apache 2.0 | GitHub |
| Otros modelos OCR vietnamitas | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con la implementación original de VietOCR en PyTorch, de la que esta exportación deriva y con la que mantiene paridad numérica según la model card. No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo reconoce vietnamita; no se documenta soporte de otros idiomas.
- No se publican benchmarks, por lo que no hay evidencia cuantitativa de precisión en producción.
- La model card advierte de que los consumidores deben fijar un commit concreto del repositorio y no la rama `main`, ya que los artefactos pueden cambiar.
- No se documentan sesgos conocidos ni tasas de alucinación, aunque al ser un modelo OCR el riesgo principal es la transcripción incorrecta de caracteres, especialmente en texto degradado o con diacríticos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar también la licencia del proyecto original `pbcquoc/vietocr` y de los datos de entrenamiento, no detallados aquí.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria ni soporte.
- No se documentan cuantizaciones ni formatos alternativos (GGUF, safetensors), lo que limita las opciones de despliegue a ONNX Runtime.
- El modelo solo cubre reconocimiento de líneas de texto; no incluye detección de texto ni corrección ortográfica, que deben aportarse con componentes externos.

## Enlaces

- Hugging Face: https://huggingface.co/lawrnsfeng/vietocr-onnx
- Proyecto original VietOCR: https://github.com/pbcquoc/vietocr
