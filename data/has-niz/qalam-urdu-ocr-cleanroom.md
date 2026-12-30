# has-niz/qalam-urdu-ocr-cleanroom

## Resumen

Qalam Urdu OCR clean-room es un conjunto de cuatro checkpoints de reconocimiento óptico de caracteres (OCR) para urdu en escritura nastaliq, publicados por el autor has-niz bajo licencia Apache-2.0. El repositorio agrupa los modelos que consume el servidor MCP `qalam-urdu-ocr` (repositorio GitHub de HassanNizami) para las tareas `docs`, `print`, `handwriting` y `newspaper`, con un enrutado `auto` entre ellos. El objetivo es ofrecer OCR de urdu con pesos y datos de entrenamiento de procedencia permisiva ("clean-room"), evitando ascendencia de modelos con licencias restrictivas como UTRNet.

El modelo `docs` emplea una arquitectura HRNet-w32 con BiLSTM-256 y cabeza CTC, a 64 px de altura de línea y anchura adaptativa, con un conjunto de 335 clases de caracteres. Los otros tres especialistas (`print`, `handwriting`, `newspaper`) son redes de unos 70 millones de parámetros con HRNet-w48 + BiLSTM + CTC a 32 px de altura. El repositorio ocupa 1,0 GB y se distribuye en formato de pesos PyTorch (`.pt`), no en safetensors ni GGUF.

