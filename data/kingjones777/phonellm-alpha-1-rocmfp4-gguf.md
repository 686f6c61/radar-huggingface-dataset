# kingjones777/PhoneLLM-Alpha-1-ROCmFP4-GGUF

## Resumen
PhoneLLM-Alpha-1-ROCmFP4-GGUF es un repositorio de cuantizaciones en formato GGUF del modelo PhoneLLM Alpha 1, un fine-tune de parametros completos de NVIDIA Nemotron 3 Nano 30B-A3B-BF16 desarrollado por el equipo de Pipecat/Daily y distribuido originalmente por pipecat-ai en Hugging Face. El publicador de este repositorio, kingjones777, aporta unicamente la escalera de cuantizacion ROCmFP4/ROCmFPX orientada a las APU AMD Strix Halo (gfx1151) junto con mediciones de rendimiento; el trabajo del modelo base corresponde a sus autores originales.

El modelo esta disenado para un proposito concreto: agentes de voz que llaman a la herramienta correcta en el momento adecuado, con el modo de razonamiento (thinking) desactivado y baja latencia propia de una llamada telefonica. Es un modelo hibrido Mamba-Transformer con arquitectura Mixture of Experts de 30.000 millones de parametros totales y aproximadamente 3.500 millones activos. Su relevancia actual reside en que demuestra que un modelo de estas caracteristicas puede ejecutarse con cuantizacion de 4 bits en un Ryzen AI Max+ 395 con GPU Radeon 8060S integrada, co-hostando ademas los modelos de ASR y TTS del pipeline de voz en el mismo equipo.

Este repositorio requiere un fork especifico de llama.cpp con soporte para los tipos de tensor ROCmFP4 y ROCmFPX (tipos 100-119), ya que la version upstream solo reconoce hasta el tipo 43. El repositorio ocupa 147,2 GB e incluye seis variantes de cuantizacion, desde 15,83 GiB hasta 33,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-Transformer Mixture of Experts |
| Parametros totales | 31.577.940.288 (aproximadamente 30B, segun el nombre del modelo base) |
| Parametros activos | Aproximadamente 3,5B (indicado como "30B total, 3.5B active") |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo en la documentacion del autor) |
| Tipos de cuantizacion | ROCmFP4 (4,25 y 4,5 bits por peso) combinado con Q8_0; ROCmFPX de 6 y 8 bits; Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | BSD-2-Clause |
| Formato de pesos | GGUF (con tipos de tensor ROCmFP4/ROCmFPX, IDs 100-119) |

## Arquitectura y entrenamiento
La arquitectura del modelo base NVIDIA Nemotron 3 Nano 30B-A3B es hibrida Mamba-Transformer con capas de mezcla de expertos (MoE), con un total de aproximadamente 30.000 millones de parametros de los cuales unos 3.500 millones estan activos por token. El tamano oculto es de 2688, dato que condiciona la eleccion de esquemas de cuantizacion: los cuantizadores K-quants usan superbloques de 256 elementos, y 2688 no es divisible por 256, por lo que no pueden aplicarse al tensor de salida (output.weight). Esta es la razon tecnica por la que todas las variantes de este repositorio protegen la cabeza de salida con Q8_0, que usa bloques de 32 elementos (2688 es divisible entre 32).

PhoneLLM Alpha 1 es un fine-tune de parametros completos de Nemotron 3 Nano 30B-A3B realizado por el equipo de Pipecat/Daily, especializado en el rol de LLM dentro de un pipeline de agente de voz con llamada a herramientas. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni la existencia de fases de RLHF o DPO. El repositorio de cuantizacion no introduce cambios en la arquitectura ni en el entrenamiento: solo añade el esquema de cuantizacion ROCmFP4/ROCmFPX y las mediciones asociadas.

## Capacidades
- Generacion de texto en ingles, orientada a conversacion y contexto de llamada telefonica.
- Llamada a herramientas y function calling: el modelo devuelve llamadas estructuradas en `tool_calls` sobre el endpoint `/v1/chat/completions` cuando llama.cpp usa `--jinja`.
- Integracion con Pipecat para pipelines de agentes de voz; el modelo es la etapa de texto a texto, no un modelo de voz.
- Modo de razonamiento configurable: la documentacion recomienda desactivarlo con `temperature=0` y `{"chat_template_kwargs": {"enable_thinking": false}}` para llamadas de voz.
- Razonamiento multi-paso propio de un agente, limitado por la ventana de contexto de 32K tokens.
- Soporte de plantilla de chat resuelta por llama.cpp como `peg-native`.
- Operacion en dos backends de inferencia (HIP/ROCm y Vulkan) mediante el selector `-dev` en tiempo de ejecucion.

