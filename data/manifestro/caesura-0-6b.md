# manifestro/caesura-0.6B

## Resumen

Caesura es un modelo de texto a voz (TTS) de aproximadamente 620 millones de parámetros desarrollado por Manifestro, diseñado específicamente para generar habla conversacional con disfluencias naturales (muletillas, pausas y vacilaciones) en lugar de una locución perfectamente ensayada. El modelo aborda un problema concreto: la mayoría de sistemas TTS leen el texto como un locutor de informativos, mientras que Caesura aprende de conversaciones espontáneas reales para producir un habla que suena a persona hablando, no leyendo. Es relevante porque las disfluencias emergen del propio modelo y no se insertan mediante reglas ni reescrituras con LLM.

Arquitectura basada en un transformer temporal con bucle sobre frames que predice códigos de Mimi (8 codebooks, 12,5 frames por segundo), combinado con un transformer de profundidad para los codebooks restantes. Incluye un control de "nivel de animación" (0 calmado, 1 animado, 2 muy animado) mediante un vector aprendido y classifier-free guidance en inferencia. El modelo está entrenado exclusivamente en inglés y se distribuye bajo licencia Apache 2.0.

La propuesta diferencial es el control explícito de expresividad conversacional mediante un único parámetro (`level`), con resultados medidos de inserción de muletillas (de 0,14 a 3,25 por cada 100 palabras según nivel) manteniendo un WER bajo (0,043–0,066). El repositorio ocupa 2,5 GB e incluye pesos en float32, una voz de referencia y muestras de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer temporal con bucle (2 capas prelude, 4 capas core repetidas 4 veces con pesos compartidos, 2 capas coda) + transformer de profundidad de 6 capas; predicción de códigos Mimi |
| Parametros totales | ~620M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa texto en fragmentos de hasta 25 palabras) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en float32) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`caesura.pt`, float32) |

## Arquitectura y entrenamiento

El modelo genera códigos de Mimi (8 codebooks, 12,5 frames por segundo) frame a frame, condicionado por una única secuencia con la estructura `[SEP] voice prompt [SEP] text [SEP + level] speech … [END]`. El transformer temporal tiene anchura 2048, 16 cabezas con 4 cabezas clave/valor, posiciones rotatorias y predice el codebook 0; un transformer de profundidad de 6 capas y anchura 1024 predice los codebooks 1–7 de cada frame con retardo acústico 1. Cada token BPE de GPT-2 lleva asociados los fonemas ARPAbet de su palabra, lo que permite pronunciar correctamente palabras raras y nombres propios. El nivel de estilo se implementa como un vector aprendido sobre el separador previo al habla, con un 20% de dropout durante el entrenamiento y classifier-free guidance en inferencia. Se impone un límite de 7 frames silenciosos consecutivos (0,56 s) para eliminar silencios muertos sin degradar el WER.

El entrenamiento se realizó en tres fases: (1) preentrenamiento solo de audio sobre habla conversacional; (2) ajuste fino de texto a voz sobre conversaciones espontáneas de pódcast y YouTube, nunca habla leída, conservando en los objetivos cada muletilla, repetición y reinicio; (3) etiquetado de niveles de estilo según el número de muletillas y repeticiones por cada 100 palabras en transcripción verbatim (nivel 0: ninguna, nivel 1: menos de 6,67, nivel 2: 6,67 o más). No se menciona uso de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de voz a partir de texto con habla conversacional natural en inglés.
- Inserción espontánea de muletillas, pausas y vacilaciones generadas por el modelo, no por reglas.
- Control de expresividad mediante un parámetro `level` (0 calmado, 1 animado, 2 muy animado, `None` sin condicionar).
- Control de intensidad del estilo mediante `strength` (por defecto 3,0; 1 lo desactiva, 2–3 aplican más guiado a doble cómputo).
- Muestreo con temperatura configurable (por defecto 0,8) y semilla fija para reproducibilidad.
- Pronunciación basada en fonemas ARPAbet por token, útil para palabras raras y nombres propios.
- Manejo de textos largos mediante fragmentación en piezas de hasta 25 palabras que continúan el audio anterior.
- Limitación de silencios a 0,56 s como máximo.
- Normalización de texto previa: eliminación de comillas y apóstrofos, lectura de `!` como `.`, adición de punto final si falta, y deletreo de números, ordinales y moneda.
- Salida de audio mono a 24 kHz.
- No soporta tool calling, function calling, agentes ni visión (no aplica a un modelo TTS).

## Casos de uso

