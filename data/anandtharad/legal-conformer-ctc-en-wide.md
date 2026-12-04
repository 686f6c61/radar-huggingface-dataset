# AnandTharad/legal-conformer-ctc-en-wide

## Resumen

legal-conformer-ctc-en-wide es un modelo de reconocimiento automático del habla (ASR) especializado en audio de vistas judiciales del Tribunal Supremo de la India en inglés indio. Lo desarrolla AnandTharad como adaptación del modelo base nvidia/stt_en_conformer_ctc_large, sobre el que se entrena un adaptador que representa solo el 0,98% de los pesos, manteniendo congelados los pesos originales. El resultado es un sistema que reduce el WER en el dominio legal sin sacrificar en exceso el rendimiento en inglés general.

El modelo aborda un problema concreto: los sistemas ASR genéricos fallan de forma sistemática en el vocabulario y las convenciones del discurso judicial indio (fórmulas de tratamiento como "my lord", citas de jurisprudencia, estilo del transcriptor). La solución mediante adaptadores es relevante porque demuestra que con muy pocos parámetros entrenables (menos del 1% del total) y 24,95 horas de audio se obtiene una mejora del 43% en WER sobre el conjunto de test completo y del 59% en spans limpios, con una degradación moderada en inglés general (de 2,22% a 3,10% en LibriSpeech test-clean).

Arquitectura Conformer con decodificación CTC, licencia CC-BY-4.0, empaquetado en formato NeMo (.nemo) y orientado a segmentos cortos de audio (1-20 s). Es un modelo de nicho, con pocas descargas (8) y sin likes, pero técnicamente bien documentado y con una comparación explícita de estrategias de fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (transformer convolucional) con cabecera CTC y adaptador |
| Parametros totales | no disponible (adaptador = 0,98% de los pesos del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio de 1-20 s por segmento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés, con especialización en inglés indio judicial) |
| Licencia | cc-by-4.0 |
| Formato de pesos | .nemo (NeMo); repo de 1,0 GB |

## Arquitectura y entrenamiento

El modelo parte de nvidia/stt_en_conformer_ctc_large, un Conformer con salida CTC, y le añade un adaptador entrenable mientras congela el resto de pesos. El adaptador constituye el 0,98% de los pesos totales. Se entrenó sobre el dataset AnandTharad/Legal-ASR, compuesto por audio de vistas del Tribunal Supremo de la India, con un total de 24,95 horas en la versión publicada. El modelo final es la media de los 3 mejores checkpoints según WER de desarrollo; también se publica el mejor checkpoint individual (best_single.nemo).

El autor comparó tres estrategias sobre datos idénticos: fine-tuning completo (100% de pesos), PEFT LoRA (7,03%) y adaptador (0,98%). El adaptador ganó en precisión y en retención de inglés general en ambos tamaños de datos probados (12,17 h y 17,66 h), por lo que LoRA se descartó tras la primera comparación y el fine-tuning completo no se repitió sobre las 24,95 h. La normalización de texto para evaluación (minúsculas, sin puntuación, números a dígitos, contracciones expandidas) se aplica a ambos lados antes de calcular WER; la salida del modelo mantiene los números como palabras.

## Capacidades

- Transcripción de voz a texto en inglés, con especialización en inglés indio de ámbito judicial.
- Reconocimiento de fórmulas de tratamiento judiciales ("my lord", "your lordships") y citas de jurisprudencia palabra por palabra.
- Estilo de transcripción de sala: reducción drástica de muletillas (de 180 a 2 en el test).
- Manejo de segmentos cortos de audio (1-20 s) con mayor ganancia en spans breves (−63% en spans de menos de 3 s).
- Inferencia en CPU o GPU (usa GPU si está disponible).
- Entrada: audio mono a 16 kHz. Salida: texto en minúsculas, sin puntuación, números como palabras.
- No soporta tool calling, agentes, visión ni audio más allá de ASR.
- Capacidad multilingüe: no, solo inglés.

## Casos de uso

- Transcripción de vistas judiciales: el modelo convierte grabaciones de audiencias del Tribunal Supremo de la India en texto, con manejo correcto de fórmulas de tratamiento y citas legales que los modelos genéricos transcriben mal.
- Generación de actas y registros de sala: a partir de segmentos de 1-20 s, se puede construir un transcriptor por tramos que produzca borradores de actas para revisión humana.
- Indexación y búsqueda de jurisprudencia oral: transcribir audiencias para permitir búsqueda textual sobre argumentos y citas, aprovechando la mejora en citas de law reports.
- Subtitulado y accesibilidad de audiencias públicas: generar subtítulos en inglés para retransmisiones o archivos de vistas judiciales.
- Análisis lingüístico del discurso judicial: estudiar patrones de tratamiento, muletillas y estilo del transcriptor con un ASR afinado al dominio.
- Preprocesado para pipelines de NLP legal: alimentar sistemas de extracción de entidades o resumen con transcripciones más fiables en el dominio judicial indio.
- Evaluación comparativa de estrategias de adaptación: servir de referencia reproducible para quien quiera comparar adaptadores frente a LoRA o fine-tuning completo en ASR de dominio.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Modelo | Test, all (2 176) | Test, clean (1 209) | LibriSpeech test-clean | vs base |
|---|---|---|---|---|
| base | 14,17% | 9,57% | 2,22% | 1,00× |
| adapter, averaged | 8,08% (−43%) | 3,93% (−59%) | 3,10% | 1,40× |
| adapter, best single | 8,33% | 4,13% | 3,10% | 1,40× |

