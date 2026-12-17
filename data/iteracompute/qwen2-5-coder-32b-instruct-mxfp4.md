# IteraCompute/Qwen2.5-Coder-32B-Instruct-MXFP4

## Resumen

IteraCompute/Qwen2.5-Coder-32B-Instruct-MXFP4 es una cuantizacion en formato OCP MXFP4 del modelo Qwen2.5-Coder-32B-Instruct de Alibaba Qwen, realizada por IteraCompute. El modelo base es un transformer denso de 32B parametros especializado en generacion de codigo, con licencia Apache 2.0 y soporte para ingles, chino y otros idiomas. Esta version cuantizada comprime los pesos de 61,03 GiB en BF16 a 18,34 GiB (-69,9%), permitiendo ejecutar un modelo de 32B en una unica GPU de 24 GB.

La cuantizacion emplea el formato OCP MXFP4 con escalas E8M0 y busqueda MSE de tres candidatos por bloque de 32 pesos, alcanzando un SQNR medio de 18,887 dB. El checkpoint mantiene en BF16 nativo las capas de embedding, lm_head, biases y todas las RMSNorms (129 en total), mientras que las 448 capas lineales densas estan cuantizadas. Es relevante porque demuestra que modelos de codigo de 32B pueden desplegarse en hardware consumer de gama alta (RTX 5090) o en GPUs de centro de datos con soporte Marlin W4A16 en Hopper y Ampere.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-Coder), 64 capas, hidden_size=5120, intermediate_size=27648 |
| Parametros totales | 32B (modelo base Qwen2.5-Coder-32B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | OCP MXFP4 (E8M0, group_size=32, W4A16), con capas criticas en BF16 nativo |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compressed-tensors), 5 shards, 1219 tensores |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-Coder-32B-Instruct es un transformer denso de 64 capas con dimension oculta de 5120 y dimension intermedia de 27648, entrenado por Alibaba Qwen para tareas de generacion de codigo. La version MXFP4 de IteraCompute no reentrena el modelo: aplica cuantizacion post-entrenamiento sobre las 448 capas lineales densas, manteniendo en BF16 nativo los embeddings, la cabeza de salida, los biases QKV y las 129 RMSNorms.

La innovacion tecnica principal es la busqueda MSE de tres candidatos de escalas E8M0 por bloque de 32 pesos (E_base - 1, E_base, E_base + 1), que produce un SQNR medio de 18,887 dB (minimo 16,74 dB, RMSE aproximado del 11,37%). El checkpoint usa el formato compressed-tensors de vLLM y es compatible con kernels Marlin W4A16 en Ampere y Hopper, y con aceleracion nativa en Blackwell y AMD ROCm. No se dispone de informacion sobre el proceso de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y codigo en ingles, chino y otros idiomas.
- Razonamiento y resolucion de problemas de programacion.
- Soporte de conversacion multi-turno (modelo Instruct).
- Capacidades multilingues segun la model card (en, zh, multilingual).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido para esta version cuantizada.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede autocompletar y generar codigo en un unico GPU de 24 GB, lo que permite desplegarlo localmente en estaciones de trabajo con RTX 5090 sin depender de APIs externas.
- Generacion de codigo en pipelines de CI/CD: al ocupar 18,34 GiB en disco y caber en GPU consumer, se puede integrar en servidores de build con vLLM para generar tests, documentacion o parches automaticos.
- Servicio de chat tecnico multilingue: su soporte para ingles y chino lo hace adecuado para atencion a desarrolladores en equipos internacionales, con conversaciones multi-turno.
- Refactorizacion y migracion de codigo: el modelo base esta especializado en codigo y puede procesar fragmentos extensos para traducir entre lenguajes o actualizar APIs.
- Evaluacion y generacion de documentacion tecnica: puede resumir repositorios y generar docstrings o guias a partir de codigo fuente.
- Despliegue en entornos con GPU AMD ROCm: la compatibilidad nativa con MI350X/MI355X permite usar el modelo en infraestructura AMD sin recompilar.
- Prototipado de agentes de codigo en local: aunque la model card no documenta tool calling explicito, el modelo base Qwen2.5-Coder-Instruct se usa habitualmente en flujos de agente; la version cuantizada mantiene el comportamiento del base con menor huella de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica de rendimiento proporcionada es la fidelidad de cuantizacion: SQNR medio de 18,887 dB (minimo 16,74 dB, RMSE aproximado del 11,37%) sobre las 448 capas lineales cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: 18,34 GiB de pesos en MXFP4; con overhead de KV cache y activaciones, el modelo esta disenado para caber en una GPU de 24 GB.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, B200) y AMD ROCm (MI350X/MI355X) con soporte nativo MXFP4; Hopper (H100) y Ampere (A100, RTX 4090) mediante kernels Marlin W4A16 en vLLM.
- Cabe en GPU consumer: si, en RTX 5090 (24 GB) de forma nativa; en RTX 4090 (24 GB) mediante Marlin W4A16.
- Opciones de despliegue: vLLM (libreria declarada en el repo), con soporte compressed-tensors; no se documentan otras opciones como llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-32B-Instruct (BF16) | 32B | No disponible | BF16, 61,03 GiB | Apache 2.0 | Hugging Face |
| IteraCompute/Qwen2.5-Coder-32B-Instruct-MXFP4 | 32B | No disponible | MXFP4, 18,34 GiB | Apache 2.0 | Hugging Face |
| IteraCompute/Qwen2.5-Coder-32B-Instruct-NVFP4 | 32B | No disponible | NVFP4, 19,25 GiB | Apache 2.0 | Hugging Face |

La version MXFP4 ofrece la menor huella (18,34 GiB) y mayor compatibilidad entre fabricantes (Blackwell, Hopper/Ampere via Marlin, AMD ROCm), mientras que la version NVFP4 tiene mayor SQNR (20,481 dB) pero requiere NVIDIA Blackwell. El modelo BF16 de referencia necesita una GPU de 80 GB o dos de 48 GB.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: SQNR medio de 18,887 dB y RMSE aproximado del 11,37% en las capas lineales, lo que puede degradar tareas de codigo sensibles a precision.
- No se han publicado benchmarks especificos de esta version cuantizada; el rendimiento real en tareas de codigo no esta verificado en la informacion disponible.
- La model card no documenta sesgos conocidos ni tasas de alucinacion del modelo base.
- La longitud de contexto no esta indicada en la informacion proporcionada; debe consultarse la model card del modelo base Qwen2.5-Coder-32B-Instruct.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base.
- El despliegue requiere vLLM con soporte compressed-tensors y kernels adecuados (Marlin W4A16 en Ampere/Hopper, nativo en Blackwell/ROCm); otras herramientas no estan documentadas.
- El modelo esta orientado a codigo y texto; no se documentan capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen2.5-Coder-32B-Instruct-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct
- Version NVFP4 hermana: https://huggingface.co/IteraCompute/Qwen2.5-Coder-32B-Instruct-NVFP4
- Coleccion de modelos FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
