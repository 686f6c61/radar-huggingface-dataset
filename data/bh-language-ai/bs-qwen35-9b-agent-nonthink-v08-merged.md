# BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08-merged

## Resumen

LUMI-9B v08 es un ajuste fino del modelo base Qwen3.5-9B (Apache-2.0) desarrollado por BH-Language-AI, orientado a tareas de agente y tool calling en bosnio, croata, serbio e ingles. El modelo se distribuye como pesos completos fusionados (merge_and_unload del adaptador PEFT v08 sobre el modelo base), lo que permite su despliegue directo en vLLM, TGI o transformers sin necesidad de cargar adaptadores LoRA por separado.

La propuesta de valor del modelo es cubrir el hueco de asistentes agénticos en lenguas eslavas del sur, un nicho poco atendido por los modelos generalistas. Con 9.409.813.744 parametros, se posiciona en la franja de 9B, lo que lo hace desplegable en GPUs de consumo alto y en instancias cloud de gama media. El entrenamiento se centra en el dialecto XML de tool calling y en el modo non-thinking (sin etiquetas think), lo que reduce la latencia en pipelines de agentes.

La relevancia actual del modelo radica en su enfoque en evaluacion reproducible: el autor publica comandos, ficheros y predicciones por item para cada benchmark, y documenta resultados negativos (DPO sobre GSM8K no mejoro el rendimiento). Esta transparencia es poco habitual en ajustes finos de nicho y facilita la evaluacion por parte de equipos tecnicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B, familia qwen3_5) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en el repo principal; existe variante GGUF publicada por el autor (repo -gguf) |
| Idiomas soportados | bs (bosnio), hr (croata), sr (serbio), en (ingles) |
| Licencia | Apache-2.0 (modelo base y ajuste fino) |
| Formato de pesos | safetensors (repo de 18,8 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen3.5-9B, un transformer denso de aproximadamente 9,4 mil millones de parametros. El ajuste fino se realizo mediante PEFT (adaptadores) y posteriormente se fusiono con merge_and_unload, generando pesos completos en bf16 listos para inferencia estandar. El modelo esta entrenado en modo non-thinking, es decir, sin las etiquetas think que emplean otras variantes de la familia Qwen, lo que simplifica el parseo de salidas en pipelines de agente.

Los datos de entrenamiento combinan fuentes publicas (tulu-3, IFEval-personas, GSM8K) con datos internos del autor; la procedencia por fuente no esta completamente auditada segun la propia model card. El entrenamiento incluye tool calling en dialecto XML con el formato `<tool_call>{"name": "ALAT", "arguments": {...}}</tool_call>`, donde las herramientas se proporcionan en el system prompt. Se intento DPO sobre pares de GSM8K, pero el autor documenta que no mejoro el rendimiento (GSM8K 0,820 y degradacion de comportamiento), un resultado negativo que se reporta explicitamente.

## Capacidades

- Generacion de texto conversacional multi-turno en bosnio, croata, serbio e ingles.
- Tool calling / function calling en dialecto XML propietario, con herramientas declaradas en el system prompt.
- Razonamiento agéntico de varios pasos (multi-step reasoning) orientado a flujos de agente.
- Capacidades matematicas basicas (GSM8K strict 0,845), inferiores a la version v06.
- Seguimiento de instrucciones (IFEval p-strict 0,730), por debajo del modelo base.
- Modo non-thinking: no emite etiquetas think, lo que reduce tokens de salida y latencia.
- Capacidades multilingues limitadas al grupo bs/hr/sr y al ingles; no se documentan otros idiomas.
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en bosnio, croata o serbio: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar pedidos o estados de cuenta, usando el dialecto XML para invocar APIs internas. Es adecuado por su cobertura de las tres lenguas y su entrenamiento especifico en agentes.
- Automatizacion de back-office con ERP/PDV: integrado como agente que invoca funciones de consulta y registro. Requiere una capa determinista para calculos monetarios, ya que la aritmetica con dinero no es fiable segun el autor.
- Asistente de desarrollo para equipos en la region: generacion de codigo y explicaciones en serbocroata, con soporte de tool calling para integracion en editores o pipelines CI/CD.
- Enrutamiento y clasificacion de tickets: el modelo puede clasificar y extraer entidades de mensajes de usuario en las cuatro lenguas soportadas, con salidas estructuradas via tool calling.
- Agentes de navegacion GUI: la linea de investigacion del autor publica el benchmark cua (ScreenSpot-Pro 85,71 %), lo que sugiere uso en tareas de computer-use con grounding visual, aunque el modelo en si no documenta vision.
- Evaluacion comparativa de ajustes finos: util como referencia reproducible para equipos que investigan el impacto de DPO y de datos sinteticos en lenguas de bajos recursos, gracias a la publicacion de predicciones por item.
- Despliegue en infraestructura propia: al distribuirse como pesos completos bf16, se integra en vLLM o TGI sin PEFT, simplificando el serving en produccion.

## Benchmarks y rendimiento

Resultados reportados por el autor (harness comun, medidos el 22.11.2026):

| Metrica | v08 | v06 | Qwen3.5-9B base |
|---|---|---|---|
| BS golden (43) | 79,1 % | 72,1 % | 74,4 % |
| BS-Eval v1 (400) | 72,75 % | 72,0 % | 72,5 % |
| EN golden (30) | 96,7 % | 93,3 % | 96,7 % |
| Tool bench (72) | 98,6 % | 100,0 % | 97,2 % |
| GSM8K strict | 0,845 | 0,925 | 0,790 |
| IFEval p-strict | 0,730 | 0,795 | 0,830 |

El autor advierte que los conjuntos de evaluacion son pequenos y que diferencias de 1-2 casos son ruido estadistico. El benchmark cua (ScreenSpot-Pro) reporta 1.355/1.581 = 85,71 % con predicciones por item y scorer publicados.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 18,8 GB solo para pesos, mas overhead de KV cache; se recomienda 24 GB o mas para contexto moderado.
- VRAM en cuantizacion 8 bits: alrededor de 9-10 GB; en 4 bits (GGUF): alrededor de 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) para bf16 con contexto limitado.
- Cabe en GPU de consumo: si, en RTX 4090 en bf16 con contexto moderado, y en RTX 3090/4080 mediante cuantizacion GGUF.
- Opciones de despliegue: vLLM (`--trust-remote-code`), TGI, transformers, llama.cpp/Ollama mediante la variante GGUF publicada por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| LUMI-9B v08 (este) | 9,41 B | no disponible | Apache-2.0 | bs, hr, sr, en | Tool calling XML, modo non-thinking |
| Qwen3.5-9B base | ~9 B | no disponible | Apache-2.0 | multilingue amplio | Mejor IFEval (0,830), sin foco en bs/hr/sr |
| bs-qwen35-9b-agent-nonthink-v06 | ~9 B | no disponible | Apache-2.0 | bs, hr, sr, en | Mejor GSM8K (0,925) y tool bench (100 %) |
| Qwen3.5-9B-BOS-Q8-NonThinking | ~9 B | no disponible | no disponible | bs, en | Modelo de partida del autor, cuantizado Q8 |

