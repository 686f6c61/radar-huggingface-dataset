# aj4700/LiveJev

## Resumen

LiveJev es un checkpoint de investigación experimental publicado por el usuario aj4700 en Hugging Face. Se trata de un modelo de decisión en streaming, simétrico y *state-only*, que monitoriza simultáneamente los lados de llamante y agente en una conversación de voz, detectando intención hablada, compromisos y tono vocal directamente a partir de los estados ocultos internos de Moshi 7B, sin ASR externo, sin tokens de texto hablado y sin reglas manuales en inferencia (un único umbral fijo de 0,5).

El modelo combina un backbone de voz congelado (`kyutai/moshiko-pytorch-bf16`, con taps en las capas 25 y 32 a 12,5 Hz / tramas de 80 ms) con un LM base congelado (`Qwen/Qwen3-Embedding-0.6B`, capas 4–27) adaptado mediante un `TaskMoE-LoRA` de 4 expertos. Sobre esa base se añaden componentes entrenados: un `StateActivityGate` de dos canales, un `PlatonicBridge` de alineación voz-texto, una rama de prosodia causal y cabezas de respuesta desacopladas para preguntas `yes_no`, `choice` y `score` ordinal.

Es relevante por su enfoque: sustituye la cascada habitual ASR + LLM por una lectura directa de estados ocultos del modelo de voz, con un total de 24,71 M de parámetros entrenados y un coste de cómputo de LM nulo en las tramas sin evento (aproximadamente el 80–84 % de las tramas). El repositorio ocupa 0,1 GB y cuenta con 2 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de decisión en streaming sobre estados ocultos de Moshi 7B (taps en capas 25 y 32, opcionalmente 8 y 12) + LM base Qwen3-Embedding-0.6B con TaskMoE-LoRA; incluye StateActivityGate, PlatonicBridge, ProsodyBranch y cabezas de respuesta |
| Parametros totales | 24.705.570 entrenados (24,71 M); 8,39 M adicionales congelados del bridge (W0, b0) en `model_delta.safetensors` |
| Parametros activos | No es MoE a nivel de modelo completo; el TaskMoE-LoRA usa E=4 expertos con top_k=2 (6.291.456 params LoRA + 4.100 params de router) |
| Longitud de contexto | Ventana de eventos del `StaticRingKVCache`: prefijo de pregunta + últimos 24 eventos; tramas de 80 ms a 12,5 Hz |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`model_delta.safetensors`, `normalizer.safetensors`) |

## Arquitectura y entrenamiento

LiveJev lee los estados ocultos congelados de Moshi 7B (`L25 + L32`, 8192 dimensiones, normalizados con z-score mediante `normalizer.safetensors`) y los procesa con un modelo simétrico para preguntas de llamante y de agente. El primer componente es un `StateActivityGate` de dos canales (`Linear(8192 -> 2)`, 16.386 parámetros) que predice `agent_word_event` (F1 de 95,1 %) y `caller_active` (F1 de 98,4 %); las tramas sin evento (80–84 %) evitan el cómputo del LM y mantienen `h_ev`. Un constructor causal de eventos emite en cada palabra del agente o cada 4 tramas activas del llamante (mean pooling) con un volcado inmediato de cola en la primera trama silenciosa.

El `PlatonicBridge` (8.389.632 parámetros) es un mapa lineal inicializado por ridge (8192 -> 1024) que proyecta los eventos de Moshi directamente a la capa 4 de `Qwen/Qwen3-Embedding-0.6B`, saltando las capas 0–3. Se alineó con InfoNCE contrastivo más destilación coseno/MSE sobre 11.823 enunciados LibriSpeech + AMI-IHM (CC-BY-4.0). El LM base congelado (capas 4–27) se adapta con un `TaskMoE-LoRA` de 4 expertos (rank 8, alpha 16,0 en `q_proj, v_proj, o_proj`) enrutado una vez por pregunta con top_k=2. El prefijo de opciones (`format_choice_prefix`) codifica las opciones candidatas en el prefijo cacheado y aporta +11,6 puntos en MINDS-14 Choice y +9,5 puntos en SLURP Choice.

