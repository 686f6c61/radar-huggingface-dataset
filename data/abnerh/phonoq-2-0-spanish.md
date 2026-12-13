# abnerh/phonoq-2.0-spanish

## Resumen

PhonoQ 2.0 Spanish es un modelo de reconocimiento de rasgos fonológicos a nivel de trama (framewise) para habla en castellano. Lo desarrolla Abner Hernandez (usuario `abnerh`) en el marco de un trabajo académico presentado en Interspeech 2026, en colaboración con investigadores de FAU Erlangen-Nürnberg (Arias-Vergara, Maier, Pérez-Toro) y otros coautores. El modelo no transcribe fonemas de forma directa: devuelve, para cada trama de audio, probabilidades sobre cinco dimensiones fonológicas (modo de articulación, altura vocálica, posterioridad vocálica, punto de articulación y sonoridad) más una representación condicional dura de 22 dimensiones.

La relevancia práctica es que expone la estructura fonológica subyacente del habla como señales numéricas interpretables, lo que resulta útil para investigación fonética, evaluación de pronunciación, análisis de habla patológica y sistemas de síntesis o reconocimiento que necesiten información articulatoria. Es un modelo pequeño (328 millones de parámetros, 3,2 GB de repo) que se apoya en un encoder wav2vec2 preentrenado y añade una cabeza conformer específica para la tarea.

El checkpoint publicado corresponde a la ejecución en castellano `output_conf_a25`, época 16, con un macro-F1 de validación de 0,8994. La arquitectura combina un encoder wav2vec2 XLSR-53 (fine-tuneado sobre espeak, `facebook/wav2vec2-xlsr-53-espeak-cv-ft`) con las primeras 20 capas congeladas, y una cabeza conformer de 512 dimensiones ocultas, 2 capas y 4 cabezas de atención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 XLSR-53 (encoder congelado parcialmente) + cabeza conformer (hidden 512, 2 capas, 4 cabezas) |
| Parametros totales | 328.098.198 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por tramas; la ventana efectiva depende del feature extractor de wav2vec2, típicamente ~30 s por chunk) |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | es (castellano) |
| Licencia | MIT |
| Formato de pesos | safetensors (más `best.ckpt` para compatibilidad con la CLI) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/wav2vec2-xlsr-53-espeak-cv-ft`, un encoder wav2vec2 XLSR-53 de 53 idiomas ya ajustado para reconocimiento fonético con etiquetas espeak. Sobre él se apilan las primeras 20 capas congeladas y se entrena una cabeza conformer (hidden size 512, 2 capas, 4 cabezas de atención) que proyecta las representaciones del encoder a cinco cabezas de clasificación fonológica: modo (9 clases), altura vocálica (3), posterioridad vocálica (3), punto de articulación (5) y sonoridad (2). La salida `features` es una representación condicional dura de 22 dimensiones por trama, construida a partir de las predicciones anteriores.

El entrenamiento se realizó sobre habla en castellano; la model card no detalla el número de horas, la composición exacta del corpus ni si hubo etapas de RLHF o DPO (no aplica en un modelo discriminativo de este tipo). El checkpoint publicado corresponde a la época 16 de la ejecución `output_conf_a25`, con macro-F1 de validación de 0,8994. La innovación principal es el enfoque multi-etiqueta jerárquico: en lugar de predecir fonemas, predice rasgos articulatorios independientes que luego pueden componerse en fonemas o usarse como representación intermedia. El artículo de Interspeech 2026 describe el sistema multilingüe completo del que esta ficha es la variante española.

## Capacidades

- Reconocimiento de rasgos fonológicos a nivel de trama: modo de articulación (silencio, oclusiva, nasal, rótica, fricativa, africada, aproximante, lateral, vocal), altura vocálica, posterioridad vocálica, punto de articulación y sonoridad.
- Salida de probabilidades calibradas por cabeza (`manner_probabilities`, `vowel_height`, `vowel_backness`, `place_probabilities`, `voice_probabilities`).
- Representación condicional dura de 22 dimensiones por trama (`features`), útil como embedding fonológico para modelos posteriores.
- Alineamiento temporal implícito: cada trama del encoder corresponde a una ventana de audio, lo que permite segmentar y localizar fonos.
- Extracción de características de audio (pipeline `feature-extraction` / `audio-classification`).
- Soporte de audio mono; la model card indica promediar canales si la señal es estéreo.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo discriminativo de audio.
- Capacidad multilingüe: no en este checkpoint (solo castellano); el sistema PhonoQ 2.0 completo del paper es multilingüe, pero esta ficha cubre únicamente la variante española.

## Casos de uso

- Investigación fonética y análisis acústico: extraer curvas de rasgos articulatorios por trama para estudiar fenómenos como la espirantización de oclusivas sonoras o la reducción vocálica en habla rápida, sin necesidad de anotación manual.
- Evaluación de pronunciación en aprendizaje de lenguas: comparar las probabilidades de punto y modo de articulación del alumno con las de un hablante nativo para detectar sustituciones (por ejemplo, realizar una oclusiva donde se espera una fricativa).
- Análisis de habla patológica: cuantificar la precisión articulatoria (modo, sonoridad, punto) en pacientes con disartria o apraxia del habla, generando métricas objetivas por fonema y por trama.
- Preprocesado para reconocimiento de fonemas o síntesis: usar la representación de 22 dimensiones como entrada a un modelo de alineamiento forzado o a un sintetizador que necesite información articulatoria explícita.
- Detección de silencios y segmentación: la cabeza de modo incluye la clase `silence`, lo que permite trocear audio en regiones con y sin habla a partir de las probabilidades por trama.
- Sistemas de búsqueda por similitud fonológica: indexar utterances mediante las secuencias de rasgos y recuperar ejemplos con el mismo patrón articulatorio (por ejemplo, para construir datasets equilibrados por fonema).
- Docencia y visualización: la CLI `phonoq predict --pretty` genera vistas alineadas tipo IPA con probabilidades, útil para materiales didácticos de fonética.

## Benchmarks y rendimiento

La model card solo reporta el macro-F1 de validación del checkpoint publicado. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K no aplican; en audio no se aportan F1 por cabeza ni comparación con otros sistemas).

| Metrica | Valor |
|---|---|
| Macro-F1 de validación (época 16, run `output_conf_a25`) | 0,8994 |
| F1 por cabeza (modo, altura, posterioridad, punto, sonoridad) | no disponible |
| Comparación con otros sistemas fonológicos | no disponible |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~1,3 GB solo de pesos (328 M de parámetros), más activaciones y buffers; en la práctica ~2-3 GB con batches pequeños.
- En fp16/bf16: ~0,7 GB de pesos; cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: RTX 3060/4060 o superiores para uso interactivo; A100/H100 no son necesarias para este tamaño, aunque aceleran el procesado por lotes de corpus grandes.
- Cabe en GPU consumer: sí, incluso en GPUs integradas con suficiente memoria compartida o en CPU para audios cortos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por el código custom), CLI oficial `phonoq` (`pip install git+https://github.com/abnerLing/PhonoQ-2.0.git`). No se documentan integraciones con vLLM, TGI, llama.cpp ni Ollama (no aplican a este tipo de modelo, pero tampoco se ofrecen alternativas como ONNX Runtime).
- Latencia y throughput: no disponibles. Por el tamaño del encoder wav2vec2 XLSR-53 y la cabeza conformer de 2 capas, se espera procesado en tiempo real o más rápido en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhonoQ 2.0 Spanish (este) | 328 M | audio por tramas (wav2vec2) | Rasgos fonológicos framewise en es | MIT | Hugging Face |
| `facebook/wav2vec2-xlsr-53-espeak-cv-ft` | ~317 M | audio por tramas | Reconocimiento fonético (fonemas espeak) | MIT (según repo original) | Hugging Face |
| PhonoQ original (TAriasVergara/PhonoQ) | no disponible | audio por tramas | Rasgos fonológicos (sistema previo) | no disponible | GitHub |
| Modelos ASR tipo Whisper small | ~244 M | audio 30 s | Transcripción a texto | MIT | Hugging Face / OpenAI |

