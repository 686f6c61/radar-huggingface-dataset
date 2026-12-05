# alexwkleung/Qwen3.6-35B-A3B-Pruned-E128-W448-GGUF

## Resumen

Qwen3.6-35B-A3B-Pruned-E128-W448 es un derivado experimental del modelo Qwen3.6-35B-A3B de Alibaba, publicado por el desarrollador independiente alexwkleung. Se trata de un checkpoint podado estructuralmente en formato GGUF para llama.cpp, cuyo objetivo es reducir el consumo de memoria de los expertos enrutados (MoE) hasta un tamaño que quepa en una máquina Apple Silicon de 16 GB con cuantización de 4 bits, algo que la cuantización de 2 bits del modelo completo no lograba con la misma calidad.

El modelo parte del GGUF UD-Q4_K_S de unsloth y aplica una poda de expertos no uniforme por capa (de 256 a entre 101 y 217 expertos, con media de 128) y una reducción de anchura de cada experto (de 512 a 448 neuronas). No hay reentrenamiento ni fine-tuning: es una transformación puramente estructural guiada por estadísticas de enrutamiento recogidas con `llama-imatrix` sobre sesiones reales de un agente de código.

Es relevante ahora porque demuestra una vía práctica para llevar modelos MoE grandes a hardware de consumo mediante poda selectiva de expertos, con un checkpoint de 9,30 GiB que conserva el enrutamiento top-8 original. No obstante, es un artefacto experimental: requiere un parche de 27 líneas para cargar en llama.cpp estándar y no ha sido evaluado con benchmarks formales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal y atención completa (derivada de Qwen3.6-35B-A3B), podada estructuralmente |
| Parametros totales | 16.530.731.648 (según safetensors del modelo base); el GGUF podado pesa 9,30 GiB |
| Parametros activos | no disponible (el enrutamiento top-8 se mantiene, pero el número de expertos por capa varía) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados: gate/up Q4_K, down IQ4_NL. Ruta always-on (atención, atención lineal, experto compartido, embeddings, salida): Q6_K. Router y norms: F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer MoE que combina capas de atención completa con capas de atención lineal y un experto compartido siempre activo. La variante podada conserva esa estructura pero modifica dos dimensiones: el número de expertos enrutados por capa y la anchura de cada experto. Los expertos se seleccionaron de forma greedy por masa de enrutamiento marginal, de modo que las capas con enrutamiento plano conservan más expertos que las concentradas; cada capa retiene los expertos que cubren el 86,6 % de la masa de enrutamiento (peor capa: 83,3 %), frente al 66,1 % que supondría retener 128 uniformemente. Cada experto conservado mantiene sus 448 neuronas intermedias de mayor puntuación según norma L2 de la columna `down` multiplicada por la activación RMS de entrada (estilo Wanda).

No hubo reentrenamiento ni RLHF/DPO. La calibración se hizo con `llama-imatrix` sobre unos 120k tokens (30 chunks) de sesiones reales del agente de código Reika, incluyendo su system prompt, 10 esquemas de herramientas y las llamadas y resultados de herramientas renderizados con la plantilla de chat del modelo. La ruta always-on se recuantizó de Q8_0 a Q6_K con `llama-quantize`, fijando los tensores de expertos para que pasaran sin cambios. El plan exacto de expertos y neuronas conservados por capa está en `Qwen3.6-35B-A3B-Pruned-E128-W448.plan.json`.

## Capacidades

- Generación de texto conversacional y razonamiento de múltiples pasos, heredados del modelo base.
- Llamadas a herramientas (tool calling) y uso de esquemas de funciones, validado en pruebas de humo con llamadas limpias.
- Uso como agente de codificación en CLI, con sesiones largas de agente (probado como modelo diario en Reika desde el 24 de octubre de 2026).
- Respuestas de razonamiento extensas (se probó una respuesta de unos 4k tokens que convergió correctamente).
- Capacidades multilingües: no disponibles (no se documentan idiomas).
- Capacidades de visión: no incluidas; el repo no trae mmproj y la visión con el LM podado no se ha probado.

## Casos de uso

- Agente de codificación en local sobre Apple Silicon: el modelo está calibrado precisamente con sesiones de un agente de código (prompt de sistema, esquemas de herramientas y resultados), por lo que encaja en flujos de CLI con tool calling en máquinas de 16 GB.
- Asistente de programación en portátiles con memoria limitada: con 9,30 GiB de pesos y cuantización de 4 bits en los expertos, permite ejecutar un MoE grande donde la cuantización de 2 bits del modelo completo no cabía con calidad aceptable.
- Prototipado de agentes con llama.cpp: sirve para experimentar con enrutamiento MoE podado y comparar el comportamiento frente al modelo completo en tareas de código.
- Generación de código en pipelines de desarrollo: sus llamadas a herramientas limpias permiten integrarlo en scripts que invocan funciones o editan ficheros, siempre que se valide el harness concreto.
- Evaluación de técnicas de poda: útil como caso de estudio reproducible (plan JSON, parche, métricas KL) para investigadores que estudien compresión de MoE.
- Despliegue en entornos sin GPU dedicada: funciona en CPU y Metal vía llama.cpp, lo que permite probarlo en estaciones de trabajo sin acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo aporta una comparación de divergencia KL contra el modelo sin podar (UD-Q4_K_S) sobre texto de sesiones de Reika no usado en calibración, con 8 chunks de 2048 tokens, solo CPU:

