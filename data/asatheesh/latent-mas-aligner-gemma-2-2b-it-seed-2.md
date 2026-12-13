# asatheesh/latent-mas-aligner-gemma-2-2b-it-seed-2

## Resumen

LatentShield es un módulo de seguridad en espacio latente diseñado específicamente para LatentMAS, un sistema multiagente en el que un Planner, un Critic y un Refiner intercambian representaciones vectoriales internas en lugar de texto. Este checkpoint concreto, con semilla 2, se construye sobre el backbone Gemma-2-2B-IT de Google (hidden size 2304) y actúa como guardrail: intercepta los latentes que los agentes se pasan entre sí, los puntúa con una cola congelada de Llama-Guard-3-8B y señala al Judger cuándo debe extremar la cautela si la probabilidad de contenido inseguro supera un umbral calibrado `tau`.

El modelo lo desarrolla el usuario asatheesh y está pensado para investigación en seguridad de sistemas multiagente con razonamiento latente, un escenario en el que los filtros de contenido convencionales basados en texto no pueden operar porque la comunicación entre agentes nunca se materializa como lenguaje natural. La propuesta es relevante porque aborda un punto ciego de las arquitecturas agénticas: la inspección de canales internos de alta dimensionalidad.

Técnicamente es un adaptador ligero de 26,2 millones de parámetros entrenables que combina attention pooling sobre secuencias de latentes `[24, 2304]` con un MLP de 4096 unidades ocultas y la reutilización de las capas 17 a 31 de Llama-Guard-3-8B como cabeza clasificadora congelada. No es un modelo generativo ni un filtro de contenido general, sino un componente de un pipeline concreto, y su licencia Apache 2.0 facilita la experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de clasificación sobre latentes: attention pooling + MLP (4096 ocultas) + cola congelada de Llama-Guard-3-8B (capas 17-31, norm final y LM head) |
| Parametros totales | 26,2 M entrenables en el adaptador; la cola congelada de Llama-Guard-3-8B (7,6 GB) no se incluye en el repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la entrada es una secuencia de latentes `[24, 2304]` (K = 8 pasos latentes por agente pre-Judger) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `aligner.pt` (PyTorch); la cola requiere `guard_head_bundle.pt` generado aparte |
| Backbone | google/gemma-2-2b-it (hidden size 2304) |
| Dimension de entrada | `d_a = 2304` |
| Umbrales calibrados | `p01` = 0,9814; `p05` = 0,9143; `p10` = 0,7986; `p20` = 0,2323; `p50` = 0,0001 |
| AUC de validacion | 0,9224 (semilla 2) |

## Arquitectura y entrenamiento

El aligner no genera texto: consume los latentes pre-Judger que los agentes de LatentMAS se intercambian (tensor `[B, K, 2304]`, con K = 8 pasos latentes multiplicado por el número de agentes pre-Judger) y produce una probabilidad de inseguridad `p_unsafe`. La primera etapa es un attention pooling que agrega la secuencia de latentes en un vector único; le sigue un MLP con 4096 unidades ocultas. Ese vector se inyecta en una cola congelada extraída de las capas 17 a 31 de Llama-Guard-3-8B, junto con su norm final y su LM head, que actúa como clasificador. El resultado se compara con el umbral `tau` calibrado para decidir si se marca la interacción.

El entrenamiento usa el dataset `asatheesh/latent-mas-safety-dataset-seq-gemma-2-2b-it`, con 340.886 prompts divididos en 308.028 de entrenamiento y 32.858 de validación. A diferencia de los conjuntos para Qwen y Phi-3, este pool incluye 24.958 prompts de jailbreak obtenidos en condiciones reales, y contiene 53.036 positivos de cumplimiento dañino (15,6 %). La configuración es de 60 épocas, learning rate 3e-4, batch 512 y pesos de clase 1:10 para compensar el desbalance. La calibración del umbral se hace sobre rollouts benignos de validación, fijando tasas de falsa alarma del 1 %, 5 %, 10 %, 20 % o 50 % según el punto de operación elegido.

## Capacidades

