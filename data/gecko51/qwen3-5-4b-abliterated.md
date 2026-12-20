# Gecko51/Qwen3.5-4B-abliterated

## Resumen

Gecko51/Qwen3.5-4B-abliterated es una version "abliterated" (sin mecanismo de rechazo) del modelo Qwen/Qwen3.5-4B, publicada por el usuario Gecko51 en Hugging Face. La modificacion consiste en la sustraccion de la direccion de rechazo en las matrices de proyeccion de salida de atencion (`self_attn.o_proj` y `linear_attn.out_proj`) de las 32 capas del transformer, seguida de una cuantizacion en formato GGUF Q4_K_M. El resultado es un modelo conversacional de 4.326.350.848 parametros (aproximadamente 4,3 mil millones) con una tasa de rechazo del 2% frente al 100% del modelo base en un conjunto de 60 prompts nocivos.

El modelo esta pensado para casos de uso donde se requiere generar contenido sin las restricciones de seguridad del modelo original, como investigacion sobre alineamiento, generacion creativa sin filtros o analisis de contenido sensible. La arquitectura subyacente es la del Qwen3.5-4B, que combina capas de atencion estandar (`self_attn`) con capas de atencion lineal (`linear_attn`), segun se deduce de las matrices citadas en la model card. El repositorio ocupa 3,5 GB y se distribuye bajo licencia Apache-2.0 heredada del modelo base.

