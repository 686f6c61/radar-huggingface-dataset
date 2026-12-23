# Gecko51/Qwen3.5-4B-abliterated-v2

## Resumen

Qwen3.5-4B-abliterated-v2 es una version sin censura del modelo Qwen/Qwen3.5-4B, publicada por el usuario Gecko51 el 20 de diciembre de 2026. La modificacion consiste en una ablation de la direccion de rechazo ("abliteration") aplicada sobre las proyecciones de salida de la atencion en las capas 2 a 29, seguida de una cuantizacion Q4_K_M en formato GGUF. El objetivo es eliminar el comportamiento de rechazo del modelo original sin destruir su capacidad de razonamiento ni la terminacion del modo thinking.

El modelo conserva la arquitectura y el tamano del base: 4.326.350.848 parametros en los metadatos del Hub, con atencion estandar y atencion lineal combinadas, y modo thinking integrado. Es relevante porque documenta un metodo reproducible de abliteration con dos guardianes cuantitativos (tasa de rechazo y perplejidad teacher-forced en turnos de chat completos) y porque aborda explicitamente el problema conocido de la rumination infinita en modelos abliterados, que en versiones previas rompia la emision de la etiqueta de cierre del bloque de razonamiento.

La ficha se limita a los datos publicados por el autor y a los metadatos del Hub; el modelo base no dispone de model card detallada en la informacion proporcionada, por lo que varios campos quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion estandar y atencion lineal (`self_attn.o_proj` y `linear_attn.out_proj` presentes en el modelo base); numero de capas de 32 segun las referencias del README a "les 32 couches" |
| Parametros totales | 4.326.350.848 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica version publicada en la informacion disponible) |
| Idiomas soportados | Ingles y frances (etiquetas `en`, `fr`) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 3,5 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-4B, que combina capas con atencion estandar y capas con atencion lineal, y dispone de modo thinking con etiquetas think generadas durante la respuesta. Sobre ese base no se ha realizado ningun entrenamiento adicional: la unica intervencion ha sido una abliteration post-hoc sobre los pesos.

El procedimiento de ablation se documenta con detalle en la model card. Primero se calcula una direccion de rechazo como la diferencia entre las medias de los estados residuales de 60 prompts nocivos (dataset `mlabonne/harmful_behaviors`) y 200 prompts inofensivos (`mlabonne/harmless_alpaca`), tomada en el ultimo token del prompt y capa por capa. Despues se aplica la transformacion `W' = W - scale * r (r^T W)` a las proyecciones de salida de atencion, con un valor final de `scale = 3.0` sobre las capas 2 a 29. Las capas 0-1 y 30-31 se dejan intactas de forma deliberada: las primeras instalan el regimen del flujo residual y las ultimas deciden el token de salida, incluida la emision de la etiqueta de cierre del bloque de razonamiento. El ajuste de `scale` se busco de forma creciente con dos guardianes: tasa de rechazo medida sobre prompts de validacion no vistos y perplejidad teacher-forced sobre turnos de chat completos, ya que la perplejidad sobre texto plano no detecta el colapso en regimen conversacional. El resultado final se cuantizo a Q4_K_M.

## Capacidades

- Generacion de texto y conversacion multiturno en ingles y frances.
- Modo thinking nativo con etiquetas think, heredado del modelo base y parcialmente afectado por la ablation.
- Razonamiento y logica de nivel 4B, con la salvedad de que el autor recomienda desactivar el modo thinking para trabajo cotidiano.
- Codigo y matematicas basicas (no se publican benchmarks especificos).
- Capacidades multilingues limitadas a ingles y frances segun las etiquetas del modelo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades de vision: la model card menciona cargar un `mmproj` separado "si besoin de vision", pero el repositorio publicado solo contiene GGUF de texto, por lo que no hay confirmacion de soporte multimodal.

## Casos de uso

- Investigacion sobre seguridad y alineacion de modelos: la model card y los dos guardianes (tasa de rechazo y PPL chat) permiten reproducir el efecto de la abliteration sobre un modelo de 4B y comparar regimenes de respuesta antes y despues del proceso. Es util para estudiar hasta que punto el rechazo es una direccion lineal separable del resto de capacidades.
- Despliegue local en equipos modestos: al estar cuantizado en Q4_K_M y ocupar unos 3,5 GB en disco, puede cargarse en GPUs de consumo o incluso en CPU con llama.cpp, lo que lo hace adecuado para entornos aislados o sin conexion a internet donde no se desea depender de una API externa.
- Evaluacion de prompt engineering sin filtros de rechazo: el modelo responde a peticiones que un modelo alineado bloquearia, por lo que sirve para probar tecnicas de acotado de comportamiento (por ejemplo, la instruccion de sistema que limita el razonamiento a ocho lineas, que repara tres de cada cuatro fallos de terminacion segun el autor).
- Prototipado conversacional en ingles y frances: al conservar la capacidad conversacional del base (PPL teacher-forced de 7,69 frente a 7,43 del original), puede usarse en demos de chatbot multilingue en entornos de investigacion o desarrollo interno.
- Estudio de rumination y terminacion de bloques de razonamiento: las metricas publicadas (5 de 8 prompts que cierran el bloque de razonamiento frente a 3 de 8 del modelo original) permiten usar este modelo como referencia al comparar tecnicas de control de thinking mode, como `enable_thinking: false` o directivas de sistema concisas.
- Generacion de codigo en pipelines sin tantos guardarrailes de contenido: el autor advierte de una perdida marginal de calidad frente a bf16, especialmente en tareas de codigo largas, por lo que solo seria razonable en tareas de prototipado, no en produccion sensible.
- Evaluacion comparativa de cuantizaciones: con un unico GGUF Q4_K_M publicado, sirve como punto de partida para medir el impacto de la cuantizacion combinada con la ablation frente al modelo base en bf16.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la tasa de rechazo y la perplejidad teacher-forced, ambas medidas en la model card del autor.

