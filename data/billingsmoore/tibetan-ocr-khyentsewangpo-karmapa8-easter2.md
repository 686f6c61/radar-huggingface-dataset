# billingsmoore/tibetan-ocr-khyentsewangpo-karmapa8-easter2

## Resumen

`tibetan-ocr-khyentsewangpo-karmapa8-easter2` es un checkpoint de investigación de OCR para tibetano (བོད་ཡིག) desarrollado por J. Moore (billingsmoore) como parte de un estudio de evaluación y benchmarking sobre reconocimiento óptico de caracteres en lenguas de bajos recursos. Emplea la arquitectura Easter2.0 —convoluciones 1D con bloques squeeze-and-excitation y decodificación CTC— con 6,18 millones de parámetros, entrenada desde inicialización aleatoria sobre imágenes de línea redimensionadas a 64x2048 píxeles.

El modelo se entrenó de forma conjunta sobre dos corpus del Buddhist Digital Resource Center: KhyentseWangpo (tipografía moderna) y Karmapa8 (impresión xilográfica), con 34.648 líneas de entrenamiento y 3.852 de test. Su relevancia radica en que forma parte de un conjunto de 32 checkpoints que comparan sistemáticamente reconocedores (CRNN, Easter2.0, TrOCR-small/base en precisión estándar, 8 bits y 4 bits, y Qwen3-VL con QLoRA de 4 bits) bajo siete condiciones de escritura, y publica métricas a nivel de sílaba y palabra —CER, SER, BoTok-SWER, BERT-SWER y Gem-SWER— que permiten reproducir y auditar los resultados del artículo arXiv:2611.21303.

Se trata explícitamente de un checkpoint de investigación, no de un modelo de producción: el propio autor advierte de que debe evaluarse sobre datos propios antes de usarlo y que el rendimiento caerá fuera de su conjunto de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Easter2.0: convoluciones 1D con squeeze-and-excitation y decodificacion CTC |
| Parametros totales | 6.183.914 (6,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen fija de 64x2048 px por linea) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en safetensors; el estudio evalua variantes de otros reconocedores en 8 y 4 bits) |
| Idiomas soportados | tibetano (bo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, state_dict) |

## Arquitectura y entrenamiento

Easter2.0 es una red convolucional 1D con bloques squeeze-and-excitation y cabeza CTC, propuesta por Chaudhary y Bali (2022). En esta implementación se entrenó desde inicialización aleatoria, sin modelo base, y se reimplementó sin aumento de datos TACo ni pérdida CTC ponderada, de modo que los dos modelos CTC del estudio compartieran un único procedimiento de entrenamiento. Las imágenes de línea se redimensionan a 64x2048 píxeles antes de la inferencia.

El entrenamiento fue conjunto sobre KhyentseWangpo (tipografía moderna) y Karmapa8 (xilografía). Cada corpus se dividió 90/10 agrupando por página de origen, de forma que ninguna página aporta líneas a ambos splits; los conjuntos finales son la concatenación de las particiones de cada componente: 34.648 líneas de entrenamiento y 3.852 de test. El presupuesto de pasos se escala con el número de datasets para mantener aproximadamente constante el número de pasadas sobre cada ejemplo. Hiperparámetros: 8.000 pasos, warmup del 12,5 % (1.000 pasos), learning rate 1e-3, batch efectivo de 16 x 8 de acumulación de gradiente = 128, semilla 42.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de línea de texto tibetano, tanto tipografía moderna como impresión xilográfica.
- Salida de transcripción a nivel de carácter mediante decodificación CTC voraz (greedy).
- Vocabulario de caracteres incluido en `ctc_vocab.json` (carácter -> id, blank = 0).
- Evaluación a nivel de sílaba (SER, sílabas delimitadas por tsheg) y de palabra tras segmentación con botok, con `KoichiYasuoka/tibetan-bert-base-upos` o con Gemini 2.5 Flash Lite.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión general ni audio: es un reconocedor de línea especializado.
- Capacidad multilingüe: únicamente tibetano (bo).

## Casos de uso

- Digitalización de canon budista tibetano: el modelo puede transcribir líneas de ediciones xilográficas (Karmapa8) y tipográficas modernas (KhyentseWangpo) con un CER de 0,0094 en el conjunto de test del estudio, lo que lo hace útil como primer paso de un pipeline de digitalización masiva de fondos BDRC.
- Reproducción y auditoría de resultados de investigación: al ser uno de los 32 checkpoints del artículo arXiv:2611.21303, permite verificar las métricas publicadas (CER, SER, BoTok-SWER, BERT-SWER, Gem-SWER) y reejecutar la comparativa entre reconocedores.
- Línea base para modelos de bajos recursos: con 6,2 M de parámetros y entrenamiento desde cero, sirve como referencia de coste mínimo frente a modelos como TrOCR o Qwen3-VL en condiciones de pocos datos.
- Etiquetado asistido de corpus tibetanos: las transcripciones del modelo pueden usarse como preanotación para revisión humana en proyectos de creación de datasets, dado su bajo CER en dominios cercanos al entrenamiento.
- Investigación sobre métricas de evaluación: el checkpoint acompaña a la librería `tibetan-wer` y a las segmentaciones botok/BERT/Gemini, por lo que es adecuado para estudiar la diferencia entre CER, SER y SWER en tibetano.
- Prototipado de aplicaciones de lectura de textos tibetanos: integrado en un script de inferencia de línea (`inference.py` del repositorio del estudio), permite construir demos de OCR sobre recortes de línea con preprocesado documentado.
- Estudio de robustez entre dominios: al haberse entrenado conjuntamente con dos estilos de impresión, permite medir la degradación al pasar a otras manos, libros o escaneos, tal como advierte el autor.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test (3.852 líneas), promediados por línea tras eliminar espacios iniciales y finales, con intervalos bootstrap del 95 % (10.000 remuestreos) entre corchetes:

