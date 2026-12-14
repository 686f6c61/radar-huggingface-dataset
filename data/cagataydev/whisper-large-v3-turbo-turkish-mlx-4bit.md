# cagataydev/whisper-large-v3-turbo-turkish-mlx-4bit

## Resumen

Whisper large v3 turbo turco en 4 bits para MLX es una versión cuantizada del modelo de reconocimiento automático del habla (ASR) `darkem0/whisper-large-v3-turbo-turkish`, ajustado específicamente para turco sobre la arquitectura Whisper large v3 turbo de OpenAI. El autor de esta conversión es el usuario de Hugging Face `cagataydev`, que ha transformado los pesos originales al formato MLX de Apple y los ha reducido a 4 bits, obteniendo un artefacto de unos 463 MB (0,5 GB de repositorio) pensado para ejecutarse en hardware Apple Silicon, incluidos dispositivos iOS.

El modelo resuelve el problema de transcribir audio en turco con un consumo de memoria y almacenamiento muy reducido, manteniendo una precisión cercana a la versión de 8 bits del mismo autor. Frente al Whisper large v3 turbo original (multilingüe y de mayor tamaño), esta variante está especializada en turco y empaquetada para el ecosistema `mlx-audio`, lo que facilita su integración en aplicaciones locales de macOS e iOS sin depender de servicios en la nube.

