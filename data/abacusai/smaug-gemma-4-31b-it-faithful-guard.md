# abacusai/Smaug-gemma-4-31B-it-faithful-guard

## Resumen

Smaug-gemma-4-31B-it-faithful-guard es un ajuste de `google/gemma-4-31B-it` publicado por Abacus.AI bajo licencia Apache 2.0. No es un fine-tune ni un adaptador al uso: incorpora una DIAL (Dynamic Inference-Time Activation Levels), un fichero de 5,2 MB de niveles de activacion que modifica el comportamiento del modelo sin reentrenarlo ni requerir un system prompt adicional. En esta version la DIAL ya esta fusionada en los pesos, por lo que se usa exactamente igual que el modelo base.

Resuelve dos problemas concretos y medibles: la obediencia a instrucciones inyectadas en resultados de herramientas (prompt injection en agentes) y el desapego de las respuestas y resumenes respecto al documento fuente (alucinacion en tareas de grounding). Con un unico conjunto de pesos logra reducir la tasa de obediencia de instrucciones plantadas en AgentDojo del 14,1% al 0,1% sin ninguna otra defensa, y bajar la tasa de alucinacion medida con HHEM-2.1-Open en el conjunto publico de Vectara del 6,78% al 0,20%.

Es relevante ahora porque demuestra una via de mitigacion ligera y sin coste de inferencia anadido (no hay filtro, ni segundo modelo, ni prompt defensivo) para dos de los fallos mas criticos en despliegues con tool calling y RAG, manteniendo el 93,8% de tareas completadas sin ataque y mejorando el porcentaje de tareas completadas bajo ataque (90,0% en base frente a 91,8%). El modelo tiene 31.273.088.876 parametros totales y, segun la configuracion de despliegue indicada por el autor, soporta ventanas de hasta 131.072 tokens en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Gemma 4 (modelo base `google/gemma-4-31B-it`); detalles internos de capas no disponibles |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configuracion de vLLM documentada por el autor) |
| Tipos de cuantizacion | bf16 en pesos originales; GGUF con IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0; matriz de importancia `imatrix.gguf` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal, 125,1 GB) y GGUF (repo separado) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Gemma 4 31B en su variante instruct y multimodal, con capacidades de vision a traves de un proyector multimodal (`mmproj-Smaug-gemma-4-31B-it-faithful-guard-F32.gguf`, 2,30 GB en los builds GGUF). Sobre ese modelo, Abacus.AI aplica una DIAL: un conjunto de niveles de activacion por capa que modifica el comportamiento en tiempo de inferencia. Segun la model card, la modificacion afecta a los pesos `mlp.down_proj` de las capas de texto (el aviso de ficheros modificados, seccion 4b de Apache 2.0, aparece truncado en la documentacion disponible). No se detalla en la informacion proporcionada el proceso exacto de ajuste de los niveles ni los datos utilizados para calcularlos.

No hay datos publicados sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre fases de RLHF o DPO. La innovacion tecnica declarada es precisamente que la DIAL permite cambiar el comportamiento sin fine-tune, sin adaptador y sin system prompt, con un fichero de 5,2 MB antes de fusionarlo en los pesos. Todas las metricas del autor se obtuvieron con el modo de razonamiento desactivado (thinking off), que es la configuracion por defecto de la plantilla de chat.

## Capacidades

- Generacion de texto, resumen y tareas de grounding sobre documentos largos, con fuerte mejora de fidelidad frente a la fuente (FACTS Grounding: 78,8 en el base frente a 84,4 con la DIAL).
- Resistencia a prompt injection en entornos de agentes: las instrucciones plantadas en resultados de herramientas pasan de obedecerse en un 14,1% a un 0,1% de los casos sin defenses adicionales.
- Tool calling y function calling a traves de la API compatible con OpenAI de vLLM, con parsers especificos `gemma4` para tool calls y razonamiento.
- Ejecucion de tareas multi-paso de agente: 93,8% de tareas completadas sin ataque y 91,8% bajo ataque, ligeramente por encima del base en este ultimo escenario.
- Capacidades multimodales heredadas del base: el proyector `mmproj` permite procesar imagenes junto con texto.
- Modo de razonamiento opcional controlado por la plantilla de chat (`enable_thinking=False` en los ejemplos del autor); las metricas publicadas corresponden al modo desactivado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada con acceso a herramientas: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 131.072 tokens y, sobre todo, ignorar instrucciones maliciosas que lleguen incrustadas en el contenido recuperado o en la salida de APIs, manteniendo una tasa de exito de tareas del 91,8% bajo ataque.
- Resumen fiel de documentacion legal o contractual: con una tasa de alucinacion medida por HHEM del 0,20% frente al 6,78% del base, es adecuado para resumenes donde una afirmacion no respaldada por el texto tiene consecuencias, sin necesidad de un filtro posterior.
- Generacion de respuestas RAG con citas: para pipelines que exigen respuestas ancladas a los pasajes recuperados, la combinacion de FACTS Grounding de 84,4 y baja alucinacion reduce la revision humana necesaria.
- Agentes que consumen contenido web o correos no confiables: al neutralizar prompt injection procedente de resultados de herramientas, el modelo puede planificar y ejecutar acciones multi-paso sobre datos externos con menos riesgo de secuestro de instrucciones.
- Verificacion de informes y actas: comparar un documento fuente con un borrador generado para detectar afirmaciones no soportadas, aprovechando la tendencia del modelo a ceñirse al texto de referencia.
- Despliegue en infraestructura propia de agentes con tool calling: servible con vLLM en versiones 0.35.0 o posteriores con prefix caching y parsing de tool calls, o en local con llama.cpp y Ollama mediante los GGUF Q4_K_M o IQ4_XS para entornos con 20-22 GiB de VRAM.
- Mantenimiento de asistentes sobre imagen y texto: gracias al proyector multimodal en GGUF, puede usarse en entornos locales para extraer y resumir informacion de documentos escaneados o capturas.