La `ProsodyBranch` (4.531.207 parámetros) combina una proyección L25 (4096 -> 256) con una proyección acústica temprana opcional (L08+L12, 8192 -> 256), un GRU causal de 256 dimensiones y un acumulador causal de [media, máximo] activado por `caller_active`, fusionado e inyectado mediante tres rutas residuales con compuertas sigmoideas. La cabeza de respuesta (1.451.539 parámetros) soporta `yes_no`, `choice` y `score` ordinal CORAL (0–5, K <= 16), y la cabeza `READY/DEFER` (4.021.250 parámetros) es un GRU causal de 256 dimensiones modulado por FiLM. La regla de decisión en inferencia es un único corte fijo de 0,5 (`hand_rules: false`).

## Capacidades

- Detección de actividad de habla por lado (agente y llamante) en tiempo real a 12,5 Hz.
- Decisión en streaming sobre intención hablada, compromisos y tono vocal directamente desde estados ocultos de audio.
- Soporte de tres tipos de pregunta: `yes_no` (K=2), `choice` (K>2) y `score` ordinal CORAL (0–5).
- Cabecera `READY / DEFER` modulada por FiLM para decidir si hay información suficiente.
- Modelo simétrico: aplica el mismo procesamiento a llamante y agente.
- Sin ASR ni tokens de texto hablado en inferencia.
- Captura de información prosódica mediante la rama de prosodia dual (L25 y, opcionalmente, L08+L12).
- Conexión de eventos de voz con un espacio de embeddings de texto (Qwen3-Embedding-0.6B) mediante el PlatonicBridge.
- No se documentan capacidades de generación de texto, código, matemáticas ni visión.

## Casos de uso

- Agentes de voz de atención al cliente con detección de intención en tiempo real: el modelo decide cuándo el agente ha comprometido una respuesta (`READY/DEFER`) y detecta la reactividad del llamante a partir de las tramas de 80 ms, sin necesidad de transcribir audio.
- Verificación de compromisos en llamadas comerciales: el `StateActivityGate` y las cabezas `yes_no`/`score` permiten comprobar sobre 1.886 filas planificadas si el agente cumplió con una pregunta de compromiso, con una BA_end del 90,6 % en llamadas de temas no vistos.
- Análisis de llamadas con preguntas de elección: el prefijo de opciones cached (`format_choice_prefix`) permite clasificar entre múltiples resultados candidatos (por ejemplo, MINDS-14 o SLURP Choice) con Qwen3 atendiendo a todas las opciones mientras llegan los eventos de audio.
- Detección de tono y emoción en streaming: la `ProsodyBranch` alcanza 84,2 % de AUC 6-emo en CREMA-D y 82,2 % en RAVDESS sin el tap acústico temprano, útil para monitorizar satisfacción o urgencia en tiempo real.
- Integración como interfaz de decisión tipada sobre un modelo de voz existente: al leer directamente los estados ocultos de Moshi 7B, se puede acoplar a un despliegue de Moshi sin añadir una cascada ASR+LLM y con cómputo de LM nulo en el 80–84 % de las tramas.
- Modo `state-only` sin ASR para entornos con restricciones de privacidad: al no procesar transcripciones, el flujo se mantiene en representaciones latentes, lo que reduce la exposición de datos de texto asociados a la conversación.

## Benchmarks y rendimiento

Datos de la model card, sobre 173 llamadas de agente en temas no vistos (1.886 filas planificadas: 307 sí / 1.579 no; 5.129 pares totales), con corte fijo de 0,5 y sin reglas manuales, comparando validación (106 llamadas) y re-test:

| Métrica (filas planificadas, corte 0,5) | VAL (106 llamadas) | Re-Test (173 llamadas) | IC 95 % bootstrap (Re-Test) |
|---|---:|---:|---|
| Balanced Accuracy al final del turno (`BA_end`) | 91,6 % | 90,6 % | 87,9–93,0 % |
| Balanced Accuracy en el primer READY (`BA_commit`) | 91,0 % | 90,4 % | 87,7–92,7 % |
| TPR (`TPR_end` / `TPR_commit`) | 86,8 % / 86,5 % | 85,7 % / 86,3 % | 80,3–90,4 % / 81,– (no disponible completo) |

