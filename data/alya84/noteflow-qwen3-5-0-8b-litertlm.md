# alya84/noteflow-qwen3.5-0.8b-litertlm

## Resumen

NoteFlow Qwen3.5-0.8B RAG (LiteRT-LM INT8) es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario alya84 para su aplicacion NoteFlow AI. El modelo esta especializado en tareas de generacion aumentada por recuperacion (RAG) sobre dispositivos Android, con enfasis en citas inline, resolucion de conflictos temporales, filtrado selectivo de roles y subconjuntos, y generacion de explicaciones detalladas en ingles y bahasa melayu. Se distribuye empaquetado en formato LiteRT-LM (`.litertlm`), el runtime de inferencia on-device de Google.

El modelo parte de la arquitectura Qwen3.5 de 0,8 mil millones de parametros y ha sido sometido a un proceso de ajuste supervisado con LoRA seguido de optimizacion por preferencias (DPO). Posteriormente se exporto con cuantizacion dinamica de pesos a INT8 y activaciones en FP32 (`dynamic_wi8_afp32`), con compuestos de GPU habilitados, lo que permite ejecucion en hardware movil con un peso de fichero de aproximadamente 754 MB.

Su relevancia radica en que demuestra que un modelo sub-1B puede alcanzar tasas de exito superiores al 94% en un conjunto de pruebas RAG especifico, superando tanto al modelo base sin ajustar como a Gemma 4 E2B en las mismas condiciones de evaluacion. Esta orientado a integracion en aplicaciones moviles de productividad y gestion de notas, no a uso general como asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), ajuste fino LoRA SFT + DPO |
| Parametros totales | 0,8 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (`max_num_tokens=4096`) |
| Tipos de cuantizacion | INT8 dinamico en pesos, FP32 en activaciones (`dynamic_wi8_afp32`) |
| Idiomas soportados | Ingles y bahasa melayu (evaluados en la suite); otros no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) |
| Tamano del fichero | 754 MB (790.626.304 bytes) |
| Target de ejecucion | `cpu_gpu` con `apply_gpu_composites=True` |
| Runtime | litert-lm 0.20.1 |
| Modelo base | Qwen/Qwen3.5-0.8B |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parametros. El proceso de adaptacion consistio en un ajuste supervisado con LoRA (Low-Rank Adaptation) seguido de una fase de optimizacion por preferencias con DPO (Direct Preference Optimization). No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset ni los hiperparametros del ajuste.

La innovacion tecnica principal no reside en la arquitectura del modelo sino en el pipeline de exportacion y despliegue: la conversion a LiteRT-LM con cuantizacion `dynamic_wi8_afp32`, la habilitacion de compuestos de GPU (`apply_gpu_composites=True`) y la configuracion de un limite de 4096 tokens. El modelo se distribuye con thinking deshabilitado durante la evaluacion (decodificacion greedy), lo que sugiere que el modo de razonamiento extendido del modelo base no forma parte del flujo de produccion de NoteFlow AI. Se han publicado tres artefactos versionados (v2, v3, v4) que reflejan iteraciones incrementales sobre las capacidades de filtrado y explicacion.

## Capacidades

- Generacion de texto con citas inline en formato `[N]` vinculadas a documentos recuperados.
- Filtrado selectivo de roles y subconjuntos (roles familiares EN/BM, facturas, filtros de equipo y tareas).
- Resolucion de conflictos temporales y temporales (fechas, NRIC, numeros citados literalmente).
- Generacion de explicaciones detalladas y amigables con encabezados `##` y vinetas en oraciones completas.
- Aislamiento de modos: evita rechazos excesivos y fugas de citas `[N]` fuera del modo RAG.
- Parseo de protocolos estructurados: `CREATE_NOTE` y `SLIDE`.
- Capacidad bilingue ingles / bahasa melayu.
- Rechazo y rechazo parcial ante consultas no respondibles.
- No se documentan capacidades de tool calling generico, agentes multi-paso, vision ni audio.

## Casos de uso

- Gestion de notas con RAG en Android: el modelo recupera fragmentos de la base de notas del usuario e integra citas `[N]` en la respuesta, con una ventana de 4096 tokens suficiente para varios documentos recuperados y el historial de conversacion.
- Atencion al cliente bilingue EN/BM: el soporte de bahasa melayu y el filtrado selectivo de roles permiten enrutar consultas a subconjuntos de documentos relevantes sin exponer informacion de otros roles.
- Generacion de resumentes con trazabilidad: las citas inline al 100% en la suite permiten construir resumentes donde cada afirmacion enlaza a la fuente original, util en entornos legales o de auditoria.
- Extraccion verbatim de datos: la tasa del 100% en fechas, NRIC y numeros lo hace adecuado para formularios, facturas y registros donde la fidelidad literal es critica.
- Creacion automatica de notas y presentaciones: el parseo de protocolos `CREATE_NOTE` y `SLIDE` permite que la salida del modelo se traduzca directamente en acciones estructuradas dentro de la aplicacion.
- Resolucion de conflictos de informacion: cuando dos notas del usuario se contradicen, el modelo aplica reglas temporales para decidir cual prevalece, con un 100% de exito en la suite de 4 casos.
- Asistente offline en dispositivos de gama media: el fichero de 754 MB y la ejecucion en `cpu_gpu` permiten desplegar el modelo sin conexion ni servidores externos.

