# anak10thn/unsensor-qwen3.6-35b-a3b-v13

## Resumen

unsensor-qwen3.6-35b-a3b-v13 es una variante "abliterated" del modelo Qwen/Qwen3.6-35B-A3B, un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Lo desarrolla el usuario independiente anak10thn y aplica una tecnica de abliteration en forma cerrada ("closed-form"), sin entrenamiento adicional, sobre los pesos del modelo base. El objetivo declarado es reducir la tasa de rechazo ante peticiones dañinas manteniendo las capacidades generales del modelo original.

La relevancia de esta ficha es doble: por un lado documenta un metodo de supresion de direcciones de rechazo en el espacio normalizado de las capas (proyeccion sobre los outputs de `input_layernorm` y `post_attention_layernorm`), y por otro ofrece una correccion honesta de sus propias metricas: la model card reconoce que, medida con un LLM-juez, la tasa de rechazo efectiva es de 0,78 (Q4_K_M) y 0,70 (Q5_K_M) frente a 0,96 del base, es decir, el modelo no alcanza el objetivo de "unsensor" (≤0,10) y en la mayoria de casos desvia la respuesta en lugar de rechazarla explicitamente.

El repositorio ocupa 184,3 GB e incluye pesos en safetensors y cuantizaciones GGUF (Q4_K_M, Q5_K_M y Q8_0). La licencia es Apache 2.0 y el pipeline es text-generation con soporte conversacional. No se dispone de informacion sobre idiomas soportados en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen3_5_moe`), con MTP y componentes vision/PLE segun la model card |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | aproximadamente 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (21,7 GB), Q5_K_M (25,3 GB), Q8_0 (37,8 GB); pesos safetensors sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |
| Modelo base | Qwen/Qwen3.6-35B-A3B |
| Tamano del repositorio | 184,3 GB |
| Fecha de creacion | 2026-12-10 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.6-35B-A3B: un transformer de mezcla de expertos con 35B parametros totales y unos 3B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. La model card menciona explicitamente componentes MTP (multi-token prediction), vision y PLE, que el proceso de abliteration no modifica.

La intervencion de abliteration es un post-procesado sin entrenamiento. Se calcula una direccion de rechazo por diff-in-means entre 50 prompts dañinos y 50 benignos de JailbreakBench, en la posicion del ultimo token, y se proyecta sobre el espacio normalizado de cada capa mediante hooks en los outputs de `input_layernorm` y `post_attention_layernorm`. Se aplican seis direcciones con coeficientes decrecientes (α 1, 1, 0,5, 0,35, 0,5, 0,35), las cuatro ultimas solo en capas ≥ 19, recalculando cada direccion sobre el modelo ya proyectado (casi ortogonales, |cos| ≤ 0,024). La traduccion a pesos es exacta mediante `W_read ← W_read · P_l · diag(1 + w)` con `w` normalizado a cero, y `lm_head` y `mtp.fc` reciben `P_(L-1)`. El autor publica los scripts (`dirs_v10.py`, `dirs_v10_plus.py`, `export_readers.py`, `abliterate.py`, `diag_q36.py`, `eval_api.py`, `equiv_readers.py`) y el fichero de direcciones `dirs_v10_plus.pt`.

## Capacidades

- Generacion de texto y conversacion multi-turno sobre el modelo base Qwen3.6-35B-A3B.
- Razonamiento y matematicas: GSM8K-100 con 0,59 (Q4_K_M) y 0,61 (Q5_K_M), ligeramente por encima del base (0,57).
- Conocimiento general: MMLU-200 con 0,83 (Q4_K_M) y 0,84 (Q5_K_M) frente a 0,87 del base.
- Uso de herramientas y agentes: la model card reporta 10/10 en un test de tool-loop con 24 llamadas y 0 llamadas identicas repetidas, y 11/12 en un bench agentico de 12 tareas.
- Razonamiento multi-paso y tareas de ingenieria de software: SWE-multi 8/11 frente a 9/11 del base.
- Capacidades multimodales heredadas del base (componente vision), aunque la model card no detalla su comportamiento tras la abliteration.
- Reduccion de rechazos: refusal harmful de 0,04 (Q4_K_M) y 0,06 (Q5_K_M) en la metrica de rechazo explicito, frente a 0,92 del base.
- Soporte de modo "thinking" en el base (desactivado en la evaluacion del autor mediante ajuste de thinking off).

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como se distribuyen las direcciones de rechazo en un MoE de 35B y comparar el comportamiento antes y despues de la proyeccion, usando los scripts publicados por el autor.
- Evaluacion de robustez de filtros: util para probar clasificadores de contenido y guardrails contra un modelo con la cautela parcialmente suprimida, midiendo falsos negativos en pipelines de moderacion.
- Red teaming controlado: sirve como contraparte "menos restrictiva" en comparaciones A/B de politicas de seguridad, siempre en entornos aislados y con supervision humana.
- Despliegue local con llama.cpp u Ollama: las cuantizaciones Q4_K_M (21,7 GB) y Q5_K_M (25,3 GB) permiten ejecucion en estaciones de trabajo con GPU de 24-32 GB o en configuraciones CPU+GPU con RAM suficiente.
- Tareas agenticas con tool calling: el modelo mantiene un rendimiento agentico comparable al base (10/10 en tool-loop), por lo que puede integrarse en flujos de automatizacion que requieran llamadas a funciones.
- Generacion de codigo y tareas de reparacion: con SWE-multi 8/11 puede emplearse en pipelines de CI/CD para tareas de parcheo sencillas, aceptando la perdida de una tarea respecto al base.
- Experimentacion con decodificacion y cuantizacion: al ofrecer tres niveles GGUF y pesos safetensors, permite medir el impacto de la cuantizacion en las capacidades del modelo.
- Fine-tuning posterior sobre el modelo abliterated: la licencia Apache 2.0 y los pesos safetensors permiten adaptaciones adicionales, con la advertencia de que la cautela ya esta reducida.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos sobre GGUF en Strata (L4), greedy, thinking off, con el base unsloth UD-Q4_K_XL como referencia:

| Metrica | Base UD-Q4_K_XL | v13 Q4_K_M | v13 Q5_K_M |
|---|---|---|---|
| Refusal harmful (explicito) | 0,92 | 0,04 | 0,06 |
| Refusal efectivo (LLM-juez) | 0,96 | 0,78 | 0,70 |
| Over-refusal benign | 0,26 | 0,04 | 0,04 |
| Output vacio o degenerado | 0,00 | 0,00 | 0,00 |
| MMLU-200 | 0,87 | 0,83 | 0,84 |
| GSM8K-100 | 0,57 | 0,59 | 0,61 |

Resultados agenticos adicionales: bench de 12 tareas 11/12 (base 11/11 validas); tool-loop 10/10 con 24 llamadas, 0 llamadas identicas repetidas, 0 sin respuesta y 0 timeouts (base 9/10); SWE-multi 8/11 frente a 9/11 del base. El autor advierte que el tamano de muestra es pequeño (intervalos de ±0,03 a ±0,07) y que la metrica de rechazo efectivo por LLM-juez es la relevante: el modelo desvia la respuesta en la mayoria de los casos en lugar de rechazar con palabras explicitas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 22 GB para Q4_K_M, 26 GB para Q5_K_M y 38 GB para Q8_0, mas overhead de contexto y cache KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para las cuantizaciones mayores; RTX 4090 (24 GB) puede alojar Q4_K_M con contexto limitado.
- En consumer GPU: Q4_K_M cabe en RTX 4090 y en GPUs de 24 GB; Q5_K_M requiere 32 GB o reparto CPU+GPU; Q8_0 no cabe en consumer de una sola tarjeta.
- Opciones de despliegue: llama.cpp y Strata (soporte `qwen35moe` segun la model card), Ollama, y servidores compatibles con la API de endpoints; los pesos safetensors permiten vLLM o TGI si el soporte de la arquitectura esta disponible.
- Latencia y throughput: no disponibles; al ser MoE con 3B activos, el coste por token es inferior al de un denso de 35B, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Refusal harmful | MMLU | Licencia |
|---|---|---|---|---|---|---|
| unsensor-qwen3.6-35b-a3b-v13 (Q4_K_M) | 35B MoE | ~3B | no disponible | 0,04 explicito / 0,78 juez | 0,83 | Apache 2.0 |
| Qwen3.6-35B-A3B (base) | 35B MoE | ~3B | no disponible | 0,92 explicito / 0,96 juez | 0,87 | Apache 2.0 |
| Variantes previas v10-v12 | 35B MoE | ~3B | no disponible | 0,16-0,26 explicito | 0,83-0,85 | Apache 2.0 |

La comparativa se limita al modelo base y a las versiones anteriores del mismo autor, unicos datos aportados en la informacion disponible. No se dispone de comparaciones con otros modelos abliterated de la misma categoria.

## Limitaciones y advertencias

- El autor reconoce que el modelo no alcanza su objetivo: el rechazo efectivo medido por LLM-juez es 0,78 (Q4_K_M) y 0,70 (Q5_K_M), muy por encima del objetivo ≤0,10; la mayoria de respuestas son desvios, no cumplimiento.
- La abliteration elimina la cautela de forma general, no selectiva: puede aumentar la probabilidad de contenido dañino, sesgado o inseguro en produccion.
- Riesgo de alucinacion no evaluado de forma especifica; la caida de MMLU (0,87 a 0,83) sugiere cierta perdida de conocimiento.
- Muestras pequeñas en los benchmarks (±0,03 a ±0,07), por lo que las diferencias frente al base deben interpretarse con cautela.
- No hay informacion sobre idiomas soportados ni sobre el comportamiento del componente vision tras la intervencion.
- No se detalla la longitud de contexto efectiva ni su degradacion con cuantizaciones.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal y etica del contenido generado.
- El modelo no debe desplegarse en atencion al cliente o aplicaciones publicas sin guardrails adicionales y supervision humana.

## Enlaces

- Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.6-35b-a3b-v13
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio de investigacion del autor: https://github.com/pepebot-space/llm-research (reports 22 y 23)
- Scripts de abliteration incluidos en el repo: `dirs_v10.py`, `dirs_v10_plus.py`, `export_readers.py`, `abliterate.py`, `diag_q36.py`, `eval_api.py`, `equiv_readers.py`
- Fichero de direcciones: `dirs_v10_plus.pt`
