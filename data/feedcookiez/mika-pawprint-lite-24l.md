# Feedcookiez/mika-pawprint-lite-24l

## Resumen

MIKA // PawPrint Lite (24L English) es un modelo de síntesis de voz (text-to-speech, TTS) publicado por el usuario Feedcookiez bajo el paraguas de ProjectMIKA. Se trata de un fine-tune del modelo base `kyutai/pocket-tts` de Kyutai Labs, concretamente de la variante de 24 capas en inglés, que parte de unos 100 millones de parámetros y es capaz de clonar voz a partir de audio de referencia. El resultado es un modelo de aproximadamente 336 millones de parámetros en formato safetensors que genera audio mono a 24 kHz condicionado por un clip de referencia de unos 10 segundos.

El modelo no pretende ser un TTS de propósito general, sino una voz concreta: la del personaje ficticio M.I.K.A., entrenada sobre 497 clips sintetizados con Qwen3-TTS VoiceDesign a partir de líneas escritas, distribuidos en seis registros emocionales (cálido, sarcástico, nervioso, suave, emocionado y feroz). El fine-tune se realizó durante 5000 pasos con una tasa de aprendizaje de 1e-5 y se publicó el checkpoint del paso 1500, que el autor consideró el mejor equilibrio antes de que el entrenamiento empezara a sobreajustar.

Su relevancia es acotada pero clara: demuestra el flujo de trabajo de personalización de un TTS ligero y de código abierto para integrarlo en una aplicación Android (PURR-TTS) con inferencia en CPU a velocidades conversacionales mediante sherpa-onnx. Es un caso práctico de fine-tune de voz sobre una arquitectura pequeña, con licencia MIT y un corpus de entrenamiento declarado de aproximadamente 1,7 horas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fine-tune de Kyutai Pocket TTS (24 capas, TTS condicionado por audio de referencia) |
| Parametros totales | 336.068.290 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona un build sherpa-onnx para CPU, sin detallar cuantizacion) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors; configuracion YAML (`mika_pawprint_lite.yaml`) para la libreria pocket-tts |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Kyutai Pocket TTS en su variante de 24 capas para inglés, un sistema de síntesis de voz condicionado por audio de referencia que permite clonar la voz a partir de un clip corto. La salida es audio mono a 24 kHz. El fine-tune se ejecutó durante 5000 pasos con tasa de aprendizaje 1e-5, guardando checkpoints cada 500 pasos; los pesos publicados corresponden al paso 1500 por ser el que el autor consideró más estable antes del sobreajuste observado en pasos posteriores.

El corpus de entrenamiento consta de 497 clips (500 generados, 3 descartados por verificación de transcripción) repartidos en seis registros emocionales, con un total aproximado de 1,7 horas de audio. Los clips se sintetizaron con Qwen3-TTS VoiceDesign a partir de líneas escritas y se alinearon mediante forced alignment con wav2vec2. No se menciona el uso de RLHF ni DPO; el proceso es un fine-tune supervisado sobre el modelo base.

## Capacidades

- Síntesis de voz en inglés condicionada por audio de referencia (voice cloning a partir de un clip de unos 10 segundos).
- Generación de audio mono a 24 kHz.
- Reproducción de distintos registros emocionales aprendidos del corpus: cálido, sarcástico, nervioso, suave, emocionado y feroz.
- Integración con la librería `pocket-tts` mediante configuración YAML remota (`hf://`).
- Despliegue en CPU mediante build sherpa-onnx a velocidades conversacionales, según el autor.
- No soporta tool calling, agentes, visión ni audio de entrada más allá del clip de referencia.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Personaje de voz en aplicaciones Android: integrado en PURR-TTS como nivel LITE del módulo MIKA-1, el modelo genera respuestas habladas del personaje en tiempo real sobre CPU, lo que encaja con un despliegue móvil sin GPU.
- Prototipado de asistentes con personalidad: equipos que quieran experimentar con voces sintéticas consistentes y con matices emocionales pueden usar el modelo como referencia para diseñar la capa de voz de un asistente conversacional.
- Investigación en clonación de voz ligera: sirve como caso de estudio de fine-tune sobre Pocket TTS con un corpus pequeño (1,7 horas) y publicado con licencia MIT, útil para reproducir el pipeline de alineamiento y selección de checkpoints.
- Generación de audio para contenido ficticio: narración de líneas de un personaje de ficción en demos, vídeos o juegos indie, siempre que se respete la naturaleza ficticia de la voz.
- Evaluación de TTS en CPU: permite medir latencia y throughput de un modelo de ~336 M parámetros en dispositivos de gama media mediante sherpa-onnx.
- Docencia y talleres sobre TTS: ejemplo práctico de fine-tune de un modelo de voz abierto con configuración declarada y pesos publicados, adecuado para explicar el ciclo completo desde el corpus hasta el despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 336 M parámetros en safetensors, el peso en precisión completa ronda 1,3 GB, por lo que en FP16 cabría en torno a 0,7 GB y en cuantizaciones de 8 bits alrededor de 0,35 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no se especifican; el autor destaca el despliegue en CPU mediante sherpa-onnx, por lo que no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, cualquier GPU con más de 2 GB de VRAM podría alojarlo en FP16, aunque el caso de uso declarado es CPU.
- Opciones de despliegue: librería `pocket-tts` (comando `pocket-tts generate` con configuración YAML), build sherpa-onnx para Android/CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor afirma velocidades conversacionales en CPU en el build sherpa-onnx, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| MIKA PawPrint Lite 24L | 336 M | No disponible | Ingles | MIT | Fine-tune de voz de personaje sobre Pocket TTS |
| Kyutai Pocket TTS (base) | ~100 M (variante 24L) | No disponible | Ingles | MIT | Modelo base, clonacion de voz generica |
| Qwen3-TTS VoiceDesign | No disponible | No disponible | No disponible | No disponible | Usado para sintetizar el corpus de entrenamiento |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, licencia y proposito.

## Limitaciones y advertencias

- El corpus de entrenamiento es de solo 1,7 horas, por lo que se trata de un fine-tune y no de un modelo entrenado desde cero; el autor advierte de asperezas ocasionales.
- Todo el audio de entrenamiento fue sintetizado por otro modelo (Qwen3-TTS VoiceDesign); no existe grabacion real de la voz.
- La voz es un personaje ficticio de IA y no clona a ninguna persona viva; el autor pide explicitamente no usarla para suplantacion o enganno.
- Solo soporta ingles.
- Requiere un clip de referencia de unos 10 segundos para generar voz, lo que condiciona el flujo de inferencia.
- Riesgo de alucinacion acustica y artefactos en prosodia fuera de los registros emocionales vistos en entrenamiento.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.
- Licencia MIT permite uso comercial, pero las advertencias eticas del autor sobre suplantacion deben respetarse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Feedcookiez/mika-pawprint-lite-24l
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Repositorio de la aplicacion (mencionado en la model card): ProjectMIKA/PURR-Engine
- Libreria de inferencia: paquete `pocket-tts` (pip)
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
