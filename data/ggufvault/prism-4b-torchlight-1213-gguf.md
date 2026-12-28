# ggufvault/Prism-4B-Torchlight-1213-GGUF

## Resumen

Prism-4B-Torchlight-1213-GGUF es la distribucion cuantizada en formato GGUF del modelo Prism-4B-Torchlight-1213, publicada por el usuario ggufvault. El modelo original, alojado en saurabh4269/Prism-4B-Torchlight-1213, es un ajuste derivado de Qwen/Qwen3-4B-Instruct-2507, por lo que hereda la arquitectura Qwen3ForCausalLM con 4.022.468.096 parametros totales y una ventana de contexto maxima de 262.144 tokens.

Esta version GGUF se ha generado con llama.cpp mediante cuantizacion estatica K-Quant en cuatro variantes (Q8_0, Q6_K, Q5_K_M y Q4_K_M), pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo esta orientado a generacion de texto conversacional, extraccion de informacion en JSON y uso con plantillas ChatML que incluyen soporte de tool calling.

Su relevancia actual radica en que ofrece un modelo de 4.000 millones de parametros con contexto muy largo (256K) y licencia Apache 2.0, ejecutable en equipos de consumo mediante cuantizacion Q4_K_M, lo que lo hace adecuado para tareas de extraccion estructurada y agentes ligeros sin depender de APIs en la nube. La model card incluye, ademas, una plantilla Jinja2 de chat especializada en extraccion de campos de facturas, lo que indica un ajuste orientado a tareas de parsing documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estatico); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3ForCausalLM, un transformer causal denso de 4,02 mil millones de parametros. Hereda el linaje de Qwen/Qwen3-4B-Instruct-2507 y ha sido ajustado posteriormente en saurabh4269/Prism-4B-Torchlight-1213. La ventana de contexto maxima declarada es de 262.144 tokens. La plantilla de chat es ChatML, copiada del modelo original, con 33.920 caracteres y compatible con `--jinja` en llama.cpp. Los tokens de parada son `<|im_start|>` y `<|im_end|>`. Los valores por defecto de muestreo del `generation_config.json` original son temperature=0.0, top_p=1.0 y top_k=-1.

