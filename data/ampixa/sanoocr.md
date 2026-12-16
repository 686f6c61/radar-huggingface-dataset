# ampixa/sanoOCR

## Resumen
sanoOCR (सानो, "pequeño" en nepalí) es un sistema OCR de código abierto desarrollado por ampixa para reconocer texto impreso y manuscrito en nepalí (escritura devanagari) e inglés. A diferencia de los OCR basados en modelos de visión-lenguaje de gran tamaño, sanoOCR se compone de redes neuronales que en conjunto suman menos de 0,9 millones de parámetros (873.889 en la versión v0.2), se ejecuta en CPU sin necesidad de GPU ni PyTorch y se distribuye en formato ONNX.

El modelo resuelve un problema específico y poco cubierto: el OCR fiable de nepalí, tanto impreso como manuscrito, en condiciones reales de captura (fotos de móvil, páginas giradas o invertidas). Existen tres versiones públicas: v0.1 (lector de imprenta), v0.2 (lector de manuscrito) y v0.1.1 (v0.1 con corrección automática de orientación). Su relevancia radica en que logra errores de carácter (CER) muy bajos para su tamaño, superando en manuscrito devanagari a modelos de cientos de millones de parámetros como Surya 2, PaddleOCR-VL o GLM-OCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ligera para OCR (image-to-text) con localizador de líneas, lector y modelo de lenguaje opcional de caracteres; no disponible el detalle exacto de capas |
| Parametros totales | 873.889 (v0.2); el sistema completo incluye además un LM de 7-gramas (`lm.npz`) que es una tabla de búsqueda, no una red |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos ONNX) |
| Idiomas soportados | Nepalí (devanagari) e inglés |
| Licencia | other / internal (licencia personalizada "internal") |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
sanoOCR es un sistema OCR entrenado desde cero, compuesto por un localizador de líneas, un lector de texto y un modelo de lenguaje de caracteres opcional de 7-gramas (`lm.npz`). Todo el conjunto de redes suma menos de 0,9 millones de parámetros, lo que permite inferencia en CPU sin PyTorch. La versión v0.2 se obtuvo entrenando adicionalmente el lector de v0.1 con reglas de cuaderno (fondos de papel rayado) y una simulación de aspecto de foto de móvil sobre imágenes de manuscrito, lo que redujo el CER en fotos reales de manuscrito del 16,71 % al 10,25 %.

La versión v0.1.1 añade un módulo de corrección de orientación (`upright.py`) que mide la inclinación a partir de la alineación de la tinta y endereza la página; solo aplica rotación lateral cuando la imagen es claramente más nítida y rotación de 180° cuando coinciden la confianza del lector y la posición del titular en devanagari. El sistema también procesa PDF a través de su capa de texto. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades
- Reconocimiento de texto impreso en nepalí (devanagari) e inglés: escaneos, periódicos, PDF.
- Reconocimiento de manuscrito en nepalí e inglés, incluido en fotos reales de móvil (v0.2).
- Corrección automática de orientación de página: inclinación, giro de 90° y 180° (v0.1.1).
- Extracción de texto de PDF mediante su capa de texto.
- Ejecución en CPU sin GPU ni PyTorch, con pesos ONNX.
- No dispone de tool calling, agentes, modo de razonamiento ni capacidades multimodales más allá de imagen a texto.
- Soporte multilingüe limitado a nepalí e inglés.

## Casos de uso
- Digitalización de periódicos y documentos impresos en nepalí: el lector de imprenta v0.1 alcanza un CER del 0,37 % en líneas de Gorkhapatra, adecuado para archivos y corpus de texto.
- Lectura de formularios y cuadernos manuscritos: la v0.2 reconoce escritura a mano con un CER del 10,25 % en fotos reales de móvil, útil para digitalizar registros escolares o administrativos.
- Procesamiento de PDF gubernamentales: el sistema extrae texto de la capa de texto de PDF con un CER del 4,75 % en 118 páginas, lo que permite indexar documentos sin GPU.
- Escaneo de documentos girados o invertidos: la v0.1.1 corrige automáticamente páginas a 90° (CER del 6,17 % frente al 79,79 % de v0.1) y a 180°, adecuada para lotes de escaneos sin control de orientación.
- Despliegue en dispositivos de borde o servidores sin GPU: al requerir menos de 1 millón de parámetros y ejecutarse en CPU con ONNX, puede integrarse en aplicaciones móviles o servicios ligeros.
- Extracción de texto en inglés y nepalí de documentos mixtos: con un CER del 6,23 % en documentos reales en inglés, sirve para digitalizar material bilingüe.

## Benchmarks y rendimiento
Resultados en conjuntos de test bloqueados (CER % / WER %, menor es mejor; sistema completo):