Comparación de estrategias de fine-tuning (WER en clean spans · LibriSpeech como múltiplo del base):

| Datos de entrenamiento | Full fine-tune (100%) | PEFT LoRA (7,03%) | Adapter (0,98%) |
|---|---|---|---|
| 12,17 h | 0,0562 · 2,48× | 0,0584 · 6,60× | 0,0493 · 1,36× |
| 17,66 h | 0,0544 · 3,57× | no ejecutado | 0,0442 · 1,53× |
| 24,95 h | no ejecutado | no ejecutado | 0,0393 · 1,40× (este modelo) |

Desglose de los 2 694 errores del test por causa:

| Causa | Errores | Puntos de WER |
|---|---|---|
| Palabras funcionales cortas omitidas o cambiadas (a, the, it, i) | 632 | 1,9 |
| Casi-aciertos en nombres y palabras raras ("assam" → "asam", "sam") | 454 | 1,4 |
| "my lord" unido en una palabra ("mylod", "malot") | 161 | 0,5 |
| Singular/plural ("lordship"/"lordships") | 55 | 0,2 |
| Referencia errónea, modelo correcto | 22+ | 0,1 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 1,0 GB y el modelo base es un Conformer large, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con suficiente memoria para un Conformer large (RTX 3090/4090, A100, H100); el modelo también funciona en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna con varios GB de VRAM; el autor no publica cifras exactas.
- Despliegue: NeMo Toolkit (`nemo_toolkit[asr]`, hecho con NeMo 3.0.0), carga mediante `ASRModel.restore_from`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato).
- Latencia y throughput: no disponibles. El autor advierte que una audiencia completa en una sola llamada agota la memoria; hay que segmentar en clips de 1-20 s (por ejemplo con un detector de actividad de voz; el `segment.py` del pipeline lo hace).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER legal (clean) | LibriSpeech | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| legal-conformer-ctc-en-wide | adaptador 0,98% sobre Conformer large | segmentos 1-20 s | 3,93% | 3,10% | CC-BY-4.0 | Hugging Face (NeMo) |
| nvidia/stt_en_conformer_ctc_large (base) | Conformer large | segmentos cortos | 9,57% | 2,22% | no disponible en la información | Hugging Face (NeMo) |
| legal-conformer-ctc-en-clean | adaptador sobre el mismo base | segmentos cortos | 4,93% (12,17 h) | 1,36× base | CC-BY-4.0 | Hugging Face (NeMo) |

No se dispone de datos de otros ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo con inglés indio judicial; el rendimiento en otras variantes de inglés o en otros dominios no está garantizado.
- Degradación en inglés general: LibriSpeech pasa de 2,22% a 3,10%; 126 de 1 000 enunciados empeoran y 35 mejoran. Parte de los nuevos errores son de estilo ("mister" → "mr", "colour", "honour", "to night" → "tonight").
- Errores frecuentes en palabras funcionales cortas (632 errores, 1,9 puntos de WER) y en nombres propios o palabras raras.
- "My lord" puede aparecer unido ("mylod", "malot"); mapearlo de nuevo a dos palabras bajaría el WER de 0,0808 a 0,0794.
- El 82% de los errores están en spans no limpios, donde la referencia es menos fiable; hay casos en que la referencia es errónea y el modelo acierta.
- Requiere segmentar el audio en clips de 1-20 s; una audiencia completa en una sola llamada agota la memoria.
- Entrada obligatoria: audio mono a 16 kHz. Salida en minúsculas, sin puntuación y con números como palabras, lo que puede requerir postprocesado.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar los términos exactos antes de producción.
- Modelo de nicho con muy poca adopción (8 descargas, 0 likes); los benchmarks son declarados por el autor y no están verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnandTharad/legal-conformer-ctc-en-wide
- Dataset: https://huggingface.co/datasets/AnandTharad/Legal-ASR
- Código: https://github.com/anandtharad/Legal-ASR
- Informe completo: https://app.notion.com/p/42bc30ca419281f39d30dd9897e0d613
- Modelo relacionado (12,17 h): https://huggingface.co/AnandTharad/legal-conformer-ctc-en-clean
