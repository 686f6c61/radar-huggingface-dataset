# billingsmoore/crnn-tibetan-ocr-khyentsewangpo-karmapa8

## Resumen

El modelo `billingsmoore/crnn-tibetan-ocr-khyentsewangpo-karmapa8` es un reconocedor óptico de caracteres (OCR) a nivel de línea para texto tibetano impreso, tanto tipográfico moderno como xilográfico. Lo desarrolla Jacob Moore (usuario `billingsmoore`) en el marco de un estudio académico sobre evaluación de OCR tibetano a nivel de sílaba y palabra, publicado en arXiv. Es un modelo compacto de 8,8 millones de parámetros basado en la arquitectura CRNN clásica (CNN + BiLSTM con decodificación CTC), entrenado desde inicialización aleatoria.

Su relevancia radica en que el tibetano es un idioma de bajos recursos con poca disponibilidad de modelos OCR públicos, y este checkpoint ofrece una línea base reproducible y de código abierto (licencia Apache 2.0) entrenada sobre dos corpus del Buddhist Digital Resource Center (BDRC). El modelo procesa imágenes de línea redimensionadas a 64×2048 píxeles y reporta un CER de 0,0096 en el conjunto de test conjunto de KhyentseWangpo y Karmapa8.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + BiLSTM) con CTC; altura de entrada de 64 px |
| Parámetros totales | 8.777.610 (≈8,8 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a texto; entrada de 64×2048 px) |
| Tipos de cuantización | No disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | Tibetano (`bo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (state_dict de PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CRNN de Shi et al. (2017): una red convolucional que extrae características de la imagen de línea, seguida de una BiLSTM y una capa de salida con pérdida CTC para decodificación greedy. La única modificación respecto a la arquitectura publicada es la altura de entrada de 64 px en lugar de 32 px, necesaria porque las sílabas tibetanas pueden apilar hasta cuatro componentes glíficos en vertical.

Se entrenó desde inicialización aleatoria, sin modelo base, durante 8.000 pasos con warmup del 12,5 % (1.000 pasos), tasa de aprendizaje 1e-3, tamaño de lote efectivo de 128 (16 × 8 de acumulación de gradientes) y semilla 42. Los datos combinan KhyentseWangpo (tipografía moderna) y Karmapa8 (impresión xilográfica), ambos del BDRC, con particiones 90/10 agrupadas por página de origen para evitar fuga entre train y test: 34.648 líneas de entrenamiento y 3.852 de test. El presupuesto de pasos se escala con el número de datasets para mantener constante el número de pasadas por ejemplo.

## Capacidades

- Reconocimiento de texto tibetano a nivel de línea en imágenes de entrada (pipeline `image-to-text`).
- Manejo de texto tipográfico moderno y de impresión xilográfica, gracias al entrenamiento conjunto sobre ambos dominios.
- Soporte de sílabas apiladas verticalmente (hasta cuatro componentes) mediante la altura de entrada ampliada a 64 px.
- Decodificación greedy CTC a partir del vocabulario `ctc_vocab.json` (carácter → id, blank = 0).
- No dispone de tool calling, modo de razonamiento, capacidades multimodales más allá de imagen a texto, ni soporte multilingüe fuera del tibetano.

## Casos de uso

- Digitalización de fondos bibliográficos tibetanos: el modelo convierte imágenes de líneas escaneadas de textos del BDRC en transcripciones, con un CER por debajo del 1 % en el dominio de entrenamiento, lo que reduce el coste de catalogación manual de colecciones.
- Procesamiento de textos xilográficos históricos: al haberse entrenado sobre Karmapa8 (impresión xilográfica), es adecuado para digitalizar ediciones antiguas con irregularidades de tinta y trazo que los OCR genéricos no cubren.
- Evaluación comparativa de OCR tibetano: el checkpoint forma parte de un estudio con métricas a nivel de sílaba (SER) y palabra (BoTok-SWER, BERT-SWER), por lo que sirve como línea base reproducible para nuevos modelos.
- Integración en pipelines de investigación en humanidades digitales: los scripts de inferencia públicos (`inference.py`) permiten aplicar el preprocesado del paper y la decodificación greedy sobre lotes de líneas segmentadas.
- Segmentación y anotación asistida de corpus: las salidas del modelo pueden alimentar herramientas de segmentación (botok, BERT tibetano) para construir corpus etiquetados a nivel de palabra.
- Despliegue en entornos con recursos limitados: con 8,8 M de parámetros y un repositorio de 0,1 GB, el modelo puede ejecutarse en CPU o en GPU de consumo para tareas de digitalización por lotes sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el test conjunto KhyentseWangpo + Karmapa8 (3.852 líneas), con intervalos bootstrap del 95 % entre corchetes:

| Configuración | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| CRNN | 0,0096 [0,0074, 0,0126] | 0,0226 [0,0199, 0,0260] | 0,0308 [0,0277, 0,0348] | 0,0722 [0,0679, 0,0769] | 0,2099 [0,1580, 0,2694] |

Las métricas están macro-promediadas por línea tras eliminar espacios iniciales y finales. SER se calcula sobre sílabas delimitadas por tsheg; BoTok-SWER y BERT-SWER son tasas de error a nivel de palabra tras segmentación con botok y `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER usa segmentación de Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 líneas. Los cálculos se realizaron con el paquete `tibetan-wer`.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión de entrenamiento, dado el tamaño de 8,8 M de parámetros; no se han publicado mediciones específicas.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requieren A100 ni H100. Una RTX 4090 o incluso GPU de gama baja ejecutan el modelo sin cuello de botella.
- Cabe en GPU de consumo y en CPU: el modelo puede ejecutarse en CPU para procesamiento por lotes, aunque no hay latencias publicadas.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` en la clase de `crnn.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos OCR tibetanos concretos. El estudio asociado evalúa el CRNN frente a otras configuraciones del mismo trabajo, pero no se detallan en la información proporcionada.

| Modelo | Parámetros | Contexto | Rendimiento (CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRNN tibetano (este modelo) | 8,8 M | No aplica | 0,0096 | Apache 2.0 | Hugging Face |
| Alternativas OCR tibetanas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con datos del BDRC (KhyentseWangpo y Karmapa8); su rendimiento fuera de esos dominios tipográficos y xilográficos no está verificado.
- Solo reconoce tibetano (`bo`); no soporta otros idiomas ni escrituras.
- Requiere segmentación previa en líneas: es un modelo de OCR a nivel de línea, no de página completa.
- El dataset Karmapa8 no declara licencia en su página, lo que puede afectar a la redistribución o al uso comercial de derivados entrenados con él, pese a que el modelo se publica bajo Apache 2.0.
- Riesgo de alucinación en caracteres poco representados o en imágenes de baja calidad; no se han publicado análisis de errores por tipo de glifo.
- Dependencia de código externo: `crnn.py` importa `src.config` del código del estudio para la altura de entrada por defecto de 64, por lo que la carga requiere el bundle de entrenamiento.
- No dispone de cuantizaciones publicadas ni de integración con frameworks de servicio estándar (vLLM, TGI), lo que limita su despliegue en producción sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/crnn-tibetan-ocr-khyentsewangpo-karmapa8
- Paper: https://arxiv.org/abs/2611.21303
- Salidas de evaluación: https://huggingface.co/datasets/billingsmoore/tibetan-ocr-eval-outputs
- Colección de OCR tibetano: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Código de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-bundle
- Dataset KhyentseWangpo: https://huggingface.co/datasets/BDRC/KhyentseWangpo
- Dataset Karmapa8: https://huggingface.co/datasets/BDRC/Karmapa8
- Paquete `tibetan-wer`: https://pypi.org/project/tibetan-wer/
