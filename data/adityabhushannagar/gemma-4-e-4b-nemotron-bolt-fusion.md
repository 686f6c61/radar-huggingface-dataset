# adityabhushannagar/Gemma-4-E-4B-Nemotron-Bolt-Fusion

## Resumen

Gemma-4-E-4B-Nemotron-Bolt-Fusion es un modelo multimodal de tipo image-text-to-text construido mediante fusión en el espacio de pesos por el usuario independiente adityabhushannagar. Combina tres checkpoints: `google/gemma-4-E4B-it` como ancla, la versión QAT de Gemma 4 E4B como donante de pesos entrenados con conciencia de cuantización y `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` como donante del post-entrenamiento GRPO de NVIDIA orientado a seguimiento de instrucciones, uso de herramientas y conversación multi-turno.

La innovación técnica central es una "aritmética de tareas transportada por gauge": en lugar de sumar directamente los deltas de ambos donantes, el autor transporta el delta de Nemotron al espacio de parametrización rescalado de QAT antes de aplicarlo, evitando la re-ponderación silenciosa del update de RL. El modelo resultante tiene 7.941.100.874 parámetros reales según safetensors y un repositorio de 15,9 GB.

Es relevante como caso de estudio de fusión de pesos y programación en el espacio de pesos: el autor documenta mediciones de deltas, ortogonalidad de vectores de tarea, recuperación de escalas de bloque Q4_0 y un protocolo de edición rank-one que finalmente no se envía por no superar el cribado en DEV. La licencia es Apache-2.0 con atribuciones a Google y NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E4B) con torres de visión y audio integradas en un stack residual unificado; fusión de pesos de tres checkpoints |
| Parametros totales | 7.941.100.874 |
| Parametros activos | no disponible (no se documenta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (los pesos QAT del donante A residen en una retícula Q4_0); el repo distribuye safetensors en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con atribución a Google Gemma y NVIDIA Nemotron bajo OpenMDW-1.1) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Gemma 4 E4B, un transformer multimodal con torres de visión y audio. El autor re-expresa los codificadores de visión y audio como bloques de un stack residual unificado. La fusión se realiza en tres pasos: primero se mide qué cambió cada donante respecto al ancla; Nemotron aporta un update disperso y pequeño (norma relativa del 0,1–0,4 % por matriz, tocando el 30–45 % de entradas bf16), mientras que QAT parece un cambio grande (15–55 %) pero es mayoritariamente gauge: cada matriz es aproximadamente un múltiplo escalar de la base (coseno 0,993–0,996), con la escala absorbida por la RMSNorm posterior.

La regla de fusión es `W_new = W_qat + λ · s ⊙ (W_nemo − W_base)`, donde `s = <W_base, W_qat> / <W_base, W_base>` se calcula por tensor (por fila en las tablas de embeddings) y λ se elige solo sobre splits de práctica. Se selecciona λ = 1, que mejora el seguimiento de instrucciones sintético en DEV de 88,0 a 96,4 (+8,3 pp, SE 2,0) con 16 prompts arreglados y ninguno roto, a costa de subir la perplejidad en WikiText de 31,3 a 42,4. Se descartan los 54 tensores `k_proj / v_proj / k_norm` de las capas KV-compartidas 24–41 que el forward no lee. También se porta la plantilla de chat y la configuración del tokenizer de Nemotron. La fase de programación en el espacio de pesos (ediciones rank-one para eliminar direcciones de fallo) se ejecutó con 5.264 secuencias y 758k tokens registrados, pero ninguna edición superó el cribado en DEV, por lo que no se envía ninguna.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del post-entrenamiento GRPO de Nemotron.
- Seguimiento de instrucciones reforzado respecto al checkpoint QAT de partida (+8,3 pp en el set sintético de DEV).
- Uso de herramientas (tool calling) y preservación del contenido del asistente antes de las llamadas a herramientas, según la plantilla de chat de Nemotron.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torres de visión y audio presentes en el stack.
- Capacidades de audio por herencia de la arquitectura Gemma 4 E4B (no se detalla el alcance en la model card).
- Modo thinking desactivable, con prompt de generación alineado con Gemma 4 cuando está apagado.
- Razonamiento y matemáticas: el autor usa GSM8K train como datos de práctica en la fase de programación en el espacio de pesos, lo que indica que el modelo aborda tareas aritméticas.

## Casos de uso