| Conjunto de test | v0.1 | v0.2 | Indra OCR 0.3.2 (2,19M) |
|---|---|---|---|
| Documentos reales en nepalí de Sarvam (437 bloques) | 4,76 / 15,5 | 4,92 / 16,6 | 21,59 / 66,1 |
| Documentos reales en inglés de Sarvam (299 bloques) | 6,34 / 16,7 | 6,23 / — | 7,21 / 20,3 |
| Líneas de periódico Gorkhapatra | 0,37 | 0,35 | — |
| Líneas manuscritas (92 escritores no vistos) | 5,28 | 5,33 | — |
| Fotos reales de móvil de manuscrito (610 líneas, 27 páginas) | 16,71 / 61,0 | 10,25 / 32,9 | — |

Comparativa con otros sistemas OCR (CER % / WER %, medido el 24 de noviembre de 2026 con el mismo evaluador):

| Sistema | Parámetros | Devanagari manuscrito IndicScan (835) | Nepalí manuscrito h1 (871) | Documentos nepalí Sarvam (437) | Documentos inglés Sarvam (299) |
|---|---|---|---|---|---|
| sanoOCR v0.2 | 873.889 | 15,4 / 44,4 | 13,6 / 34,8 | 4,71 / 15,2 | 6,05 / 15,7 |
| PP-OCRv5 Devanagari mobile | ~2,0M (rec) | 25,1 / 64,4 | 40,7 / 81,3 | 11,7 / 39,4 | 3,86 / 9,9 |
| Indra OCR 1.1.2 | 3,61M | 96,4 / 100,4 | 81,3 / 97,1 | 27,3 / 44,8 | 4,88 / 10,6 |
| Tesseract 4.1.1 (nep/hin/eng) | no contado | 83,3 / 122,5 | 80,6 / 104,0 | 4,32 / 11,8 | 4,48 / 11,5 |
| Surya 2 | 686M | 45,2 / 74,9 | 166,1 / 209,4 | no ejecutado | no ejecutado |
| PaddleOCR-VL-1.6 | 906M | 110,9 / 105,9 | 143,1 / 104,4 | 55,4 / 86,2 | 1,49 / 6,3 |
| GLM-OCR | 1.107M (cargado) | 124,3 / 133,3 | 137,9 / 134,4 | 104,3 / 128,6 | 1,43 / 6,4 |
| Qwen3-VL-4B-Instruct | 4.438M | no ejecutado | no ejecutado | 16,05 / 43,2 | 1,24 / 4,2 |

## Requisitos de hardware
- VRAM: no requiere GPU; el sistema completo pesa 0,2 GB en el repositorio y ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier CPU es suficiente.
- Cabe en GPU de consumo y en dispositivos sin GPU (móviles, Raspberry Pi, servidores ligeros).
- Opciones de despliegue: runtime ONNX (ONNX Runtime), sin necesidad de PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER manuscrito devanagari | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanoOCR v0.2 | 873.889 | No aplica | 15,4 % (IndicScan) | other / internal | Hugging Face, ONNX |
| Indra OCR 1.1.2 | 3,61M | No aplica | 96,4 % (IndicScan) | No disponible | No disponible |
| Tesseract 4.1.1 | No contado | No aplica | 83,3 % (IndicScan) | Apache 2.0 (conocida) | Amplia |
| Surya 2 | 686M | No aplica | 45,2 % (IndicScan) | No disponible | No disponible |

sanoOCR es entre 2,5 y 4 veces más pequeño que Indra OCR y alrededor de 1.000 veces más pequeño que GLM-OCR o PaddleOCR-VL, con el menor error en manuscrito devanagari de todos los sistemas comparados.

## Limitaciones y advertencias
- Licencia "other" con nombre "internal": restricciones de uso comercial no detalladas; es necesario revisar los términos antes de producción.
- Es una vista previa de investigación (research preview); no se garantiza estabilidad de API ni de resultados.
- El rendimiento en inglés impreso es inferior al de modelos grandes como Qwen3-VL-4B (CER del 6,05 % frente al 1,24 %).
- Los modelos grandes comparados fallan en manuscrito devanagari emitiendo escrituras incorrectas (bengalí, tibetano), LaTeX o bucles; sanoOCR está especializado y no cubre otras escrituras.
- El CER en fotos reales de manuscrito (10,25 %) sigue siendo notablemente superior al de documentos impresos.
- Riesgo de alucinación no documentado; al ser un sistema OCR determinista con LM de 7-gramas, el riesgo es bajo, pero no se han publicado análisis de sesgos.
- No se dispone de información sobre el conjunto de entrenamiento, posibles sesgos por escritor o región, ni sobre latencia.

## Enlaces
- Hugging Face: https://huggingface.co/ampixa/sanoOCR
- Versiones: `v0.1/`, `v0.2/`, `v0.1.1/` dentro del repositorio (descarga con `hf download ampixa/sanoOCR --revision v0.1.1 ...`)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