- Síntesis de voz para asistentes conversacionales: el modelo puede generar respuestas habladas con pausas y muletillas naturales en inglés, lo que reduce la sensación de locución robótica en interacciones multi-turno.
- Audiolibros y narración con estilo coloquial: para contenidos que requieren un tono cercano, el nivel 1 o 2 aporta vacilaciones y pausas que imitan a un narrador que habla de forma espontánea, no que lee.
- Generación de voz para pódcast y contenido de YouTube: el modelo fue ajustado sobre conversaciones espontáneas de pódcast, por lo que encaja en la producción de locuciones con tono conversacional para formatos de audio largo.
- Prototipado de interfaces de voz: el parámetro `level` permite ajustar rápidamente el grado de expresividad sin reentrenar, útil para pruebas de experiencia de usuario en productos de voz.
- Síntesis para doblaje o localización de contenido informal: en inglés, permite generar tomas con distintos niveles de animación a partir del mismo texto, facilitando la elección de tono en postproducción.
- Investigación en habla conversacional: el modelo sirve como base para estudiar la generación controlada de disfluencias y su efecto en métricas como WER y UTMOS, con evaluación reproducible fijando semilla y temperatura.
- Generación de datos de audio sintético para entrenamiento de sistemas ASR: las muestras con muletillas controladas pueden usarse para aumentar la robustez de transcriptores ante habla espontánea.

## Benchmarks y rendimiento

Evaluación sobre 30 textos reservados (cotidianos, narrativos, emocionales, informativos, palabras complejas, nombres, números y monólogos), con la voz publicada, una toma, temperatura 0,8 y guiado de nivel 3. Las muletillas se cuentan en transcripción verbatim con Whisper large-v3 más allá de las escritas en el texto; WER medido con Whisper large-v3; calidad con UTMOS22.

| Nivel | Muletillas insertadas / 100 palabras | WER | UTMOS |
|---|---|---|---|
| 0 calmado | 0,14 | 0,053 | 3,74 |
| 1 animado | 2,44 | 0,043 | 3,81 |
| 2 muy animado | 3,25 | 0,066 | 3,82 |

Dos sistemas TTS comerciales insertan 0 muletillas sobre los mismos textos, según la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~620M parámetros en float32, los pesos ocupan aproximadamente 2,5 GB, por lo que se recomienda una GPU con al menos 4–6 GB de VRAM para margen de activaciones y audio.
- GPU recomendadas: no se especifican modelos concretos; la model card indica que se recomienda una GPU.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 6 GB o más de VRAM (por ejemplo, RTX 3060 en adelante), aunque el fabricante no publica una lista oficial.
- Opciones de despliegue: paquete Python `caesura-tts` (PyPI) con API `Caesura.from_checkpoint` y CLI `caesura-say`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Caesura 0.6B | ~620M | no disponible (fragmentos de 25 palabras) | inglés | Apache 2.0 | TTS conversacional con disfluencias controladas |
| Sistemas TTS comerciales (referenciados en la model card) | no disponible | no disponible | no disponible | propietaria | TTS sin inserción de muletillas (0 por 100 palabras) |
| Mimi (kyutai/mimi) | no disponible | no disponible | no disponible | no disponible | Códec de audio empleado como base de representación por Caesura |

No se dispone de datos de benchmarks comparativos con otros modelos TTS open source en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe.
- Funciona mejor con la voz de referencia publicada; la clonación de voz zero-shot no forma parte de esta versión.
- La animación proviene principalmente de las disfluencias; el control de estilo es limitado a tres niveles.
- Riesgo de alucinación en la pronunciación de palabras o nombres poco frecuentes, aunque mitigado por la información fonética ARPAbet.
- El WER empeora en el nivel 2 (0,066) frente al nivel 1 (0,043), por lo que un exceso de expresividad puede reducir la inteligibilidad.
- La evaluación se realizó con una sola toma por texto y con Whisper large-v3 como transcriptor, lo que introduce dependencia del sistema de evaluación.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las licencias de los datos de entrenamiento originales, no detalladas en la model card.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica adopción muy temprana y poca validación comunitaria.
- No se especifican requisitos de hardware oficiales ni latencias, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/manifestro/caesura-0.6B
- GitHub: https://github.com/Manifestro/caesura
- PyPI: https://pypi.org/project/caesura-tts/
- Códec Mimi: https://huggingface.co/kyutai/mimi
- Diagrama de arquitectura: https://raw.githubusercontent.com/Manifestro/caesura/main/docs/architecture.svg
