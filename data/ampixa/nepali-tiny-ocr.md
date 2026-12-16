# ampixa/nepali-tiny-ocr

## Resumen

sanoOCR (anteriormente Nepali Tiny OCR) es un sistema de OCR desarrollado por ampixa, orientado a texto impreso y manuscrito en nepalí (devanagari) e inglés. Su principal particularidad es el tamano: el conjunto de redes suma menos de 0,9 M de parámetros (873.889 en la versión v0.2), lo que permite ejecutarlo en CPU sin GPU ni PyTorch. Se distribuye en formato ONNX y esta entrenado desde cero.

El modelo resuelve un problema concreto: el reconocimiento de texto devanagari en condiciones reales (documentos escaneados, periódicos, fotos de móvil de cuadernos y formularios) donde los modelos grandes fallan sistemáticamente, emitiendo escrituras incorrectas o bucles de repetición. Existen tres versiones públicas: v0.1 (impreso), v0.2 (manuscrito) y v0.1.1 (impreso con corrección automática de orientación).

Es relevante porque demuestra que un OCR especializado y muy pequeno puede superar en devanagari manuscrito a modelos de 686 M a 4.438 M de parámetros, con un coste de despliegue mínimo. Se trata de una research preview con licencia interna, no de un modelo listo para producción comercial sin revisión de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento OCR (detalles internos no disponibles); pipeline completo con localizador de líneas, lector y modelo de lenguaje de caracteres 7-gram opcional (`lm.npz`) |
| Parametros totales | 873.889 (v0.2); menos de 0,9 M en el sistema completo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada por líneas de imagen) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo ocupa 0,2 GB) |
| Idiomas soportados | nepalí (devanagari) e inglés |
| Licencia | other / internal (licencia interna del autor) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de las redes en la información disponible. El sistema completo integra un localizador de líneas, un lector y un modelo de lenguaje de caracteres 7-gram (`lm.npz`) que es una tabla de consulta, no una red neuronal, y no se cuenta en el total de parámetros. Todo el sistema esta entrenado desde cero, sin partir de un modelo preentrenado.

Las mejoras entre versiones documentadas son: v0.2 entrena el lector de v0.1 con reglas de cuaderno (fondos de papel rayado) y una simulación de aspecto de foto de móvil sobre imágenes de entrenamiento manuscrito, lo que reduce el CER en fotos reales de móvil del 16,71 % al 10,25 %. v0.1.1 anade corrección automática de orientación (`upright.py`): mide la inclinación a partir de la alineación de la tinta, corrige giros laterales solo si la imagen resultante es claramente más nítida y corrige 180° solo cuando coinciden la confianza del lector y la posición del titular devanagari. No se mencionan datos de RLHF ni DPO.

## Capacidades

- Reconocimiento de texto impreso en nepalí (devanagari) e inglés.
- Reconocimiento de escritura manuscrita en nepalí e inglés (versión v0.2).
- Extracción de texto de PDF a través de su capa de texto.
- Corrección automática de orientación de página: inclinación, giro de 90° y 180° (v0.1.1).
- Ejecución en CPU sin GPU y sin PyTorch, mediante ONNX.
- Salida image-to-text por líneas, con localizador de líneas integrado.
- No se documentan tool calling, function calling, capacidades de agente ni modo de razonamiento.

## Casos de uso

- Digitalización de periódicos y documentos escaneados en nepalí: el pipeline localiza líneas y las lee con un CER de 0,37 % en líneas de Gorkhapatra y 4,76 % en documentos reales de Sarvam, por lo que es adecuado para archivo masivo en CPU sin infraestructura GPU.
- Procesamiento de formularios y cuadernos manuscritos fotografíados con móvil: la versión v0.2 alcanza 10,25 % CER en 610 líneas de fotos reales de 27 páginas, frente al 16,71 % de v0.1, lo que la hace viable para captura de campo en dispositivos sin aceleración.
- Digitalización de PDF con capa de texto: el sistema puede extraer el texto directamente de la capa del PDF, evitando el coste de OCR sobre imagen en documentos ya digitales.
- Escaneo de documentos girados o mal orientados: v0.1.1 corrige páginas a 90° (de 79,8 % a 6,2 % CER) y a 180° (de 86,9 % a 6,5 %), útil en lotes de escaneo sin control de orientación.
- Despliegue en entornos con recursos muy limitados: con menos de 0,9 M de parámetros y formato ONNX, cabe en dispositivos embebidos o servidores sin GPU para tareas de OCR en tiempo casi real.
- Preprocesado para pipelines de NLP en nepalí: el texto extraído puede alimentar busqueda, indexación o análisis posterior en aplicaciones de administración pública o medios.

## Benchmarks y rendimiento

Resultados en conjuntos de test bloqueados (CER % / WER %, menor es mejor; sistema completo):

| Test set | v0.1 CER / WER | v0.2 CER / WER | Indra OCR 0.3.2 (2,19 M) |
|---|---|---|---|
| Sarvam documentos reales nepalí (437 bloques) | 4,76 % / 15,5 % | 4,92 % / 16,6 % | 21,59 % / 66,1 % |
| Sarvam documentos reales inglés (299 bloques) | 6,34 % / 16,7 % | 6,23 % | 7,21 % / 20,3 % |
| Líneas de periódico Gorkhapatra | 0,37 % | 0,35 % | — |
| Líneas manuscritas (92 escritores no vistos) | 5,28 % | 5,33 % | — |
| Fotos reales de móvil de manuscrito (610 líneas, 27 páginas) | 16,71 % / 61,0 % | 10,25 % / 32,9 % | — |

