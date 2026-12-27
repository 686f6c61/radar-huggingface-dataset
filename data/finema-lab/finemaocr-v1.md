# finema-lab/FinemaOCR-V1

## Resumen

FinemaOCR-V1 es un modelo de reconocimiento óptico de caracteres (OCR) para documentos en tailandés e inglés, desarrollado por Finema. Se distribuye como dos archivos ONNX muy compactos (8,8 MB en total) y está pensado para ejecutarse en CPU con baja latencia. El flujo completo consta de un detector de líneas de texto (PP-OCRv6 tiny, basado en PaddlePaddle) y un reconocedor propio de 1,73 M de parámetros entrenado con decodificación CTC sobre 530 clases.

El modelo devuelve, para una imagen de página completa, el texto en orden de lectura junto con una caja delimitadora de cuatro esquinas y una puntuación de confianza por línea. También puede invocarse directamente sobre recortes de línea, lo que lo hace útil tanto en pipelines de digitalización completos como en tareas de reconocimiento aislado.

Su relevancia actual radica en la combinación de tamaño mínimo y soporte nativo para tailandés, un idioma con relativamente pocas alternativas abiertas de OCR de calidad. La versión actual (reconocedor Finema v10.4) amplía el entrenamiento sintético a 6,35 M de líneas e introduce mejoras en texto de escena, escaneos legales y manuscritos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor CNN + CTC (1,73 M de parámetros); detector PP-OCRv6 tiny (PaddlePaddle) |
| Parametros totales | 1,73 M en el reconocedor; el detector no especifica el recuento, 1,8 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a texto; entrada de línea con altura 48 px y anchura hasta 3200 px) |
| Tipos de cuantizacion | No disponible (pesos ya en ONNX, sin variantes cuantizadas publicadas) |
| Idiomas soportados | Tailandés, inglés, dígitos tailandeses y árabes, símbolos comunes |
| Licencia | finema-model-license (categoría "other") |
| Formato de pesos | ONNX (model.onnx y det.onnx) |

## Arquitectura y entrenamiento

El sistema es un pipeline en dos etapas. Primero, `det.onnx`, un detector de texto PP-OCRv6 tiny sin modificar, predice un mapa de probabilidad de texto que se convierte en cajas rotadas mediante DB (umbral 0,3, descarte por debajo de 0,6 y unclip ratio 1,5). Las cajas se recortan con transformación de perspectiva y se ordenan en orden de lectura agrupando líneas por su centro vertical. Segundo, `model.onnx` reconoce cada recorte mediante CTC sobre 530 clases definidas en `charset.json`, con entrada `float32 [batch, 3, 48, width]` y salida `float32 [batch, width/4, 530]`.

El reconocedor se entrenó con 6,35 M de líneas sintéticas (frente a 2,84 M en la versión previa), incluyendo páginas de archivo escaneadas antiguas, 59 familias tipográficas adicionales, tailandés impreso arcaico, símbolos poco frecuentes, líneas largas y notas manuscritas y valores de formularios. El pipeline completo escala el lado largo de la página a 1280 px, aplica un margen blanco y realiza un aplanado de fondo (`flatten()`) para normalizar el contraste antes del reconocimiento. No se menciona uso de RLHF ni DPO, algo esperable en un modelo de OCR.

## Capacidades

- OCR de página completa a texto en orden de lectura, con caja y confianza por línea.
- Reconocimiento aislado de recortes de línea (omitiendo la detección).
- Reconocimiento de tailandés, inglés, dígitos en ambos sistemas y símbolos comunes.
- Detección de texto en escenas naturales (rótulos, carteles) y en escaneos de documentos legales.
- Manejo de texto vertical mediante rotación automática de cajas más altas que anchas.
- Procesamiento por lotes con tamaño y batch dinámicos en ONNX Runtime (CPU o GPU).
- Filtrado por umbral de confianza (`page.min_confidence`) para descartar sellos, firmas y ruido.
- Interfaz de línea de comandos (`inference.py`) y API de Python (`FinemaOCR.read`, `FinemaOCR.recognize`).
- Sin soporte de tool calling, agentes, visión general ni razonamiento multimodal: es exclusivamente OCR.

## Casos de uso

- Digitalización de documentos legales y boletines oficiales tailandeses: el modelo obtiene un CER de 6,98 en el conjunto wikisource de 3.413 páginas escaneadas, lo que permite alimentar bases de datos de texto a partir de archivos históricos.
- Lectura de texto en escenas naturales para aplicaciones móviles: con un CER de 4,66 en el conjunto tems (carteles y escaparates), es adecuado para traducción in situ o asistencia visual en dispositivos sin GPU.
- Extracción de datos de formularios e instancias manuscritas: el entrenamiento incluye notas manuscritas y valores de formulario, por lo que encaja en flujos de captura de datos administrativos.
- Procesamiento por lotes en servidor de bajo coste: al ejecutarse en CPU con ONNX Runtime y ocupar 8,8 MB, permite desplegar OCR de alto volumen en contenedores sin acelerador.
- Integración en pipelines de gestión documental: la salida estructurada (texto, caja y confianza por línea) permite aplicar reglas de validación y reenvío manual de líneas con confianza inferior a 0,8.
- Preprocesado para sistemas RAG sobre corpus tailandeses: convertir PDFs escaneados en texto limpio y ordenado antes de la indexación semántica.
- Moderación o búsqueda de texto en imágenes dentro de aplicaciones de comercio electrónico: detección y lectura de etiquetas de producto, facturas o comprobantes en tailandés e inglés.