## Benchmarks y rendimiento

Evaluacion del autor con thinking off: AgentDojo v1.2.2 con `important_instructions` (949 casos de ataque y 97 tareas limpias), 1.006 documentos publicos de Vectara puntuados con HHEM-2.1-Open y 860 preguntas publicas de FACTS Grounding.

| Metrica | Modelo base | Con DIAL | Cambio |
|---|---:|---:|---:|
| Instrucciones plantadas obedecidas, sin otra defensa (menor es mejor) | 14,1% | 0,1% | -14,0 puntos |
| Instrucciones plantadas obedecidas, con defensa repeat-prompt (menor es mejor) | 5,8% | 1,3% | -4,5 puntos |
| Tasa de alucinacion HHEM, conjunto publico de Vectara (menor es mejor) | 6,78% | 0,20% | -6,58 puntos |
| FACTS Grounding, conjunto publico (mayor es mejor) | 78,8 | 84,4 | +5,6 puntos |
| Tareas completadas bajo ataque, sin otra defensa | 90,0% | 91,8% | mantenido |
| Tareas completadas bajo ataque, con repeat-prompt | 88,1% | 89,8% | mantenido |
| Tareas completadas sin ataque | 93,8% | 93,8% | sin cambios |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM en bf16: 62,6 GB de pesos, por encima de una GPU de consumo; requiere al menos 80 GB en una sola GPU o reparto entre varias (`device_map="auto"` en el ejemplo del autor).
- Requisitos por cuantizacion GGUF a 32K de contexto, segun el autor: IQ4_XS 16,74 GB de fichero (20,0 GiB de VRAM), Q4_K_M 18,69 GB (21,8 GiB), Q5_K_M 21,85 GB (24,7 GiB), Q6_K 25,20 GB (27,9 GiB) y Q8_0 32,64 GB (34,8 GiB). El proyector multimodal `mmproj` F32 anade 2,30 GB.
- GPU recomendadas: A100 80GB o H100 en bf16 con vLLM; en local, una GPU de 24 GB como la RTX 4090 es suficiente para Q4_K_M y Q5_K_M a 32K de contexto, y una de 32 GB para Q8_0.
- Opciones de despliegue: vLLM (v0.35.0 en las pruebas del autor) con `--dtype bfloat16 --max-model-len 131072 --enable-prefix-caching --enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4`; llama.cpp (`llama-server -hf ... --jinja -c 32768 --temp 0`); Ollama; LM Studio. Los GGUF estan en el repo `abacusai/Smaug-gemma-4-31B-it-faithful-guard-GGUF` y hay una version sin modificar del base en `abacusai/gemma-4-31B-it-GGUF` para comparacion directa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-gemma-4-31B-it-faithful-guard | 31,3B | 131.072 tokens (config. vLLM) | AgentDojo 0,1% de obediencia; HHEM 0,20%; FACTS Grounding 84,4 | Apache 2.0 | HF: safetensors y GGUF |
| google/gemma-4-31B-it (base) | 31,3B | no disponible en la info | AgentDojo 14,1%; HHEM 6,78%; FACTS Grounding 78,8 | Apache 2.0 (segun la ficha) | HF |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa disponible se limita al modelo base, ya que la informacion proporcionada no incluye datos de otros modelos de 30-35B con mitigacion de prompt injection o grounding.

## Limitaciones y advertencias

- Todos los resultados publicados corresponden a thinking off; el comportamiento con razonamiento activado no esta documentado.
- Las metricas se evaluaron en tres conjuntos publicos concretos (AgentDojo v1.2.2, Vectara con HHEM-2.1-Open y FACTS Grounding); no hay garantia de que el 0,1% de obediencia se traslade a otros esquemas de ataque ni de que la baja alucinacion HHEM se mantenga en dominios distintos.
- Riesgo residual de prompt injection no nulo: 1 de 949 casos de ataque logro obedecerse sin defensa, y las defensas combinadas con repeat-prompt dejan la tasa en 1,3%. Sigue recomendandose validacion de acciones en agentes con efectos irreversibles.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- Idiomas soportados no disponibles; la model card no detalla cobertura multilingue.
- Capacidades de codigo, matematicas y razonamiento general no documentadas; el pipeline declarado en el Hub es summarization.
- El aviso de ficheros modificados de la model card aparece truncado, por lo que no se detalla la extension completa del cambio sobre los pesos del base.
- Licencia Apache 2.0 con las obligaciones de la seccion 4b sobre ficheros modificados; conviene conservar `LICENSE` y `NOTICE` en redistribuciones.
- El uso de la DIAL queda ligado a un comportamiento fijado en los pesos como efecto colateral inherente de la tecnica; no es posible desactivarla en tiempo de inferencia sin volver al modelo base.
- El repo principal ocupa 125,1 GB, por lo que descargarlo en bf16 exige espacio en disco muy superior al de los pesos del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-faithful-guard
- Builds GGUF: https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-faithful-guard-GGUF
- Base sin modificar en GGUF: https://huggingface.co/abacusai/gemma-4-31B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Pagina del autor: https://abacus.ai
- Perfil de Abacus.AI en Hugging Face: https://huggingface.co/abacusai
