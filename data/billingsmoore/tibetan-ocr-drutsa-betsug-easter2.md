# billingsmoore/tibetan-ocr-drutsa-betsug-easter2

## Resumen

`tibetan-ocr-drutsa-betsug-easter2` es un modelo de reconocimiento óptico de caracteres (OCR) centrado en líneas de escritura tibetana manuscrita cursiva (drutsa) y semicursiva (betsug). Lo publica el investigador Jacob Moore (usuario `billingsmoore`) como parte de un estudio comparativo sobre evaluación de OCR tibetano a nivel de sílaba y palabra. El modelo resuelve un problema poco cubierto: la digitalización fiable de manuscritos tibetanos, un dominio de bajos recursos con recursos computacionales limitados y una ortografía sin separadores de palabra convencionales.

Técnicamente se trata de una reimplementación de Easter2.0, una arquitectura puramente convolucional (convoluciones 1D con bloques squeeze-and-excitation) entrenada con pérdida CTC desde inicialización aleatoria, sin modelo base ni preentrenamiento. Con 6,2 millones de parámetros y una entrada fija de 64x2048 píxeles, el modelo se ha entrenado de forma conjunta sobre dos corpus publicados por OpenPecha y curados por el Buddhist Digital Resource Center (BDRC): OCR-Drutsa y OCR-Betsug, con 54.601 líneas de entrenamiento y 6.077 de test.