La cuantizacion se realizo con llama.cpp mediante K-Quant estatico. El corpus de calibracion empleado fue `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool calling, codigo y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se usaron los parametros `--chunks 40` y `--chunk 512`, equivalentes a unos 20.480 tokens de calibracion. No se detalla en la informacion disponible el numero de tokens de entrenamiento del modelo original ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato ChatML con soporte de system prompt.
- Extraccion de informacion estructurada en JSON; la plantilla Jinja2 embebida incluye macros para parsing de importes, tipos de IVA (0%, 3%, 5%, 12%, 18%, 28%) y normalizacion de fechas a YYYY-MM-DD.
- Soporte de tool calling y function calling mediante bloques `<tools>` y `<tool_call>` en la plantilla ChatML.
- Razonamiento de cadena de pensamiento (CoT) para matematicas, segun el corpus de calibracion que incluye OpenHermes-2.5 y GSM8K.
- Generacion de codigo, segun el corpus de calibracion que incluye python_code_instructions_18k_alpaca.
- Capacidades multilingues: no disponible (el campo de idiomas no esta declarado en el repositorio).
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Extraccion de datos de facturas: el modelo incluye una plantilla ChatML especializada que instruye a devolver un unico JSON compacto con el esquema exacto, normalizando fechas a YYYY-MM-DD e importes sin separadores de miles. Con 256K tokens de contexto puede procesar documentos largos o lotes de facturas en una sola pasada.
- Automatizacion de atencion al cliente: conversaciones multi-turno con contexto largo gracias a la ventana de 262.144 tokens, ejecutable en local con llama.cpp u Ollama para evitar costes de API.
- Agentes y llamadas a herramientas: la plantilla ChatML con bloques `<tools>` y `<tool_call>` permite integrar el modelo en pipelines de function calling con herramientas JSON, util en asistentes que consultan APIs internas.
- Procesamiento de documentos extensos: resumen y consulta sobre contratos, informes o expedientes de hasta 256K tokens en despliegue local sin subir datos a terceros.
- Generacion asistida de codigo en entornos sin conexion: cuantizado en Q4_K_M ocupa un espacio reducido y puede ejecutarse en portatiles con GPU de consumo para autocompletado y explicacion de codigo.
- Razonamiento matematico con CoT: la calibracion incluye GSM8K, por lo que el modelo puede resolver problemas aritmeticos paso a paso en entornos educativos o de validacion de calculos.
- Despliegue en LM Studio o Open WebUI para prototipado rapido: los GGUF son compatibles directamente con estas interfaces, sin necesidad de escribir codigo de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta los parametros de calibracion de la cuantizacion (corpus `bartowski_v6`, 40 chunks de 512 tokens), no metricas de evaluacion como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,5 GB en Q8_0, 6,5 GB en Q6_K, 5,5 GB en Q5_K_M y 4,5 GB en Q4_K_M (estimaciones orientativas para 4,02B de parametros; el tamano total del repositorio es de 20,2 GB porque contiene todas las variantes).
- GPU recomendadas para produccion: A100 40GB, H100 o L40S para maximizar throughput; RTX 4090 (24 GB) para servir Q8_0 con contexto largo.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4070 12 GB y RTX 4060 Ti 16 GB en Q4_K_M y Q5_K_M; en GPUs de 8 GB el margen es ajustado y dependera de la longitud de contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (el tag `vllm` aparece en el repositorio; la ejecucion con llama.cpp esta confirmada en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Prism-4B-Torchlight-1213-GGUF | 4,02B | 262.144 | apache-2.0 | GGUF | Cuantizacion estatica K-Quant; plantilla ChatML con macros de extraccion JSON |
| ggufvault/Prism-4B-Torchlight-1213-i1-GGUF | 4,02B | no disponible | no disponible | GGUF (iQuants) | Variante ponderada iMatrix con IQ4_NL, IQ4_XS, IQ3_M |
| saurabh4269/Prism-4B-Torchlight-1213 | 4,02B | no disponible | no disponible | safetensors | Modelo base sin cuantizar |
| Qwen/Qwen3-4B-Instruct-2507 | no disponible | no disponible | no disponible | safetensors | Linaje upstream citado en la model card |

La comparativa se limita a los modelos citados en la informacion proporcionada; no se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; como derivado de Qwen3-4B-Instruct-2507 hereda los sesgos del modelo original, que no estan cuantificados en la informacion disponible.
- Riesgo de alucinacion: no se reporta evaluacion especifica; en tareas de extraccion JSON la plantilla exige un esquema estricto, pero no hay datos de tasa de error.
- Limitaciones de contexto o idioma: el campo de idiomas no esta declarado; el contexto maximo es de 262.144 tokens, pero no se documenta el rendimiento real a esa longitud.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; conviene verificar la licencia del modelo base original, no declarada en la informacion disponible.
- La plantilla Jinja2 embebida es muy especifica (macros para importes, IVA y facturas) y puede comportarse de forma inesperada fuera de tareas de extraccion documental; para uso conversacional generico conviene revisar o sustituir la plantilla.
- Los archivos GGUF son cuantizaciones estaticas; la variante iMatrix ponderada esta en un repositorio separado (i1-GGUF), no en este.
- Uso de temperature=0.0 por defecto: produce salidas deterministas, pero puede reducir la diversidad en tareas creativas; ajustar segun el caso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Prism-4B-Torchlight-1213-GGUF
- Modelo base: https://huggingface.co/saurabh4269/Prism-4B-Torchlight-1213
- Linaje upstream: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante iQuant: https://huggingface.co/ggufvault/Prism-4B-Torchlight-1213-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion: teknium/OpenHermes-2.5 (https://huggingface.co/datasets/teknium/OpenHermes-2.5), openai/gsm8k (https://huggingface.co/datasets/openai/gsm8k), iamtarun/python_code_instructions_18k_alpaca (https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca)
