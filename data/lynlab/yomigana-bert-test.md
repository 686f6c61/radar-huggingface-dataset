# LynLab/yomigana-bert-test

## Resumen

yomigana-bert-test es un modelo de clasificación de tokens (token classification) desarrollado por LynLab para la desambiguación de lecturas en japonés de palabras homógrafas heterónimas, es decir, términos que comparten escritura pero cambian de pronunciación según el contexto. El modelo está pensado como preprocesamiento para sistemas de síntesis de voz (TTS), donde asignar la lectura correcta a cada token es un paso previo imprescindible para generar audio inteligible.

Se trata de un modelo de prueba (test model) de la serie "LynLab test01", construido sobre el checkpoint `tohoku-nlp/bert-base-japanese-v3` y afinado para predecir la lectura correcta de 20 palabras con 40 lecturas posibles. El autor indica explícitamente que se entrenó con datos generados por plantillas y se evaluó con plantillas no vistas, por lo que su función es la validación de la tubería de datos y entrenamiento, no un uso en producción.

Con 110.648.105 parámetros y un tamaño de repositorio de 0,4 GB, es un BERT base de dominio japonés con licencia Apache 2.0. Su relevancia actual es acotada: sirve como referencia metodológica para pipelines de yomigana (asignación de lectura) en TTS y como punto de comparación frente a baselines clásicos como pykakasi y MeCab con UniDic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), base japonesa `tohoku-nlp/bert-base-japanese-v3` |
| Parametros totales | 110.648.105 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 segun checkpoint) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT base japonés (12 capas, 768 dimensiones ocultas, ~110 M de parámetros) adaptado a clasificación de tokens. La tarea consiste en predecir, para cada token de una palabra homógrafa, la lectura correcta entre las 40 lecturas asociadas a las 20 palabras objetivo. La cabeza de clasificación se entrena sobre las representaciones contextuales del encoder, de modo que la decisión depende del contexto sintáctico y semántico de la oración.

El entrenamiento se realizó con datos generados a partir de plantillas, y la evaluación se hizo con plantillas no vistas (template-held-out, n=90). El autor no proporciona el número de tokens de entrenamiento, la composición del corpus ni si hubo ajuste por RLHF o DPO; tampoco detalla hiperparámetros de entrenamiento. La innovación principal no está en la arquitectura, sino en el enfoque de evaluación por plantillas retenidas para medir generalización fuera de la distribución de entrenamiento.

## Capacidades

- Clasificación de tokens para desambiguación de lecturas (yomigana) en japonés.
- Predicción de lectura contextual para 20 palabras homógrafas con 40 lecturas posibles.
- Preprocesamiento para pipelines de TTS: convierte texto japonés en lecturas correctas antes de la síntesis.
- Procesamiento de texto japonés a nivel de token con contexto oracional.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al japonés.

## Casos de uso

- Preprocesamiento de TTS en japonés: el modelo asigna la lectura correcta a palabras homógrafas antes de enviar el texto al sintetizador, lo que evita pronunciaciones erróneas en nombres propios y términos ambiguos.
- Validación de pipelines de datos: al ser un modelo de prueba con evaluación por plantillas retenidas, sirve para verificar que la tubería de generación de datos y etiquetado funciona antes de entrenar la versión de producción.
- Comparación de baselines: permite contrastar el enfoque de token classification contextual frente a pykakasi (0,444) y MeCab con UniDic (0,522) en la misma tarea y conjunto de evaluación.
- Investigación en procesamiento morfológico japonés: útil para estudiar cómo un BERT japonés representa el contexto necesario para resolver homógrafos heterónimos.
- Prototipado de sistemas de lectura asistida: integrable en herramientas que convierten texto japonés a yomigana para estudiantes o lectores con dificultades.
- Generación de datasets etiquetados: el modelo puede usarse para preetiquetar corpus de texto japonés con lecturas, que luego se revisan manualmente antes de entrenar la versión final.
- Evaluación de robustez ante plantillas: su diseño held-out permite medir la degradación del rendimiento cuando el texto de entrada se aleja de los patrones de entrenamiento.

## Benchmarks y rendimiento

Evaluación template-held-out con n=90, según la model card:

| Modelo | Precisión |
|---|---|
| yomigana-bert-test | 0,767 |
| MeCab (UniDic) baseline | 0,522 |
| pykakasi baseline | 0,444 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp32 y menos de 0,5 GB en fp16, dado el tamaño de 110 M de parámetros.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060 o superior es más que suficiente. Para lotes grandes, A100 o H100 no aportan ventaja significativa por el reducido tamaño del modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3050, RTX 4090, etc.) e incluso en CPU para inferencia de baja concurrencia.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime, TorchScript; también es compatible con endpoints de Hugging Face (tag `endpoints_compatible`). No se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI para esta tarea de token classification.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LynLab/yomigana-bert-test | 110,6 M | no disponible | Token classification (yomigana) | Apache 2.0 | Hugging Face |
| tohoku-nlp/bert-base-japanese-v3 | ~110 M | no disponible | Modelo base japonés (MLM) | Apache 2.0 | Hugging Face |
| pykakasi (baseline) | no aplica (reglas) | no aplica | Transliteración y lectura | GPL | Librería |
| MeCab + UniDic (baseline) | no aplica (analizador morfológico) | no aplica | Análisis morfológico | BSD / varias | Librería |

La comparación directa solo es posible frente a los baselines incluidos en la model card, donde el modelo supera a MeCab (0,522) y pykakasi (0,444) con 0,767 en el conjunto template-held-out. No se dispone de comparación con otros modelos neuronales de yomigana en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de prueba (test model): el propio autor indica que la versión de producción se entrenará con datos reales y se publicará por separado.
- Entrenado con datos generados por plantillas: la generalización a texto real no está garantizada y el rendimiento podría degradarse fuera de los patrones de plantilla.
- Evaluación limitada: n=90 y solo 20 palabras con 40 lecturas; no cubre el conjunto de homógrafos del japonés.
- Solo japonés: no admite otros idiomas.
- Riesgo de alucinación de lectura: puede asignar una lectura plausible pero incorrecta en contextos ambiguos o poco representados.
- Sesgos: no se documentan sesgos específicos, pero al derivar de un BERT japonés base puede heredar sesgos del corpus de preentrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo de prueba no se recomienda su despliegue en producción sin validación adicional.
- No apto para generación de texto, razonamiento, código ni tareas conversacionales.

## Enlaces

- Hugging Face: https://huggingface.co/LynLab/yomigana-bert-test
- Modelo base: https://huggingface.co/tohoku-nlp/bert-base-japanese-v3
- pykakasi (baseline): https://github.com/rspeer/pykakasi
- MeCab (baseline): https://taku910.github.io/mecab/
- UniDic: https://unidic.ninjal.ac.jp/
