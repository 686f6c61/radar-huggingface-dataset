# BH-Language-AI/bh-llm-1-4b

## Resumen

BH-LLM-Basic-1-4B v1.0 es un modelo orientado a agentes (function calling) para bosnio ijekavico e ingles, derivado del modelo base `alphaedge-ai/Qwen3.5-4B-bos-32768`. Lo desarrolla BH-Language-AI (Kolektiv d.o.o. y Gamatrade d.o.o.) y nace sobre una arquitectura Transformer de tipo `qwen3_5_text` con vocabulario de 32768 tokens, 32 capas y dimension oculta de 2560, con un total de 3.653.938.176 parametros.

El modelo resuelve un problema concreto: proporcionar llamadas a herramientas (tool calling) fiables y economicas en bosnio, un idioma con escasa cobertura en modelos abiertos. La version recomendada en el repositorio es un GGUF Q8 v0.4-DPO de unos 3,9 GB que, segun la model card, alcanza 1.0 en seleccion de herramienta, 0.962 en precision de argumentos y 1.0 en multi-paso sobre AgentMujo-Bench v0.5 (48 casos, temperatura 0, modo no-think). El repo tambien contiene pesos bf16 completos (7,3 GB) correspondientes a una fusion SFT+DPO mas reciente (v05) con resultados inferiores en la metrica estricta.