Es relevante ahora porque demuestra la viabilidad de desplegar ASR de calidad en dispositivos de consumo mediante cuantización agresiva y el runtime MLX, un patrón cada vez más habitual para aplicaciones de privacidad y transcripción offline. La licencia Apache 2.0 del modelo base se mantiene en esta conversión. No se dispone de información sobre el número exacto de parámetros ni sobre la composición del dataset de entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large v3 turbo (transformer encoder-decoder para ASR), convertida a MLX y cuantizada a 4 bits |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio tipica de Whisper large v3 turbo, no confirmada en la informacion) |
| Tipos de cuantizacion | 4 bits (esta version); existe variante de 8 bits del mismo autor |
| Idiomas soportados | Turco (`tr`); el modelo base es multilingue pero esta version esta ajustada solo a turco |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`, `mlx-audio`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper large v3 turbo, un transformer encoder-decoder diseñado para reconocimiento automático del habla que procesa audio en ventanas y genera transcripciones token a token. Sobre esa base, `darkem0/whisper-large-v3-turbo-turkish` aplicó un ajuste fino específico para turco. Esta versión de `cagataydev` no reentrena el modelo: convierte los pesos al formato MLX de Apple y los cuantiza a 4 bits, reduciendo el artefacto a aproximadamente 463 MB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original. La model card advierte explícitamente que la página original no indica sobre qué grabaciones se entrenó, por lo que parte de los clips de test en turco podrían haber formado parte de los datos de entrenamiento. La innovación técnica destacable es la propia cuantización a 4 bits con pérdida mínima de precisión (5,9 % de palabras erróneas en turco frente a 5,7 % en 8 bits sobre FLEURS) y su empaquetado para `mlx-audio`.

## Capacidades

- Transcripción de voz a texto (ASR) en turco, con detección automática del idioma por parte del modelo.
- Generación de transcripciones con puntuación y mayúsculas (aunque la evaluación las ignora al medir precisión).
- Procesamiento de audio limpio de lectura en voz alta con alta precisión (5,9 % de palabras erróneas en FLEURS turco).
- Manejo razonable de frases cortas y audio de YouTube, con degradación progresiva según la dificultad acústica.
- Capacidad multilingüe residual: la model card reporta métricas en inglés cercanas a Whisper large v3 turbo, aunque el ajuste está orientado a turco.
- Ejecución local en Apple Silicon e iOS mediante `mlx-audio`, sin tool calling ni capacidades de agente (no es un modelo de lenguaje generativo general).
- No soporta visión, audio generation, function calling ni razonamiento multi-paso; es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción offline en aplicaciones iOS: integrado con `mlx-audio`, el modelo permite dictado y notas de voz en turco directamente en el dispositivo, sin enviar audio a servidores y con un peso de 463 MB asumible en apps móviles.
- Subtitulado de vídeos en turco: adecuado para contenido de YouTube o grabaciones de lectura, donde la tasa de error se sitúa en torno al 12,4 % en el conjunto MediaSpeech, suficiente para subtítulos revisables.
- Actas de reuniones en inglés: aunque el ajuste es turco, las métricas en inglés (17,6 % de error en AMI) permiten usar el modelo para borradores de actas que luego se revisan manualmente.
- Prototipado rápido en macOS: gracias a MLX y a la carga sencilla con `mlx_audio.stt.load`, sirve para validar pipelines de ASR en portátiles Apple antes de escalar a soluciones en servidor.
- Investigación en cuantización de ASR: útil como referencia para estudiar la degradación de precisión al pasar de 8 a 4 bits en modelos Whisper, con métricas comparativas publicadas por el autor.
- Aplicaciones de accesibilidad: transcripción local de voz a texto para personas con dificultades auditivas en entornos de habla turca, priorizando privacidad y funcionamiento sin conexión.
- Preprocesado de corpus de audio turco: generación de transcripciones automáticas para etiquetar datasets de voz antes de una revisión humana, dado el bajo coste computacional del modelo cuantizado.

## Benchmarks y rendimiento

El autor publica tasas de palabras erróneas (WER, menor es mejor) medidas con `mlx-audio 0.6.10` sobre los primeros 100 clips de cada conjunto de test de FLEURS, con idioma detectado por el modelo, ignorando mayúsculas y puntuación.

| Version | Turco | Ingles |
|---|---|---|
| 8 bits | 5,7 % | 4,3 % |
| 4 bits (esta version) | 5,9 % | 4,4 % |

Rendimiento en grabaciones mas dificiles para esta version de 4 bits:

| Tipo de grabacion | Turco | Ingles |
|---|---|---|
| Lectura en voz alta (FLEURS, 100 clips) | 5,9 % | 4,4 % |
| Frases cortas (Common Voice 17, 200 turco y 150 ingles) | 7,6 % | 13,6 % |
| YouTube (MediaSpeech, 150) | 12,4 % | no disponible |
| Reuniones (AMI, 150) | no disponible | 17,6 % |
| Sala ruidosa (FLEURS con eco, ruido y voces simulados, 100) | 43,4 % | 26,9 % |

El propio autor advierte que, con 100 clips, las diferencias de alrededor de un punto pueden deberse al azar. No se han publicado resultados de MMLU, HumanEval ni GSM8K, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM/memoria unificada: el artefacto de 4 bits ocupa aproximadamente 463 MB, por lo que la inferencia cabe holgadamente en la memoria unificada de cualquier chip Apple Silicon reciente.
- GPU recomendadas: chips Apple M1, M2, M3 y M4 (y sus variantes Pro, Max y Ultra) mediante MLX; también ejecutable en dispositivos iOS compatibles con `mlx-audio`.
- Cabe en GPU de consumo: sí, en el ecosistema Apple Silicon; no está pensado para GPUs NVIDIA ni para CUDA.
- Opciones de despliegue: `mlx-audio` (librería oficial de carga e inferencia); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER turco (FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (4 bits MLX) | no disponible | no disponible | 5,9 % | Apache 2.0 | Hugging Face, formato MLX |
| `cagataydev/whisper-large-v3-turbo-turkish-mlx-8bit` | no disponible | no disponible | 5,7 % | Apache 2.0 | Hugging Face, formato MLX (864 MB) |
| `darkem0/whisper-large-v3-turbo-turkish` (base sin cuantizar) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Whisper large v3 turbo original (OpenAI) | no disponible | no disponible | no disponible (multilingue, no ajustado a turco) | Apache 2.0 (segun modelo original) | Hugging Face |

La comparación se limita a las variantes del mismo linaje, ya que la información proporcionada no incluye métricas de otros modelos ASR. La versión de 8 bits ofrece una precisión marginalmente mejor a cambio de duplicar el tamaño; el modelo base sin cuantizar no tiene métricas publicadas en esta ficha.

## Limitaciones y advertencias

- El modelo está ajustado únicamente a turco; su uso en otros idiomas, aunque posible, no está garantizado más allá de las métricas residuales en inglés.
- Riesgo de contaminación de test: la model card indica que la página original no especifica las grabaciones de entrenamiento, por lo que algunos clips de evaluación en turco podrían haber estado en los datos de entrenamiento.
- Degradación severa en condiciones acústicas adversas: 43,4 % de WER en turco con eco, ruido y voces simulados, frente al 5,9 % en audio limpio.
- El rendimiento en reuniones (AMI) solo se reporta en inglés (17,6 %), sin datos para turco.
- No es un modelo generativo general: no soporta tool calling, agentes, visión ni razonamiento; su uso está acotado a ASR.
- Las diferencias de precisión entre 4 y 8 bits pueden no ser estadísticamente significativas con solo 100 clips de evaluación.
- Licencia Apache 2.0, que permite uso comercial manteniendo los términos del modelo original; el autor no impone restricciones adicionales, pero conviene conservar la atribución a `darkem0` y a OpenAI.
- Dependencia del ecosistema Apple: el formato MLX no es portable directamente a GPUs NVIDIA ni a servidores CUDA sin reconversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/whisper-large-v3-turbo-turkish-mlx-4bit
- Variante de 8 bits: https://huggingface.co/cagataydev/whisper-large-v3-turbo-turkish-mlx-8bit
- Modelo base: https://huggingface.co/darkem0/whisper-large-v3-turbo-turkish
- Libreria `mlx-audio`: no disponible en la informacion proporcionada
- Paper de Whisper: no disponible en la informacion proporcionada
