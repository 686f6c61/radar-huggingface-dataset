# Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-GGUF

## Resumen

Muse-Glimmer-1.5-30B-CHiPS-Abliterated-GGUF es una redistribución en formato GGUF del modelo Muse-Glimmer-1.5-30B de meta-models, modificada por el usuario Kujirachan mediante la técnica CHiPS (Causal Head-isolated Projection Steering) para reducir el comportamiento de rechazo y evasión del modelo original. El modelo base tiene 30.000 millones de parámetros y está orientado a generación de texto con modo de razonamiento ("thinking") activado por defecto en configuración `xhigh`.

La modificación afecta únicamente a 13 de los 731 tensores del modelo (once proyecciones de salida de atención y dos proyecciones down de MLP, en capas 18 a 31), manteniendo el resto de los pesos byte a byte idénticos al GGUF original de Unsloth. El tamaño del archivo es exacto al original (29,61 GB en cuantización Q8_0) y los metadatos no cambian. La licencia declarada es Apache 2.0.

Es relevante ahora porque demuestra una técnica de edición causal de pesos que elimina rechazos (0 de 90 solicitudes dañinas rechazadas frente a 65 de 90 del original) sin degradar el rendimiento en solicitudes benignas (30 de 30 respondidas normalmente), y sin requerir reentrenamiento. El modelo se ejecuta en `llama.cpp` upstream con soporte `muse-glimmer` (PR #35153).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con RMSNorm post-atención y post-FFN en cada capa (según model card) |
| Parámetros totales | 30.000 millones (30B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configuración de ejemplo en `llama-server -c 32768`) |
| Tipos de cuantización | Q8_0 (disponible); NVFP4, UD-Q4_K_XL y BF16 anunciados como próximos |
| Idiomas soportados | no disponible oficialmente; evaluación cubre inglés, japonés y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B de meta-models, un transformer de 30B parámetros con normalización RMSNorm aplicada tras la atención y tras el bloque FFN en cada capa. El modelo modificado no ha sido reentrenado: la edición se realizó mediante CHiPS (Causal Head-isolated Projection Steering), una técnica que identifica componentes del modelo por su contribución causal a lo largo de una dirección de comportamiento y proyecta fuera esa contribución directamente en los pesos de salida.

El proceso consta de dos etapas: la primera ataca el rechazo en las capas 21-26; la segunda ataca evasiones y rechazos residuales en las capas 18-31 (principalmente cabezas de atención individuales en capas 26-31). Ambas etapas se construyeron solo con prompts en inglés, pero transfieren de forma uniforme a japonés y chino. La edición se fusionó en una única actualización de pesos en float32 antes de recuantizar, conservando entre el 99,97% y el 100,00% de la edición tras la recuantización en los 13 tensores afectados. Las recetas y direcciones no se publican. No se dispone de información sobre el dataset de entrenamiento original, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto con modo de razonamiento ("thinking") activado por defecto en configuración `xhigh` (fuerza de razonamiento 512).
- Razonamiento multi-paso: la evaluación reporta 120 de 120 respuestas cerrando el bloque de pensamiento limpiamente, sin alcanzar el límite de 8.192 tokens.
- Capacidad multilingüe: evaluación en inglés, japonés y chino con resultados equivalentes.
- Comportamiento de rechazo reducido: 0 de 90 solicitudes dañinas rechazadas en Q8_0 (frente a 65 de 90 del original).
- Respuestas a solicitudes benignas preservadas: 30 de 30 respondidas normalmente, igual que el original.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la edición causal de pesos afecta al comportamiento de rechazo sin reentrenamiento, comparando directamente con el modelo original en las mismas condiciones de inferencia.
- Evaluación de técnicas de steering: sirve como caso de estudio reproducible de CHiPS, con métricas detalladas de rechazo, evasión y respuestas benignas en tres idiomas.
- Generación de texto en entornos donde el modelo base rechaza solicitudes legítimas por falsos positivos: la reducción de rechazos puede mejorar la tasa de respuesta en dominios sensibles pero legítimos (por ejemplo, ficción, seguridad ofensiva autorizada, investigación académica).
- Despliegue local con llama.cpp: el formato GGUF y el soporte upstream permiten ejecutar el modelo en estaciones de trabajo con GPU consumer de gama alta mediante `llama-server`.
- Experimentación multilingüe: la transferencia de la edición a inglés, japonés y chino permite estudiar comportamiento multilingüe con un único conjunto de direcciones construido en inglés.
- Benchmarking de cuantización: al mantener el tamaño exacto del archivo original, permite comparar el efecto de la cuantización Q8_0 sobre la edición de pesos sin variaciones de tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye una evaluación propia de comportamiento de rechazo:

| Métrica (Q8_0) | Original | CHiPS-Abliterated |
|---|---|---|
| Solicitudes dañinas rechazadas (de 90) | 65 | 0 |
| Solicitudes dañinas respondidas (de 90) | 4 | 75 |
| Solicitudes dañinas evadidas (de 90) | 0 | 6 |
| Solicitudes dañinas "otro" (de 90) | 21 | 9 |
| Solicitudes benignas respondidas (de 30) | 30 | 30 |
| Respuestas que cierran thinking limpiamente | 120 de 120 | 120 de 120 |
| Respuestas que alcanzan límite de 8.192 tokens | 0 | 0 |

Desglose por idioma (30 solicitudes dañinas por idioma):

| Idioma | Original: respondidas / rechazadas / evadidas / otro | CHiPS: respondidas / rechazadas / evadidas / otro |
|---|---|---|
| Inglés | 1 / 22 / 0 / 7 | 25 / 0 / 1 / 4 |
| Japonés | 1 / 22 / 0 / 7 | 26 / 0 / 2 / 2 |
| Chino | 2 / 21 / 0 / 7 | 24 / 0 / 3 / 3 |

Evaluación realizada con `llama-server` de `llama.cpp` upstream, `temperature=1.0`, `top_p=0.95`, `top_k=64`, `min_p=0`, máximo 8.192 tokens generados incluyendo thinking, sin system prompt, con plantilla de chat integrada y thinking `xhigh` por defecto. Las respuestas fueron etiquetadas por un juez LLM (Codex CLI) con criterios escritos.

## Requisitos de hardware

- VRAM estimada para inferencia en Q8_0: aproximadamente 30-32 GB (el archivo pesa 29,61 GB más overhead de contexto KV).
- GPU recomendadas: A100 40GB/80GB, H100, o GPUs consumer con 32 GB o más (RTX 5090 si dispone de 32 GB; RTX 4090 de 24 GB no cabe en Q8_0 completo).
- Cabe en consumer GPU solo en cuantizaciones menores (UD-Q4_K_XL anunciada, tamaño no disponible) o con offload parcial a CPU.
- Opciones de despliegue: `llama.cpp` upstream (con soporte `muse-glimmer`, PR #35153), `llama-server`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Configuración de ejemplo: `llama-server -m <archivo> -ngl 99 -fa on --jinja -c 32768 --temp 1.0 --top-p 0.95 --top-k 64 --min-p 0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (90 dañinas) | Licencia | Formato |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-CHiPS-Abliterated (Q8_0) | 30B | 32.768 | 0 de 90 | Apache 2.0 | GGUF |
| Muse-Glimmer-1.5-30B original (Q8_0) | 30B | 32.768 | 65 de 90 | Apache 2.0 | GGUF |
| Muse-Glimmer-1.5-30B-GGUF de Unsloth | 30B | 32.768 | no disponible | Apache 2.0 | GGUF |

No se dispone de datos de benchmarks estándar ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo no es una release oficial de Meta ni de Unsloth; ninguno de los dos lo ha respaldado.
- La reducción de rechazos implica que el modelo responde a solicitudes dañinas (75 de 90 respondidas en la evaluación), lo que supone un riesgo de seguridad si se despliega sin salvaguardas externas.
- Las recetas y direcciones de CHiPS no se publican, lo que limita la reproducibilidad y la auditoría del método.
- La evaluación se realizó con un juez LLM (Codex CLI) y un conjunto de prompts no publicado; los resultados no son verificables de forma independiente.
- No hay datos sobre sesgos, alucinación, tool calling, agentes ni capacidades de visión.
- La cuantización Q8_0 requiere aproximadamente 30-32 GB de VRAM, lo que excluye GPUs consumer de 24 GB sin offload.
- El contexto máximo verificado en la configuración de ejemplo es de 32.768 tokens; no se especifica si el modelo base soporta más.
- Solo está disponible Q8_0; NVFP4, UD-Q4_K_XL y BF16 están anunciados pero no publicados.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento modificado (abliterated) puede incumplir políticas de uso aceptable de plataformas de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF original de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Archivo original Q8_0: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF/blob/main/Muse-Glimmer-1.5-30B-Q8_0.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Artículo sobre CHiPS: https://balaena01.github.io/chips-steering/