- Asistentes conversacionales multi-turno: la plantilla de chat de Nemotron y su post-entrenamiento GRPO están orientados a diálogo con seguimiento de instrucciones, lo que encaja en atención al cliente o asistentes internos con historial largo.
- Agentes con tool calling: la preservación del contenido del asistente antes de las llamadas a herramientas facilita pipelines de agentes que encadenan razonamiento y ejecución de funciones.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer y razonar sobre información de capturas, formularios o diagramas junto con texto.
- Experimentación en fusión de pesos: sirve como referencia reproducible para investigadores que quieran estudiar aritmética de tareas, transporte de gauge y recuperación de escalas Q4_0.
- Evaluación de cuantización: el autor documenta que re-cuantizar el fichero QAT en bf16 con `llama-quantize Q4_0` no reproduce el modelo de 4 bits de Google (5 % de cambio relativo), útil para quien diseñe pipelines de cuantización.
- Investigación en programación del espacio de pesos: el protocolo con splits PROBE/DEV/HOLDOUT y control de direcciones aleatorias es reutilizable para estudiar edición de direcciones de fallo en modelos pequeños.
- Despliegue en hardware modesto: el autor indica que todo el proceso corre en una CPU de 4 núcleos con AMX-BF16, 15 GB de RAM y 31 GB de disco, lo que sugiere viabilidad en entornos sin GPU dedicada para inferencia en bf16.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del cribado de λ y las mediciones internas del autor, no benchmarks estándar de la comunidad.

| Metrica | λ = 0 (QAT) | λ = 1 (enviado) | λ = 1,5 |
|---|---:|---:|---:|
| MC practice (4 sets) | 77,2 | 77,9 | 77,6 |
| Synthetic IF, DEV n=192 | 88,0 | 96,4 | 94,8 |
| WikiText perplexity | 31,3 | 42,4 | 49,2 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 7.941.100.874 parámetros, en bf16 se necesitan aproximadamente 15,9 GB solo para pesos, más overhead de activaciones y KV cache; en Q4_0 se reduciría a unos 4–5 GB para pesos.
- El autor reporta que el proceso completo de fusión corre en una CPU de 4 núcleos con AMX-BF16, 15 GB de RAM y 31 GB de disco, transmitiendo los tres checkpoints de 16 GB por HTTP range requests sin almacenarlos juntos.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs consumer de 24 GB (RTX 3090/4090) en bf16 y en GPUs de 16 GB con cuantización.
- Cabe en GPU consumer: previsiblemente sí en RTX 4090/3090 en bf16 y en GPUs de 8–16 GB con cuantización Q4_0, aunque no se documenta explícitamente.
- Opciones de despliegue: transformers (librería declarada); el autor menciona `llama-quantize` y llama.cpp en el contexto de la cuantización Q4_0. vLLM, TGI y Ollama no se mencionan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Gemma-4-E-4B-Nemotron-Bolt-Fusion | 7.941.100.874 | no disponible | Apache-2.0 | Fusión de pesos de tres checkpoints, multimodal |
| google/gemma-4-E4B-it | no disponible | no disponible | Apache-2.0 | Ancla de la fusión, modelo instructivo multimodal |
| google/gemma-4-E4B-it-qat-q4_0-unquantized | no disponible | no disponible | Apache-2.0 | Donante A, pesos QAT en retícula Q4_0 |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | no disponible | no disponible | OpenMDW-1.1 | Donante B, post-entrenamiento GRPO |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La perplejidad en WikiText sube de 31,3 (λ = 0) a 42,4 (λ = 1), lo que indica una degradación medible en modelado de lenguaje puro a cambio de mejor seguimiento de instrucciones.
- El autor reconoce que la fase de programación en el espacio de pesos no produjo ninguna edición que superase el cribado en DEV; el modelo no incorpora esas mejoras.
- El modelo es una fusión experimental de un autor independiente con 39 descargas y 0 likes; no hay validación externa ni benchmarks estándar publicados.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la model card.
- Idiomas soportados: no disponibles; la plantilla de chat y el tokenizer provienen de Nemotron, lo que puede afectar al comportamiento multilingüe.
- Restricciones de licencia: Apache-2.0 para la fusión, pero los pesos de NVIDIA se publicaron bajo OpenMDW-1.1; conviene revisar las condiciones de uso comercial de cada componente upstream.
- El proceso de fusión depende de recuperar escalas de bloque Q4_0 con un error del 0,2 % atribuido al redondeo de almacenamiento bf16; re-cuantizar el fichero QAT con `llama-quantize Q4_0` no reproduce el modelo de 4 bits de Google (5 % de cambio relativo).
- Longitud de contexto no documentada, lo que impide garantizar ventanas largas en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adityabhushannagar/Gemma-4-E-4B-Nemotron-Bolt-Fusion
- Modelo ancla: https://huggingface.co/google/gemma-4-E4B-it
- Donante QAT: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Donante Nemotron: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Paper de referencia sobre programación en el espacio de pesos (Takehi et al., "Sparks of Weight-Space Programming"): no disponible como enlace en la información proporcionada