Comparativa con otros sistemas OCR, misma evaluación (CER % / WER %, medido el 24 de noviembre de 2026):

| Sistema | Parámetros | Devanagari manuscrito IndicScan (835) | Nepalí manuscrito h1 (871) | Sarvam nepalí (437) | Sarvam inglés (299) |
|---|---|---|---|---|---|
| sanoOCR v0.2 | 873.889 | 15,4 / 44,4 | 13,6 / 34,8 | 4,71 / 15,2 | 6,05 / 15,7 |
| PP-OCRv5 Devanagari mobile | ~2,0 M (rec) | 25,1 / 64,4 | 40,7 / 81,3 | 11,7 / 39,4 | 3,86 / 9,9 |
| Indra OCR 1.1.2 | 3,61 M | 96,4 / 100,4 | 81,3 / 97,1 | 27,3 / 44,8 | 4,88 / 10,6 |
| Tesseract 4.1.1 (nep/hin/eng) | no contado | 83,3 / 122,5 | 80,6 / 104,0 | 4,32 / 11,8 | 4,48 / 11,5 |
| Surya 2 (mejor de 2 modos) | 686 M | 45,2 / 74,9 | 166,1 / 209,4 | no ejecutado | no ejecutado |
| PaddleOCR-VL-1.6 | 906 M | 110,9 / 105,9 | 143,1 / 104,4 | 55,4 / 86,2 | 1,49 / 6,3 |
| GLM-OCR | 1.107 M | 124,3 / 133,3 | 137,9 / 134,4 | 104,3 / 128,6 | 1,43 / 6,4 |
| Qwen3-VL-4B-Instruct | 4.438 M | no ejecutado | no ejecutado | 16,05 / 43,2 | 1,24 / 4,2 |

Resultados de corrección de orientación (CER %, v0.1 frente a v0.1.1): Sarvam nepalí 4,58 frente a 4,58; Sarvam inglés 6,73 frente a 6,73; PDF gubernamental 4,75 frente a 4,77; nepalí girado 90° 79,79 frente a 6,17; líneas manuscritas giradas 180° 95,93 frente a 50,89.

## Requisitos de hardware

- VRAM: no se requiere GPU; el modelo esta disenado para ejecución en CPU en formato ONNX.
- GPU recomendadas: no aplica; cualquier CPU es suficiente dado el tamano (menos de 0,9 M de parámetros, repo de 0,2 GB).
- Cabe en cualquier dispositivo con CPU moderna, incluidos portátiles y entornos embebidos.
- Opciones de despliegue: runtime ONNX (onnxruntime) en CPU; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Devanagari manuscrito | Nepalí impreso | Licencia | Formato |
|---|---|---|---|---|---|
| sanoOCR v0.2 | 873.889 | 15,4 % CER | 4,71 % CER | internal | ONNX |
| Indra OCR 1.1.2 | 3,61 M | 96,4 % CER | 27,3 % CER | no disponible | no disponible |
| Tesseract 4.1.1 | no contado | 83,3 % CER | 4,32 % CER | Apache 2.0 (no indicada en la información) | no disponible |
| PaddleOCR-VL-1.6 | 906 M | 110,9 % CER | 55,4 % CER | no disponible | no disponible |

sanoOCR es entre 2,5 y 4 veces menor que Indra OCR y entre 1.000 y 1.270 veces menor que PaddleOCR-VL o GLM-OCR, con el menor error en manuscrito devanagari. En inglés impreso, los modelos grandes (Qwen3-VL, PaddleOCR-VL) obtienen CER menores (1,24 % y 1,49 %), por lo que sanoOCR no es la mejor opción para inglés de alta precisión.

## Limitaciones y advertencias

- Licencia "internal": no hay autorización clara para uso comercial sin consultar con el autor; el modelo es una research preview.
- En inglés impreso, los modelos grandes de visión-lenguaje obtienen mejor CER (Qwen3-VL-4B: 1,24 % frente a 6,05 % de sanoOCR).
- En documentos nepalí impresos reales, Tesseract obtiene un CER ligeramente mejor (4,32 % frente a 4,71 %), aunque con peor rendimiento en manuscrito.
- En fotos reales de móvil de manuscrito el error sigue siendo alto (10,25 % CER, 32,9 % WER), insuficiente para transcripción automática sin revisión.
- La corrección de orientación en líneas manuscritas giradas 180° solo reduce el CER al 50,89 %, lejos de un resultado fiable.
- Los modelos grandes tienden a emitir escrituras incorrectas o bucles en devanagari manuscrito; sanoOCR esta especializado y puede degradarse en textos fuera de su dominio (otros idiomas, tablas complejas).
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no documentado; al ser un OCR de reconocimiento de caracteres, el riesgo principal es de sustitución de caracteres, no de generación libre.

## Enlaces

- Hugging Face: https://huggingface.co/ampixa/nepali-tiny-ocr
- Versión v0.1 (impreso): https://huggingface.co/ampixa/nepali-tiny-ocr/tree/main/v0.1
- Versión v0.2 (manuscrito): https://huggingface.co/ampixa/nepali-tiny-ocr/tree/main/v0.2
- Versión v0.1.1 (impreso con corrección de orientación): https://huggingface.co/ampixa/nepali-tiny-ocr/tree/main/v0.1.1
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