## Casos de uso
- Agente de voz para atencion telefonica: el modelo ocupa la etapa LLM de un pipeline Pipecat, gestiona turnos de conversacion y decide que herramienta invocar en cada llamada; su baja latencia y la desactivacion del modo thinking son adecuadas para conversacion en tiempo real.
- Centralita automatizada con integracion de CRM: mediante function calling puede consultar o actualizar registros del cliente, abrir incidencias o escalar a un operador humano, devolviendo llamadas estructuradas que el orquestador ejecuta.
- Asistente de cocina o hogar en dispositivo local: el usuario final puede ejecutar la cuantizacion STARX LEAN de 15,91 GiB en un Strix Halo de 128 GB, co-hostando modelos de ASR y TTS en el mismo equipo y evitando envio de audio a la nube.
- Verificacion de herramientas en CI antes de despliegue: los seis niveles de cuantizacion permiten al equipo comparar que variantes mantienen el comportamiento de llamada a herramientas en los tests de integracion.
- Evaluacion de cuantizaciones en hardware AMD: investigadores o desarrolladores pueden medir la perdida de calidad entre tiers de 4, 6 y 8 bits con el mismo conjunto de pruebas de function calling, tal como describe el autor del repositorio.
- Agente de soporte en aplicacion de mensajeria: con 32K tokens de contexto, el modelo puede mantener historiales largos de conversacion y llamar a funciones que recuperan estado de pedidos o cuentas.
- Chat de consulta sobre documentacion tecnica en ingles: aunque no es su proposito principal, un modelo de 30B con fine-tune conversacional puede responder preguntas sobre rendering documental propio de un asistente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el autor del repositorio realizo mediciones privadas ("our probe") que indican que los tiers Q8 de 30 GiB no puntuan mejor que los de 4 bits de 16 GiB en la tarea de llamada a herramientas, pero no se incluyen los numeros, el conjunto de pruebas ni los resultados detallados. Tampoco se proporcionan resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar.

## Requisitos de hardware
- Tamano de los ficheros: de 15,83 GiB (Q4_0_ROCMFP4_FAST) a 33,1 GB (Q8_0_ROCMFPX_AGENT); la variante recomendada, Q4_0_ROCMFP4_STRIX_LEAN, ocupa 15,91 GiB / 17,07 GB.
- VRAM necesaria para inferencia: no especificada; las variantes de 4 bits caben en una APU Strix Halo de 128 GB de memoria unificada con margen amplio para co-hostear ASR y TTS, segun la documentacion del autor.
- GPU objetivo: AMD Ryzen AI Max+ 395 con GPU Radeon 8060S (gfx1151). El autor no proporciona requisitos para otras GPU.
- Las cuantizaciones ROCmFP4/ROCmFPX no son cargables por llama.cpp upstream; se necesita una compilacion con soporte para los tipos de tensor 100-119 y con los backends HIP y Vulkan activados.
- Despliegues compatibles: llama.cpp con el fork mencionado (llama-server). No se menciona compatibilidad con vLLM, Ollama, TGI ni otros motores.
- La invocacion de ejemplo usa `-ngl 999`, `-fa on`, `-np 1`, `-c 32768`, `-b 4096`, `-t 8`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|
| PhoneLLM-Alpha-1-ROCmFP4-GGUF (este repositorio) | 31,58B / ~3,5B | 32K (config. de ejemplo) | BSD-2-Clause | Hugging Face, requiere fork con ROCmFP4/ROCmFPX | GGUF cuantizado |
| pipecat-ai/phonellm-alpha-1 | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face | No especificado en la informacion |
| pipecat-ai/phonellm-alpha-1-nvfp4 | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face | NVFP4 (NVIDIA Blackwell) |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | ~30B / ~3,5B | No disponible | No disponible en la informacion | Hugging Face | BF16 |

El modelo base Nemotron 3 Nano 30B-A3B y la version NVFP4 de Pipecat son los terminos directos de comparacion. No se dispone en esta informacion de otros modelos de voz con arquitectura MoE hibrida comparables de forma cuantitativa.

## Limitaciones y advertencias
- El modelo solo soporta ingles segun el metadato de idiomas; no se garantiza comportamiento adecuado en castellano u otros idiomas.
- Es un modelo texto-a-texto: no realiza sintesis ni reconocimiento de voz, por lo que en un agente de voz exige modelos ASR y TTS adicionales en el pipeline.
- Riesgo de alucinacion no cuantificado en la informacion; no hay datos publicados de evaluations de seguridad o de tasas de error.
- Sesgos conocidos: no se documentan en la informacion disponible. Al ser un fine-tune de un modelo generalista, hereda los sesgos del modelo base.
- Requiere una compilacion especifica de llama.cpp; la version upstream no carga los ficheros (los tipos de tensor ROCmFP4/ROCmFPX no estan registrados). Esto complica el despliegue en pipelines estandar.
- La cuantizacion a 4 bits puede degradar el comportamiento en tareas distintas de function calling; el autor advierte que el probe se centra en llamada a herramientas.
- El uso de `temperature=0` y thinking desactivado es la configuracion recomendada por los autores del modelo base para llamadas de voz; usarlo fuera de ese modo puede dar resultados diferentes a los esperados.
- El repositorio tiene 726 descargas y 0 likes en la fecha de consulta, lo que indica adopcion muy limitada y poca validacion externa.
- La licencia BSD-2-Clause es permisiva con el uso comercial, pero no se proporciona informacion adicional sobre terminos de atribucion o garantias en la documentacion del modelo base.

## Enlaces
- Repositorio de cuantizaciones: https://huggingface.co/kingjones777/PhoneLLM-Alpha-1-ROCmFP4-GGUF
- Version LEAN publicada por separado: https://huggingface.co/kingjones777/PhoneLLM-Alpha-1-ROCmFP4-STRIX-LEAN-GGUF
- Modelo base original: https://huggingface.co/pipecat-ai/phonellm-alpha-1
- Version NVFP4 de Pipecat: https://huggingface.co/pipecat-ai/phonellm-alpha-1-nvfp4
- Modelo Nemotron 3 Nano 30B-A3B BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Pipecat: https://www.pipecat.ai/
- Daily: https://www.daily.co/