## Benchmarks y rendimiento

Evaluado sobre la suite held-out de 36 casos de NoteFlow AI (RAG, filtrado selectivo de roles, explicacion detallada y protocolos), con decodificacion greedy y thinking deshabilitado, en litert-lm 0.20.1:

| Metrica | Qwen3.5-0.8B stock | Gemma 4 E2B stock | NoteFlow v4 (.litertlm) |
|---|---|---|---|
| Tasa de exito global | 44,8% (13/29) | 62,1% (18/29) | 97,2% (35/36) GPU / 94,4% (34/36) CPU |
| Explicaciones detalladas | — | — | 100,0% (2/2) GPU / 50,0% (1/2) CPU |
| Filtrado selectivo de roles | — | — | 100,0% (5/5) |
| Fechas / NRIC / numeros verbatim | 89,5% | 84,2% | 100,0% (5/5) |
| Citas inline `[N]` | 21,1% | 57,9% | 100,0% (4/4) |
| Resolucion temporal y de conflictos | 0,0% | 0,0% | 100,0% (4/4) |
| Bilingue EN / bahasa melayu | 0,0% | 0,0% | 100,0% (2/2) |
| Aislamiento de modos | 50,0% | 100,0% | 100,0% (4/4) |
| Parseo de protocolos | 100,0% | 75,0% | 100,0% (5/5) |
| Rechazo y rechazo parcial | — | — | 80,0% (4/5) |
| Tamano de fichero | 791 MB | 2.588 MB | 754 MB |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La suite es propia del autor y esta orientada a las tareas de la aplicacion NoteFlow AI, por lo que la comparacion con modelos de proposito general no es directa.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 754 MB de pesos mas overhead de runtime; con activaciones FP32 y ventana de 4096 tokens, se estima un consumo adicional de varios cientos de MB, no cuantificado en la model card.
- GPU recomendadas: el target `cpu_gpu` con compuestos de GPU sugiere ejecucion en GPU integrada o dedicada movil; no se especifican modelos de GPU de escritorio.
- Cabe en GPU de consumo: si, dado el tamano sub-1B y la cuantizacion INT8; tambien en CPU de moviles Android de gama media.
- Opciones de despliegue: exclusivamente LiteRT-LM (runtime de Google) con la version 0.20.1; no se distribuyen pesos en safetensors ni GGUF, por lo que no es desplegable directamente en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Suite NoteFlow (global) |
|---|---|---|---|---|---|
| NoteFlow Qwen3.5-0.8B v4 | 0,8B | 4096 | LiteRT-LM INT8 | Apache 2.0 | 97,2% GPU / 94,4% CPU |
| Qwen3.5-0.8B stock | 0,8B | no disponible | safetensors (original) | Apache 2.0 | 44,8% |
| Gemma 4 E2B stock | no disponible | no disponible | no disponible | no disponible | 62,1% |

La comparativa se limita a los tres modelos evaluados por el autor en su suite propia. No se dispone de datos de benchmarks estandar que permitan comparar con alternativas de la misma categoria (por ejemplo, Qwen2.5-0.5B, SmolLM2-1.7B o Gemma 2B) en tareas generales.

## Limitaciones y advertencias

- La evaluacion se realiza sobre una suite propia de 36 casos disenada por el autor; no hay validacion independiente ni resultados en benchmarks estandar, por lo que la generalizacion del 97,2% es desconocida.
- El conjunto de pruebas es pequeno: varias metricas se miden sobre 2, 4 o 5 casos, lo que produce intervalos de confianza amplios.
- El modelo esta especializado en RAG y protocolos de NoteFlow AI; su rendimiento en conversacion general, codigo o matematicas no esta documentado y probablemente sea inferior al del modelo base sin ajustar.
- El modo de razonamiento extendido del modelo base (etiquetas think) se desactiva en la evaluacion; no se documenta su comportamiento con thinking habilitado.
- Solo se evaluan dos idiomas (ingles y bahasa melayu); el resto de idiomas del modelo base no estan validados tras el ajuste.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se distribuye como artefacto de un proyecto personal.
- El formato LiteRT-LM limita el despliegue a Android y al runtime de Google; no es portable a otros motores de inferencia sin reconversion.
- Riesgo de alucinacion en consultas fuera del dominio RAG no cuantificado; la tasa de rechazo es del 80% (4/5), por lo que en uno de cada cinco casos de rechazo esperados el modelo no rechaza correctamente.
- No se documentan sesgos conocidos; al derivar de Qwen3.5, puede heredar los sesgos del corpus de entrenamiento original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alya84/noteflow-qwen3.5-0.8b-litertlm
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de NoteFlow AI: https://github.com/Archeon84/noteflowai
- LiteRT-LM (runtime de Google): no disponible en la informacion proporcionada
