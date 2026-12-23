# billingsmoore/easter2-tibetan-ocr-khyentsewangpo-karmapa8

## Resumen

Easter2.0 para OCR tibetano es un modelo de reconocimiento óptico de caracteres a nivel de línea, especializado en texto tibetano impreso (tipografía moderna y xilografía). Lo desarrolla billingsmoore como parte de un estudio comparativo sobre evaluación de OCR tibetano a nivel de sílaba y palabra (arXiv:2611.21303). El modelo sigue la arquitectura Easter2.0 original de Chaudhary y Bali (2022), basada en convoluciones 1D con bloques squeeze-and-excitation y decodificación CTC, reimplementada desde inicialización aleatoria.

Con 6,18 millones de parámetros, es un modelo muy compacto orientado a un caso de uso de bajos recursos: el tibetano (código de idioma `bo`). Se entrena conjuntamente sobre dos corpus del Buddhist Digital Resource Center (BDRC): KhyentseWangpo (texto tipográfico moderno) y Karmapa8 (xilografía), con 34.648 líneas de entrenamiento y 3.852 de test. Su relevancia radica en que ofrece métricas de evaluación rigurosas (CER, SER, BoTok-SWER, BERT-SWER y Gem-SWER) con intervalos de confianza bootstrap, algo poco habitual en OCR de idiomas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D con squeeze-and-excitation y decodificacion CTC (Easter2.0) |
| Parametros totales | 6.183.914 (~6,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen de linea fija a 64x2048 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tibetano (`bo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Easter2.0: una red de convoluciones 1D con bloques squeeze-and-excitation y una cabeza CTC para decodificación greedy. Las imágenes de línea se redimensionan a 64x2048 píxeles. A diferencia de la implementación original de Chaudhary y Bali, esta reimplementación omite el aumento de datos TACo y la pérdida CTC ponderada, de modo que ambos modelos CTC del estudio comparten un único procedimiento de entrenamiento.

El entrenamiento parte de inicialización aleatoria (sin modelo base), con 8.000 pasos, warmup del 12,5 % (1.000 pasos), tasa de aprendizaje de 1e-3, tamaño de lote efectivo de 128 (16 x 8 de acumulación de gradiente) y semilla 42. Los datos provienen de KhyentseWangpo y Karmapa8, cada uno dividido 90/10 agrupado por página de origen para evitar fuga entre entrenamiento y test. El presupuesto de pasos se escala con el número de datasets para mantener constante el número de pasadas por ejemplo. El vocabulario de caracteres se define en `ctc_vocab.json` (carácter a id, con blank = 0).

## Capacidades

- Reconocimiento óptico de caracteres (OCR) a nivel de línea sobre texto tibetano impreso y xilográfico.
- Decodificación CTC greedy sobre imágenes de línea de 64x2048 px.
- Salida de texto tibetano como secuencia de caracteres, evaluable a nivel de carácter (CER), sílaba (SER) y palabra (SWER).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada exclusivamente al tibetano (`bo`).
- No dispone de modo thinking, visión general ni audio; su única modalidad de entrada es imagen de línea de texto.

## Casos de uso

- Digitalización de archivos budistas: el modelo convierte imágenes de líneas de xilografía y tipografía moderna tibetana en texto transcribible, con un CER del 0,94 % en el conjunto de test, lo que lo hace adecuado para proyectos de preservación documental del BDRC.
- Procesamiento por lotes de corpus históricos: al ser un modelo de 6,2 M de parámetros, puede ejecutarse en CPU o GPU modesta para transcribir miles de líneas de colecciones como Karmapa8 sin infraestructura pesada.
- Integración en pipelines de OCR completo: puede combinarse con un detector de líneas previo para segmentar páginas y después reconocer cada línea, usando el script `inference.py` del bundle como referencia de preprocesado.
- Evaluación comparativa de OCR tibetano: el modelo sirve como línea base reproducible en estudios de métricas a nivel de sílaba y palabra, con salidas de test publicadas en `billingsmoore/tibetan-ocr-eval-outputs`.
- Investigación en idiomas de bajos recursos: su procedimiento de entrenamiento documentado (pasos, warmup, lote, semilla) facilita reproducir experimentos y comparar arquitecturas CTC en tibetano.
- Corrección y control de calidad de transcripciones: las métricas SER y SWER permiten detectar líneas con errores de segmentación silábica y priorizar su revisión manual.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test (3.852 líneas), macro-promediados por línea tras eliminar espacios al inicio y al final; intervalos bootstrap del 95 % (10.000 remuestreos) entre corchetes.

| Configuracion | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| Easter2.0 | 0,0094 [0,0072; 0,0125] | 0,0189 [0,0165; 0,0217] | 0,0255 [0,0230; 0,0284] | 0,0522 [0,0484; 0,0563] | 0,1973 [0,1461; 0,2566] |

SER se calcula sobre sílabas delimitadas por tsheg; BoTok-SWER y BERT-SWER son tasas de error a nivel de palabra tras segmentar con botok y con `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER usa segmentación con Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 líneas. Las tasas se calculan con el paquete `tibetan-wer`.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para pesos en precisión completa (6,2 M de parámetros, ~25 MB en fp32), más el coste de procesar imágenes de 64x2048 px.
- GPU recomendadas: cualquier GPU moderna; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU de gama baja es sobrada.
- Cabe en GPU consumer y en CPU: el modelo es lo bastante pequeño para ejecutarse en CPU para procesamiento por lotes.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` en la clase de `easter2.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el modelo no es un LLM).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada. El estudio de referencia (arXiv:2611.21303) compara Easter2.0 con otro modelo CTC bajo el mismo procedimiento de entrenamiento, pero los resultados de ese modelo alternativo no se incluyen en esta ficha.

## Limitaciones y advertencias

- Entrenado exclusivamente en tibetano (`bo`); no reconoce otros idiomas ni escrituras.
- Orientado a texto impreso y xilográfico; el rendimiento en manuscritos no está documentado.
- La evaluación se realiza a nivel de línea sobre imágenes de 64x2048 px; el preprocesado (detección y recorte de líneas) debe hacerse por separado.
- Las métricas declaradas en el model-index tienen `verified: false`, es decir, no están verificadas por un tercero.
- El dataset Karmapa8 no declara licencia en su página, lo que puede afectar a la redistribución o uso comercial de modelos derivados; KhyentseWangpo usa ODC-By v1.0.
- Riesgo de alucinación de caracteres en imágenes de baja calidad o con ruido, no cuantificado en la información disponible.
- La licencia del modelo es Apache 2.0, pero las condiciones de los datos de entrenamiento deben revisarse antes de un uso comercial.
- No es un modelo generativo de lenguaje: no admite prompts de texto ni razonamiento; su única tarea es transcribir imágenes de línea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/easter2-tibetan-ocr-khyentsewangpo-karmapa8
- Paper del estudio: https://arxiv.org/abs/2611.21303
- Paper de Easter2.0: https://arxiv.org/abs/2205.14879
- Salidas de evaluación: https://huggingface.co/datasets/billingsmoore/tibetan-ocr-eval-outputs
- Colección de OCR tibetano: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Bundle de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-bundle
- Dataset KhyentseWangpo: https://huggingface.co/datasets/BDRC/KhyentseWangpo
- Dataset Karmapa8: https://huggingface.co/datasets/BDRC/Karmapa8
- Paquete `tibetan-wer`: https://pypi.org/project/tibetan-wer/