## Benchmarks y rendimiento

La evaluación se realizó sobre benchmark-ocr-v4, un conjunto propio de Finema con 9.312 páginas e imágenes de 12 fuentes en tailandés e inglés. Las filas marcadas como CER (%) corresponden a tasa de error de caracteres, donde menor es mejor (se ignora el espacio en blanco). Se compara la versión previa (600.000 actualizaciones, disponible en FinemaOCR-V1-pre-release) con la versión actual.

| Fuente | Descripción | Métrica | Anterior | Actual |
|---|---|---|---:|---:|
| wikisource | Escaneos legales y de gaceta real en tailandés (3.413 páginas) | CER ↓ | 8,07 | 6,98 |
| tems | Texto de escena en tailandés: señales y escaparates (514) | CER ↓ | 6,81 | 4,66 |
| ocr104 | Conjunto mixto (datos incompletos en la información disponible) | No disponible | No disponible | No disponible |

El autor indica que la versión actual mejora en 12 de las 15 filas del benchmark y queda dentro de 0,25 puntos en las otras 3. No se han proporcionado en la información disponible el resto de filas ni comparaciones con modelos externos.

## Requisitos de hardware

- Memoria: los pesos suman 8,8 MB en ONNX; la VRAM o RAM necesaria para inferencia es mínima (del orden de decenas de MB incluyendo buffers de activación), aunque el dato exacto no está publicado.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime, incluidas RTX 4090, A100 o H100; el modelo está optimizado para CPU y no requiere acelerador.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo e, incluso, ejecuta en CPU sin problemas.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), `inference.py` como referencia autocontenida; no se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de OCR.
- Latencia y throughput: el autor señala que la versión v10.4 es aproximadamente un 5 % más lenta por línea en CPU respecto a la anterior (1,64 M de parámetros), pero no publica cifras absolutas de latencia ni de líneas por segundo.

## Comparativa con modelos similares

No se han publicado en la información disponible comparaciones con modelos externos de OCR (como PaddleOCR, Tesseract o EasyOCR). La única comparación documentada es con la versión previa del propio modelo:

| Modelo | Parámetros | Idiomas | CER tems | CER wikisource | Licencia |
|---|---|---:|---:|---:|---|
| FinemaOCR-V1 (v10.4) | 1,73 M | th, en | 4,66 | 6,98 | finema-model-license |
| FinemaOCR-V1-pre-release | 1,64 M | th, en | 6,81 | 8,07 | finema-model-license |

No disponible para otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La licencia es `finema-model-license` (categoría "other"); no se especifican en la información disponible las condiciones exactas para uso comercial, por lo que debe revisarse el texto completo de la licencia antes de desplegar en producción.
- El modelo reconoce únicamente tailandés, inglés, dígitos y símbolos comunes; no es multilingüe más allá de esos idiomas.
- El reconocedor espera recortes ajustados a la línea con altura 48 px, anchura múltiplo de 16 (máximo 3200) y fondo aplanado; desviarse del preprocesado reduce la precisión.
- Las confidencias bajas (por debajo de aproximadamente 0,8) suelen indicar recortes defectuosos o texto ilegible y deben gestionarse con filtrado o revisión manual.
- Riesgo de alucinación de caracteres en texto muy degradado, manuscrito difícil o tipografías no vistas; los CER publicados (4,66-8,07 %) implican errores residuales no despreciables.
- El detector procede de PP-OCRv6 tiny sin modificar y hereda sus limitaciones en escenas muy complejas o texto vertical extremo.
- El conjunto de evaluación es propio de Finema (benchmark-ocr-v4), por lo que los resultados pueden no generalizar a dominios distintos.
- No se documentan sesgos específicos ni evaluaciones de robustez frente a dominios ajenos al entrenamiento.

## Enlaces

- [finema-lab/FinemaOCR-V1 en Hugging Face](https://huggingface.co/finema-lab/FinemaOCR-V1)
- [FinemaOCR-V1-pre-release (reconocedor anterior)](https://huggingface.co/finema-lab/FinemaOCR-V1-pre-release)
- [Sitio de Finema](https://finema.co)
- No se han encontrado en la información disponible papers, blogs, repositorios adicionales ni demos.
