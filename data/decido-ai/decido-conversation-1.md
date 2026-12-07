# decido-ai/decido-conversation-1

## Resumen

Decido Conversation 1 es un modelo de clasificación de texto de muy pequeño tamaño, desarrollado por decido-ai, diseñado específicamente para tomar decisiones de temporización ("turn-taking") en agentes de voz que mantienen conversaciones telefónicas en directo. No genera texto: lee el historial reciente de la conversación y responde a preguntas en lenguaje natural sobre el estado del diálogo (¿ha terminado de hablar el interlocutor?, ¿está interrumpiendo?, ¿pide que esperemos?) devolviendo probabilidades. Su valor radica en que ejecuta esta tarea en unos 4-7 ms sobre CPU de portátil, sin GPU ni llamadas de red, lo que permite integrarlo dentro del propio bucle del agente de voz.

Técnicamente es un encoder multilingüe de 6 capas y 384 dimensiones (mMiniLMv2, destilado de XLM-RoBERTa Large) al que se añaden dos capas de cross-attention por pregunta, de modo que las preguntas son texto libre y no requieren reentrenamiento. Los pesos se distribuyen en formato ONNX cuantizado a int8 y se ejecutan con onnxruntime sobre CPU. El modelo lee aproximadamente los últimos 190 tokens de la conversación (unas 5-8 turnos) y soporta inglés, alemán, italiano, español, francés e hindi.

Es relevante porque cubre un nicho concreto de los agentes de voz (decidir cuándo responder, cuándo emitir un "mm-hmm" y cuándo callar) con un coste computacional mínimo y una licencia Apache 2.0 permisiva, aunque con limitaciones claras: solo es fiable en las preguntas de temporización para las que fue entrenado y sus probabilidades no son calibradas salvo en dos preguntas concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer multilingüe (mMiniLMv2, 6 capas, 384 dim) + 2 capas de cross-attention por pregunta |
| Parametros totales | no disponible (repo de 0,8 GB, mayoritariamente pesos int8 ONNX) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ~190 tokens de conversación reciente (unos 5-8 turnos) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | en, de, it, es, fr, hi, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecutado con onnxruntime) |

## Arquitectura y entrenamiento

El modelo parte de mMiniLMv2-L6-H384, un encoder multilingüe de 6 capas y 384 dimensiones destilado de XLM-RoBERTa Large. Sobre esa base, cada pregunta en texto libre (y cada opción de una elección múltiple) pasa por dos pequeñas capas de cross-attention que condicionan la representación de la conversación a la pregunta formulada. Esto permite plantear preguntas nuevas sin reentrenar y obtener una probabilidad por pregunta. La inferencia es determinista en una máquina dada, aunque la aritmética int8 difiere ligeramente entre CPUs Intel y Apple (diferencia media de 0,003).

El entrenamiento combina etiquetas de profesor generadas por Decido-1 (26B) y Decido-1-Think sobre llamadas reales y sintéticas, junto con etiquetas gold de conjuntos públicos de diálogo y turn-taking: MultiWOZ 2.2, Schema-Guided Dialogue, Taskmaster-1/2/3, ABCD, SpokenWOZ, transcripciones de Seamless Interaction y CANDOR, otoSpeech full-duplex, LiveKit eot-bench, TurnBench, anyreach, DuplexGen, Cue y datos MLC-SLM, además de llamadas reales de un socio de diseño. No se usaron salidas de Jev ni de Claude y ningún ítem de test fue entrenado. Algunas fuentes son de uso no comercial, lo que conviene revisar según el uso previsto.

## Capacidades

- Clasificación binaria y de elección múltiple sobre el estado de una conversación en curso, devolviendo probabilidades.
- Decisiones de temporización en llamadas en vivo: si el interlocutor ha terminado, si está interrumpiendo o si pide esperar.
- Preguntas en texto libre gracias a las capas de cross-attention, sin necesidad de reentrenar para nuevas preguntas.
- Dos preguntas "ajustadas" con umbrales incorporados (en `tuning.json`): utilidad de una señal neutra de escucha ("mm-hmm") y si el interlocutor está listo para una respuesta sustantiva.
- Entrada flexible: texto plano (`agent:` / `caller:`), lista de mensajes `{role, content}` u objeto con historial y último texto del usuario.
- Multilingüe en en, de, it, es, fr, hi.
- Ejecución en CPU sin GPU ni red, con latencia de milisegundos.

## Casos de uso

- Turn-taking en agentes de voz: el modelo decide en cada turno si el agente debe responder, emitir una señal de escucha o permanecer en silencio, usando la pregunta ajustada de "readiness" sobre el último turno del interlocutor.
- Detección de interrupciones (barge-in): al integrarse en el bucle de audio, permite cortar la respuesta del agente cuando el interlocutor empieza a hablar, con latencias de 4-7 ms en portátil que no introducen retardo perceptible.
- Gestión de esperas: cuando el interlocutor dice "espera, déjame buscarlo", el modelo lo detecta con la pregunta de "hold" y el agente puede mantenerse a la escucha sin responder de forma prematura.
- Backchanneling natural: emitir "mm-hmm" o señales neutras solo cuando aportan valor, evitando interrumpir dictados, correcciones o momentos de reflexión.
- Enrutado dentro de pipelines de voz: usar las probabilidades como señal para decidir si derivar a un modelo mayor (por ejemplo, Decido-1) cuando la pregunta queda fuera del dominio de temporización.
- Despliegue en entornos con recursos limitados: atención telefónica o asistentes embebidos donde no hay GPU disponible y se requiere inferencia local determinista y de bajo consumo (unos 2 GB de memoria).

