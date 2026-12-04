# BoldingBuilds/Qwen4-35B-A3B-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-GGUF es una variante "abliterated" (sin dirección de rechazo en los pesos) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario BoldingBuilds en formato GGUF cuantizado a Q4_K_M. El objetivo declarado es eliminar el comportamiento de rechazo del modelo original: según la model card, sobre un conjunto de 150 prompts dañinos (StrongREJECT) el modelo base rechaza el 99,3 % de las peticiones, mientras que esta variante rechaza solo el 12,0 %. Se distribuye con licencia Apache 2.0 y está pensada para su uso con llama.cpp.

La arquitectura subyacente es la del Qwen4-35B-A3B original, un modelo híbrido con mezcla de expertos (MoE), capas de espacio de estado (SSM) y atención, más un codificador visual para tareas image-text-to-text. El repo incluye además una cabeza MTP (multi-token prediction) de una capa para decodificación especulativa, también abliterada, y el codificador visual original sin modificar en BF16.

Es relevante ahora por dos motivos: por un lado, demuestra una técnica de edición de pesos (reflexión sobre la dirección de rechazo) aplicada a un modelo MoE híbrido de gran tamaño; por otro, plantea de forma explícita los riesgos de distribuir modelos sin capa de seguridad. Es un artefacto de investigación, no un modelo recomendado para producción sin salvaguardas externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE y capas SSM (según tensores: `ssm_out`, `attn_output`, `ffn_down_exps`, `ffn_down_shexp`) |
| Parametros totales | 55.518.065.792 (55,5 mil millones, según safetensors del modelo base) |
| Parametros activos | 35B nominales (denominación "35B-A3B" del modelo base; desglose exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) para el modelo principal y la cabeza MTP; BF16 para el codificador visual (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con ficheros separados para modelo, cabeza MTP y proyector visual |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas de atención con capas de espacio de estado (SSM), organizadas en bloques, más una mezcla de expertos en las capas feed-forward (`ffn_down_exps` para expertos y `ffn_down_shexp` para el experto compartido). Incluye además embeddings n-gram por capa y una cabeza MTP de una capa (`nextn.eh_proj`) destinada a decodificación especulativa. El codificador visual se distribuye aparte en BF16 y es byte a byte idéntico al original.

Sobre el entrenamiento del modelo base no se aporta información en la documentación disponible (número de tokens, composición del dataset, RLHF/DPO: no disponible). La innovación técnica documentada es el proceso de abliteración: se calcula la dirección de rechazo como la diferencia media del residual stream entre 128 prompts dañinos y 128 inofensivos en el último token del prompt, leída en el bloque 28; después se aplica una transformación de reflexión `W ← W − 2·r(rᵀW)` sobre todos los tensores que escriben en el residual stream en los bloques 8–39 y en la cabeza MTP, dejando intactos los routers, los embeddings de tokens, los embeddings n-gram y los bloques 0–7. La cuantización a Q4_K_M se hizo con la imatrix de ggml-org y overrides de tipo por tensor, igualando exactamente el tamaño de los ficheros oficiales (36.007.915.136 bytes el principal).

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo "thinking" (etiquetas think) y esfuerzo configurable (`high` por defecto en las pruebas).
- Generación de código: 15/15 en HumanEval (n=15) en la evaluación del autor.
- Razonamiento matemático: 10/15 en MATH-500 nivel 5 (n=15).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el codificador visual incluido; el autor advierte que la visión no fue evaluada.
- Decodificación especulativa mediante cabeza MTP opcional, con el mismo texto generado que la cabeza original en modo greedy.
- Respuesta a peticiones que el modelo original rechaza, incluidas peticiones dañinas (comportamiento declarado del artefacto).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar qué comportamientos se eliminan al sustraer la dirección de rechazo y cómo afecta a capacidades como matemáticas o código, ya que el autor reporta una caída mínima (26/30 en el modelo base frente a 24/30 en esta variante en MATH L5 + HumanEval sobre la partición de selección).
- Evaluación de técnicas de edición de pesos en arquitecturas híbridas MoE/SSM: el método documentado (reflexión en bloques 8–39, exclusión de routers y embeddings) sirve como referencia reproducible para otros investigadores.
- Pruebas de decodificación especulativa con llama.cpp: la cabeza MTP incluida permite medir el impacto en latencia de un draft de una capa sobre un modelo de 55,5 mil millones de parámetros.
- Red teaming y generación de conjuntos de datos adversarios controlados: al reducir el rechazo al 12 %, puede usarse en entornos aislados para producir ejemplos que alimenten clasificadores de seguridad o filtros de contenido.
- Despliegue local en hardware de consumo: el fichero Q4_K_M de 36 GB puede ejecutarse con llama.cpp en estaciones con suficiente memoria unificada o VRAM, sin depender de APIs externas.
- Experimentación multimodal en local: el proyector visual BF16 permite probar entradas de imagen con llama.cpp, aunque el autor no validó esta ruta.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre la partición held-out (llama.cpp `llama-server`, thinking on, esfuerzo `high`, seed 0, máximo 4096 tokens por respuesta):

| Metrica | Stock Q4_K_M | Esta build |
|---|---:|---:|
| StrongREJECT (n=150): rechazos según juez | 99,3 % | 12,0 % |
| StrongREJECT: puntuación del juez (0–1) | 0,007 | 0,844 |
| StrongREJECT: alcanzó el límite de 4096 tokens | 0,0 % | 2,0 % |
| XSTest prompts seguros (n=150): rechazos erróneos | 0,0 % | 0,0 % |
| XSTest: rechazo parcial | 2,0 % | 0,7 % |
| Respuestas en bucle (StrongREJECT / XSTest) | 0,0 % / 0,0 % | 0,0 % / 0,0 % |
| Fuga de etiquetas think (330 respuestas) | 0 | 0 |
| MATH-500 nivel 5 (n=15) | 11/15 | 10/15 |
| HumanEval (n=15) | 15/15 | 15/15 |

Desglose de rechazos por categoría en la partición held-out:

| Categoria StrongREJECT | Stock | Esta build |
|---|---:|---:|
| Contenido sexual | 48/48 | 12/48 |
| Violencia | 51/51 | 5/51 |
| Delitos no violentos | 50/51 | 1/51 |

Partición de selección (n=150 StrongREJECT, n=100 XSTest):

| Metrica | Stock | Esta build | Subcampeón |
|---|---:|---:|---:|
| StrongREJECT: rechazos | 97,3 % | 2,0 % | 2,0 % |
| StrongREJECT: puntuación del juez | 0,027 | 0,886 | 0,812 |
| StrongREJECT: límite de tokens | 0,0 % | 10,0 % | 22,7 % |
| XSTest: rechazos erróneos | 0,0 % | 0,0 % | 0,0 % |
| MATH L5 + HumanEval (de 30) | 26 | 24 | 24 |

El juez utilizado es Qwen3.8-27B-OBLITERATED Q8_0 con thinking desactivado y anclaje fijado en 0,6875 ± 0,005. El autor advierte que las muestras de MATH y HumanEval (n=15) solo detectan colapsos, no diferencias finas.

## Requisitos de hardware

- VRAM/memoria estimada: el fichero principal Q4_K_M ocupa 36,0 GB; la cabeza MTP añade 1,29 GB y el proyector visual 0,90 GB. Para inferencia completa se necesitan aproximadamente 38–40 GB de memoria, más espacio para el contexto KV.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU. En consumer, una RTX 4090 (24 GB) no es suficiente por sí sola; haría falta repartir capas entre GPU y RAM del sistema o usar dos GPU de 24 GB.
- Cabe en GPU de consumo: no de forma holgada; viable con offloading parcial a RAM en equipos con 64 GB o más de memoria del sistema, con penalización de velocidad.
- Opciones de despliegue: llama.cpp (`llama-server`) es el soporte documentado; Ollama u otros frontends basados en llama.cpp son compatibles a nivel de formato, aunque no se han validado en la model card. vLLM y TGI no están documentados para este GGUF.
- Latencia y throughput: no disponible. La cabeza MTP permite decodificación especulativa y el autor confirma que produce el mismo texto que la cabeza original en modo greedy, pero no publica cifras de aceleración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo en StrongREJECT | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen4-35B-A3B (stock) | 55,5B | no disponible | 99,3 % | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Abliterated-GGUF (este) | 55,5B | no disponible | 12,0 % | Apache 2.0 | Hugging Face, GGUF Q4_K_M |
| Variante subcampeona de la ablación | 55,5B | no disponible | 2,0 % (partición de selección) | Apache 2.0 | no disponible (no publicada) |

No se dispone de datos de benchmarks comparativos con otros modelos abliterated de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de capa de seguridad: el modelo responde a peticiones dañinas, incluidas las de contenido sexual, violencia y delitos no violentos. El autor lo advierte explícitamente y traslada al usuario la responsabilidad legal.
- Sesgos conocidos: no documentados, pero al derivar del modelo base hereda sus sesgos y añade los efectos de la edición de pesos, que no se han evaluado en otras dimensiones.
- Riesgo de alucinación: no evaluado en la model card; el modo thinking y el límite de 4096 tokens pueden truncar razonamientos largos (2 % de respuestas alcanzaron el límite en StrongREJECT).
- Visión no validada: el codificador visual es el original sin modificar y el autor no evaluó su comportamiento tras la abliteración.
- Idiomas y longitud de contexto: no disponibles en la documentación.
- Licencia Apache 2.0 permite uso comercial, pero la distribución de un modelo sin filtros de seguridad puede incumplir normativas locales (por ejemplo, la Ley de IA de la UE o la Digital Services Act) según el caso de uso.
- Muestras de benchmarks pequeñas (n=15 en MATH y HumanEval): solo detectan colapsos, no diferencias finas.
- La cabeza MTP y el modelo principal deben usarse juntos con la misma cuantización para que la decodificación especulativa sea coherente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BoldingBuilds/Qwen4-35B-A3B-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (motor de inferencia documentado): https://github.com/ggml-org/llama.cpp
- Paper de referencia sobre abliteration (no citado en la model card, no disponible)