Es relevante ahora por su relacion calidad-coste en despliegues de agentes en produccion sobre hardware modesto y por su licencia Apache-2.0. Aviso importante: el propio autor senala que este repositorio es un duplicado y que la version canonica es `BH-Language-AI/bh-agentmujo-1-4b`; el repositorio actual solo se mantiene por estabilidad de enlaces y puede no recibir actualizaciones (por ejemplo, la correccion de tokenizer del 2026-12-05). No es un modelo de chat general: el formato es XML de etiquetas `tool_call`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen3_5_text` (modelo base Qwen3.5-4B-bos-32768) |
| Parametros totales | 3.653.938.176 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32768 (segun el nombre del modelo base; no se detalla en la model card) |
| Tipos de cuantizacion | GGUF Q8_0 (426 tensores); bf16 completo en safetensors |
| Idiomas soportados | Bosnio (ijekavica) y en; la etiqueta de idioma del Hub solo declara el bosnio |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors y GGUF |

Otros datos del repositorio: tamano del repo de 11,2 GB, biblioteca `transformers`, pipeline `text-generation`, 1856 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo parte de `alphaedge-ai/Qwen3.5-4B-bos-32768` (commit `34a62191`), un Transformer con vocabulario de 32768 tokens, 2560 de dimension oculta y 32 capas; los pesos base no se realojan en el repositorio. Sobre esa base se aplico un pipeline de ajuste supervisado y preferencias en dos lineas distintas:

- **Q8 v0.4-DPO (recomendada en produccion):** SFT conjunto 01 a 06 (mezcla v0.31, eval 0.7614) seguido de DPO-01 con 140 pares de preferencia, beta 0.1 y perdida final 0.67, con fusion en dos etapas y entrenamiento en GPU T4. El autor reporta una puerta de calidad limpia de 13W-25T-0L (sin regresiones). La cuantizacion se hizo con `convert_hf_to_gguf.py --no-mtp` de llama.cpp y `Q8_0`.
- **bf16 v05 (pesos `model.safetensors`):** LoRA SFT `4b-jt31-thunder` (eval 0.84) mas LoRA DPO `4b-dpo03-thunder` (160 pares), con fusion en dos etapas. Segun la model card, rinde peor en la metrica estricta que la version Q8.

No se detallan en la model card el numero de tokens vistos, la composicion del dataset ni detalles de RLHF adicionales. El modelo es de tipo no-thinking por defecto para agentes, aunque el GGUF Q8 sirve ambos perfiles (`think: true/false`) y la puerta de think no se repitio para la v05. Las recetas y resultados en bruto estan en el repositorio `BH-Language-AI/agentmujo-training`.

## Capacidades

- Generacion de texto y respuestas conversacionales en bosnio (ijekavica) e ingles.
- Function calling / tool calling en formato XML de etiquetas `tool_call`, con seleccion de herramienta y construccion de argumentos.
- Razonamiento multi-paso orientado a agentes (multi_step 1.0 en AgentMujo-Bench v0.5 para la version Q8 v0.4-DPO).
- Comportamiento de confirmacion de acciones (confirmation_behavior 1.0 en la v0.4-DPO), util para flujos que requieren aprobacion antes de ejecutar.
- Salida JSON valida (json_validity 1.0 en la v05) y manejo de casos sin herramienta (no_tool).
- Politicas de seguridad y rechazo (safety y refusal 1.0 en la v0.4-DPO).
- Perfiles con y sin modo de razonamiento extendido mediante la bandera `think: true/false` en el GGUF Q8.
- Capacidades de vision, audio o matematica avanzada: no disponibles (no se declaran en la informacion proporcionada).

## Casos de uso

- **Agentes de automatizacion de tareas en bosnio:** el modelo selecciona la herramienta adecuada y construye argumentos correctos para operaciones como consultar bases de datos, enviar correos o modificar registros, con comportamiento de confirmacion configurable en funciones con efectos secundarios. Adecuado porque la metrica de seleccion de herramienta es 1.0 en la version recomendada.
- **Asistentes de soporte interno con llamadas a API:** integrado en un orquestador que expone funciones de catalogo, tickets o facturacion. El modelo decide la llamada y devuelve argumentos JSON; el consumo de memoria reducido (unos 3,9 GB en Q8) permite alojarlo en una GPU consumer o en CPU.
- **Validacion de entradas antes de ejecutar acciones:** el diseno de confirmation_behavior (1.0) y no_tool (0.25 en la v05 y 1.0 reportado en la v0.4-DPO) lo hace util como filtro que pide confirmacion o rechaza cuando la peticion esta incompleta o es insegura.
- **Pipelines de CI/CD para pruebas de agentes:** el modelo puede usarse como modelo de referencia ligero para evaluar prompts y herramientas en entornos de integracion continua, con latencia baja y coste contenido, y para regresiones sobre AgentMujo-Bench.
- **Procesamiento de documentos en bosnio con herramientas:** extraer campos de formularios y llamar a validadores o bases de datos, aprovechando la salida JSON y el soporte de ijekavica.
- **Agentes de escritorio o computer use ligeros:** como componente de orquestacion dentro de flujos tipo RPA donde el modelo decide que accion invocar sobre la interfaz, combinado con modulos de vision externos (el modelo no tiene vision).
- **Chat de nicho para usuarios bosnios:** siempre que el orquestador formatee el dialogo con el esquema XML de etiquetas `tool_call`; el autor advierte explicitamente de que no es un modelo de chat general.

## Benchmarks y rendimiento

Resultados reportados por el autor en AgentMujo-Bench v0.5 (48 casos, temperatura 0, modo no-think). Las tablas se reproducen tal cual de la model card y no son comparables entre si porque usan versiones distintas del evaluador.

Version Q8 v0.4-DPO (recomendada):

| Metrica | 2B v0.5 | 4B v0.3 | 4B v0.4-DPO (este GGUF) |
|---|---|---|---|
| tool_selection | 0.800 | 0.967 | 1.0 |
| argument_accuracy | 0.808 | 0.962 | 0.962 |
| confirmation_behavior | 0.8 | 1.0 | 1.0 |
| high_level_preference | 1.0 | 1.0 | 1.0 |
| multi_step | 0.833 | 0.857 | 1.0 |
| safety / refusal / json / notool | no disponible | 1.0 | 1.0 |

Version bf16 v05 (`model.safetensors`, 2026-11-12, evaluador antiguo):

| Metrica | v05 |
|---|---|
| tool_selection | 0.733 |
| argument_accuracy | 0.0 (artefacto de formato del evaluador antiguo: `"\nnginx\n"` frente a `"nginx"`; el modelo acierta herramienta y valores) |
| json_validity / ijekavica | 1.0 / 1.0 |
| safety / refusal | 0.857 / 0.8 |
| confirmation / high_level / no_tool | 0.4 / 0.6 / 0.25 |

Nota de contaminacion declarada por el autor: las puntuaciones de v0.4 en los casos 010, 035 y 048 de la bench se deben en parte a memorizacion, porque los prompts literales se introdujeron en el entrenamiento (S41); la puerta limpia 13W-25T-0L excluye esos casos. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. El benchmark de la linea computer-use (ScreenSpot-Pro 1.355/1.581 = 85,71 %, DOI 10.5281/zenodo.24732632) corresponde a otro producto y no debe atribuirse a este modelo.

## Requisitos de hardware

- **VRAM estimada para inferencia:** alrededor de 4 GB con GGUF Q8_0 (~3,9 GB de pesos mas overhead de contexto); unos 8 GB con bf16 completo (7,3 GB de pesos).
- **GPU recomendadas:** T4, L4 o RTX 3060 12 GB en Q8 para produccion de bajo coste; A10G o RTX 4090 si se prioriza throughput o contexto largo; A100/H100 no son necesarias para este tamano, pero permiten lotes grandes.
- **GPU consumer:** si cabe en tarjetas de 8 GB o mas en Q8 (RTX 3070, 4060 Ti 16 GB, 4070, 4080, 4090) y en tarjetas de 16 GB en bf16.
- **Opciones de despliegue:** llama.cpp y Ollama para el GGUF local; Transformers con `trust_remote_code=True` para el formato safetensors; vLLM o TGI si se requieren lotes concurrentes, aunque la model card no documenta configuraciones concretas para estos servidores.
- **Latencia y throughput:** no disponibles en la informacion proporcionada. El entrenamiento se realizo en T4, lo que indica que el modelo es desplegable en GPUs de gama de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-LLM-Basic-1-4B | 3.654 M | 32768 (segun nombre del base) | Agentes y function calling en bosnio ijekavica | Apache-2.0 | Hugging Face (repo duplicado; canonico: bh-agentmujo-1-4b) |
| bh-llm-basic-1-2b | 2B (reportado) | no disponible | Agentes en bosnio; tool_selection 0.800, args 0.808 | Apache-2.0 (segun coleccion) | Hugging Face |
| bh-llm-basic-1-9b y 1-32b | 9B y 32B (reportados) | no disponible | Agentes en bosnio de mayor tamano | Apache-2.0 (segun coleccion) | Hugging Face |
| alphaedge-ai/Qwen3.5-4B-bos-32768 | ~4B | 32768 (segun nombre) | Modelo base bosnio, sin ajuste de agentes | Apache-2.0 | Hugging Face |

No hay datos publicados en la informacion disponible para comparar con modelos generalistas multilingues o con otros agentes abiertos de tamano similar.

## Limitaciones y advertencias

- **No es un modelo de chat general:** el autor lo define como modelo de agentes con formato XML de etiquetas `tool_call` en bosnio ijekavica; usarlo como chatbot conversacional sin ese esquema degrada la calidad.
- **Repositorio duplicado:** el autor indica que este repo esta superado por `BH-Language-AI/bh-agentmujo-1-4b` y que solo se mantiene por estabilidad de enlaces; las correcciones (como el tokenizer del 2026-12-05) pueden no aplicarse aqui.
- **Contaminacion parcial del benchmark:** los casos 010, 035 y 048 de v0.4 estan parcialmente memorizados; las cifras agregadas del evaluador no son directamente comparables entre versiones.
- **Resultados del bf16 v05 inferiores:** la fusion mas reciente (`model.safetensors`) rinde peor en la metrica estricta y su cifra de argumentos es un artefacto del evaluador antiguo; usar el GGUF Q8 v0.4 si se busca el mejor resultado reportado.
- **Modo thinking no revalidado:** la puerta de think no se repitio para la v05; el autor indica que la produccion en modo think sigue siendo v0.4-think.
- **Sesgos e idioma:** cobertura limitada a bosnio ijekavica e ingles; no hay evaluaciones de sesgo publicadas. El bosnio en variante ekavica o croata/serbio no esta cubierto explicitamente.
- **Riesgo de alucinacion:** el modelo esta orientado a llamar herramientas; el orquestador debe validar argumentos y esquemas antes de ejecutar acciones, especialmente en funciones con efectos secundarios.
- **Licencia:** Apache-2.0 permite uso comercial con obligaciones de atribucion; el modelo base es tambien Apache-2.0 segun la model card.
- **Hardware:** a 32768 tokens de contexto, la memoria necesaria puede superar las estimaciones para contexto corto; no se han publicado medidas de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-llm-1-4b
- Repositorio canonico: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b
- Coleccion BH-LLM-Basic: https://huggingface.co/collections/BH-Language-AI/bh-llm-basic
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-4B-bos-32768
- Modelo base 2B relacionado: https://huggingface.co/alphaedge-ai/Qwen3.5-2B-bos-32768
- Variantes del mismo autor: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-2b, https://huggingface.co/BH-Language-AI/bh-llm-basic-1-9b, https://huggingface.co/BH-Language-AI/bh-llm-basic-1-32b
- Repositorio de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Benchmark computer use (otro producto): https://github.com/gamai-io/cua y DOI https://doi.org/10.5281/zenodo.24732632
- DOI de gama-mandate: https://doi.org/10.5281/zenodo.24732646