La comparativa se limita a variantes de la misma familia por falta de datos de modelos externos comparables en la informacion disponible.

## Limitaciones y advertencias

- Matematicas e IFEval por debajo de v06 y del base: GSM8K 0,845 frente a 0,925 de v06; IFEval 0,730 frente a 0,830 del base.
- El DPO sobre pares de GSM8K no funciono (resultado negativo documentado): GSM8K 0,820 y degradacion de comportamiento.
- Aritmetica monetaria (PDV/ERP) no fiable sin una capa determinista externa.
- Conjuntos de evaluacion pequenos: diferencias de 1-2 casos son ruido, no mejoras significativas.
- Procedencia de datos no completamente auditada (mezcla de publico e interno).
- Cobertura linguistica limitada a bs, hr, sr y en; no se documentan otros idiomas.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la model card.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre los datos de entrenamiento.
- Los espejos (GitCode, CSDN) pueden no estar actualizados; la version oficial es la de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08-merged
- Adaptador v08: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08
- Version v06: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v06
- Variante GGUF: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08-gguf
- Modelo de partida: https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Benchmark cua (DOI): https://doi.org/10.5281/zenodo.24732632
- Repositorio cua: https://github.com/gamai-io/cua
- Evidencia gama-mandate (DOI): https://doi.org/10.5281/zenodo.24732646
