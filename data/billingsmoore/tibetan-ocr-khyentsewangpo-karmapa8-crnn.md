# billingsmoore/tibetan-ocr-khyentsewangpo-karmapa8-crnn

## Resumen

`tibetan-ocr-khyentsewangpo-karmapa8-crnn` es un checkpoint de investigación de reconocimiento óptico de caracteres (OCR) para tibetano (བོད་ཡིག), desarrollado por J. Moore (usuario `billingsmoore`) como parte del estudio "Syllable- and Word-Level Evaluation of Tibetan OCR" (arXiv:2611.21303). Se trata de una red CRNN (CNN + BiLSTM con decodificación CTC) de 8,8 millones de parámetros, entrenada desde inicialización aleatoria para leer texto tibetano tipográfico y xilográfico a partir de imágenes de líneas individuales.

El modelo forma parte de un conjunto de 32 checkpoints que respaldan las nueve configuraciones de reconocedores comparadas en el artículo (CRNN, Easter2.0, TrOCR-small, TrOCR-base y Qwen3-VL 4-bit QLoRA, en distintas condiciones de cuantización y scripts). Su relevancia radica en que proporciona una línea base reproducible y verificable para OCR en un idioma de bajos recursos, con métricas a nivel de carácter, sílaba y palabra (CER, SER, BoTok-SWER, BERT-SWER, Gem-SWER) y con una arquitectura sencilla que puede ejecutarse en hardware modesto.

El autor advierte explícitamente de que se trata de un checkpoint de investigación y no de un modelo de producción: fue entrenado para un estudio de evaluación y benchmarking, no para ser el mejor OCR tibetano disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + BiLSTM + CTC, Shi et al., 2017), altura de entrada 64 px |
| Parámetros totales | 8.777.610 (≈8,8 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a texto por línea; entrada de imagen 64×2048 px) |
| Tipos de cuantización | No disponible (el checkpoint se distribuye en safetensors; el estudio evalúa configuraciones estándar/8-bit/4-bit para otros reconocedores) |
| Idiomas soportados | Tibetano (bo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, state_dict) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CRNN publicada (CNN + BiLSTM + CTC) con una modificación clave: la altura de entrada es de 64 px en lugar de los 32 px originales, porque el tibetano apila hasta cuatro componentes glíficos verticalmente. Las imágenes de línea se redimensionan a 64×2048 px. Se entrenó desde inicialización aleatoria (sin modelo base) durante 8.000 pasos, con warmup del 12,5 % (1.000 pasos), tasa de aprendizaje 1e-3, batch efectivo de 128 (16×8 con acumulación de gradientes) y semilla 42. El presupuesto de pasos se escala con el número de datasets para mantener aproximadamente constante el número de pasadas sobre cada ejemplo.

Los datos de entrenamiento son KhyentseWangpo (tipografía moderna) y Karmapa8 (xilografía), ambos del Buddhist Digital Resource Center (BDRC). Cada dataset se dividió 90/10 agrupado por página fuente, de modo que ninguna página aporta líneas a ambos conjuntos; el conjunto de entrenamiento resultante tiene 34.648 líneas y el de test 3.852 líneas. No se emplearon técnicas de RLHF ni DPO; el entrenamiento es puramente supervisado con pérdida CTC.

## Capacidades

- Reconocimiento de texto tibetano (bo) en imágenes de líneas individuales, tanto tipografía moderna como xilografía.
- Salida de secuencia de caracteres mediante decodificación CTC voraz (greedy).
- Procesamiento de imágenes de línea de hasta 64×2048 px, adecuado para glifos apilados verticalmente.
- Evaluación a nivel de carácter (CER), sílaba (SER) y palabra (SWER) mediante el paquete `tibetan-wer`.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo de pensamiento (thinking mode), visión general ni audio.
- Capacidad multilingüe limitada al tibetano; no se declaran otros idiomas.

## Casos de uso

