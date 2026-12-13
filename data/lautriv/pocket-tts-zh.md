# Lautriv/pocket-tts-zh

## Resumen

Pocket-TTS Chinese es un ajuste fino (finetune) en chino del modelo de síntesis de voz Kyutai Pocket-TTS, publicado por el usuario Lautriv en Hugging Face. El modelo parte de los pesos del modelo inglés de Kyutai (24 capas) y se reentrena sobre corpus chinos (principalmente WenetSpeech y parches de AISHELL-3) mediante un protocolo de texto espaciado por G2P. Está pensado exclusivamente para síntesis de voz en mandarín, con soporte de clonación de voz a partir de una referencia de audio de 3 a 5 segundos.

El repositorio incluye dos variantes de pesos: un modelo principal de 24 capas FlowLM entrenado durante 210 000 pasos y un estudiante destilado de 6 capas (80 000 pasos) que incorpora el CFG en los pesos y permite inferencia con classifier-free guidance de 1.0. El paquete pesa 3,3 GB e incluye pesos en formato `.pt` (no safetensors), tokenizador e `infer.py`.

Es relevante porque cubre un hueco concreto: la adaptación de un modelo TTS ligero de código abierto a un idioma con fonética y prosodia muy distintas del inglés, manteniendo clonación de voz y una variante destilada apta para despliegue con pocos recursos. No obstante, su licencia no es comercial por defecto y su calidad depende fuertemente de la referencia de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FlowLM (transformer de flujo) sobre códec Mimi; variantes de 24 capas y 6 capas destilada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen checkpoints `.pt` en precisión original) |
| Idiomas soportados | chino (zh) únicamente |
| Licencia | other (pesos sujetos a licencias de los datos de entrenamiento; uso por defecto solo investigación/experimentos personales, no comercial) |
| Formato de pesos | `.pt` (PyTorch); se recomienda usar los checkpoints crudos, no los safetensors EMA por defecto |

## Arquitectura y entrenamiento

El modelo es un finetune del Pocket-TTS de Kyutai, un sistema TTS que combina un transformer de flujo (FlowLM) con el códec neuronal Mimi para generar audio. La variante principal tiene 24 capas y se inicializa en caliente desde el modelo inglés de 24 capas de Kyutai aplicando `reset_text_embedding`, lo que reinicia los embeddings de texto para adaptarlos al chino. El estudiante de 6 capas se obtiene por destilación del profesor de 24 capas a 210 000 pasos, e incorpora el classifier-free guidance (CFG) directamente en los pesos, de modo que se infiere con CFG 1.0 en lugar de 2.0.

El entrenamiento usa un protocolo de texto espaciado por G2P (`g2p_spaced`), con configuraciones como `cross_utterance_voice_prob=0.3` y `text_dropout=0`, y un batch efectivo de 64. Los datos principales son WenetSpeech y corpus chinos relacionados, complementados con subconjuntos de AISHELL-3 para utterances cortas; no se incluyó supervisión bilingüe `en_*`, por lo que el modelo no es fiable en inglés. El tokenizador se distribuye en `tokenizer/tokenizer.model`. La receta completa está en el repositorio de entrenamiento.

## Capacidades

- Síntesis de voz en mandarín a partir de texto, con protocolo de texto espaciado por G2P.
- Clonación de voz zero-shot a partir de una referencia de audio de aproximadamente 3 a 5 segundos.
- Generación de audio mediante el códec Mimi, con salida en fichero WAV a través de `infer.py`.
- Variante destilada de 6 capas para inferencia más ligera con CFG 1.0.
- No soporta inglés ni code-switching de forma fiable (para eso existe el modelo hermano `pocket-tts-zh-en`).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Lectura de textos en mandarín: el modelo convierte frases y párrafos en audio con una voz de referencia, adecuado para audiolibros o contenido accesible en chino.
- Asistentes de voz para domótica en chino: frases cortas como instrucciones de control ("abre la cortina del dormitorio") encajan con el modo de utterances cortas del entrenamiento.
- Clonación de voz para prototipos: a partir de 3 a 5 segundos de audio de una persona se puede generar una voz personalizada para demos o investigación.
- Generación de avisos y notificaciones: integración en pipelines que necesiten locuciones breves en chino con una voz consistente.
- Investigación en TTS multilingüe: sirve como base para estudiar adaptación de modelos ingleses a chino y comparar con el modelo hermano zh-en.
- Evaluación de destilación: la pareja 24L/6L permite medir el coste de calidad de la variante destilada en un despliegue real.
- Dooblaje experimental de contenido corto: siempre que se respeten las restricciones de licencia y la calidad de la referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 3,3 GB, pero el consumo real depende de la variante (24L o 6L) y del códec Mimi.
- GPU recomendadas: no disponibles; por el tamaño del repo, una GPU consumer con suficiente VRAM podría ejecutar la variante de 6 capas, pero no hay datos confirmados.
- ¿Cabe en GPU consumer? No confirmado; la variante de 6 capas es la candidata más razonable.
- Opciones de despliegue: el flujo documentado es clonar el repositorio de entrenamiento, instalar dependencias con `uv sync --extra zh`, exportar `POCKET_TTS_CODE_ROOT` y ejecutar `infer.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Clonación de voz | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lautriv/pocket-tts-zh | chino | FlowLM + Mimi (24L / 6L destilado) | Sí, referencia de 3-5 s | other (no comercial por defecto) | Hugging Face, repo de 3,3 GB |
| Lautriv/pocket-tts-zh-en | chino + inglés (code-switching) | FlowLM + Mimi | Sí | other | Hugging Face (modelo hermano) |
| Kyutai Pocket-TTS (inglés) | inglés | FlowLM + Mimi | Sí | MIT en código; pesos según Kyutai | GitHub y Hugging Face de Kyutai |

No se dispone de datos de benchmarks para comparar rendimiento con alternativas.

## Limitaciones y advertencias

- Solo chino: las entradas en inglés tienden a divagar o alucinar; no usar para síntesis en inglés.
- Frases largas pueden perder palabras o volverse inestables; conviene segmentar el texto.
- La calidad de la clonación depende de la referencia (calidad y duración de 3 a 5 s).
- La prosodia no es de calidad de estudio, ya que deriva de un profesor inglés general.
- Licencia "other": los pesos están sujetos a las licencias de los datos de entrenamiento (WenetSpeech, AISHELL-3); el uso comercial requiere revisión propia y no está concedido por defecto.
- El código es MIT, pero eso no cubre los pesos.
- Riesgo de sesgos y alucinaciones acústicas inherente a los modelos TTS; no se documentan evaluaciones de sesgo.
- Los datos de entrenamiento (audio y jsonl) no se distribuyen, lo que dificulta la reproducibilidad completa.
- Es necesario clonar el repositorio de código para la inferencia; el repo de pesos por sí solo no basta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lautriv/pocket-tts-zh
- Modelo hermano zh-en: https://huggingface.co/Lautriv/pocket-tts-zh-en
- Repositorio de entrenamiento e inferencia: https://github.com/Laurtiv27/pocket-tts-zh-train
- Receta de entrenamiento: https://github.com/Laurtiv27/pocket-tts-zh-train/blob/main/docs/RECIPE.md
- Pocket-TTS de Kyutai (código): https://github.com/kyutai-labs/pocket-tts
- Voces de Kyutai: https://huggingface.co/kyutai/tts-voices