| Configuracion | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| Easter2.0 | 0,0094 [0,0072; 0,0125] | 0,0189 [0,0165; 0,0217] | 0,0255 [0,0230; 0,0284] | 0,0522 [0,0484; 0,0563] | 0,1973 [0,1461; 0,2566] |

Notas: SER se calcula sobre sílabas delimitadas por tsheg; BoTok-SWER y BERT-SWER son tasas de error a nivel de palabra tras segmentar con botok y con `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER usa segmentación de Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 líneas. Las tasas se calculan con el paquete `tibetan-wer`. Las métricas del model-index figuran como no verificadas (`verified: false`).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 6,2 M de parámetros en safetensors el peso del modelo ocupa del orden de decenas de MB en fp32, por lo que cabe holgadamente en cualquier GPU consumer y también en CPU.
- GPU recomendadas: no se requieren GPU de datacenter; cualquier RTX consumer (por ejemplo, serie RTX 30/40) o incluso CPU es suficiente. No se especifican A100/H100 porque el modelo no las necesita.
- Cabe en GPU consumer: sí, en todas las disponibles actualmente, y en memoria de sistema para ejecución en CPU.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` en la clase definida en `easter2.py`; el script de inferencia de línea (`inference.py`) del repositorio `billingsmoore/tibetan-ocr-khyentsewangpo` implementa el preprocesado del artículo y la decodificación greedy. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

El estudio del que forma parte este checkpoint compara Easter2.0 con otros reconocedores bajo las mismas condiciones (siete condiciones de escritura, variantes estándar/8 bits/4 bits y Qwen3-VL 4-bit QLoRA). Sin embargo, en la información disponible solo se publican los resultados numéricos de Easter2.0, por lo que no es posible construir una tabla comparativa con cifras de los alternativas.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Easter2.0 (este checkpoint) | 6,2 M | línea de 64x2048 px | CER 0,0094; SER 0,0189 (test del estudio) | Apache 2.0 | Hugging Face, safetensors |
| CRNN (mismo estudio) | no disponible | no disponible | no disponible | no disponible | colección Tibetan OCR de billingsmoore |
| TrOCR-small / TrOCR-base (mismo estudio) | no disponible | no disponible | no disponible | no disponible | colección Tibetan OCR de billingsmoore |
| Qwen3-VL 4-bit QLoRA (mismo estudio) | no disponible | no disponible | no disponible | no disponible | colección Tibetan OCR de billingsmoore |

## Limitaciones y advertencias

- Checkpoint de investigación, no modelo de producción: el autor indica explícitamente que no es el mejor modelo de OCR tibetano disponible y que se publica para verificar y reproducir los resultados del estudio.
- Riesgo de degradación fuera de dominio: se esperan más errores en otros libros, manos, escrituras o escaneos distintos de los del conjunto de test; debe evaluarse sobre datos propios antes de cualquier uso.
- Sesgos de dominio: entrenado solo con dos corpus (KhyentseWangpo y Karmapa8), ambos del BDRC, lo que limita la generalización a otras colecciones o estilos de impresión.
- Limitación de idioma: únicamente tibetano (bo); no cubre otras lenguas ni escrituras relacionadas.
- Limitación de entrada: procesa líneas individuales redimensionadas a 64x2048 px; no está diseñado para páginas completas ni para detección de layout.
- Restricciones de licencia de los datos: el modelo es Apache 2.0, pero el dataset Karmapa8 no declara licencia en su página, mientras que KhyentseWangpo usa ODC-By v1.0; conviene revisar las condiciones de atribución y uso de los datos de entrenamiento antes de un uso comercial.
- Métricas no verificadas: los resultados del model-index figuran con `verified: false` y los intervalos de confianza son amplios en Gem-SWER (0,1461–0,2566), lo que refleja alta incertidumbre en la métrica de palabra con segmentación por LLM.
- Sin soporte documentado de cuantización ni de motores de despliegue estándar (vLLM, llama.cpp, Ollama, TGI); la integración requiere usar el código del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-karmapa8-easter2
- Colección Tibetan OCR (32 checkpoints): https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Repositorio con código de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo
- Artículo: J. Moore and P. Lauren, "Syllable- and Word-Level Evaluation of Tibetan OCR," arXiv:2611.21303, 2026: https://arxiv.org/abs/2611.21303
- Dataset KhyentseWangpo (BDRC): https://huggingface.co/datasets/BDRC/KhyentseWangpo
- Dataset Karmapa8 (BDRC): https://huggingface.co/datasets/BDRC/Karmapa8
- Paquete `tibetan-wer`: https://pypi.org/project/tibetan-wer/
- Modelo de segmentación `KoichiYasuoka/tibetan-bert-base-upos`: https://huggingface.co/KoichiYasuoka/tibetan-bert-base-upos