Su relevancia reside en que ofrece una referencia reproducible y ligera para OCR tibetano con métricas desglosadas más allá del error de carácter (CER), incluyendo error de sílaba (SER) y error de palabra tras segmentación (BoTok-SWER, BERT-SWER), y publica código, datos de evaluación y salidas del conjunto de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D con squeeze-and-excitation y head CTC (Easter2.0) |
| Parametros totales | 6,19 M (6.194.174 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen de 64x2048 píxeles (línea) |
| Tipos de cuantizacion | no disponible (pesos en fp32 safetensors; cuantización no documentada) |
| Idiomas soportados | tibetano (`bo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) + `ctc_vocab.json` |
| Framework | PyTorch (`pytorch`, `library_name`) |
| Tarea (pipeline) | image-to-text (OCR de línea) |
| Decodificación | greedy CTC (según script de inferencia del bundle) |

## Arquitectura y entrenamiento

El modelo sigue Easter2.0 (Chaudhary & Bali, 2022): una pila de convoluciones 1D con bloques de squeeze-and-excitation que procesan la imagen de línea aplanada por columnas, seguida de una cabeza CTC. No utiliza mecanismos de atención ni transformer, y no parte de ningún modelo preentrenado. En esta reimplementación se han eliminado la aumentación TACo y la pérdida CTC ponderada del trabajo original, con el fin de unificar el procedimiento de entrenamiento con el otro modelo CTC del estudio.

El entrenamiento es conjunto sobre OCR-Drutsa (manuscrito cursivo) y OCR-Betsug (manuscrito semicursivo), ambos con licencia ODC-By 1.0 y publicados por OpenPecha. Cada corpus se divide 90/10 agrupando por página de origen (ninguna página aporta líneas a ambos splits), lo que da 54.601 líneas de entrenamiento y 6.077 de test. El presupuesto de pasos se escala con el número de datasets para mantener constante el número de pasadas sobre cada ejemplo. Hiperparámetros: inicialización aleatoria, 8.000 pasos, warmup del 12,5 % (1.000 pasos), learning rate 1e-3, batch efectivo 16x8 acumulación = 128, semilla 42. No se reporta RLHF, DPO ni ajuste por preferencias.

## Capacidades

- OCR de líneas de escritura tibetana manuscrita cursiva (drutsa) y semicursiva (betsug).
- Transcripción a nivel de carácter con decodificación CTC greedy; salida alineada con vocabulario `ctc_vocab.json` (índice 0 reservado para blank).
- Reconocimiento en un único dominio lingüístico (tibetano); no está orientado a otros idiomas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No hay capacidades multimodal más allá de la imagen de línea de entrada (sin visión general, sin audio).
- La evaluación y segmentación asociadas (BoTok, BERT tibetano) son herramientas externas del ecosistema, no funciones internas del modelo.

## Casos de uso

- Digitalización de manuscritos budistas: transcripción línea a línea de escaneos de textos drutsa y betsug procedentes de archivos como los del BDRC, donde el modelo ligeramente convolucional permite procesar grandes lotes sin GPU de gama alta.
- Marcos de evaluación de OCR tibetano: el modelo sirve como referencia baseline reproducible en estudios comparativos que reportan CER, SER y SWER con bootstrap y datos de salida publicados.
- Corpus lingüísticos de bajos recursos: generación masiva de transcripciones preliminares para entrenar o validar taggers y modelos de lenguas tibetanas, con revisión humana posterior.
- Indexación y búsqueda en archivo documental: transcribir líneas de catálogos escaneados para habilitar búsqueda por texto completo sobre colecciones históricas digitalizadas.
- Integración en pipelines de preservación digital: inserción del modelo en flujos de digitalización existentes (preprocesado de línea a 64x2048, inferencia y postprocesado de espacios) con código de inferencia de ejemplo en el bundle del autor.
- Plataformas de investigación colaborativa: publicación de checkpoints y salidas de test como referencia para reproducir resultados en papers, aprovechando la licencia Apache 2.0 y las dependencias abiertas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros) sobre el split de test conjunto Drutsa + Betsug (6.077 líneas), macro-promediados por línea após eliminar espacios iniciales y finales. Entre corchetes, intervalos bootstrap al 95 % con 10.000 remuestreos.

| Configuracion | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| Easter2.0 | 0,0468 [0,0455; 0,0483] | 0,0796 [0,0768; 0,0826] | 0,1129 [0,1091; 0,1168] | 0,1724 [0,1670; 0,1779] | 0,5544 [0,4846; 0,6282] |

Notas de medición: SER se calcula sobre sílabas delimitadas por tsheg; BoTok-SWER y BERT-SWER son errores de palabra tras segmentación con `botok` y con `KoichiYasuoka/tibetan-bert-base-upos`, respectivamente; Gem-SWER usa segmentación de Gemini 2.5 Flash Lite en un subconjunto aleatorio de 500 líneas. Todas las tasas se computan con el paquete `tibetan-wer` (PyPI). No se han publicado otros resultados de benchmarks (por ejemplo, MMLU o HumanEval, que no aplican a esta tarea) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 6,19 M de parámetros (unos 25 MB en fp32). La memoria dominante no son los pesos, sino la activación de las convoluciones 1D sobre una entrada de 64x2048 píxeles; cabe cómodamente en cualquier GPU con 4 GB o más, con margen amplio según tamaño de batch.
- GPU recomendadas: innecesarias de gama alta; puede ejecutarse en CPU. Para lotes grandes se recomienda cualquier GPU consumer reciente (RTX 3060, RTX 4060, RTX 4090), o incluso iGPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 4 GB, y también en CPU para procesos por lotes.
- Opciones de despliegue: inferencia PyTorch con `safetensors.torch.load_file` y la clase de `easter2.py`; script `inference.py` del bundle `billingsmoore/tibetan-ocr-khyentsewangpo-bundle`. No se documenta exportación a ONNX, GGUF ni despliegue con vLLM, llama.cpp, Ollama o TGI (son herramientas para modelos de lenguaje, no aplicables directamente a esta CNN).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto/entrada | CER en Drutsa+Betsug | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tibetan-ocr-drutsa-betsug-easter2 (este modelo) | 6,19 M | CNN 1D + CTC (Easter2.0) | línea 64x2048 px | 0,0468 | Apache 2.0 | Hugging Face, código y datos públicos |
| Easter2.0 original (Chaudhary & Bali, 2022) | ~5-7 M (no disponible en detalle) | CNN 1D + CTC | línea de texto | no disponible | no disponible | Paper arXiv:2205.14879 y repositorio del autor original |
| Otros modelos CTC del estudio tibetano | no disponible | CTC (posiblemente CNN o híbrido) | línea | no disponible | no disponible | Colección Tibetan OCR de billingsmoore (enlaces abajo) |

Nota: los resultados de benchmarks comparativos entre los modelos de la colección de OCR tibetano de `billingsmoore` figuran en el paper arXiv:2611.21303, pero los valores concretos de los modelos comparables no estaban disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos y sesgo de dominio: entrenado exclusivamente con dos corpus (Drutsa y Betsug) curados por el BDRC, con probable sobrerrepresentación de textos budistas; el rendimiento sobre otros estilos de escritura tibetana (por ejemplo, uchen impreso, escritura digital o manuscritos de otras tradiciones) no está documentado.
- Riesgo de alucinación: al ser un modelo CTC de clasificación de caracteres no generativo, no inventa texto libre, pero puede producir caracteres plausibles incorrectos en zonas ilegibles o degradadas.
- Limitaciones de idioma: solo tibetano (`bo`); no está entrenado para otros idiomas ni para texto mixto.
- Limitaciones de entrada: asume líneas ya segmentadas y redimensionadas a 64x2048 píxeles; el preprocesado (segmentación de línea, detección de página) debe hacerse externamente.
- Postprocesado y segmentación: las métricas de palabra dependen de herramientas externas (botok, BERT tibetano, Gemini); el error a nivel de palabra (BERT-SWER 0,172) y especialmente con segmentación de LLM (Gem-SWER 0,554) es notablemente mayor que el CER.
- Licencia: Apache 2.0 para el modelo, pero los datos de entrenamiento están bajo ODC-By 1.0, por lo que su reutilización requiere atribución al BDRC y OpenPecha. No se identifican restricciones comerciales prohibidas en la licencia del modelo, aunque el uso sobre manuscritos con derechos propios requiere autorización de los titulares.
- Estado del modelo: etiquetado como investigación y no verificado (`verified: false` en las métricas); creado y actualizado en diciembre de 2026, sin descargas ni likes, por lo que no hay evidencia de uso en producción.
- Código: `easter2.py` importa `src.config` del código del estudio para el valor por defecto de altura de entrada (64); sin ese módulo, la carga requiere un pequeño ajuste, disponible en el bundle público.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-drutsa-betsug-easter2
- Paper: J. Moore y P. Lauren, "Syllable- and Word-Level Evaluation of Tibetan OCR", arXiv:2611.21303 (2026): https://arxiv.org/abs/2611.21303
- Paper de Easter2.0: Chaudhary y Bali, arXiv:2205.14879 (2022): https://arxiv.org/abs/2205.14879
- Dataset OCR-Drutsa: https://huggingface.co/datasets/openpecha/OCR-Drutsa
- Dataset OCR-Betsug: https://huggingface.co/datasets/openpecha/OCR-Betsug
- Salidas de evaluación del test: https://huggingface.co/datasets/billingsmoore/tibetan-ocr-eval-outputs
- Colección Tibetan OCR: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Código de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-bundle
- Paquete de métricas `tibetan-wer`: https://pypi.org/project/tibetan-wer/
- Segmentador BoTok: https://pypi.org/project/botok/
- Modelo de segmentación BERT tibetano: https://huggingface.co/KoichiYasuoka/tibetan-bert-base-upos
