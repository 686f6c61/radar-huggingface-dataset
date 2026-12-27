# AEUPH/jinxai-qwen3-8b-pot71-v1

## Resumen

AEUPH/jinxai-qwen3-8b-pot71-v1 es una version cuantizada del modelo Qwen/Qwen3-8B publicada por AEUPH bajo el esquema propietario JINXAI EISEN-NC7, denominado PoT 7+1. El modelo aplica una cuantizacion power-of-two por fila con un codebook de 3 bits de desplazamiento (`{0, ±s, ±2s, ±4s}` con `s = 2^e`), mas un 2% de valores de escape FP16 sin recortar, alcanzando aproximadamente 3.322 bits por peso en las capas lineales.

El resultado es una reduccion del peso en disco de 15.26 GB a 5.01 GB (factor 3.05x), con 252 capas lineales cuantizadas y 147 tensores de frontera (embeddings, normas, `lm_head` y biases) conservados sin perdida. La perplexity medida sobre un corpus fijo de 6 textos sube de 53.12 (FP16) a 62.09, mientras que la similitud coseno media es de 0.978843 y la retencion de pesos atipicos es de 1.0.

Es relevante ahora porque demuestra una alternativa de cuantizacion de 3 bits sin escalado uniforme clasico, pensada para despliegues con requisitos de memoria muy ajustados y compatible con el ecosistema MCP 2.0 que el autor promociona. No obstante, la ficha debe leerse con cautela: el repositorio tiene 0 descargas, 0 likes y no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3-8B (arquitectura base no detallada en la model card) |
| Parametros totales | 8B (modelo base); el numero de parametros activos no aplica |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | PoT 7+1: 3 bits por peso power-of-two por fila (`{0, ±s, ±2s, ±4s}`, `s = 2^e` con exponente int8 por fila) mas 2% de valores de escape FP16; aproximadamente 3.322 bpw en capas lineales |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.pot71.safetensors`), con tensores `pot71_packed`, `pot71_exp` y `pot71_esc`; capas lineales empaquetadas y tensores de frontera en formato original |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base Qwen/Qwen3-8B ni detalles sobre datasets, numero de tokens o tecnicas de alineamiento (RLHF/DPO). Lo que hace este repo es una transformacion post-entrenamiento, es decir, una cuantizacion del modelo base sin informacion de fine-tuning adicional. La model card menciona que el modelo tiene etiquetas `mcp` y `power-of-two` y que la cuantizacion es "zero-shot RTN", lo que indica cuantizacion round-to-nearest sin reentrenamiento ni ajuste fino.

El esquema PoT 7+1 se basa en un codebook de 3 bits de desplazamiento por fila: para cada fila se selecciona un exponente int8 `e` y se cuantizan los pesos a los niveles `{0, ±s, ±2s, ±4s}` con `s = 2^e`. Para mitigar errores se identifica un 2% de valores atipicos (escapados) que se almacenan en FP16 sin recortar. La seleccion de esos escapes se realizo, en el benchmark de perplexity, mediante `|w| * activation_L2`; sin embargo, el empaquetado final del release usa solo `|w|`, por lo que los pesos desplegados pueden diferir ligeramente de los evaluados. La model card indica 252 capas lineales cuantizadas y 147 tensores de frontera sin perdida.

## Capacidades

- Generacion de texto en formato conversacional (`pipeline_tag: text-generation`, tag `conversational`): el modelo hereda las capacidades del base Qwen/Qwen3-8B, que la model card no detalla exhaustivamente.
- Al ser una cuantizacion de Qwen3-8B, se espera que mantenga las capacidades del modelo base (razonamiento, codigo, matematicas, tool calling), aunque no se documenta explicitamente en la model card.
- Soporte de MCP (Model Context Protocol) indicado por las etiquetas y por los enlaces del autor a un gateway MCP 2.0 y un "Agent Studio".
- Capacidades multilingues: no disponibles; el repo no lista idiomas.
- Capacidades de agente y multi-step reasoning: los tags apuntan a uso con agentes en el ecosistema JAUPH/MCP, pero no hay evaluaciones publicadas.
- El modelo mantiene los pesos de `lm_head` sin cuantizar y conserva tensores de frontera en su dtype original, lo que reduce la degradacion en embeddings, normas y proyecciones finales.

## Casos de uso

- Despliegue en GPU con memoria limitada: con aproximadamente 5.01 GB en disco y ~3.32 bpw en las capas lineales, el modelo cabe en GPUs consumer de 8-12 GB sin recurrir a cuantizaciones GGUF adicionales; util para entornos donde no se dispone de A100 o H100.
- Servidores de agentes con MCP 2.0: el autor publica un gateway MCP 2.0 y un Agent Studio; el modelo puede integrarse como back-end de texto en flujos de agentes que usan herramientas expuestas por MCP, aunque no hay pruebas publicadas de su tasa de exito en tool calling.
- Investigacion en cuantizacion de bajo bitwidth: el repositorio proporciona un unpacker (`pot71_loader.py` y `unpack_pot71`) que permite cargar capas individuales para analizar el error de cuantizacion, la distribucion de exponentes y el impacto de los escapes FP16.
- Prototipos de chat conversacional locales: el pipeline `text-generation` y el tag `conversational` permiten usarlo como base de un chatbot en local, siempre que el usuario aplique el chat template de Qwen3 manualmente (la evaluacion de PPL no lo aplico).
- Evaluacion de la perdida de calidad de esquemas power-of-two: con un corpus fijo de 6 textos se puede reproducir el protocolo de perplexity del autor para comparar PoT 7+1 frente a otras cuantizaciones de 3-4 bits.
- Pruebas de integracion en pipelines con `safetensors`: al conservar los tensores de frontera con los nombres originales, partes del codigo de carga de Qwen3 pueden reutilizarse para capas no cuantizadas y sustituirse solo las lineales por el unpacker.

## Benchmarks y rendimiento

La model card incluye una evaluacion de perplexity sobre un corpus fijo de 6 textos (2,837 bytes UTF-8, 423 tokens, chat template no aplicado), en FP16 sobre NVIDIA A16, con `lm_head` sin cuantizar:

| Regimen | bpw | PPL | BPB | Top-1 vs FP16 | Top-5 vs FP16 | KL vs FP16 |
|---|---:|---:|---:|---:|---:|---:|
| FP16 baseline | 16.00 | 53.12 | 1.525 | 100.0% | 100.0% | 0.000 |
| PoT71_2pctEsc_3.26b | 3.26 | 62.09 | 1.585 | 75.9% | 96.2% | 0.210 |

Nota relevante: el run de PPL selecciono el 2% de escapes por `|w| * activation_L2`, pero el empaquetado final del release usa solo `|w|`. Por tanto, los pesos desplegados pueden diferir ligeramente de los evaluados. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de ningun benchmark estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el peso empaquetado es de 5.01 GB; con activaciones, overhead del runtime y algunos tensores sin cuantizar (embeddings, normas, `lm_head`), la VRAM realista para inferencia es del orden de 7-9 GB en FP16 para los tensores no cuantizados.
- GPU recomendadas: se ha medido en una NVIDIA A16. No se publican mediciones en A100, H100, RTX 4090 ni otros modelos.
- Cabe en GPU consumer de 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070) segun el peso de 5.01 GB mas el overhead de los tensores no cuantizados; no hay validacion publicada.
- Opciones de despliegue: el repo es proprietary en el sentido de que necesita el unpacker `pot71_loader.py` y `telemetry.json`; no hay conversiones a GGUF ni soporte declarado de vLLM, llama.cpp, Ollama o TGI. La carga se realiza con `safetensors` y el unpacker.
- Latencia y throughput: no disponibles. La unica medicion publicada es PPL/BPl sobre 423 tokens en una A16, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peso en disco | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| AEUPH/jinxai-qwen3-8b-pot71-v1 | 8B | no disponible | 5.01 GB (~3.322 bpw) | apache-2.0 | PPL 62.09 sobre corpus fijo de 6 textos |
| Qwen/Qwen3-8B (base) | 8B | no disponible en esta informacion | no disponible en esta informacion | no disponible en esta informacion | PPL 53.12 FP16 en el mismo protocolo |
| Otras cuantizaciones de Qwen3-8B (GGUF, AWQ, GPTQ) | 8B | no disponible en esta informacion | no disponible | no disponible | no disponible en esta informacion |

No hay comparativas formales con modelos de 8B de otros proveedores (Llama, Mistral, Gemma) en la informacion disponible. La unica comparacion cuantitativa es frente a su propio modelo base en FP16 y en PPL.

## Limitaciones y advertencias

- Cuantizacion agresiva: el salto de PPL de 53.12 a 62.09 y un Top-1 de 75.9% frente a FP16 indican una degradacion no trivial; no es apto sin evaluacion previa en tareas sensibles.
- Repositorio sin traccion: 0 descargas y 0 likes en la fecha de consulta; el modelo no tiene validacion comunitaria.
- Dependencia de codigo propietario: la carga requiere `pot71_loader.py` y `telemetry.json`; no es un safetensors estandar y no funciona directamente con las herramientas habituales (llama.cpp, vLLM, Ollama, TGI) sin desarrollos adicionales.
- Discrepancia entre benchmark y release: el run de PPL y el empaquetado final usan criterios distintos para seleccionar el 2% de escapes (`|w|*activation_L2` frente a `|w|`).
- Sin datos de idiomas ni de contexto: no se puede garantizar el comportamiento multilingue ni el uso con contextos largos.
- Sin resultados en benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que no hay evidencia publicada de rendimiento en codigo, matematicas o razonamiento.
- La licencia apache-2.0 cubre el repositorio, pero el esquema y el loader propietario podrian tener condiciones adicionales no documentadas en la model card; conviene revisarlos antes de uso comercial.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo base Qwen3-8B no viene acompanado de notas de seguridad en este repo.

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-qwen3-8b-pot71-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Interactive Agent Studio Space: https://huggingface.co/spaces/AEUPH/jinxai-nc5-ue-pro-agent-studio
- Verified GPU Benchmarks: https://mcp.dubwarz.live/benchmarks
- Live MCP 2.0 Gateway: https://mcp.dubwarz.live/MCP
