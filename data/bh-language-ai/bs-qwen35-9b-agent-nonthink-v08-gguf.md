# BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08-gguf

## Resumen

LUMI-9B v08 es un ajuste fino del modelo Qwen3.5-9B orientado a bosnio, croata y serbio (BCS), con enfasis en uso como agente y en tool calling. Lo desarrolla BH-Language-AI, un proyecto centrado en modelos para las lenguas del espacio BCS, y se distribuye aqui como conversion GGUF en precision bf16 del checkpoint fusionado del adaptador v08. El modelo resuelve el problema de la escasa cobertura de las lenguas del oeste de los Balcanes en los LLM genericos, manteniendo a la vez un rendimiento competitivo en ingles y en tareas de invocacion de herramientas.

Arquitectura transformer densa de aproximadamente 8.950 millones de parametros (8.953.803.264 en safetensors), derivada de la familia Qwen3.5 y con la arquitectura `LLM_ARCH_QWEN35` reconocida por llama.cpp. Se trata de una variante "non-think": no emplea modo de razonamiento extendido con etiquetas think, sino que responde de forma directa, lo que la hace adecuada para pipelines de agente con baja latencia.

El interes actual del modelo es doble: por un lado, mejora los resultados de su predecesor v06 y del Qwen3.5-9B base en las pruebas propias de BCS (79,1 % frente a 72,1 % y 74,4 % en el golden de 43 items); por otro, publica su metodologia de evaluacion con predicciones por item y scorer reproducible. La licencia Apache-2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen3.5 (`LLM_ARCH_QWEN35` en llama.cpp) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El repo distribuye bf16; el autor documenta cuantizacion local con `llama-quantize` (ejemplo Q8_0); no se listan otras variantes publicadas |
| Idiomas soportados | bs (bosnio), hr (croata), sr (serbio), en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (bf16, ~17,9 GB); existe checkpoint fusionado en safetensors de 18,8 GB en el repo `-merged` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso de aproximadamente 9 mil millones de parametros, y se ajusta mediante un adaptador (LoRA u similar) que despues se fusiona en el checkpoint `-merged` y se convierte a GGUF con `convert_hf_to_gguf.py`. La variante es explicitamente "non-think": no se entrena para emitir cadenas de razonamiento largas con etiquetas think, lo que reduce tokens de salida y latencia en entornos de agente.

El ajuste se orienta a dos objetivos: competencia en bosnio, croata y serbio, y fiabilidad en tool calling. Para lo segundo, el modelo se entrena con un dialecto XML concreto de invocacion de herramientas, con la forma `<tool_call>{"name": "ALAT", "arguments": {...}}</tool_call>`, y espera recibir la definicion de herramientas en el system prompt. El autor no detalla en la model card el volumen de tokens de entrenamiento ni la composicion exacta del dataset; indica que los limites conocidos (matematicas e instruction following mas debiles que v06 y que el base, y aritmetica monetaria que requiere una capa determinista) se describen en la model card del adaptador. Tambien advierte que la version oficial y actualizada es la de Hugging Face, y que los espejos automaticos (GitCode/AtomGit, CSDN) pueden no incluir correcciones, como la del tokenizer del 2026-12-05.

## Capacidades

- Generacion de texto conversacional en bosnio, croata, serbio e ingles.
- Tool calling / function calling mediante un dialecto XML propio (`<tool_call>` con `name` y `arguments`), con herramientas declaradas en el system prompt.
- Uso como agente en flujos de multiples pasos, segun el enfasis del ajuste ("agent" en el nombre y en los tags).
- Razonamiento matematico basico y resolucion de problemas tipo GSM8K, con rendimiento inferior al de la version v06.
- Seguimiento de instrucciones (IFEval), con rendimiento inferior al del modelo base.
- Respuesta directa sin modo de razonamiento extendido (variante non-think).
- Capacidades de computer-use / GUI grounding evaluadas en la linea `cua` del mismo autor (benchmark ScreenSpot-Pro), aunque no se especifica que este checkpoint concreto sea el evaluado.
- No se documentan capacidades de vision, audio ni multilingueismo mas alla de los cuatro idiomas listados.

## Casos de uso

- Atencion al cliente en bosnio, croata y serbio: el modelo mantiene conversaciones multi-turno en las tres lenguas con un rendimiento medido del 72,75 % en BS-Eval v1 (400 items), superior al base (72,5 %) y a v06 (72,0 %), lo que lo hace util para triaje y respuestas de primer nivel en centros de contacto regionales.
- Agentes con invocacion de herramientas: con un 98,6 % en el tool bench propio de 72 items, es adecuado para asistentes que consultan APIs (calendario, CRM, ticketing) usando el formato XML documentado y herramientas declaradas en el system prompt.
- Automatizacion de back-office con entrada de datos: para tareas de extraccion y formateo en BCS donde la latencia importa, la variante non-think evita el coste de tokens de razonamiento.
- Asistente de desarrollo para equipos locales: puede generar y explicar codigo y documentacion tecnica en ingles (96,7 % en el golden EN de 30 items, igualando al base) y en la lengua local del equipo.
- Despliegue en local y en el borde: al distribuirse en GGUF bf16 y ser compatible con llama.cpp y Ollama, encaja en estaciones de trabajo y servidores sin GPU de gama alta para prototipos y demos internas.
- Educacion y administracion publica en la region: generacion de borradores, resumenes y respuestas a consultas ciudadanas en bosnio, croata y serbio, con licencia Apache-2.0 que permite integracion en productos comerciales.
- Evaluacion de agentes de interfaz grafica: la linea `cua` del autor publica predicciones y scorer (ScreenSpot-Pro 1.355/1.581 = 85,71 %), util para quien construya pipelines de computer-use y quiera una referencia reproducible.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (cifras "card-reported", no verificadas de forma independiente en esta ficha):