Métricas adicionales disponibles en la información proporcionada:

| Componente / Experimento | Métrica | Valor |
|---|---|---|
| `StateActivityGate` | F1 `agent_word_event` / `caller_active` | 95,1 % / 98,4 % |
| `PlatonicBridge` — LibriSpeech dev-clean (n=500) | R@1 antes -> después; R@5 | 43,2 % -> 99,4 %; 100,0 % |
| `PlatonicBridge` — AMI val (n=200) | R@1 antes -> después; R@5 | 42,5 % -> 95,0 %; 98,0 % |
| `PlatonicBridge` — retención post-fine-tuning (n=250) | R@1 / R@5 | 100,0 % / 100,0 % |
| Prefijo de opciones — MINDS-14 Choice | Incremento | +11,6 puntos |
| Prefijo de opciones — SLURP Choice | Incremento | +9,5 puntos |
| ProsodyBranch — CREMA-D (sin tap temprano) | AUC 6-emo | 84,2 % |
| ProsodyBranch — RAVDESS (sin tap temprano) | AUC 6-emo | 82,2 % |
| ProsodyBranch — tap temprano L08+L12 | Incremento BA | +0,8–2,2 puntos |

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,1 GB solo con los deltas y normalizador; el peso del backbone Moshi 7B y de Qwen3-Embedding-0.6B no está incluido en el tamaño del repo.
- GPU recomendadas: no disponibles. El modelo depende del backbone Moshi 7B congelado, por lo que se recomienda una GPU con capacidad suficiente para servirlo (no se especifica un modelo concreto en la información).
- Ajuste en GPU de consumo: no disponible.
- Opciones de despliegue: la librería declarada es `moshi`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: el diseño reporta 0,0 ms de cómputo de LM en el 80–84 % de las tramas sin evento; no se publican cifras de throughput ni latencia extremo a extremo.

## Comparativa con modelos similares

No disponible. No se han encontrado modelos comparables con las mismas características (modelo de decisión state-only sobre estados ocultos de Moshi 7B) en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación experimental; no se garantiza estabilidad ni soporte para producción.
- El modelo está diseñado para el dominio concreto de evaluación de intención y compromisos en diálogos; su rendimiento fuera de ese dominio no está validado.
- No es un modelo de generación de texto ni de transcripción: no debe esperarse salida textual arbitraria.
- Las métricas publicadas corresponden a un umbral fijo de 0,5; cambios en el umbral o en la longitud de la ventana de eventos (prefijo + 24 eventos) pueden variar los resultados.
- Los intervalos de confianza bootstrap de 5.000 muestras son amplios (por ejemplo, BA_end 87,9–93,0 %), lo que indica incertidumbre residual.
- La alineación voz-texto se entrenó con LibriSpeech + AMI-IHM (CC-BY-4.0); el comportamiento con acentos, idiomas o acústicas distintas a las de esos corpus no está documentado.
- La dependencia de `kyutai/moshiko-pytorch-bf16` y de una revisión concreta de Qwen3-Embedding-0.6B implica requisitos de versionado estrictos.
- No se documentan sesgos ni restricciones adicionales de licencia; la licencia Apache-2.0 permite uso comercial, pero el carácter experimental del checkpoint lo desaconseja sin validación propia.
- El repositorio tiene 2 descargas y 0 likes; no hay evidencia de uso o comunidad que avale el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/aj4700/LiveJev
- Paper referenciado (arXiv:2410.00037): https://arxiv.org/abs/2410.00037
- Paper referenciado (arXiv:2506.05176): https://arxiv.org/abs/2506.05176
- Modelo base LM: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Backbone de voz: https://huggingface.co/kyutai/moshiko-pytorch-bf16