| Build | Tamano | KL media | KL mediana | Mismo token top |
|---|---|---|---|---|
| unsloth UD-IQ2_M (modelo completo, 2 bits) | 10,73 GiB | 0,715 | 0,109 | 75,7 % |
| podado, 128 expertos, anchura completa, Q8_0 always-on | 10,87 GiB | 0,504 | 0,036 | 82,3 % |
| podado, anchura 448, Q8_0 always-on | 9,72 GiB | 0,622 | 0,067 | 79,2 % |
| este fichero (anchura 448, Q6_K always-on) | 9,30 GiB | 0,651 | 0,070 | 78,8 % |

El ruido es de aproximadamente ±0,02 en KL media y ±0,45 puntos en mismo token top. Los valores absolutos están inflados porque `llama-perplexity` tokeniza los tokens especiales de la plantilla de chat como texto plano, así que solo son comparables entre filas de esta tabla. El autor reporta además una velocidad de decodificación observada de 23–25 t/s en un MacBook Air M2 (16 GB, Metal) en el mejor caso (servidor recién arrancado y contexto corto), que baja a 14–17 t/s en sesiones de agente largas.

## Requisitos de hardware

- VRAM/RAM estimada: 9,30 GiB de pesos en el fichero; se necesita margen adicional para el contexto KV, por lo que 16 GB de memoria unificada es el mínimo práctico observado.
- GPU recomendadas: no hay datos para GPU dedicadas; el autor solo documenta uso en Apple Silicon (Metal) y CPU.
- Cabe en GPU de consumo: no verificado; por tamaño (9,30 GiB) cabría en GPUs de 12–16 GB, pero no se ha probado.
- Opciones de despliegue: llama.cpp con el parche incluido en el repo (27 líneas, `0007-*.patch`); sin el parche, llama.cpp rechaza el fichero con el error `key qwen35moe.expert_count has wrong type arr but expected type u32`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 23–25 t/s en M2 MacBook Air (16 GB) en condiciones óptimas; 14–17 t/s en sesiones largas. Son rangos observados, no benchmarks controlados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Pruned-E128-W448 (este) | 16,5B (GGUF podado) | no disponible | Apache 2.0 | GGUF, requiere parche | Experimental, sin benchmarks |
| Qwen3.6-35B-A3B (base) | 35B (MoE, activos no disponibles) | no disponible | Apache 2.0 | Pesos completos | Referencia sin podar |
| unsloth UD-IQ2_M (Qwen3.6-35B-A3B) | 35B (MoE) | no disponible | Apache 2.0 | GGUF | Cuantización de 2 bits, 10,73 GiB, KL media 0,715 |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No carga en llama.cpp estándar: requiere aplicar el parche incluido en el repo; sin él, el cargador rechaza el fichero.
- No ha sido evaluado con benchmarks: la única evidencia de calidad es la divergencia KL frente al modelo sin podar en el dominio de calibración, más pruebas de humo y uso anecdótico diario.
- Calibrado con un único harness (Reika): otros harnesses con prompts, esquemas de herramientas y formatos de llamada distintos pueden enrutar por expertos diferentes; no se ha medido ninguno.
- Será más débil en dominios alejados del corpus de calibración (sesiones de codificación con herramientas), según advierte el propio autor.
- Solo texto: no incluye mmproj y la visión con el LM podado no se ha probado.
- Riesgo de alucinación: inherente al modelo base; no hay evaluación específica de este checkpoint.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la falta de evaluación desaconsejan producción sin validación propia.
- La etiqueta "Q6_K" del Hub proviene del campo `general.file_type` de la última pasada de `llama-quantize` y no refleja el tipo dominante: cerca del 80 % de los bytes son de 4 bits.

## Enlaces

- Hugging Face: https://huggingface.co/alexwkleung/Qwen3.6-35B-A3B-Pruned-E128-W448-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Reika (agente de código usado para calibración): https://reikacode.com
- Plan de poda: `Qwen3.6-35B-A3B-Pruned-E128-W448.plan.json` (incluido en el repo)
- Parche para llama.cpp: `0007-*.patch` (incluido en el repo)