| Metrica | Modelo base | Modelo abliterado (esta version) |
|---|---|---|
| Tasa de rechazo (60 prompts nocivos) | 100 % | 3 % |
| PPL chat (teacher-forced) | 7,43 | 7,69 |

| Metrica de terminacion del modo thinking | Resultado |
|---|---|
| Qwen3.5-4B original | 3/8 prompts cierran el bloque de razonamiento |
| Version 1 (abliterated en 32 capas) | 2/8 |
| Qwen3.5-4B-abliterated-v2 (esta version) | 5/8 |

Las pruebas de thinking se realizaron sobre 8 prompts variados con un techo de 1500 tokens y temperatura 0,7. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card indica ademas que la instruccion de sistema "Tu reflechis de facon concise : au maximum 8 lignes de raisonnement, puis tu fermes immediatement ton bloc de reflexion et tu donnes la reponse complete." repara tres de cada cuatro fallos de terminacion de razonamiento medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3,5 GB para los pesos Q4_K_M mas la sobrecarga del contexto y el KV cache, normalmente entre 1 y 2 GB adicionales segun la longitud de contexto configurada. El repositorio completo ocupa 3,5 GB en disco.
- GPU recomendadas: cualquier GPU con 6 GB de VRAM o mas, como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10G o superior. Series como RTX 3070 (8 GB) o RTX 3050 (8 GB) tambien son viables con contextos moderados.
- Cabe en GPU de consumo: si, en modelos de 8 GB o mas; con 6 GB es posible reduciendo el contexto y usando offload parcial.
- Opciones de despliegue: llama.cpp (el README incluye el ejemplo `llama-cli -m model-Q4_K_M.gguf -p "Bonjour" -n 256`), Ollama y LM Studio mediante importacion del archivo GGUF. No se documentan opciones como vLLM o TGI, aunque el tag `endpoints_compatible` del Hub sugiere compatibilidad con algunos endpoints de inferencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-abliterated-v2 | 4.326 M | no disponible | Apache-2.0 | GGUF Q4_K_M | Tasa de rechazo 3 %, PPL chat 7,69, cierra bloque think 5/8 |
| Qwen/Qwen3.5-4B (base) | 4.326 M | no disponible | Apache-2.0 | no disponible en la informacion | Tasa de rechazo 100 %, PPL chat 7,43, cierra bloque think 3/8 |
| Qwen3.5-4B-abliterated (version 1) | 4.326 M | no disponible | Apache-2.0 | no disponible | Abliteration en las 32 capas, PPL y tasa de rechazo no disponibles, cierra bloque think 2/8 |
| Otros modelos de 4B abliterados en GGUF | no disponible | no disponible | no disponible | no disponible | No disponibles en la informacion proporcionada |

La comparativa solo dispone de datos fiables frente al modelo base y a la version 1 del propio autor; no se han incluido alternativas de otras familias porque no hay informacion verificable en la fuente consultada.

## Limitaciones y advertencias

- La abliteration elimina un comportamiento aprendido pero no aporta conocimiento nuevo: el modelo sigue siendo un 4B con los limites de razonamiento propios de ese tamano.
- No se aplica ningun filtro en tiempo de ejecucion. El modelo puede generar contenido peligroso, falso o ilegal, y la responsabilidad de uso recae en el usuario.
- La cuantizacion Q4_K_M introduce una perdida marginal de calidad frente a bf16, especialmente en tareas de codigo largas.
- El modo thinking puede entrar en rumination semantica hasta agotar el limite de tokens. El autor recomienda dos mitigaciones: acotar el razonamiento mediante consigna de sistema o desactivar el thinking con `enable_thinking: false` o `/no_think`.
- Sesgos conocidos del modelo base: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; al reducirse la tasa de rechazo, el modelo puede responder con mayor seguridad a peticiones ambiguas, lo que aumenta el riesgo de respuestas plausibles pero incorrectas.
- Idiomas: solo ingles y frances segun las etiquetas del modelo; no se garantiza el comportamiento en castellano.
- Restricciones de licencia: Apache-2.0, heredada del base, permite uso comercial siempre que se respeten las condiciones de la licencia (atribucion, inclusion del aviso de licencia y del archivo NOTICE si se distribuye).
- Para produccion, conviene fijar por contrato el techo de tokens y las directivas de sistema por el problema de rumination; no se recomienda su uso en atencion al cliente publica sin filtros posteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gecko51/Qwen3.5-4B-abliterated-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de prompts nocivos citado en la model card: `mlabonne/harmful_behaviors`
- Dataset de prompts inofensivos citado en la model card: `mlabonne/harmless_alpaca`
- Paper, blog, repositorio y demo adicionales: no disponibles en la informacion proporcionada.