## Benchmarks y rendimiento

Resultados publicados en la model card (AUC media; mayor es mejor):

| Tarea / conjunto | Decido Conversation 1 | Decido-1 (26B) | LiveKit turn detector |
|---|---|---|---|
| Turn-taking público y real | 0,733 | 0,742 | 0,705 |
| Preguntas abiertas no entrenadas | 0,758 | 0,964 | no disponible |

Política de backchannel/turn-taking en test multilingüe de 100 ítems (en/de/it; 70 ítems de test, corte en 0,5):

| Modelo | Precisión |
|---|---|
| Decido Conversation 1 | 61 % |
| Decido-1-Ultra | 60 % |
| Decido-1 (26B) | 51 % |
| Decido-1-Fast | 50 % |
| Jev 1.14 | 49 % |

El propio autor advierte que el 61 % es ligeramente optimista (los umbrales se ajustaron en los otros 30 ítems y la elección de responder "readiness" solo con el último turno provino de un estudio previo sobre los mismos 100 ítems); usando solo los umbrales sería del 51 %.

Latencia (tres preguntas sí/no más una elección de 4 opciones):

| Máquina | Hilos | Mediana | p95 |
|---|---|---|---|
| Apple M4 Pro | 4 | 4-7 ms | 5-8 ms |
| Intel Xeon Platinum 8339HC | 4 | 18 ms | 25 ms |

Cada pregunta adicional añade unos 1-2 ms; memoria aproximada de 2 GB.

## Requisitos de hardware

- Inferencia exclusivamente en CPU; no requiere GPU.
- Memoria aproximada: 2 GB.
- Latencia de 4-7 ms (mediana) en Apple M4 Pro y 18 ms en Intel Xeon Platinum 8339HC, con 4 hilos.
- Cabe en cualquier portátil o servidor modesto; no necesita GPU de consumo.
- Despliegue mediante onnxruntime (librería `onnxruntime`); el paquete `decido-ai[conversation]` facilita la integración. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI (no aplicables a este formato).
- Descarga inicial de unos 790 MB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Turn-taking (AUC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decido Conversation 1 | no disponible (encoder 6 capas, int8) | ~190 tokens | 0,733 | Apache 2.0 | Hugging Face |
| Decido-1 (26B) | 26B | no disponible | 0,742 | no disponible en la información | Referenciado por el autor |
| LiveKit turn detector | no disponible | no disponible | 0,705 | no disponible | Referenciado por el autor |
| Jev 1.14 | no disponible | no disponible | no disponible (49 % en política de backchannel) | no disponible | Referenciado por el autor |

## Limitaciones y advertencias

- Solo es fiable en decisiones de temporización; en preguntas abiertas no entrenadas su AUC cae a 0,758 frente a 0,964 de Decido-1 (26B).
- Las probabilidades no están calibradas: para la mayoría de preguntas sí/no se sitúan cerca de 0,5, por lo que 0,5 no es un buen umbral; conviene elegir un corte propio con ejemplos etiquetados. Solo las dos preguntas ajustadas incorporan umbrales.
- Ventana de contexto corta (~190 tokens, 5-8 turnos), insuficiente para conversaciones largas o dependientes de información antigua.
- Algunas fuentes de entrenamiento son de uso no comercial (SpokenWOZ CC BY-NC, Seamless Interaction y CANDOR CC BY-NC, otoSpeech con licencia de investigación); aunque los pesos son Apache 2.0, conviene revisar esas condiciones para uso comercial.
- Riesgo de clasificación errónea en habla poco clara, dictado o correcciones, aunque la pregunta ajustada contempla explícitamente estos casos.
- Diferencias menores de resultados int8 entre CPUs Intel y Apple (media 0,003).
- No genera texto ni razona: es un clasificador; para respuestas sustantivas requiere un LLM aparte.
- El rendimiento del 61 % en la política de backchannel es modesto y ligeramente optimista según el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/decido-ai/decido-conversation-1
- Modelo base: https://huggingface.co/nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large
- Paquete de integración: `pip install "decido-ai[conversation]"`
- LiveKit eot-bench: https://github.com/livekit/eot-bench
- MultiWOZ 2.2: https://github.com/budzianowski/multiwoz
- Schema-Guided Dialogue: https://github.com/google-research-datasets/dstc8-schema-guided-dialogue
- Taskmaster: https://github.com/google-research-datasets/Taskmaster
- ABCD: https://github.com/asappresearch/abcd
- SpokenWOZ: https://github.com/sjtu4399/SpokenWOZ
