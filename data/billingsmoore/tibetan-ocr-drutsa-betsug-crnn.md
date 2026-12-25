# billingsmoore/tibetan-ocr-drutsa-betsug-crnn

## Resumen

`tibetan-ocr-drutsa-betsug-crnn` es un modelo CRNN (red convolucional más BiLSTM con decodificación CTC) para reconocimiento óptico de caracteres (OCR) a nivel de línea sobre tibetano manuscrito en escritura cursiva (drutsa) y semicursiva (betsug). Lo publica el investigador billingsmoore (Jacob Moore) junto con Paula Lauren en el marco del artículo "Syllable- and Word-Level Evaluation of Tibetan OCR" (arXiv:2611.21303, 2026), y se apoya en los corpus anotados OCR-Drutsa y OCR-Betsug del Buddhist Digital Resource Center publicados por OpenPecha.

El modelo resuelve un problema concreto de las lenguas con pocos recursos: la transcripción automática de líneas manuscritas tibetanas, donde los glifos se apilan verticalmente hasta en cuatro componentes, algo que rompe las arquitecturas OCR estándar. Para ello eleva la altura de entrada de 32 px (configuración original de Shi et al., 2017) a 64 px y trabaja con líneas redimensionadas a 64x2048 px. Con solo 8,8 millones de parámetros, obtiene un CER de 0,0332 y un SER de 0,0522 en el conjunto de test conjunto, lo que lo convierte en una referencia pública reproducible para evaluar OCR tibetano y una alternativa ligera frente a sistemas generalistas.