La comparación directa con `wav2vec2-xlsr-53-espeak-cv-ft` es la más informativa: este último predice fonemas, mientras que PhonoQ 2.0 Spanish predice rasgos articulatorios, lo que cambia el tipo de supervisión y las aplicaciones. Frente a Whisper, la diferencia es de tarea: Whisper transcribe, PhonoQ describe la articulación. No se dispone de comparativas cuantitativas publicadas entre estos sistemas en la información proporcionada.

## Limitaciones y advertencias

- Solo castellano: el checkpoint no está entrenado para otras lenguas, aunque el paper describa un sistema multilingüe.
- Modelo discriminativo: no genera texto ni mantiene conversaciones; no debe evaluarse con benchmarks de LLM.
- Requiere `trust_remote_code=True`: el código custom de Transformers debe auditarse antes de desplegarlo en producción, ya que ejecuta código del autor del modelo.
- Riesgo de alucinación en sentido estricto no aplica, pero sí de predicciones erróneas en fonemas poco representados o en habla con ruido, solapamiento o acentos no vistos en entrenamiento.
- La representación `features` es "dura" (condicional), no probabilística: si se necesita incertidumbre, hay que usar las cabezas de probabilidades por separado.
- No se documentan sesgos por género, edad o variedad dialectal; el macro-F1 de 0,8994 es agregado y puede ocultar diferencias por clase.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base `facebook/wav2vec2-xlsr-53-espeak-cv-ft` y de los datos de entrenamiento (no detallados en la model card).
- El repo incluye `best.ckpt` además de los safetensors; el tamaño total (3,2 GB) es mayor que los pesos solos, lo que puede afectar al almacenamiento en despliegues.
- No hay garantías de mantenimiento: 50 descargas y 0 likes en el momento de la ficha, lo que sugiere un modelo de investigación reciente y poco probado en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abnerh/phonoq-2.0-spanish
- Repositorio CLI PhonoQ 2.0: https://github.com/abnerLing/PhonoQ-2.0
- Sistema PhonoQ original: https://github.com/TAriasVergara/PhonoQ
- Paper (Interspeech 2026): https://doi.org/10.21437/Interspeech.2026-2735
- Modelo base: https://huggingface.co/facebook/wav2vec2-xlsr-53-espeak-cv-ft