- Digitalización de canon budista tibetano: el modelo puede transcribir líneas de textos xilográficos escaneados (como los de BDRC/Karmapa8) para alimentar bases de datos de texto, aprovechando su CER de 0,0096 en el conjunto de test del estudio.
- Línea base reproducible para investigación en OCR de bajos recursos: sirve para comparar nuevas arquitecturas o técnicas de cuantización contra una referencia pública con métricas y código de evaluación disponibles.
- Evaluación de pipelines de OCR a nivel de sílaba: al estar acompañado del paquete `tibetan-wer`, permite medir SER y SWER en corpus propios y detectar errores específicos de segmentación silábica.
- Procesamiento de colecciones tipográficas modernas: el entrenamiento conjunto con KhyentseWangpo (tipografía moderna) lo hace adecuado para transcribir ediciones impresas contemporáneas en tibetano.
- Integración en flujos de preservación documental: con 8,8 M de parámetros y un repositorio de 0,1 GB, puede desplegarse en servidores modestos o incluso en equipos locales para digitalización por lotes.
- Prototipado de correctores ortográficos tibetanos: las transcripciones del modelo pueden servir como entrada para sistemas de posprocesado o corrección basados en modelos de lenguaje tibetanos.
- Estudio comparativo de cuantización: el checkpoint forma parte de una colección de 32 modelos que permite analizar el impacto de 8-bit y 4-bit en la precisión de OCR.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test (3.852 líneas), macro-promediados por línea tras eliminar espacios iniciales y finales; intervalos bootstrap del 95 % (10.000 remuestreos) entre corchetes. SER se calcula sobre sílabas delimitadas por tsheg; BoTok-SWER y BERT-SWER son tasas de error a nivel de palabra tras segmentación con botok y `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER usa segmentación con Gemini 2.5 Flash Lite en un subconjunto aleatorio de 500 líneas. Tasas calculadas con el paquete `tibetan-wer`.

| Configuración | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| CRNN | 0,0096 [0,0074, 0,0126] | 0,0226 [0,0199, 0,0260] | 0,0308 [0,0277, 0,0348] | 0,0722 [0,0679, 0,0769] | 0,2099 [0,1580, 0,2694] |

No se han publicado en la información disponible resultados comparativos frente a los otros reconocedores del estudio (Easter2.0, TrOCR, Qwen3-VL).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (8,8 M de parámetros en fp32 ≈ 35 MB de pesos, más activaciones de las capas CNN/BiLSTM sobre imágenes de 64×2048 px).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también funciona en CPU para procesamiento por lotes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` en la clase de `crnn.py`; el repositorio incluye `inference.py` con el preprocesado y la decodificación voraz del artículo. No se declara soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento (CER test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tibetan-ocr-khyentsewangpo-karmapa8-crnn | 8,8 M | Imagen 64×2048 px | 0,0096 | Apache 2.0 | Hugging Face |
| Easter2.0 (misma colección) | No disponible | No disponible | No disponible en la información | No disponible | Colección Tibetan OCR |
| TrOCR-small (misma colección) | No disponible | No disponible | No disponible en la información | No disponible | Colección Tibetan OCR |
| TrOCR-base (misma colección) | No disponible | No disponible | No disponible en la información | No disponible | Colección Tibetan OCR |
| Qwen3-VL 4-bit QLoRA (misma colección) | No disponible | No disponible | No disponible en la información | No disponible | Colección Tibetan OCR |

Los cuatro alternativas forman parte de la misma colección de 32 checkpoints del estudio; los datos comparativos detallados están en el artículo arXiv:2611.21303, no en la información disponible.

## Limitaciones y advertencias

- Checkpoint de investigación, no de producción: el autor indica explícitamente que fue entrenado para un estudio de evaluación y benchmarking, no para ser el mejor OCR tibetano disponible.
- Riesgo de degradación fuera de dominio: se esperan más errores en otros libros, manos, scripts o escaneos distintos de los del conjunto de test.
- Sesgo de dominio: entrenado únicamente con KhyentseWangpo (tipografía moderna) y Karmapa8 (xilografía); puede fallar en manuscritos u otras tradiciones de impresión.
- Riesgo de alucinación: como todo modelo CTC entrenado de forma discriminativa, puede producir transcripciones plausibles pero incorrectas en imágenes degradadas o con ruido.
- Limitación de idioma: solo tibetano (bo); no se declara soporte para otros idiomas.
- Restricciones de licencia: el modelo es Apache 2.0, pero Karmapa8 no declara licencia en su página de dataset, lo que puede afectar a usos comerciales derivados; KhyentseWangpo es ODC-By v1.0 (requiere atribución).
- Dependencia de código externo: `crnn.py` importa `src.config` del código del estudio para la altura de entrada por defecto de 64 px, por lo que la carga requiere ese paquete.
- Sin verificación independiente: las métricas del model-index figuran con `verified: false`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-karmapa8-crnn
- Artículo: https://arxiv.org/abs/2611.21303
- Colección Tibetan OCR: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Código de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo
- Dataset KhyentseWangpo: https://huggingface.co/datasets/BDRC/KhyentseWangpo
- Dataset Karmapa8: https://huggingface.co/datasets/BDRC/Karmapa8
- Paquete `tibetan-wer`: https://pypi.org/project/tibetan-wer/