Su relevancia radica en cubrir un nicho poco servido, el OCR de nastaliq urdu, con métricas internas publicadas y evidencia reproducible, además de integrarse como servidor MCP para flujos de agentes. No obstante, el propio autor advierte que las cifras son mediciones internas clean-room y no una certificación sobre un conjunto de test bloqueado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HRNet-w32 + BiLSTM-256 + CTC (`docs`); HRNet-w48 + BiLSTM + CTC (`print`, `handwriting`, `newspaper`) |
| Parametros totales | Aproximadamente 70 millones en los especialistas `print`/`handwriting`/`newspaper`; no disponible para `docs` |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a texto por lineas; no es un LLM) |
| Tipos de cuantizacion | No disponible (pesos PyTorch `.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | Urdu (`ur`) en escritura nastaliq |
| Licencia | Apache-2.0 (codigo y pesos originales Qalam); los datos de terceros conservan sus terminos de atribucion |
| Formato de pesos | PyTorch `.pt` (cuatro ficheros: `qalam-os-docs.pt`, `qalam-1-print-v5-replay-70m.pt`, `qalam-2-handwriting-v2-70m.pt`, `qalam-3-newspaper-70m.pt`) |

## Arquitectura y entrenamiento

El checkpoint `docs` (r6 clean-room de alta resolucion) combina un backbone HRNet-w32 con una capa BiLSTM de 256 unidades y decodificacion CTC, procesando lineas de 64 px de altura con anchura adaptativa (metadatos del checkpoint `img_h=64`, `img_w=288`) y un alfabeto de 335 clases. Se entreno desde el modelo r5b sobre 301.623 filas de MMU-OCR-21 (CDLA-Permissive-1.0) mas 240.000 lineas sinteticas OFL (24.000 lineas unicas x 10, con seis fuentes OFL como Noto), filtrando todas las filas de entrenamiento que compartian cualquiera de los 596 textos de referencia de dev600. El autor indica que no hay ascendencia leaky de r3/r4 ni pesos derivados de UTRNet o Pro, y que reejecuciones independientes en CPU reprodujeron ambas puntuaciones exactamente.

Los especialistas `print`, `handwriting` y `newspaper` son modelos Qalam-1/2/3 de unos 70 millones de parametros con HRNet-w48 + BiLSTM + CTC a 32 px de altura de linea. Se entrenaron con datos permisivos o publicos: lineas historicas ALTO (con atribucion), NUST-UHWR (CC BY 4.0), PUCIT-OHUL (CC0) y renderizados de Noto Nastaliq. La evidencia completa esta en `data/evals/` y `data/models/MANIFEST.json` del repositorio GitHub. El backend opcional `newsprint` (UTRNet-Large, CC BY-NC-SA 4.0, no comercial) se publica en un repositorio separado y no forma parte de este.

## Capacidades

- Reconocimiento de texto urdu en nastaliq a partir de imagenes de linea (image-to-text), con cuatro especializaciones: documentos (`docs`), imprenta (`print`), manuscrito (`handwriting`) y periodico (`newspaper`), mas enrutado `auto`.
- Decodificacion CTC con puntuacion de lineas; el modelo `newspaper` reporta resultados con decodificacion beam y greedy.
- Integracion como servidor MCP con siete herramientas: `urdu_models`, `urdu_normalize`, `urdu_format_text`, `urdu_score`, `urdu_ocr_image`, `urdu_ocr_pdf` y `urdu_ocr_batch`.
- Procesamiento de imagenes sueltas, PDF y lotes por lotes (batch).
- Normalizacion, formateo y puntuacion de texto urdu (CER/WER) como utilidades del servidor.
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas, vision general ni tool calling fuera del protocolo MCP del servidor.
- Capacidad multilingue limitada al urdu; no se documentan otros idiomas.

## Casos de uso

- Digitalizacion de archivos historicos en urdu: el modelo `print` procesa lineas de imprenta de colecciones ALTO con un CER del 37,17 % en el conjunto held-out, adecuado para pipelines de transcripcion masiva con revision humana posterior.
- Reconocimiento de manuscritos academicos: el modelo `handwriting` se aplica a lineas de NUST-UHWR y PUCIT-OHUL (CER 40,08 % y 46,39 % respectivamente), util para digitalizar cuadernos y examenes con umbrales de calidad conocidos.
- Extraccion de texto de periodicos: el modelo `newspaper` (CER 33,53 % con beam sobre 200 lineas emparejadas) sirve para digitalizar hemerotecas y alimentar indices de busqueda.
- Procesamiento de documentos mixtos: el enrutado `auto` selecciona entre `docs`, `print`, `handwriting` y `newspaper`, lo que permite un flujo unico para lotes con tipos de linea heterogeneos.
- Integracion en agentes via MCP: las herramientas `urdu_ocr_image`, `urdu_ocr_pdf` y `urdu_ocr_batch` permiten que un agente con soporte MCP extraiga texto de PDF e imagenes dentro de un flujo multi-paso.
- Evaluacion y control de calidad de transcripciones: `urdu_score` calcula CER/WER sobre pares hipotesis-referencia, util para validar salidas de OCR antes de publicarlas.
- Normalizacion de texto urdu: `urdu_normalize` y `urdu_format_text` preparan las salidas OCR para indexacion o comparacion con referencias.

## Benchmarks y rendimiento

| Modelo | Metrica | Valor |
|---|---|---|
| `docs` (r6) | CER corpus en dev600 (text-disjoint, 262 ediciones / 10.014 caracteres) | 2,6163 % |
| `docs` (r6) | CER / lineas exactas en eval sintetico OFL de 600 lineas | 3,5109 % / 369 de 600 exactas |
| `print` | CER en lineas ALTO held-out | 37,17 % (EasyOCR emparejado: 44,81 %) |
| `handwriting` | CER en NUST / PUCIT | 40,08 % / 46,39 % |
| `newspaper` | CER en 200 lineas emparejadas | 33,53 % (beam) / 34,84 % (greedy) |
| UTRNet (pipeline antiguo, referencia) | CER macro / WER macro en UNB-829 | 6,76 % / 23,79 % |
| Gemini-2.5-Pro (segun paper UNB) | CER / WER en UNB | 3,2 % / 13,3 % |

El autor subraya que las cifras de `docs` corresponden a datos internos a nivel de linea y no se han evaluado en UNB-829 ni en un conjunto de test bloqueado, por lo que no son directamente comparables con las de UTRNet o Gemini-2.5-Pro.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los pesos `docs` ocupan unos 135,7 MB y los especialistas unos 280,6 MB cada uno, lo que sugiere inferencia viable en CPU y en GPU de gama baja.
- GPU recomendadas: no se especifican; por tamano de pesos, cualquier GPU consumer moderna (por ejemplo RTX 3060 o superiores) es suficiente, y el autor documenta reejecuciones en CPU.
- Cabe en GPU consumer: si, con margen amplio dado el tamano de los checkpoints.
- Opciones de despliegue: servidor MCP `qalam-urdu-ocr` (instalacion `pip install "qalam-urdu-ocr[mcp,data,pdf]"`), con variables `QALAM_MODELS_DIR` y overrides por modelo; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qalam Urdu OCR clean-room (`docs`) | No disponible (`docs`); ~70M especialistas | No aplica | CER 2,6163 % en dev600 interno | Apache-2.0 | Hugging Face + GitHub |
| UTRNet / UTRNet-Large | No disponible | No aplica | CER macro 6,76 % / WER 23,79 % en UNB-829 | CC BY-NC-SA 4.0 (no comercial) | Hugging Face (`has-niz/qalam-urdu-ocr`) |
| EasyOCR (urdu, pareado en ALTO) | No disponible | No aplica | CER 44,81 % en lineas ALTO held-out | Apache-2.0 (proyecto EasyOCR) | Libreria publica |
| Gemini-2.5-Pro (referencia paper UNB) | No disponible | No aplica | CER 3,2 % / WER 13,3 % en UNB | Propietaria | API comercial |

La comparacion no es homogenea: los conjuntos de evaluacion difieren (dev600 interno frente a UNB-829) y el autor lo advierte explicitamente.

## Limitaciones y advertencias

- Las metricas son mediciones internas clean-room, no una certificacion sobre test bloqueado ni una declaracion de clearance comercial.
- No se ha evaluado en UNB-829 ni en conjuntos externos, por lo que no hay comparacion directa con UTRNet o Gemini-2.5-Pro.
- El CER de los especialistas `print`, `handwriting` y `newspaper` (33-46 %) implica una tasa de error alta que exige revision humana en produccion.
- El backend `newsprint` (UTRNet-Large) queda fuera de este repositorio y tiene licencia CC BY-NC-SA 4.0 no comercial; no debe usarse en productos comerciales sin autorizacion.
- Los datos de terceros (ALTO, NUST-UHWR, PUCIT-OHUL, Noto) conservan sus propios terminos de atribucion aunque el codigo y los pesos originales sean Apache-2.0.
- El modelo solo cubre urdu en nastaliq; no hay soporte documentado para otros idiomas ni para escritura no nastaliq.
- No se documentan sesgos especificos ni tasas de alucinacion (no es un modelo generativo); el riesgo principal es el error de reconocimiento (CER).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/has-niz/qalam-urdu-ocr-cleanroom
- Repositorio GitHub del servidor MCP: https://github.com/HassanNizami/qalam-urdu-ocr
- Repositorio Hugging Face del backend `newsprint` (UTRNet-Large, no comercial): https://huggingface.co/has-niz/qalam-urdu-ocr
