# billingsmoore/crnn-tibetan-ocr-all4

## Resumen

CRNN para OCR de líneas de texto tibetano (impreso y manuscrito), desarrollado por Jacob Moore y Paula Lauren en el marco de un estudio sobre evaluación de OCR tibetano a nivel de sílaba y palabra. El modelo emplea la arquitectura CRNN clásica (CNN + BiLSTM + CTC) entrenada desde inicialización aleatoria, con una modificación clave: la altura de entrada se eleva a 64 px (frente a los 32 px del diseño original) porque las pilas tibetanas pueden acumular hasta cuatro componentes glifos en vertical.

Con 8,8 millones de parámetros y un tamaño de repositorio de 0,1 GB, es un modelo muy ligero orientado a un idioma de bajos recursos. Se entrena conjuntamente sobre cuatro corpus que cubren tipografía moderna, impresión xilográfica y escritura cursiva y semicursiva, lo que le permite generalizar entre estilos de escritura tibetana. Su relevancia radica en que ofrece una línea base reproducible y de código abierto (Apache 2.0) para digitalización de textos tibetanos, un dominio con escasez de herramientas OCR de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + BiLSTM + CTC, Shi et al. 2017) |
| Parametros totales | 8.799.669 (~8,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen de 64x2048 px por línea; sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Tibetano (bo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), más `ctc_vocab.json`, `crnn.py`, `meta.json`, `history.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CRNN publicada por Shi et al. (2017), compuesta por una red convolucional para extracción de características visuales, una BiLSTM para modelado secuencial y una cabeza CTC para decodificación sin alineamiento. La única desviación respecto al diseño original es la altura de entrada de 64 px en lugar de 32 px, necesaria para representar correctamente las pilas verticales de hasta cuatro componentes glifos del tibetano. Las imágenes de línea se redimensionan a 64x2048 px. El entrenamiento parte de inicialización aleatoria, sin modelo base preentrenado.

El entrenamiento se realiza conjuntamente sobre cuatro datasets: KhyentseWangpo (tipografía moderna), Karmapa8 (impresión xilográfica), Drutsa (escritura cursiva) y Betsug (escritura semicursiva). Cada dataset se divide 90/10 agrupado por página fuente, de modo que ninguna página aporta líneas a ambos splits; el conjunto resultante es de 89.249 líneas de entrenamiento y 9.929 de test. El presupuesto de pasos se escala con el número de datasets para mantener aproximadamente constante el número de pasadas sobre cada ejemplo. Hiperparámetros: 16.000 pasos, warmup del 12,5 % (2.000 pasos), learning rate 1e-3, batch efectivo de 128 (16 x 8 de acumulación de gradientes), semilla 42.

## Capacidades

- Reconocimiento óptico de caracteres a nivel de línea para texto tibetano impreso y manuscrito.
- Generalización entre cuatro estilos de escritura: tipografía moderna, xilografía, cursiva y semicursiva.
- Decodificación CTC voraz (greedy) sin necesidad de alineamiento previo.
- Procesamiento de imágenes de línea de 64x2048 px.
- Salida de texto plano en tibetano (bo) a nivel de carácter.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.
- Capacidad multilingüe limitada exclusivamente al tibetano.

## Casos de uso

- Digitalización de canon budista tibetano: el modelo convierte líneas escaneadas de ediciones xilográficas (como Karmapa8) en texto transcribible, aprovechando su entrenamiento específico en impresión xilográfica.
- Procesamiento de manuscritos cursivos: para archivos históricos en escritura Drutsa o Betsug, el modelo ofrece reconocimiento de línea entrenado en esos estilos, algo poco común en herramientas OCR genéricas.
- Construcción de corpus de investigación: permite generar transcripciones a escala de colecciones tibetanas para estudios lingüísticos o filológicos, con un modelo ligero y de licencia permisiva.
- Integración en pipelines de digitalización de bibliotecas: al pesar 0,1 GB y requerir pocos recursos, puede desplegarse en servidores modestos o incluso en CPU para procesamiento por lotes.
- Línea base para evaluación de OCR tibetano: el modelo sirve como referencia reproducible para comparar nuevos sistemas, dado que el paper define métricas a nivel de sílaba (SER) y palabra (SWER).
- Preprocesado para motores de búsqueda en colecciones tibetanas: las transcripciones generadas pueden indexarse para búsqueda textual sobre fondos digitalizados.
- Anotación asistida de datasets: el modelo puede preetiquetar líneas para que revisores humanos corrijan, acelerando la creación de nuevos corpus.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test conjunto (9.929 líneas), macro-promediados por línea tras eliminar espacios iniciales y finales; intervalos bootstrap del 95 % (10.000 remuestreos) entre corchetes. SER se calcula sobre sílabas delimitadas por tsheg; BoTok-SWER y BERT-SWER son tasas de error a nivel de palabra tras segmentación con botok y `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER usa segmentación de Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 líneas.

| Configuracion | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| CRNN | 0,0224 [0,0212, 0,0240] | 0,0368 [0,0351, 0,0387] | 0,0520 [0,0499, 0,0543] | 0,1080 [0,1047, 0,1115] | 0,3058 [0,2560, 0,3593] |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 8,8 M de parámetros en fp32 el modelo ocupa aproximadamente 35 MB, más el coste de activaciones de la CNN/BiLSTM sobre imágenes de 64x2048 px (del orden de cientos de MB a 1-2 GB según batch).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también funciona en GPU de datacenter (A100, H100) aunque está sobredimensionada para ellas.
- Cabe en GPU consumer y en CPU: el tamaño del repositorio (0,1 GB) y el número de parámetros permiten inferencia en CPU para procesamiento por lotes.
- Opciones de despliegue: carga directa con PyTorch (`safetensors.torch.load_file` sobre la clase de `crnn.py`) y script de inferencia `inference.py` del bundle de entrenamiento. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado en la información disponible datos de modelos comparables de OCR tibetano con los que contrastar parámetros, contexto, rendimiento o licencia. El paper de referencia (arXiv:2611.21303) evalúa configuraciones de OCR tibetano, pero sus resultados para otros sistemas no se incluyen en la model card.

| Modelo | Parametros | Contexto | CER (all4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| crnn-tibetan-ocr-all4 | 8,8 M | No aplica (imagen 64x2048) | 0,0224 | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Ámbito restringido al tibetano (bo); no reconoce otros idiomas ni escrituras.
- Entrada limitada a líneas de imagen de 64x2048 px; no procesa páginas completas ni layout complejo sin segmentación previa.
- Riesgo de error en caracteres poco frecuentes o en estilos de escritura no representados en los cuatro corpus de entrenamiento.
- El dataset Karmapa8 no declara licencia en su página, lo que puede afectar a la redistribución de derivados entrenados sobre él pese a la licencia Apache 2.0 del modelo.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index.
- El modelo requiere importar `src.config` del código del estudio para la altura de entrada por defecto de 64 px, lo que añade una dependencia externa al despliegue.
- Sin cuantizaciones publicadas ni soporte documentado en runtimes de inferencia estándar (vLLM, llama.cpp, Ollama), la integración requiere código PyTorch propio.
- El modelo no es un modelo de lenguaje: no genera texto libre, no razona ni soporta diálogo; su única salida es la transcripción de la imagen de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/crnn-tibetan-ocr-all4
- Paper: https://arxiv.org/abs/2611.21303
- Salidas de evaluación: https://huggingface.co/datasets/billingsmoore/tibetan-ocr-eval-outputs
- Colección de checkpoints OCR tibetano: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Código de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-bundle
- Dataset KhyentseWangpo: https://huggingface.co/datasets/BDRC/KhyentseWangpo
- Dataset Karmapa8: https://huggingface.co/datasets/BDRC/Karmapa8
- Dataset OCR-Drutsa: https://huggingface.co/datasets/openpecha/OCR-Drutsa
- Dataset OCR-Betsug: https://huggingface.co/datasets/openpecha/OCR-Betsug
- Paquete `tibetan-wer`: https://pypi.org/project/tibetan-wer/
