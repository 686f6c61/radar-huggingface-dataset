# Beagledata/Turn-Detection-S1

## Resumen

Turn-Detection-S1 es un modelo de clasificación de audio especializado en la detección de turnos de conversación (turn-taking) para asistentes de voz. Lo desarrolla Beagledata y se obtiene mediante un fine-tuning con LoRA sobre Qwen3-Omni-30B-A3B-Instruct, el modelo omni-modal de Qwen. El problema que resuelve es concreto: decidir cuándo un asistente de voz debe responder, esperar o gestionar una interrupción del usuario, una tarea crítica en sistemas de diálogo por voz en tiempo real donde la latencia y la precisión determinan la naturalidad de la interacción.

A diferencia de los detectores de fin de turno basados en VAD o en modelos acústicos ligeros, este modelo aprovecha la comprensión semántica de audio de Qwen3-Omni para distinguir entre habla completa, habla incompleta, ruido de fondo, interrupciones reales y backchannels (como "mm-hmm"). La predicción se realiza en un único forward pass, leyendo los logits de los tokens de respuesta candidatos, sin generar texto explicativo, lo que reduce la latencia.

El modelo tiene 31.719.205.488 parámetros totales (arquitectura MoE con aproximadamente 3B activos, según el sufijo A3B del modelo base), licencia Apache-2.0 y está pensado para integrarse en pipelines de asistentes de voz mediante CLI o API HTTP. Es relevante ahora porque los asistentes conversacionales necesitan gestionar interrupciones y solapamientos de forma fiable, y este modelo aborda esa capa específica con un enfoque condicionado por el estado de reproducción del asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE omni-modal (Qwen3-Omni-30B-A3B-Instruct), fine-tuning LoRA |
| Parametros totales | 31.719.205.488 |
| Parametros activos | Aproximadamente 3B (según nomenclatura A3B del modelo base; dato exacto no disponible) |
| Longitud de contexto | No disponible (la evaluación usa como máximo los últimos 8 segundos de audio) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible (la model card está en inglés y chino, pero no se especifican idiomas de inferencia) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Omni-30B-A3B-Instruct, un transformer MoE omni-modal que procesa audio y texto. Sobre esta base se aplicó un fine-tuning con LoRA (gestionado mediante ms-swift) para convertir el modelo generativo en un clasificador de turnos. En lugar de generar una respuesta textual, el modelo realiza un único forward pass y lee los logits de los tokens de respuesta candidatos correspondientes a las etiquetas semánticas, lo que evita la generación autoregresiva y reduce la latencia.

El entrenamiento utilizó dos datasets: ASLP-lab/Easy-Turn-Trainset y pipecat-ai/smart-turn-data-v3.2-train. La innovación principal es la condicionalidad por estado: el modelo recibe el estado de reproducción del asistente (`assistant_speaking` activado o desactivado) y puntúa solo las etiquetas válidas para ese estado (tres etiquetas de escucha o cuatro de habla). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Clasificación de turnos de conversación en cinco acciones semánticas y siete etiquetas de estado.
- Detección de fin de turno: distingue habla completa (`listen_complete`), habla incompleta (`listen_incomplete`) y ruido de fondo (`listen_background`) cuando el asistente está en silencio.
- Detección de interrupciones y backchannels durante la reproducción del asistente: distingue interrupción completada (`speak_interrupt`), feedback breve (`speak_backchannel`), habla incompleta (`speak_incomplete`) y ruido de fondo (`speak_background`).
- Puntuación condicionada por estado: el llamador debe proporcionar el estado real de reproducción del asistente, y el modelo puntúa solo las etiquetas válidas para ese estado.
- Predicción en un único forward pass sin generación de explicaciones.
- Integración de aplicación: el runtime en `eval/` proporciona inferencia por CLI y una API HTTP que devuelve etiquetas y probabilidades.
- Procesamiento de audio: entrada mono a 16 kHz PCM16, reteniendo como máximo los últimos 8 segundos.
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio generativo en la información disponible.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo decide si el usuario ha terminado de hablar (`listen_complete`) o sigue hablando (`listen_incomplete`), permitiendo al asistente responder sin cortar al usuario y sin esperas artificiales.
- Gestión de interrupciones en reproducción: cuando el asistente está hablando, el modelo distingue una interrupción real (`speak_interrupt`) de un backchannel (`speak_backchannel`), de modo que el asistente solo se detiene cuando el usuario realmente toma la palabra.
- Filtrado de ruido de fondo: clasifica sonidos ambientales, voces de terceros o eco de reproducción como `listen_background` o `speak_background`, evitando que el asistente responda a estímulos irrelevantes.
- Integración en pipelines de telefonía o call centers: mediante la API HTTP del runtime, se puede insertar la detección de turnos entre la captura de audio y el motor de diálogo para reducir latencia percibida y mejorar la naturalidad.
- Sistemas de subtitulado o transcripción en directo: la detección de habla incompleta permite segmentar el audio en unidades de turno coherentes antes de enviar al ASR o al motor de diálogo.
- Evaluación y ajuste de asistentes conversacionales: el modelo puede usarse como juez automático de turn-taking en pruebas A/B de sistemas de voz, comparando sus etiquetas con las de un detector base.
- Prototipado con CLI: el runtime de `eval/` permite probar rápidamente el comportamiento del modelo sobre muestras de audio antes de desplegarlo en producción.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación state-conditioned single-window, temperatura T=1, calibración desactivada):

| Dataset | Muestras | Correctas | Accuracy | Macro-F1 semántico |
|---|---:|---:|---:|---:|
| Easy-Turn | 800 | 789 | 98,625% | 99,00% |
| Smart-Test-4000 | 4.000 | 3.871 | 96,775% | 96,81% |