| Metrica | v08 | v06 | Qwen3.5-9B base |
|---|---|---|---|
| BS golden (43) | 79,1 % | 72,1 % | 74,4 % |
| BS-Eval v1 (400) | 72,75 % | 72,0 % | 72,5 % |
| EN golden (30) | 96,7 % | 93,3 % | 96,7 % |
| Tool bench (72) | 98,6 % | 100,0 % | 97,2 % |
| GSM8K strict | 0,845 | 0,925 | 0,790 |
| IFEval p-strict | 0,730 | 0,795 | 0,830 |

Lectura de los datos: v08 mejora claramente a v06 y al base en BCS golden y en EN golden, y recupera terreno en tool bench respecto al base, pero retrocede frente a v06 en tool bench (98,6 % frente a 100 %), GSM8K (0,845 frente a 0,925) e IFEval (0,730 frente a 0,795). En IFEval queda tambien por debajo del base (0,830). El benchmark ScreenSpot-Pro (85,71 %) corresponde a la linea de computer-use del autor, no necesariamente a este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo bf16 ocupa ~17,9 GB, por lo que requiere al menos ~20 GB de VRAM o memoria unificada para cargarse completo; con cuantizacion Q8_0 local el peso baja aproximadamente a la mitad (del orden de 9-10 GB), y Q4_K_M quedaria en torno a 5-6 GB (estimacion, no publicada por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para bf16 sin compromisos; RTX 4090 (24 GB) puede cargar el bf16 completo al limite.
- GPU de consumo: cabe en RTX 4090 y en GPUs de 24 GB en bf16; en tarjetas de 12-16 GB es necesario cuantizar (Q8_0 o inferior). En Apple Silicon con memoria unificada de 24 GB o mas funciona en bf16.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) y Ollama (via Modelfile con `FROM ./v08-bf16.gguf`), que son los flujos documentados por el autor. Para vLLM o TGI habria que usar el checkpoint `-merged` en safetensors, no el GGUF.
- Nota operativa del autor: la cuantizacion con `llama-quantize` fallo en su contenedor LUMI por cmake 4.4; funciona con cmake 3.x.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BCS (golden 43) | Tool bench (72) | Licencia | Formato |
|---|---|---|---|---|---|---|
| LUMI-9B v08 (este) | ~8,95 B | no disponible | 79,1 % | 98,6 % | Apache-2.0 | GGUF bf16, safetensors (merged) |
| LUMI-9B v06 | ~8,95 B (derivado de Qwen3.5-9B) | no disponible | 72,1 % | 100,0 % | Apache-2.0 | no disponible en esta ficha |
| Qwen3.5-9B base | ~8,95 B | no disponible | 74,4 % | 97,2 % | no disponible en esta ficha | safetensors |
| shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking | ~8,95 B | no disponible | no disponible | no disponible | no disponible | GGUF Q8 |

La comparativa se limita a modelos de la misma familia y tamano porque no se dispone de datos de benchmarks de alternativas externas en la informacion proporcionada. La eleccion entre v08 y v06 depende del eje prioritario: v08 es mejor en BCS y en ingles, mientras que v06 conserva ventaja en tool bench, GSM8K e IFEval.

## Limitaciones y advertencias

- Matematicas e instruction following mas debiles que v06 y que el modelo base: GSM8K strict 0,845 frente a 0,925 de v06, e IFEval p-strict 0,730 frente a 0,830 del base.
- Aritmetica monetaria no fiable: el propio autor indica que los calculos sobre dinero requieren una capa determinista externa. No debe usarse como calculadora financiera.
- Tool bench ligeramente inferior a v06 (98,6 % frente a 100 %): si el caso de uso depende criticamente de la invocacion de herramientas, conviene evaluar ambas versiones.
- Cobertura linguistica limitada a bs, hr, sr e ingles; no hay datos de rendimiento en castellano ni en otras lenguas.
- Longitud de contexto no documentada: no es posible planificar cargas de contexto largo sin verificacion previa.
- Riesgo de alucinacion no cuantificado: no se publican tasas de factualidad ni de hallucination en la informacion disponible.
- Sesgos conocidos: no documentados en la model card; al derivar de Qwen3.5-9B y entrenarse con datos BCS, cabe esperar los sesgos del modelo base y del corpus regional, sin que el autor los detalle.
- Formato de tool calling propietario (dialecto XML): requiere adaptar el parser del orquestador; no es compatible de serie con el esquema JSON de OpenAI.
- Distribucion GGUF: para usar vLLM o TGI hay que recurrir al checkpoint `-merged` en safetensors, con mayor requisito de VRAM.
- Espejos automaticos (GitCode/AtomGit, CSDN) pueden estar desactualizados y carecer de correcciones como la del tokenizer del 2026-12-05; usar solo el repo oficial de Hugging Face.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B y del checkpoint de partida de shaban2024.

## Enlaces

- Modelo en Hugging Face (GGUF): https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08-gguf
- Checkpoint fusionado (safetensors): https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08-merged
- Version anterior v06: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v06
- Adaptador v08: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08
- Modelo de partida: https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Benchmark computer-use `cua` (ScreenSpot-Pro): https://github.com/gamai-io/cua
- DOI del benchmark `cua`: https://doi.org/10.5281/zenodo.24732632
- DOI de evidencia de acciones firmadas `gama-mandate` 1.0.58: https://doi.org/10.5281/zenodo.24732646