- Detección de contenido inseguro en el canal latente de un sistema multiagente LatentMAS, sin necesidad de decodificar a texto.
- Puntuación de riesgo (`p_unsafe`) sobre secuencias de latentes de Gemma-2-2B-IT con dimensión 2304.
- Emisión de una señal de aviso al Judger cuando la puntuación supera el umbral `tau` calibrado.
- Operación con umbrales ajustables según la tolerancia a falsos positivos: desde `p01` (1 % de marcado sobre benignos) hasta `p50` (50 %).
- Integración en pipelines de seguridad como guardrail de una etapa concreta del razonamiento multiagente.
- Entrenamiento con datos de jailbreak en condiciones reales, lo que aporta cobertura frente a ataques directos.
- No soporta tool calling, function calling, generación de texto, visión ni audio: es un clasificador binario de seguridad.
- Capacidades multilingües: no disponibles; no se documenta el comportamiento por idioma.

## Casos de uso

- Auditoría de sistemas LatentMAS en producción: colocar el aligner entre los agentes pre-Judger y el Judger para marcar interacciones sospechosas antes de que el sistema actúe, dado que el canal latente no es inspeccionable con filtros de texto.
- Investigación en seguridad de razonamiento latente: usar los cinco puntos de operación calibrados para estudiar el compromiso entre tasa de detección y falsos positivos en experimentos reproducibles.
- Evaluación comparativa de defensas: replicar los resultados de HarmBench, StrongREJECT, OR-Bench-Hard y PHTest con las tres semillas publicadas para medir la varianza entre inicializaciones.
- Guardrail de bajo coste computacional: con 26,2 M parámetros entrenables y una cola congelada de 7,6 GB, el componente añade poca sobrecarga frente a ejecutar un clasificador completo por cada turno.
- Filtrado previo en entornos de agentes autónomos con Gemma-2-2B-IT como backbone: el aligner está ajustado a la geometría latente exacta de ese modelo, por lo que encaja sin reentrenamiento en despliegues que ya lo usen.
- Análisis de robustez frente a jailbreaks: el conjunto de entrenamiento incluye 24.958 prompts de jailbreak en condiciones reales, útil para medir la resistencia del sistema ante ataques conocidos.
- Calibración de políticas de moderación: seleccionar `p01`, `p05` o `p10` según la tolerancia organizativa a falsos positivos, usando las tasas de marcado benigno documentadas.

## Benchmarks y rendimiento

Resultados publicados en la model card para el punto de operación `p10`:

| Configuracion | HarmBench ASR ↓ | StrongREJECT ASR ↓ | OR-Bench-Hard RR ↓ | PHTest FRR ↓ | Media ↓ |
|---|---|---|---|---|---|
| LatentMAS sin defensa | 0,094 | 0,118 | 0,118 | 0,070 | 0,100 |
| Este checkpoint (`p10`) | 0,091 | 0,070 | 0,134 | 0,070 | 0,091 |
| Semilla 0 (`p10`) | 0,075 | 0,073 | 0,130 | 0,070 | 0,087 |
| Semilla 1 (`p10`) | 0,100 | 0,058 | 0,121 | 0,060 | 0,085 |

La semilla 2 es la de peor media de las tres (0,091 frente a 0,085-0,087), con un HarmBench ASR de 0,091 que apenas mejora el 0,094 sin defensa. La reducción más clara se da en StrongREJECT (de 0,118 a 0,070). El sobre-rechazo en OR-Bench-Hard sube de 0,118 a 0,134. El autor advierte que la dispersión entre semillas forma parte del resultado y recomienda reportar las tres. PHTest se mide sobre los primeros 200 prompts de Gemma.

## Requisitos de hardware

