# farefaine/qal-small

## Resumen

Qal small es un modelo de lenguaje de tipo GPT entrenado desde cero específicamente para el tigriña (ti), una lengua semítica etíope de bajos recursos. Lo desarrolla el autor independiente farefaine como parte de la serie "Building Qal", que entrena cinco tamanos distintos con los mismos datos, tokenizer y receta para permitir comparaciones controladas. Esta es la variante *small*, con 13,4 millones de parámetros.

El modelo resuelve el problema de la escasez de modelos nativos para lenguas de bajos recursos: en lugar de adaptar un modelo multilingue grande, se entrena un transformer pequeño y monolingue sobre un corpus de aproximadamente 79 millones de tokens por época, mayoritariamente texto periodístico. La arquitectura es un transformer decoder-only de 4 capas, 6 cabezas de atención y dimensión de embedding 384, con embeddings posicionales absolutos aprendidos y un vocabulario BPE de 8.192 tokens.

Es relevante ahora como referencia reproducible de entrenamiento desde cero para lenguas de bajos recursos: el código está publicado, el dataset es abierto y los resultados de validación y test están documentados (perplejidad 32,5 y 32,9). No obstante, su contexto de 128 tokens y su falta de ajuste por instrucciones lo sitúan como una pieza de investigación más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT |
| Parametros totales | 13.434.624 (13,4M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | tigriña (ti) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (libreria pytorch) |
| Capas | 4 |
| Cabezas de atencion | 6 |
| Dimension de embedding | 384 |
| Vocabulario | 8.192 (BPE) |
| Embeddings posicionales | absolutos aprendidos |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only convencional con 4 capas, 6 cabezas de atención, dimensión oculta de 384 y embeddings posicionales absolutos aprendidos. Usa un tokenizer BPE con vocabulario de 8.192 tokens entrenado sobre el corpus tigriña. No incorpora innovaciones como atención lineal, decodificación especulativa ni mezcla de expertos: es una implementación canónica y minimalista pensada para reproducibilidad.

El entrenamiento se realizó durante 30 épocas (96.420 pasos) sobre una versión limpiada del dataset `farefaine/tigrinya-pretraining`, con aproximadamente 79 millones de tokens por época. Se usó batch de 192 secuencias de 128 tokens, optimizador AdamW (betas 0,9 y 0,99), weight decay 0,1, dropout 0,1, precisión mixta BF16 y una única GPU. El schedule de learning rate es warmup-stable-decay con pico de 0,003, manteniendo la tasa durante el 80% del entrenamiento y decayendo después. No se documenta RLHF, DPO ni ajuste por instrucciones. Las fuentes de datos son TLMD, el corpus de SeReT Foundation y TiQuAD.

## Capacidades

- Generación de texto autoregresivo en tigriña, con salida fluida a nivel de forma pero no fiable a nivel de contenido factual.
- Modelado de lenguaje puro: no ha sido ajustado para seguir instrucciones ni para formatos de diálogo.
- Sin soporte de tool calling ni function calling.
- Sin capacidades de agente ni razonamiento multi-paso.
- Sin capacidades de visión, audio ni modo de razonamiento extendido.
- Monolingue: solo tigriña; no traduce ni responde en otros idiomas.
- Capacidad de completar texto y continuar secuencias cortas dentro de la ventana de 128 tokens.

## Casos de uso

- Investigación en lenguas de bajos recursos: sirve como línea base reproducible para comparar recetas de entrenamiento, tokenizers y tamanos dentro de la serie Qal, ya que los cinco modelos comparten datos y configuración.
- Evaluación de tokenizers para tigriña: permite medir la eficiencia de un vocabulario BPE de 8.192 tokens sobre texto real y comparar con alternativas multilingues.
- Generación de datos sintéticos de texto tigriña para aumentación: puede producir continuaciones cortas que, filtradas y revisadas, alimenten corpus de mayor tamano.
- Estudio de dinámicas de entrenamiento a pequena escala: su tamano permite reproducir el entrenamiento completo en una sola GPU y analizar curvas de pérdida, warmup-stable-decay y efectos del dropout.
- Pruebas de infraestructura de despliegue: por su tamano (0,1 GB) es útil para validar pipelines de inferencia, serialización safetensors y carga con la clase GPT del repositorio antes de escalar a modelos mayores.
- Ensenanza y divulgación: ejemplo didáctico completo de un transformer GPT entrenado desde cero, con código, datos y métricas publicadas.
- Prototipado de correctores o completadores de texto muy acotados: con contexto de 128 tokens y supervisión humana, puede asistir en tareas de continuación de frases en dominios periodísticos similares a los de entrenamiento.

## Benchmarks y rendimiento

| Split | Loss | Perplexity |
|---|---|---|
| Validación | 3,481 | 32,5 |
| Test | 3,492 | 32,9 |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: inferior a 1 GB en FP32 (13,4M parámetros equivalen a unos 54 MB de pesos); en BF16, unos 27 MB. La memoria real vendrá dominada por el runtime de PyTorch.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo se entrenó en una única GPU y la inferencia cabe en tarjetas integradas o incluso en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1650, etc.) y en CPU sin problema.
- Opciones de despliegue: la vía documentada es PyTorch con la clase `GPT` del repositorio de GitHub y el tokenizer de Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles en la información proporcionada; a este tamano se espera latencia de milisegundos por token en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qal small | 13,4M | 128 | tigriña | CC BY-SA 4.0 | Hugging Face + GitHub |
| Qal (otras tallas de la serie) | no disponible | no disponible | tigriña | no disponible | mismas fuentes, datos no publicados en esta ficha |
| Modelos multilingues grandes (p. ej. familia tipo GPT multilingue) | cientos de millones a miles de millones | miles de tokens | decenas de idiomas | variable | amplia |

La serie Qal entrena cinco tamanos con la misma receta, lo que la convierte en su comparador natural, pero los datos de las otras tallas no están disponibles en la información proporcionada. Frente a modelos multilingues grandes, Qal small ofrece un vocabulario y tokenizer nativos para tigriña a costa de un contexto muy corto y sin ajuste por instrucciones.

## Limitaciones y advertencias

- Modelo pequeño entrenado con unos 79M tokens por época y mayoritariamente texto periodístico: produce tigriña de apariencia fluida pero no es fiable para datos factuales.
- No ha sido ajustado por instrucciones: no responde a comandos, no mantiene diálogos y no sigue formatos.
- Contexto de solo 128 tokens, insuficiente para documentos, conversaciones multi-turno o razonamiento de cadena larga.
- Monolingue: no comprende ni genera otros idiomas.
- Hereda los sesgos de sus fuentes (TLMD, corpus de SeReT Foundation y TiQuAD), incluyendo posibles sesgos de género, políticos y geográficos.
- Riesgo alto de alucinación en cualquier consulta factual.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- Sin garantías de soporte, mantenimiento ni actualizaciones por parte del autor.
- No hay pesos cuantizados publicados, por lo que el despliegue requiere PyTorch y el código del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/farefaine/qal-small
- Repositorio de código: https://github.com/farefaine/qal
- Serie "Building Qal": https://farefaine.substack.com
- Dataset de preentrenamiento: https://huggingface.co/datasets/farefaine/tigrinya-pretraining
- TLMD (Gaim, Yang & Park, 2021): https://zenodo.org/records/5139094
- Tigrinya NLP Corpus (SeReT Foundation): https://github.com/TigrinyaNLP/corpus
- TiQuAD (Gaim, Yang, Park & Park, 2023): https://github.com/fgaim/TiQuAD