Comparativa en muestras compartidas (etiquetas semánticas originales, sin renormalizar opciones):

| Dataset | Modelo | N | Accuracy | Macro precision | Macro recall | Macro-F1 |
|---|---|---:|---:|---:|---:|---:|
| easyturn | TurnSense 1.1 GPU | 600 | 96,17% | 96,19% | 96,17% | 96,17% |
| easyturn | Smart-Turn 3.2 CPU | 600 | 76,00% | 78,21% | 76,00% | 75,52% |
| easyturn | Smart-Turn 3.2 GPU | 600 | 77,17% | 78,26% | 77,17% | 76,94% |
| easyturn | Qwen3-Omni-30B-A3B-Instruct | 600 | 92,33% | 93,40% | 92,33% | 92,53% |
| easyturn | Turn-Detection-S1 | 600 | 98,17% | 98,33% | 98,17% | 98,25% |
| smart-test | TurnSense 1.1 GPU | 4.000 | 26,28% | 75,97% | 26,28% | 38,86% |
| smart-test | Smart-Turn 3.2 CPU | 4.000 | 92,50% | 92,59% | 92,50% | 92,50% |
| smart-test | Smart-Turn 3.2 GPU | 4.000 | 93,88% | 93,89% | 93,88% | 93,87% |
| smart-test | Qwen3-Omni-30B-A3B-Instruct | 4.000 | 69,40% | 80,43% | 69,40% | 66,35% |
| smart-test | Turn-Detection-S1 | 4.000 | 96,78% | 96,87% | 96,78% | 96,81% |

La precisión, recall y F1 se promedian sobre las dos clases objetivo con ground truth (complete e incomplete); las predicciones fuera de esas clases cuentan como error y no se renormalizan. Easy-Turn cubre cinco etiquetas de estado y Smart-Test tres; ninguno tiene ground truth de fondo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 31.719.205.488 parámetros totales, los pesos en safetensors ocupan aproximadamente 63,5 GB en el repositorio; la inferencia en precisión completa requiere múltiples GPU de alta capacidad.
- GPU recomendadas: no se especifican en la información disponible. Por el tamaño del modelo, se necesitan GPU con memoria agregada elevada (por ejemplo, varias A100 o H100); no cabe en una GPU de consumo individual en precisión nativa.
- ¿Cabe en GPU de consumo? No en precisión nativa; se requeriría cuantización, cuyos formatos soportados no se detallan en la información disponible.
- Opciones de despliegue: el runtime propio en `eval/` (CLI y API HTTP) sobre transformers. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: la model card menciona una sección de latencia de petición del cliente, pero los valores concretos no están incluidos en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy (easyturn, N=600) | Accuracy (smart-test, N=4.000) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Turn-Detection-S1 | 31,7B totales (≈3B activos) | No disponible (audio máx. 8 s) | 98,17% | 96,78% | Apache-2.0 | Hugging Face |
| Qwen3-Omni-30B-A3B-Instruct | 31,7B totales (≈3B activos) | No disponible | 92,33% | 69,40% | No disponible en la información | Hugging Face |
| Smart-Turn 3.2 (GPU) | No disponible | No disponible | 77,17% | 93,88% | No disponible | No disponible |
| TurnSense 1.1 (GPU) | No disponible | No disponible | 96,17% | 26,28% | No disponible | No disponible |

Turn-Detection-S1 supera a las alternativas comparadas en ambas evaluaciones, con una ventaja especialmente amplia frente a Smart-Turn 3.2 en Easy-Turn y frente a TurnSense 1.1 en smart-test. La comparación se realiza sobre muestras compartidas y etiquetas semánticas fusionadas, según la metodología descrita en la model card.

## Limitaciones y advertencias

- La evaluación es state-conditioned single-window: el estado de reproducción se construyó con reglas de etiquetas y hashes de identificadores de muestra, no con estado real de producción.
- La ventana de audio se limita a los últimos 8 segundos, lo que puede perder contexto en turnos largos.
- Easy-Turn y Smart-Test no tienen ground truth de ruido de fondo, por lo que el rendimiento en las etiquetas `listen_background` y `speak_background` no está validado en los benchmarks publicados.
- El modelo requiere que la aplicación proporcione el estado real `assistant_speaking`; un estado incorrecto produce puntuaciones sobre etiquetas no válidas.
- No se documentan sesgos conocidos, idiomas de inferencia ni comportamiento multilingüe; la model card está en inglés y chino pero no especifica cobertura lingüística.
- Riesgo de alucinación: al ser un clasificador de etiquetas cerradas con lectura de logits, el riesgo de generar contenido inventado es bajo, pero la calibración de probabilidades no está validada (calibración desactivada en la evaluación).
- Licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribución al modelo base Qwen3-Omni-30B-A3B-Instruct.
- El tamaño del repositorio (63,5 GB) y los 31,7B parámetros totales implican costes de despliegue elevados para producción.
- No se dispone de información sobre cuantizaciones soportadas, latencia real ni throughput, datos relevantes para evaluar su viabilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beagledata/Turn-Detection-S1
- Modelo base Qwen3-Omni-30B-A3B-Instruct: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Dataset ASLP-lab/Easy-Turn-Trainset: https://huggingface.co/datasets/ASLP-lab/Easy-Turn-Trainset
- Dataset pipecat-ai/smart-turn-data-v3.2-train: https://huggingface.co/datasets/pipecat-ai/smart-turn-data-v3.2-train
- Repositorio de ms-swift (herramienta de fine-tuning): https://github.com/modelscope/ms-swift