El modelo se entrenó desde inicialización aleatoria, sin modelo base, y se distribuye con licencia Apache 2.0 junto con el vocabulario CTC y el código de definición de la arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + BiLSTM + CTC), altura de entrada de 64 px |
| Parametros totales | 8.787.870 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen de línea de 64x2048 px) |
| Tipos de cuantizacion | No disponible (no se documentan versiones cuantizadas) |
| Idiomas soportados | Tibetano (bo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (state_dict) y pytorch |

## Arquitectura y entrenamiento

La arquitectura sigue el CRNN publicado por Shi, Bai y Yao en 2017: extractor convolucional sobre la imagen de la línea, capas recurrentes bidireccionales LSTM para modelar la secuencia y pérdida/decodificación CTC con token blank en el índice 0 del vocabulario (`ctc_vocab.json`). La única desviación declarada respecto al diseño original es la altura de entrada, de 64 px en lugar de 32 px, motivada por los apilamientos verticales de hasta cuatro componentes gráficos del tibetano. El entrenamiento parte de inicialización aleatoria.

El entrenamiento se realizó de forma conjunta sobre OCR-Drutsa (cursiva) y OCR-Betsug (semicursiva), ambos con licencia ODC-By 1.0 y curados por el Buddhist Digital Resource Center. Cada conjunto se dividió 90/10 agrupando por página de origen, de modo que ninguna página aporta líneas a la vez a entrenamiento y test; la concatenación resultante da 54.601 líneas de entrenamiento y 6.077 de test. El presupuesto de pasos se escaló con el número de conjuntos para mantener aproximadamente constante el número de pasadas por ejemplo: 8.000 pasos, warmup del 12,5 % (1.000 pasos), lr 1e-3, batch efectivo de 128 (16 x 8 de acumulación de gradiente) y semilla 42.

## Capacidades

- Reconocimiento de texto a nivel de línea en tibetano manuscrito cursivo (drutsa) y semicursivo (betsug).
- Decodificación greedy sobre salidas CTC con el vocabulario de caracteres incluido en el repositorio (`ctc_vocab.json`).
- Preprocesamiento específico documentado en el script de inferencia del bundle: redimensionado de la línea a 64x2048 px.
- Evaluación a nivel de carácter (CER), sílaba delimitada por tsheg (SER) y palabra tras segmentación con `botok`, `KoichiYasuoka/tibetan-bert-base-upos` y Gemini 2.5 Flash Lite.
- Soporte de tool calling: no; es un modelo de imagen a texto, no de lenguaje general.
- Soporte de agentes y razonamiento multifase: no disponible.
- Capacidades multilingües: limitadas al tibetano; no se documentan otros idiomas.
- Capacidades especiales: salida por CTC sin modelo de lenguaje externo; el paquete `tibetan-wer` permite calcular tasas de error con la tokenización propia del tibetano.

## Casos de uso

- Digitalización de manuscritos budistas: transcripción por líneas de fondos como los del BDRC, aplicando el modelo página a página con la segmentación de línea y el preprocesado de 64x2048 px documentados en el bundle; el Apache 2.0 facilita su integración en proyectos de patrimonio documental.
- Construcción de corpus de entrenamiento: uso del OCR como primer paso para generar transcripciones preliminares que luego revisan correctores humanos; un CER de 0,0332 sobre escritura cursiva y semicursiva reduce el coste de corrección frente a transcripción manual desde cero.
- Búsqueda y recuperación de texto en archivos escaneados: pasar las líneas por el modelo para indexar texto en buscadores internos, con la ventaja de ejecutarse en un modelo de 8,8 M de parámetros que no exige infraestructura de GPU de gran porte.
- Evaluación comparativa de sistemas OCR tibetanos: sirve como línea base reproducible del artículo de 2026, con salidas de test publicadas en `billingsmoore/tibetan-ocr-eval-outputs` (columna `crnn`, split `drutsa_betsug`), para contrastar otros modelos sobre el mismo conjunto.
- Aplicaciones de lectura asistida en dispositivos modestos: al ocupar 0,1 GB de repositorio y 8,8 M de parámetros, puede embeberse en aplicaciones de escritorio o portátiles para asistir a lectores de textos tibetanos manuscritos, incluso sin conexión.
- Investigación en lenguas con pocos recursos: el modelo permite estudiar el efecto de la altura de entrada y del escalado de pasos con múltiples dominios de escritura, y comparar métricas de carácter frente a métricas de sílaba y palabra con el paquete `tibetan-wer`.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card, sobre el split de test conjunto de 6.077 líneas, con media macro por línea tras eliminar espacios al inicio y al final e intervalos bootstrap del 95 % (10.000 remuestreos). No están verificados de forma independiente (`verified: false`).

| Configuracion | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| CRNN | 0,0332 [0,0321; 0,0343] | 0,0522 [0,0502; 0,0543] | 0,0750 [0,0723; 0,0780] | 0,1467 [0,1420; 0,1516] | 0,4573 [0,3850; 0,5377] |

Notas: SER se mide sobre sílabas delimitadas por tsheg; BoTok-SWER y BERT-SWER usan segmentación con `botok` y `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER usa segmentación con Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 líneas. No se han publicado en la información disponible resultados de benchmarks frente a otros modelos comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 8,8 M de parámetros en fp32 el peso ocupa unos 35 MB, y la mayor parte del consumo vendría de las activaciones de una línea de 64x2048 px, que no se han medido en la información disponible.
- GPU recomendadas: no se indican modelos concretos; el tamaño reducido permite ejecución en CPU y en GPUs consumer, aunque no hay cifras de latencia publicadas.
- Cabe en GPU consumer: previsiblemente sí por tamaño del modelo, pero no hay medición publicada; el repositorio completo ocupa 0,1 GB.
- Opciones de despliegue: carga directa en PyTorch mediante `safetensors.torch.load_file` sobre la clase de `crnn.py` y el script `inference.py` del bundle; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni formatos GGUF/ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos sobre modelos comparables en la información disponible.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tibetan-ocr-drutsa-betsug-crnn | 8,8 M | linea 64x2048 px | CER 0,0332; SER 0,0522 (test conjunto) | Apache 2.0 | Hugging Face |
| Alternativas de OCR tibetano | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Alcance restringido: solo tibetano y solo a nivel de línea; no segmenta páginas ni párrafos por sí mismo, y no se documenta soporte para tipografía impresa u otras escrituras.
- Nivel de escritura limitado: entrenado en cursiva (drutsa) y semicursiva (betsug); el rendimiento fuera de esas variantes (por ejemplo, uchen impreso o manuscritos de otras regiones) no está evaluado.
- Métricas variables según la segmentación: el BoTok-SWER (0,0750) y el BERT-SWER (0,1467) difieren notablemente, y Gem-SWER asciende a 0,4573 con un intervalo bootstrap muy ancho [0,3850; 0,5377] calculado solo sobre 500 líneas, por lo que la comparación con otros sistemas depende fuertemente del segmentador elegido.
- Resultados no verificados: las métricas del model-index tienen `verified: false` y proceden del propio autor.
- Alucinación lingüística: al no incorporar modelo de lenguaje, el error típico es de sustitución, omisión o inserción de caracteres en las salidas CTC, más que de texto inventado gramaticalmente; la calidad depende del preprocesado de la imagen.
- Dependencias de código: `crnn.py` importa `src.config` del código del estudio para fijar la altura de entrada de 64, lo que exige disponer del bundle para la carga por defecto.
- Licencias de los datos: el modelo es Apache 2.0, pero los corpus de entrenamiento (OCR-Drutsa y OCR-Betsug) están bajo ODC-By 1.0, que obliga a atribuir al Buddhist Digital Resource Center y OpenPecha.
- Repositorio recién creado (21 de diciembre de 2026) y sin descargas ni validaciones externas registradas en la información disponible; conviene reproducir la evaluación antes de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-drutsa-betsug-crnn
- Paper: https://arxiv.org/abs/2611.21303 (Moore y Lauren, "Syllable- and Word-Level Evaluation of Tibetan OCR", 2026)
- Salidas de evaluación: https://huggingface.co/datasets/billingsmoore/tibetan-ocr-eval-outputs
- Colección de checkpoints de OCR tibetano: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Código de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-bundle
- Dataset OCR-Drutsa: https://huggingface.co/datasets/openpecha/OCR-Drutsa
- Dataset OCR-Betsug: https://huggingface.co/datasets/openpecha/OCR-Betsug
- Paquete de métricas: https://pypi.org/project/tibetan-wer/
- Segmentador BERT usado en la evaluación: https://huggingface.co/KoichiYasuoka/tibetan-bert-base-upos
