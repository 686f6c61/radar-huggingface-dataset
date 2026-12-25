# billingsmoore/tibetan-ocr-khyentsewangpo-karmapa8-easter2

## Resumen

`tibetan-ocr-khyentsewangpo-karmapa8-easter2` es un modelo de reconocimiento óptico de caracteres (OCR) a nivel de línea para tibetano impreso, publicado por el usuario de Hugging Face billingsmoore. Implementa la arquitectura Easter2.0 (convoluciones 1D con bloques squeeze-and-excitation y decodificación CTC) entrenada desde inicialización aleatoria sobre dos corpus del Buddhist Digital Resource Center: KhyentseWangpo (texto tipográfico moderno) y Karmapa8 (impresión xilográfica).

El modelo resuelve un problema concreto de las colecciones digitales de literatura tibetana: transcribir líneas escaneadas de calidad heterogénea con un modelo pequeño (6,2 millones de parámetros) que puede ejecutarse en hardware modesto. Pertenece a un estudio comparativo sobre evaluación de OCR tibetano a nivel de sílaba y palabra (arXiv:2611.21303), y se publica junto a un conjunto de salidas de evaluación y un paquete de código de entrenamiento e inferencia.

Su relevancia radica en que combina un tamaño reducido con métricas de error muy bajas en el conjunto de prueba conjunto (CER de 0,0094 y SER de 0,0189), lo que lo convierte en una referencia práctica para digitalización masiva de fondos tibetanos con recursos computacionales limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Easter2.0: red convolucional 1D con squeeze-and-excitation y cabeza CTC |
| Parámetros totales | 6.183.914 (6,2 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen de línea fijada en 64x2048 px) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Tibetano (código `bo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), con `ctc_vocab.json` para el vocabulario de caracteres |

## Arquitectura y entrenamiento

El modelo sigue Easter2.0, una arquitectura de convoluciones 1D con bloques squeeze-and-excitation y salida CTC (Chaudhary y Bali, 2022, arXiv:2205.14879), entrenada desde inicialización aleatoria sin modelo base. La implementación omite el aumento de datos TACo y la pérdida CTC ponderada del trabajo original, de modo que comparte procedimiento de entrenamiento con otros modelos CTC del mismo estudio. Las imágenes de línea se redimensionan a 64x2048 píxeles.

El entrenamiento es conjunto sobre KhyentseWangpo (tipografía moderna) y Karmapa8 (xilografía), con una partición 90/10 agrupada por página de origen para evitar fuga de líneas entre entrenamiento y prueba. El conjunto resultante tiene 34.648 líneas de entrenamiento y 3.852 de prueba. Se ejecutaron 8.000 pasos con calentamiento del 12,5 % (1.000 pasos), tasa de aprendizaje de 1e-3, tamaño de lote efectivo de 128 (16 x 8 de acumulación de gradiente) y semilla 42. El presupuesto de pasos se escala con el número de conjuntos para mantener aproximadamente constante el número de pasadas sobre cada ejemplo.

## Capacidades

- Reconocimiento de texto tibetano a nivel de línea en imágenes de texto tipográfico y xilográfico.
- Decodificación CTC voraz (greedy) sobre la salida del modelo, tal como se describe en el script de inferencia del paquete asociado.
- Salida de texto plano en tibetano (`bo`) con vocabulario de caracteres definido en `ctc_vocab.json` (identificador 0 reservado para el token blank).
- Evaluación integrada mediante el paquete `tibetan-wer`, con métricas a nivel de carácter (CER), sílaba (SER) y palabra tras segmentación con botok, BERT tibetano o Gemini 2.5 Flash Lite.
- Inferencia en CPU o GPU sin dependencias de frameworks de servidor: los pesos se cargan con `safetensors.torch.load_file` en la clase definida en `easter2.py`.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.

## Casos de uso

- Digitalización masiva de fondos tibetanos: el modelo transcribe líneas de colecciones BDRC con un CER inferior al 1 % en el conjunto de prueba, lo que permite procesar lotes grandes de escaneos en hardware modesto.
- Procesamiento de texto xilográfico histórico: al haberse entrenado también con Karmapa8, cubre impresiones de bloque de madera además de tipografía moderna, un caso habitual en archivos budélicos.
- Construcción de corpus para investigación filológica: la salida CTC y las métricas a nivel de sílaba (SER de 0,0189) facilitan la generación de transcripciones alineadas con el original para estudios de prosodia y métrica.
- Integración en pipelines de OCR de bajo coste: con 6,2 M de parámetros y pesos safetensors, puede ejecutarse en CPU junto a un detector de líneas en servidores sin GPU.
- Evaluación comparativa de OCR tibetano: el modelo forma parte de un estudio con salidas de prueba publicadas y código de inferencia, útil como línea base reproducible para nuevos modelos.
- Preprocesado para búsqueda y recuperación documental: transcribir líneas permite indexar textos tibetanos en motores de búsqueda o sistemas de gestión documental.
- Verificación asistida de transcripciones: comparar la salida del modelo con transcripciones humanas mediante el paquete `tibetan-wer` para localizar discrepancias a nivel de sílaba o palabra.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de prueba KhyentseWangpo + Karmapa8 (impresión conjunta), 3.852 líneas, macro-promediados tras eliminar espacios iniciales y finales, con intervalos de confianza bootstrap del 95 % (10.000 remuestreos) entre corchetes. SER se calcula sobre sílabas delimitadas por tsheg; BoTok-SWER y BERT-SWER son tasas de error a nivel de palabra tras segmentación con botok y con `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER usa segmentación de Gemini 2.5 Flash Lite en un subconjunto aleatorio de 500 líneas.

| Configuración | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| Easter2.0 | 0,0094 [0,0072; 0,0125] | 0,0189 [0,0165; 0,0217] | 0,0255 [0,0230; 0,0284] | 0,0522 [0,0484; 0,0563] | 0,1973 [0,1461; 0,2566] |

No se han publicado en la información disponible resultados de benchmarks comparativos con otros modelos de la misma categoría.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 6,2 M de parámetros en precisión de 32 bits el peso ronda los 25 MB, muy por debajo de cualquier GPU de consumo.
- GPU recomendadas: no disponibles; el tamaño del modelo permite inferencia en CPU y en tarjetas de consumo de gama baja.
- Cabe en GPU de consumo: sí, por el tamaño reducido de los pesos; el requerimiento real vendrá de la carga de imágenes de 64x2048 píxeles.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` y la clase de `easter2.py`; el script de inferencia de línea está en el paquete `billingsmoore/tibetan-ocr-khyentsewangpo-bundle`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento en el conjunto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tibetan-ocr-khyentsewangpo-karmapa8-easter2` | 6,2 M | Línea de 64x2048 px | CER 0,0094; SER 0,0189; BoTok-SWER 0,0255 | Apache 2.0 | Hugging Face |
| Otros modelos CTC del estudio (no especificados) | No disponible | No disponible | No disponible en la información proporcionada | No disponible | Colección `billingsmoore/tibetan-ocr` |
| OCR generalista multilingüe (no se indica modelo concreto) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos publicados en la información proporcionada para modelos alternativos de OCR tibetano.

## Limitaciones y advertencias

- Entrenado únicamente en tibetano (`bo`) y en dos corpus concretos; el rendimiento fuera de dominios tipográficos o xilográficos similares no está evaluado.
- Las métricas declaradas proceden del propio autor y están marcadas como no verificadas (`verified: false` en el model-index).
- La métrica Gem-SWER se calcula sobre un subconjunto de 500 líneas y presenta un intervalo amplio (0,1461 a 0,2566), por lo que la comparación con segmentación por LLM debe interpretarse con cautela.
- El conjunto Karmapa8 no declara licencia en su página de Hugging Face, mientras que KhyentseWangpo usa ODC-By v1.0; conviene revisar las condiciones de los datos de entrenamiento antes de un uso comercial del modelo.
- No se documenta soporte de cuantización ni formatos GGUF, lo que limita el despliegue en herramientas estándar de inferencia local.
- La carga del modelo requiere importar `src.config` del código del estudio para la altura de entrada por defecto de 64, según la descripción de `easter2.py`.
- Riesgo de alucinación no cuantificado en la documentación disponible; en OCR, los errores de segmentación de línea o de preprocesado pueden propagarse a la salida CTC.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-karmapa8-easter2
- Colección de OCR tibetano: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Código de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-bundle
- Salidas de evaluación: https://huggingface.co/datasets/billingsmoore/tibetan-ocr-eval-outputs
- Dataset KhyentseWangpo: https://huggingface.co/datasets/BDRC/KhyentseWangpo
- Dataset Karmapa8: https://huggingface.co/datasets/BDRC/Karmapa8
- Artículo sobre evaluación de OCR tibetano: https://arxiv.org/abs/2611.21303
- Artículo de Easter2.0: https://arxiv.org/abs/2205.14879
- Paquete `tibetan-wer`: https://pypi.org/project/tibetan-wer/
