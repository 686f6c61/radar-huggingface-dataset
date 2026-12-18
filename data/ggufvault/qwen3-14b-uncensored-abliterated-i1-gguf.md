# ggufvault/Qwen3-14B-uncensored-abliterated-i1-GGUF

## Resumen

Qwen3-14B-uncensored-abliterated-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo Qwen3-14B-uncensored-abliterated, un derivado "abliterated" (sin las capas de rechazo habituales) del Qwen3-14B de Alibaba. El repositorio lo publica el usuario ggufvault y su funcion es ofrecer versiones cuantizadas en formato GGUF con calibracion iMatrix (perfiles IQ4_NL e IQ4_XS) listas para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base tiene 14.768.307.200 parametros (14,77B), arquitectura Qwen3ForCausalLM con una ventana de contexto maxima de 40.960 tokens y plantilla de chat ChatML compatible con modo de razonamiento (etiquetas think). La cuantizacion emplea el metodo no lineal IQ* con proteccion de tensores de salida y embeddings en Q8_0, calibrada sobre un corpus hibrido (bartowski_v6) que mezcla chat multi-turno, tool calling, matematicas y codigo.

Es relevante para desarrolladores que quieren desplegar localmente un modelo conversacional de 14B con contexto largo, soporte de function calling y sin filtros de contenido, en hardware de consumo o en servidores modestos, sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 14.768.307.200 (14,77B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (edicion i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en el repo hermano |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (tambien transformers en el repo base) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3ForCausalLM, un transformer decoder-only de la familia Qwen3 con 14,77B de parametros y contexto nativo de 40.960 tokens. La variante "uncensored-abliterated" procede de un proceso de abliteration sobre el Qwen3-14B original, que elimina direcciones de activacion asociadas al rechazo para reducir las negativas del modelo ante peticiones sensibles. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre si hubo RLHF o DPO en el modelo base, ya que la model card del repositorio cuantizado no lo detalla.

La innovacion principal de este repositorio es el proceso de cuantizacion: se aplica el metodo iMatrix (calibracion con matriz de importancia) con cuantizaciones no lineales IQ4_NL e IQ4_XS, protegiedo los tensores de salida y de embedding en Q8_0 para preservar precision. La calibracion usa el corpus bartowski_v6, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (unos 20.480 tokens de calibracion). La plantilla de chat ChatML esta embebida en el GGUF (campo tokenizer.chat_template) con soporte para tool calling y modo thinking.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Modo de razonamiento (thinking) con etiquetas think, segun la plantilla incluida.
- Soporte de tool calling / function calling mediante etiquetas tool_call y formato JSON.
- Razonamiento multi-paso y encadenamiento de llamadas a herramientas (la plantilla gestiona multi_step_tool).
- Generacion de codigo y resolucion de problemas matematicos, reforzados por la composicion del corpus de calibracion (gsm8k, instrucciones de codigo Python).
- Contexto largo de hasta 40.960 tokens para conversaciones o documentos extensos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Sin filtros de contenido por el proceso de abliteration.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 40.960 tokens de contexto, lo que permite mantener el historial completo de una sesion y consultar documentacion extensa sin truncar.
- Agentes con tool calling: la plantilla ChatML incluye soporte nativo para function calling y multi-step tool use, adecuado para agentes que consultan APIs, bases de datos o servicios externos.
- Generacion de codigo en local: con 14,77B de parametros y calibracion que incluye instrucciones de codigo Python, puede integrarse en editores o pipelines de CI/CD mediante llama.cpp u Ollama sin enviar codigo a terceros.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones IQ4_NL e IQ4_XS reducen el peso a unos 8-9 GB, permitiendo ejecucion en GPUs de 12-16 GB de VRAM.
- Asistente de razonamiento offline: el modo thinking permite resolver problemas matematicos o logicos de varios pasos en entornos aislados sin conexion.
- Investigacion sobre alineacion y seguridad: la variante abliterated sirve para estudiar el comportamiento de modelos sin capas de rechazo y comparar respuestas frente al Qwen3-14B original.
- Prototipado rapido con LM Studio u Open WebUI: el formato GGUF y la plantilla embebida permiten cargar el modelo directamente en interfaces graficas sin configuracion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB con cuantizacion IQ4_NL o IQ4_XS (14,77B a ~4-4,5 bits por peso), mas overhead de contexto KV; el repo completo ocupa 36,1 GB por incluir multiples variantes.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 4080 (16 GB), A10G, L4 o superiores para IQ4; A100/H100 solo si se busca mayor throughput o contexto completo de 40K.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas con IQ4_XS; en 8 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo base en transformers admite vLLM o TGI si se dispone de los pesos sin cuantizar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-14B-uncensored-abliterated-i1-GGUF | 14,77B | 40.960 | other | GGUF (IQ4_NL, IQ4_XS) | Variante abliterated cuantizada con iMatrix |
| Qwen3-14B (original) | ~14,8B | 40.960 | Apache 2.0 (segun Qwen3) | safetensors, GGUF | Modelo oficial con filtros de seguridad |
| ggufvault/Qwen3-14B-uncensored-abliterated-GGUF | 14,77B | 40.960 | other | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo modelo base con cuantizaciones K-quant estaticas |
| yyyy614/Qwen3-14B-uncensored-abliterated | 14,77B | 40.960 | other | safetensors | Modelo base sin cuantizar del que deriva este repo |

## Limitaciones y advertencias

- El proceso de abliteration elimina filtros de rechazo, por lo que el modelo puede generar contenido sensible, ofensivo o inseguro; no es apto para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo de alucinacion propio de los modelos de 14B, especialmente en tareas factuales o con contexto muy largo.
- La licencia es "other" y no se detallan los terminos en la informacion disponible; es necesario consultar la licencia del modelo base antes de un uso comercial.
- No se especifican los idiomas soportados; el rendimiento fuera del ingles y el chino no esta garantizado.
- Las cuantizaciones IQ4 introducen perdida de precision frente a los pesos originales en safetensors; para tareas sensibles a la precision conviene usar Q6_K o Q8_0 del repo hermano.
- El contexto maximo de 40.960 tokens puede degradar la calidad en el extremo superior de la ventana y aumenta el consumo de VRAM por la cache KV.
- El repositorio tiene 0 likes y 1030 descargas en el momento de la consulta; no hay evaluaciones independientes publicadas.