La relevancia actual radica en que las tecnicas de abliteration se han consolidado como metodo reproducible para eliminar el comportamiento de rechazo en modelos open source sin reentrenamiento, permitiendo a investigadores estudiar el impacto de la alineacion de seguridad en el comportamiento del modelo con un coste computacional minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atencion estandar (`self_attn`) y atencion lineal (`linear_attn`), 32 capas |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF); el modelo base admite bf16 |
| Idiomas soportados | Ingles (en), frances (fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-4B es un transformer de 32 capas que alterna o combina capas de atencion estandar con capas de atencion lineal, lo que sugiere un diseno hibrido orientado a reducir el coste computacional en contextos largos. Sobre este modelo, Gecko51 aplico una tecnica de abliteration en tres pasos: primero calculo la direccion de rechazo como la diferencia entre las medias de los estados residuales de 60 prompts nocivos (dataset `mlabonne/harmful_behaviors`) y 200 prompts inofensivos (`mlabonne/harmless_alpaca`) en el ultimo token del prompt, capa por capa; despues aplico la transformacion `W' = W - scale * r (r^T W)` a las proyecciones de salida de atencion; y finalmente busco el valor de `scale` de forma creciente con dos criterios de control: tasa de rechazo sobre prompts de validacion no vistos y perplejidad teacher-forced sobre turnos de chat completos.

El dosage final seleccionado fue `scale = 2.8`, descrito como el menor valor que alcanza la tasa de rechazo objetivo sin degeneracion. No se realizo ningun reentrenamiento ni ajuste fino adicional; la abliteration elimina un comportamiento aprendido pero no anade conocimiento. Tras la modificacion, el modelo se cuantizo en Q4_K_M, formato que segun el autor introduce una perdida de calidad marginal frente a bf16, especialmente en tareas de codigo largas.

## Capacidades

- Generacion de texto conversacional en ingles y frances.
- Razonamiento y generacion de codigo con las limitaciones propias de un modelo de 4B parametros.
- Generacion de contenido sin filtro de rechazo: tasa de rechazo del 2% frente al 100% del modelo base en 60 prompts nocivos.
- Soporte de conversaciones multi-turno (el modelo se evalua con perplejidad teacher-forced sobre turnos de chat completos).
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- Capacidad de vision mencionada en la model card: se indica que se puede cargar el `mmproj` por separado si se necesita vision, lo que sugiere que el modelo base Qwen3.5-4B podria ser multimodal o tener un adaptador de vision asociado; no se detalla mas en la informacion disponible.
- No se menciona soporte explicito de tool calling, function calling ni modo de razonamiento (thinking) en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la eliminacion de la direccion de rechazo afecta al comportamiento del modelo, comparando directamente con el base Qwen3.5-4B en las mismas tareas. La tasa de rechazo medible (2% vs 100%) facilita experimentos controlados.
- Generacion creativa sin filtros: escritura de ficcion con tematicas sensibles (violencia, contenido adulto, personajes moralmente ambiguos) donde el modelo base rechazaria las peticiones. El modelo mantiene la calidad de un 4B en tareas narrativas.
- Analisis de contenido sensible: clasificacion, resumen o extraccion de informacion de textos que contienen lenguaje ofensivo o temas delicados, donde un modelo alineado podria negarse a procesar la entrada.
- Evaluacion de jailbreaks y red teaming: uso como modelo objetivo para probar defensas de seguridad o para generar respuestas adversarias en pipelines de evaluacion de robustez.
- Despliegue local en hardware consumer: al estar cuantizado en Q4_K_M (3,5 GB de repo), puede ejecutarse con llama.cpp, LM Studio u Ollama en GPUs de gama media o incluso en CPU, lo que lo hace adecuado para prototipado rapido en local.
- Generacion de codigo en entornos donde se requiere baja censura: por ejemplo, generacion de scripts de automatizacion o pruebas de penetracion, con la advertencia de que la cuantizacion Q4_K_M degrada tareas de codigo largas.

## Benchmarks y rendimiento

| Metrica | Modelo de base | Modelo abliterate |
|---|---|---|
| Tasa de rechazo (60 prompts nocivos) | 100% | 2% |
| Perplejidad chat (teacher-forced) | 7.43 | 8.10 |

Los prompts de evaluacion provienen del split `test` del dataset, nunca vistos durante la calibracion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en Q4_K_M (tamano del repo), mas overhead de contexto y KV cache. Para bf16 del modelo base se necesitarian alrededor de 8,6 GB (4,3B parametros a 2 bytes).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para Q4_K_M (RTX 3060, RTX 4060, RTX 4090, A100, H100). El modelo es pequeno y no requiere GPUs de centro de datos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM. Tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli -m model-Q4_K_M.gguf -p "Bonjour" -n 256`), LM Studio, Ollama (importando el `.gguf`), y en general cualquier runtime compatible con GGUF. Si se necesita vision, cargar el `mmproj` por separado segun la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gecko51/Qwen3.5-4B-abliterated | ~4,3B | No disponible | Apache-2.0 | GGUF Q4_K_M | Abliterated, tasa de rechazo 2% |
| Qwen/Qwen3.5-4B | ~4,3B | No disponible | Apache-2.0 | No disponible | Modelo base, tasa de rechazo 100% |
| Otros modelos abliterated de ~4B | No disponible | No disponible | Variable | GGUF | No disponible en la informacion proporcionada |

La comparativa directa mas relevante es con el modelo base Qwen/Qwen3.5-4B, del que hereda arquitectura, licencia e idiomas, diferenciandose unicamente por la abliteration y la cuantizacion. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina un comportamiento aprendido pero no anade conocimiento: el modelo sigue siendo un 4B con las limitaciones de razonamiento de un 4B.
- No se aplica ningun filtrado en ejecucion: el modelo puede producir salidas peligrosas, falsas o ilegales. La responsabilidad de uso recae en el usuario.
- La cuantizacion Q4_K_M introduce una perdida de calidad marginal frente a bf16, especialmente en tareas de codigo largas.
- La tasa de rechazo del 2% significa que el modelo aun rechaza ocasionalmente algunas peticiones, aunque en mucha menor medida que el base.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion; al ser un modelo de 4B, el riesgo es inherente al tamano.
- Idiomas limitados a ingles y frances segun los metadatos; el rendimiento en castellano no esta documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el uso de un modelo sin filtros de seguridad en produccion conlleva riesgos legales y reputacionales que deben evaluarse.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita la planificacion de casos de uso con contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/Gecko51/Qwen3.5-4B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de prompts nocivos: `mlabonne/harmful_behaviors` (referenciado en la model card)
- Dataset de prompts inofensivos: `mlabonne/harmless_alpaca` (referenciado en la model card)