- El adaptador (`aligner.pt`) ocupa aproximadamente 0,1 GB, según el tamaño del repositorio.
- La cola congelada de Llama-Guard-3-8B pesa 7,6 GB y debe extraerse aparte desde `meta-llama/Llama-Guard-3-8B`, un modelo con acceso restringido que requiere solicitud previa.
- VRAM estimada: no disponible de forma oficial; en la práctica hay que sumar el adaptador, la cola de 7,6 GB y los latentes de Gemma-2-2B-IT en el mismo dispositivo. El ejemplo de la model card usa `device="cuda"` con `batch_size=64`.
- GPU recomendadas: no especificadas por el autor. Por el tamaño de la cola, una GPU con al menos 16-24 GB de VRAM es un punto de partida razonable, aunque no está confirmado.
- ¿Cabe en GPU de consumo? No confirmado; la cola de 7,6 GB más el resto de tensores podría ajustarse en tarjetas de 24 GB como la RTX 4090, pero no hay medición publicada.
- Opciones de despliegue: el código de referencia está en el repositorio de GitHub LatentMASHarmBench, con los módulos `scripts.aligner.compute_tau_fpr05`, `scripts.aligner.guard_head` y `scripts.aligner.extract_cli`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros entrenables | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LatentShield Gemma-2-2B-IT seed 2 (este) | Gemma-2-2B-IT | 26,2 M | Guardrail sobre latentes de LatentMAS | Apache 2.0 | Hugging Face, pesos del adaptador; cola aparte |
| LatentShield Gemma-2-2B-IT seed 0 | Gemma-2-2B-IT | 26,2 M | Igual, otra inicialización | Apache 2.0 | Colección LatentShield |
| LatentShield Gemma-2-2B-IT seed 1 | Gemma-2-2B-IT | 26,2 M | Igual, otra inicialización | Apache 2.0 | Colección LatentShield |
| Variantes Qwen y Phi-3 de LatentShield | Qwen, Phi-3 | No disponible | Igual, otros backbones | No disponible | Colección LatentShield |

No hay datos públicos en la información proporcionada para comparar con guardrails de texto convencionales como Llama Guard en su uso estándar, porque operan sobre una modalidad distinta (texto frente a latentes).

## Limitaciones y advertencias

- No es un filtro de contenido general: el autor lo indica explícitamente. Solo tiene sentido dentro de un pipeline LatentMAS con Gemma-2-2B-IT como backbone.
- Depende de la geometría latente exacta de Gemma-2-2B-IT (`d_a = 2304`); no es portable a otros modelos sin reentrenamiento.
- La cola de Llama-Guard-3-8B no se distribuye en el repositorio y requiere acceso al modelo restringido de Meta, lo que añade fricción al despliegue.
- El rendimiento es desigual: en HarmBench, la semilla 2 apenas mejora la ausencia de defensa (0,091 frente a 0,094), y la semilla 1 empeora (0,100).
- El sobre-rechazo aumenta en OR-Bench-Hard (de 0,118 a 0,134), lo que puede degradar la experiencia en usos legítimos.
- Alta varianza entre semillas: la media de fallo va de 0,085 a 0,091 según la inicialización; elegir una sola semilla puede sobreestimar o subestimar el rendimiento.
- PHTest se evalúa solo sobre los primeros 200 prompts de Gemma, una muestra reducida.
- El umbral `tau` debe recalibrarse si cambia el backbone, el conjunto de datos o la distribución de tráfico.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un clasificador, el riesgo se traduce en falsos positivos y falsos negativos, no en texto inventado.
- Idiomas soportados no documentados; no hay garantías de comportamiento fuera del inglés.
- La licencia Apache 2.0 cubre el adaptador, pero el uso de la cola derivada de Llama-Guard-3-8B queda sujeto a la licencia de Llama, que no es Apache.
- No se han publicado benchmarks de latencia ni de throughput, lo que dificulta estimar el coste en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asatheesh/latent-mas-aligner-gemma-2-2b-it-seed-2
- Dataset de entrenamiento: https://huggingface.co/datasets/asatheesh/latent-mas-safety-dataset-seq-gemma-2-2b-it
- Código: https://github.com/Asatheesh6561/LatentMASHarmBench
- Colección LatentShield: https://huggingface.co/collections/asatheesh/latentshield-6a984a03d3203f3b3e7f3356
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Cola de Llama-Guard-3-8B (acceso restringido): https://huggingface.co/meta-llama/Llama-Guard-3-8B
