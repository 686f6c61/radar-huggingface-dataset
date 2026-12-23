# goodmai/Qwen3.8-27B-Heretic-PV-MACaQ-3bit-Affine-MLX

## Resumen

Qwen3.8-27B-Heretic-PV-MACaQ-3bit-Affine-MLX es una cuantizacion de 3 bits en formato MLX del modelo 0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored, una variante "abliterated" (sin censura) de la familia Qwen3.5 de 27.000 millones de parametros. El autor, goodmai, aplica una tecnica propia denominada PV-MACaQ con cuantizacion afin de 3 bits, grupo de 64 y transformada de Hadamard de bloque 64 sobre las 496 proyecciones lineales del backbone, manteniendo embed_tokens y lm_head en 4 bits.

El resultado ocupa 12,10 GB en tres shards y esta pensado para ejecutarse en Apple Silicon con al menos 24 GB de memoria unificada mediante Basalt, un runtime en Swift 6.4 sobre MLX que expone APIs compatibles con OpenAI, Anthropic y MCP. La relevancia actual reside en que permite ejecutar un modelo de 27B en un Mac de gama alta con cuantizacion agresiva pero con perdida de fidelidad medida: el autor reporta una mejora de SQNR medio de 13,97 dB a 15,54 dB frente a un RTN ingenuo de 3 bits, lo que equivale a una reduccion del 29,6 % en error cuadratico medio.

Se trata de un modelo solo texto, sin torre de vision, orientado a generacion conversacional y despliegue local con decodificacion especulativa mediante lookup.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3.5 (qwen3_5_text), solo texto |
| Parametros totales | 27B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits afin con group_size=64 y Hadamard de bloque 64 (backbone); 4 bits afin con group_size=64 (embed_tokens y lm_head) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card indica que cada repositorio lleva su propia licencia de pesos) |
| Formato de pesos | MLX safetensors, 3 shards, 12,10 GB |

## Arquitectura y entrenamiento

El modelo subyacente es una variante "abliterated" de Qwen3.5 de 27B, es decir, una version en la que se han eliminado o atenuado los mecanismos de rechazo del modelo original mediante tecnicas de edicion de pesos. Sobre ese checkpoint en BF16, el autor aplica PV-MACaQ: cuantizacion afin de 3 bits con tamano de grupo 64 y una transformada de Hadamard de bloque 64 (alpha=0,5) en las 496 proyecciones lineales del backbone. Las capas de embedding y la cabeza de salida se mantienen en 4 bits afin para preservar la fidelidad en los extremos de la red.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo original. La innovacion tecnica destacable es la propia cuantizacion PV-MACaQ, que segun el autor mejora el SQNR medio de 13,97 dB a 15,54 dB respecto a un RTN de 3 bits, con una reduccion del 29,6 % en MSE. El runtime Basalt anade soporte de decodificacion especulativa mediante lookup (`--speculative-lookup`).

## Capacidades

- Generacion de texto conversacional en modo chat, segun el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas de la familia Qwen3.5, aunque no se documentan detalles especificos en la informacion disponible.
- Modelo solo texto: no incluye torre de vision ni capacidades multimodales.
- Variante abliterated: el modelo original ha sido editado para reducir rechazos, lo que afecta al comportamiento en consultas sensibles.
- Soporte de tool calling, agentes y multi-step reasoning: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Integracion con APIs locales: Basalt expone endpoints compatibles con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`).
- Decodificacion especulativa mediante lookup en Basalt.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se sirve con Basalt en Apple Silicon con 24 GB o mas de memoria unificada, ofreciendo una API compatible con OpenAI para integrarse en clientes existentes sin salir del equipo.
- Desarrollo de agentes con MCP: Basalt expone un servidor MCP, por lo que el modelo puede conectarse a herramientas locales y orquestar flujos multi-paso en un entorno de escritorio.
- Prototipado de aplicaciones con API Anthropic: al hablar `/v1/messages`, se puede sustituir un backend remoto por este modelo local para pruebas de integracion sin coste de tokens.
- Investigacion sobre cuantizacion de 3 bits: el checkpoint sirve para evaluar la fidelidad de PV-MACaQ frente a RTN en un modelo de 27B, con metricas SQNR y MSE reportadas por el autor.
- Evaluacion de modelos abliterated: util para estudiar el comportamiento de variantes sin censura en tareas de generacion libre, con las cautelas eticas correspondientes.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local, los datos no salen del equipo, lo que encaja en escenarios con datos sensibles.
- Generacion de texto en lote para experimentos: el formato MLX y los tres shards permiten cargar el modelo en memoria y procesar prompts por lotes en un Mac de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es la fidelidad de cuantizacion: SQNR medio de 15,54 dB frente a 13,97 dB de un RTN ingenuo de 3 bits, con una reduccion del 29,6 % en MSE.

## Requisitos de hardware

- Memoria unificada: 24 GB o mas en Apple Silicon, segun la model card.
- Huella de pesos: 12,10 GB en tres shards, solo texto.
- GPU recomendadas: Apple Silicon con memoria unificada de 24 GB o superior (M-series Pro, Max y Ultra). No se documenta soporte para GPU NVIDIA ni CUDA.
- Compatibilidad con GPU de consumo: si, en Macs con 24 GB o mas de memoria unificada; no aplica a RTX 4090 u otras GPU discretas por el formato MLX.
- Opciones de despliegue: Basalt (`basalt serve goodmai/Qwen3.8-27B-Heretic-PV-MACaQ-3bit-Affine-MLX --speculative-lookup`), con soporte de REST, OpenAI, Anthropic y MCP.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Qwen3.8-27B-Heretic-PV-MACaQ-3bit-Affine-MLX | 27B | No disponible | 3 bits afin + Hadamard (MLX) | No disponible | Hugging Face, 70 descargas |
| 0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored | 27B | No disponible | BF16 | No disponible | Hugging Face (modelo base) |
| Qwen3.5 27B original | 27B | No disponible | BF16 y cuantizaciones estandar | No disponible en la informacion | Hugging Face (familia Qwen) |

La comparativa se limita a estos tres porque no se dispone de datos de otros modelos comparables en la informacion proporcionada. Frente al modelo base, este checkpoint reduce la huella de BF16 a 12,10 GB con cuantizacion de 3 bits; frente al Qwen3.5 original, la diferencia principal es la edicion abliterated y la cuantizacion especifica para MLX.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al ser una variante abliterated de un modelo base, es previsible que los sesgos del original se amplifiquen o se manifiesten sin los filtros habituales.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la cuantizacion de 3 bits puede incrementar la degradacion en tareas de razonamiento largo.
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: la licencia no esta disponible en la ficha; la model card advierte de que cada repositorio lleva su propia licencia de pesos, por lo que hay que verificar la del modelo base antes de un uso comercial.
- Caveat de produccion: la cuantizacion de 3 bits con Hadamard es una tecnica experimental; el autor reporta ganancias de SQNR, pero no hay benchmarks de tareas que confirmen la calidad final.
- Hardware: el formato MLX solo es ejecutable en Apple Silicon; no hay soporte para CUDA ni para llama.cpp en la informacion disponible.
- El modelo es solo texto; no incorpora vision ni audio.
- El recuento de parametros de 27B proviene del nombre del modelo y esta sin verificar.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Qwen3.8-27B-Heretic-PV-MACaQ-3bit-Affine-MLX
- Modelo base: https://huggingface.co/0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored
- Basalt (GitHub): https://github.com/goodmai/basalt
- Basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
- 1-Click Launcher: https://goodmai-run-with-basalt.static.hf.space/
