# fastforks/ppocrv5-mobile-rec-fp16

## Resumen

`fastforks/ppocrv5-mobile-rec-fp16` es una conversión a precisión mixta FP16 del reconocedor de texto `PaddlePaddle/PP-OCRv5_mobile_rec`, el componente de reconocimiento (rec) de la familia PP-OCRv5 mobile de PaddleOCR. El modelo original lo desarrollan PaddlePaddle y los contribuidores de PaddleOCR; la conversión la publica el usuario fastforks dentro de su librería homónima, sin reentrenamiento.

El objetivo de esta variante es reducir el peso del reconocedor de 16,46 MB a 8,30 MB convirtiendo 47 matrices a FP16, manteniendo el programa y los metadatos originales. Es un modelo especializado de OCR (reconocimiento de líneas de texto en imágenes), no un modelo de lenguaje generativo: se usa como pieza de una pipeline OCR junto al detector correspondiente.

Su relevancia es acotada pero práctica: permite desplegar el reconocedor de PP-OCRv5 mobile en entornos CUDA con FP16 consumiendo aproximadamente la mitad de memoria de parámetros, con validación declarada de equivalencia de salidas (texto, cajas y puntuaciones) frente al original en una RTX 5060 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto de PaddleOCR (PP-OCRv5 mobile rec); arquitectura interna detallada no disponible en la información proporcionada |
| Parametros totales | No disponible en número; el fichero de parámetros original ocupa 16,46 MB y el convertido 8,30 MB (47 matrices convertidas a FP16) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión para reconocimiento de texto, no de lenguaje) |
| Tipos de cuantizacion | FP16 (precisión mixta); el original está en precisión nativa Paddle |
| Idiomas soportados | No disponibles en la información proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pdiparams` (formato Paddle) con `inference.json` como programa; no usa safetensors ni GGUF |

## Arquitectura y entrenamiento

Se trata de una conversión de precisión, no de un modelo entrenado desde cero. El modelo base es `PaddlePaddle/PP-OCRv5_mobile_rec`, el reconocedor de la variante mobile de PP-OCRv5, pensado para reconocimiento de texto en imágenes con un coste computacional reducido. La información disponible no detalla la arquitectura interna (backbone, cabeza de decodificación, etc.) ni los datos de entrenamiento del original.

La conversión de fastforks transforma 47 matrices a FP16 sin reentrenamiento, manteniendo el programa (`inference.json`) y los metadatos originales y sustituyendo únicamente el flujo de parámetros por la versión reducida. El autor declara validación en una RTX 5060 Ti: los estados del runner CUDA FP16 antes y después de las llamadas de referencia son idénticos en dos modos (portable: 477 tensores, 1 llamada de referencia; kernels: 281 tensores, 2 llamadas de referencia), y la pipeline OCR completa pasa con detector o reconocedor convertido por separado, con texto, cajas y puntuaciones coincidentes. No se mencionan técnicas como RLHF, DPO ni decodificación especulativa.

## Capacidades

- Reconocimiento de texto (OCR) sobre imágenes, como componente de la pipeline PP-OCRv5 junto al detector.
- Salida de texto reconocido, cajas delimitadoras y puntuaciones de confianza (según la validación descrita por el autor).
- Ejecución en CUDA con FP16 mediante la librería FastForks.
- No dispone de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes, modo thinking ni capacidades de audio.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de documentos en producción: integrar el reconocedor en una pipeline OCR (detector + reconocedor) para extraer texto de facturas, formularios o escaneos, aprovechando la reducción a 8,30 MB de parámetros para desplegar en GPUs con poca memoria.
- Procesamiento por lotes en servidores CUDA: usar la versión FP16 en inferencia con FastForks para aumentar el número de instancias concurrentes por GPU al reducir la huella de memoria del reconocedor.
- Pipelines OCR en el borde o en equipos con GPU consumer: el tamaño reducido permite ejecutar el reconocimiento en GPUs como la RTX 5060 Ti empleada en la validación del autor.
- Extracción de texto en aplicaciones de captura de imágenes (etiquetas, matrículas, carteles) donde solo se necesita reconocimiento de líneas y no un modelo multimodal completo.
- Sustitución directa del reconocedor original en despliegues existentes de PaddleOCR: al conservar programa y metadatos, se puede intercambiar el flujo de parámetros por el FP16 cuando se ejecute en CUDA FP16.
- Validación y auditoría de conversiones de precisión: el repositorio incluye herramientas de conversión Apache-2.0 y hashes SHA-256 para reproducir la conversión y verificar equivalencia de salidas en entornos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta una validación de equivalencia funcional en RTX 5060 Ti (estados del runner idénticos y coincidencia de texto, cajas y puntuaciones entre original y convertido), sin métricas de precisión, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el flujo de parámetros convertido ocupa 8,30 MB (frente a 16,46 MB del original), por lo que el modelo cabe holgadamente en cualquier GPU con soporte CUDA FP16.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA FP16; el autor validó en una RTX 5060 Ti.
- Cabe en GPU consumer: sí, en cualquier GPU NVIDIA moderna con FP16.
- Opciones de despliegue: librería FastForks (commit probado en el repositorio de GitHub) sobre CUDA FP16; para precisión completa y inferencia nativa Paddle, usar los pesos originales de PaddlePaddle/PP-OCRv5_mobile_rec.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/ppocrv5-mobile-rec-fp16 | OCR (reconocedor), FP16 | 8,30 MB en disco (47 matrices FP16) | No aplica | Apache-2.0 | Hugging Face (fastforks) |
| PaddlePaddle/PP-OCRv5_mobile_rec | OCR (reconocedor), precisión nativa | 16,46 MB en disco | No aplica | Apache-2.0 | Hugging Face (PaddlePaddle) |
| Otros reconocedores OCR de la familia PP-OCRv5 (variantes no mobile) | OCR (reconocedor) | No disponible | No aplica | Apache-2.0 (según familia PaddleOCR) | Hugging Face / PaddleOCR |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Es un componente de reconocimiento, no un sistema OCR completo: requiere un detector y la pipeline de PaddleOCR para funcionar de extremo a extremo.
- La conversión FP16 puede introducir diferencias numéricas frente al original; el autor solo valida equivalencia en una RTX 5060 Ti y en los modos descritos, no en todo hardware ni en todos los dominios de imagen.
- Para precisión completa y inferencia nativa Paddle debe usarse el modelo original; esta variante está pensada para descargas CUDA FP16 con FastForks.
- Idiomas soportados no documentados en la información disponible; no asumir cobertura multilingüe sin verificar el modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de soporte muy limitado y dependencia de un commit concreto de FastForks para reproducir la conversión.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso; deben conservarse NOTICE y LICENSE.
- No apto para tareas de generación de texto, razonamiento o agentes; su ámbito es exclusivamente el reconocimiento de texto en imágenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/ppocrv5-mobile-rec-fp16
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_rec
- Programa de inferencia original: https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_rec/resolve/682f20538d8c086cb2128e5cfac775e6c4904e85/inference.json
- Parámetros originales: https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_rec/resolve/682f20538d8c086cb2128e5cfac775e6c4904e85/inference.pdiparams
- Repositorio FastForks (commit probado): https://github.com/kleinicke/fastforks/tree/32540c94ea544710d720b26d27b5ef3c126debaa
