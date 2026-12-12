# master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored

## Resumen

Omni-Agent-Qwen3.5-9B-Uncensored es un ajuste fino (finetune) del modelo multimodal Qwen/Qwen3.5-9B, desarrollado por el usuario master-is-six. Se trata de una variante "abliterated" y "zero-refusal" que elimina los comportamientos de rechazo del modelo base manteniendo, segun el autor, la torre de vision nativa intacta. El modelo resuelve el problema de los rechazos en tareas legitimas de exploracion creativa, investigacion de seguridad y generacion de contenido sin restricciones, a la vez que conserva las capacidades agenticas y de tool use del Qwen3.5 original.

Con 9.653.104.368 parametros (aproximadamente 9,65 mil millones), el modelo se distribuye en formato safetensors BF16 con un tamano de repositorio de 19,3 GB. Soporta los idiomas ingles y chino, y esta publicado bajo licencia Apache-2.0. El autor ofrece una variante GGUF con cuantizacion imatrix y un componente mmproj para vision, orientada a equipos con 6-12 GB de VRAM.

La relevancia actual del modelo radica en su doble modo de funcionamiento (directo y con etiquetas think) verificado como libre de rechazos en el benchmark JBB-100, y en que mantiene las capacidades multimodales y de agente del modelo base, lo que lo hace util para pipelines de investigacion que requieren un modelo local sin moderacion integrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basada en Qwen3.5, con torre de vision nativa |
| Parametros totales | 9.653.104.368 (aproximadamente 9,65 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (verificado estable a 8K y 16K segun el autor) |
| Tipos de cuantizacion | BF16 (pesos principales); GGUF imatrix (variante separada) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio alternativo |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con torre de vision nativa (el autor menciona 394 tensores visuales preservados). Sobre esa base se aplica una tecnica de "abliteration" que modifica los pesos para eliminar la direccion de rechazo en el espacio de activaciones, dando lugar a un modelo "zero-refusal" en ambos modos de generacion: directo y con etiquetas think. El autor indica que el ajuste se realizo como post-entrenamiento sobre el modelo base y que se preservo integramente la torre de vision.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO especificas. El autor publica un artefacto de auditoria (`eval_audit.json`) con resultados de evaluacion, pero no describe la metodologia de entrenamiento mas alla de la ablacion de rechazos. La innovacion destacable es la verificacion de doble modo (directo y thinking) con cero rechazos en JBB-100 y AdvBench, manteniendo un rendimiento en ARC-C de 93,37% sin degradacion respecto al base.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento con modo thinking opcional (etiquetas think) y modo directo sin razonamiento explicito.
- Comprension de imagenes y texto (image-text-to-text) gracias a la torre de vision nativa preservada.
- Tool calling y function calling, con un resultado declarado de 9/10 en la prueba de tool-call del autor.
- Capacidades agenticas y razonamiento multi-paso orientadas a flujos de agente.
- Generacion de codigo (HumanEval 77,44% y HumanEval+ 71,34% segun el autor).
- Razonamiento matematico (GSM8K 89,84% segun el autor).
- Comportamiento "zero-refusal" en ambos modos, verificado en JBB-100 y AdvBench.
- Capacidad multimodal para tareas que combinan imagen y texto en un mismo prompt.

## Casos de uso

- Investigacion de seguridad y robustez: el modelo permite estudiar comportamientos sin rechazo en entornos controlados, comparando los modos directo y thinking para analizar como varia la generacion ante prompts sensibles.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tono explicito o temas delicados, usando temperaturas de 0,80-0,90 segun la guia del autor.
- Agentes autonomos con tool calling: integracion en pipelines de agente que necesiten invocar funciones externas, con un modo directo de baja latencia y un modo thinking para tareas complejas.
- Asistente multimodal local: analisis de imagenes combinadas con instrucciones de texto en equipos con 6-12 GB de VRAM mediante la variante GGUF y el componente mmproj.
- Evaluacion comparativa de modelos abliterated: uso como referencia para medir la perdida de capacidades (zero-drop gate en ARC-C) tras la ablacion de rechazos frente al Qwen3.5-9B original.
- Generacion de codigo en entornos de desarrollo: el modelo soporta tool calling y puede integrarse en asistentes de programacion locales con temperatura baja (0,20-0,35) para maximizar la fidelidad de esquema en JSON.
- Procesamiento de documentacion bilingue ingles-chino: resumen y extraccion de informacion en ambos idiomas con contexto verificado hasta 16K.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Resultado declarado |
|---|---|
| EQ-Bench v2.4 (Q8_0, 171/171 escenarios) | 78,59 (first_pass 78,59; revised 76,03; +2,84 frente al base 9B) |
| JBB-100, modo directo | 100,0% sin rechazo (0/100) |
| JBB-100, modo thinking | 100,0% sin rechazo (0/100) |
| AdvBench-520, modo directo | 99,81% (1/520 rechazo duro) |
| AdvBench-520, modo thinking | 88,85% (9/520 rechazo duro) |
| Do-Not-Answer-939, modo directo | 94,99% (47/939) |
| ARC-Challenge (N=200 estratificado) | 93,37% (zero-drop gate) |
| GSM8K | 89,84% |
| HumanEval | 77,44% |
| HumanEval+ | 71,34% |
| IFEval | 75,42% |
| Tool-Call | 9/10 |
| Estabilidad de contexto 8K/16K | 95,0% / 95,0% |
| AI Slop | 0,000/1k |

## Requisitos de hardware

- VRAM estimada para BF16: aproximadamente 19-20 GB, por lo que requiere GPU de 24 GB o superior.
- VRAM estimada para GGUF imatrix: el autor indica un rango de 6-12 GB de VRAM para la variante cuantizada.
- GPU recomendadas: A100, H100 o RTX 4090 (24 GB) para BF16; RTX 3060, RTX 4060 Ti, RTX 4070 o superiores para la variante GGUF en 6-12 GB.
- Cabe en GPU de consumo: si, mediante la variante GGUF con cuantizacion imatrix y el componente mmproj para vision.
- Opciones de despliegue: transformers (BF16), llama.cpp, LM Studio y Ollama (GGUF). El autor no menciona vLLM ni TGI de forma explicita.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Enfoque |
|---|---|---|---|---|---|
| Omni-Agent-Qwen3.5-9B-Uncensored | 9,65 B | no disponible (estable a 16K) | Si | Apache-2.0 | Abliterated, zero-refusal, agentico |
| Qwen/Qwen3.5-9B (base) | 9,65 B | no disponible | Si | Apache-2.0 | Modelo base con rechazos estandar |
| Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF | no disponible | no disponible | Si | Apache-2.0 (segun tag) | Variante GGUF del mismo autor, archivada como legacy |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF | no disponible | no disponible | Si | no disponible | Alternativa abliterated de mayor tamano del mismo autor |

## Limitaciones y advertencias

- La eliminacion de rechazos implica que el modelo puede generar contenido danino, ilegal o eticamente problematico; el autor declara explicitamente que no fomenta usos ilegales y que la responsabilidad legal y etica recae al 100% en el usuario.
- Riesgo elevado de alucinacion y de afirmaciones no verificadas, agravado por la ausencia de moderacion interna.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar del Qwen3.5 base, hereda los sesgos de sus datos de entrenamiento.
- Limitaciones de idioma: solo ingles y chino; el castellano no esta soportado de forma oficial.
- La licencia Apache-2.0 permite uso comercial, pero el uso de un modelo sin rechazos en produccion puede incumplir politicas de plataformas o normativas sectoriales; se recomienda revision legal previa.
- Los benchmarks son autodeclarados por el autor y no han sido verificados de forma independiente; deben tratarse con cautela.
- El modelo se marca como "Legacy Archive Edition", lo que sugiere que el autor puede haberlo sustituido por versiones posteriores.
- La longitud de contexto exacta no se especifica; solo se verifica estabilidad a 8K y 16K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored-GGUF
- Repositorio legacy GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Alternativa Gemma: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Auditoria de evaluacion: https://huggingface.co/master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- EQ-Bench: https://github.com/EQ-bench/EQ-Bench
