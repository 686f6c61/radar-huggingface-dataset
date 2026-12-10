# liodon-ai/Nemotron-Cascade-14B-Thinking-FP8

## Resumen

Nemotron-Cascade-14B-Thinking-FP8 es una cuantizacion en FP8 dinamico del modelo nvidia/Nemotron-Cascade-14B-Thinking, publicada por Liodon AI. El modelo original pertenece a la familia Nemotron de NVIDIA y esta orientado a generacion de texto con modo de razonamiento (thinking), construido sobre arquitectura tipo Qwen3 segun los tags del repositorio. La cuantizacion reduce el peso de 29,5 GB a 16,3 GB, lo que facilita su despliegue en GPUs con menos memoria sin necesidad de recalibrar el modelo.

El proceso se realizo con llm-compressor bajo el esquema FP8_DYNAMIC: los pesos se convierten a FP8 (E4M3) por canal de forma anticipada y las activaciones se cuantizan dinamicamente por token en tiempo de inferencia. Al no requerir dataset de calibracion, los pesos resultantes son esencialmente un cast directo del original, lo que minimiza sesgos introducidos por el conjunto de calibracion. La cabeza de salida (lm_head) se mantiene sin cuantizar.

Es relevante para quienes quieren ejecutar un modelo de 14.768 millones de parametros con razonamiento en infraestructura Ada/Hopper o superior, aprovechando las ventajas de memoria y velocidad de FP8 en vLLM, TGI o SGLang. Al ser una cuantizacion de un modelo de NVIDIA, hereda las capacidades del original, pero tambien sus limitaciones y su licencia restrictiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (segun tags), con modo thinking |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 dinamico (E4M3, pesos por canal, activaciones por token); lm_head sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base de NVIDIA) |
| Formato de pesos | safetensors, formato compressed-tensors compatible con vLLM |
| Tamano del repo | 16,3 GB (original: 29,5 GB) |
| Libreria | transformers |
| Modelo base | nvidia/Nemotron-Cascade-14B-Thinking |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de la etiqueta qwen3 y su naturaleza de transformer para generacion de texto con capacidad de razonamiento. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

Lo que si esta documentado es el proceso de cuantizacion: se aplico el esquema FP8_DYNAMIC de llm-compressor, con pesos convertidos a FP8 E4M3 por canal y activaciones cuantizadas dinamicamente por token en inferencia. Este esquema no necesita calibracion, por lo que no hay sesgo de conjunto de calibracion. La ejecucion en FP8 requiere GPUs NVIDIA con compute capability igual o superior a 8.9 (Ada, Hopper o Blackwell); en GPUs anteriores vLLM y TGI descomprimen a mayor precision, perdiendo las ventajas de velocidad y memoria.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Modo de razonamiento (thinking) heredado del modelo base, con etiquetas think para separar el razonamiento de la respuesta final.
- Razonamiento multi-paso orientado a tareas complejas.
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible, aunque plausibles por la familia del modelo base.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agente: no confirmadas en la informacion disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).
- Vision o audio: no disponible.

## Casos de uso

- Razonamiento asistido en entornos de desarrollo: el modelo puede emplearse para descomponer problemas tecnicos en pasos y generar explicaciones detalladas, aprovechando su modo thinking para tareas de analisis.
- Generacion de codigo y revision en pipelines: adecuado para integrarse en flujos de asistencia a programadores, siempre que se valide su soporte real de tool calling antes de automatizar.
- Despliegue en GPUs de gama profesional con FP8: al ocupar 16,3 GB, encaja en tarjetas como L4, L40S o RTX 40-series con memoria suficiente, reduciendo coste frente al modelo en BF16.
- Servicio de chat con vLLM o TGI: la integracion con compressed-tensors permite levantar un endpoint compatible con OpenAI de forma directa mediante `vllm serve`.
- Prototipado de agentes conversacionales: util para experimentar con razonamiento multi-turno en entornos controlados antes de pasar a produccion.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad de FP8 dinamico frente al modelo original en tareas de razonamiento.
- Investigacion academica sobre eficiencia: permite estudiar el impacto de FP8 en modelos de 14B con modo thinking en hardware Ada/Hopper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16,3 GB solo para pesos en FP8; con cache KV y overhead de servidor, se recomienda al menos 24 GB para contextos moderados.
- GPUs recomendadas: NVIDIA con compute capability igual o superior a 8.9, es decir, RTX 40-series (por ejemplo RTX 4090), L4, L40S, H100, H200, B100, B200 y GB10.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y modelos superiores de la serie 40; en GPUs anteriores a Ada se descomprime y pierde la ventaja de FP8.
- Opciones de despliegue: vLLM (`vllm serve liodon-ai/Nemotron-Cascade-14B-Thinking-FP8`), Text Generation Inference (TGI) via contenedor Docker, SGLang (`python -m sglang.launch_server`).
- Latencia y throughput: no disponibles; dependen del hardware y de la configuracion de servido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| liodon-ai/Nemotron-Cascade-14B-Thinking-FP8 | 14,77B | no disponible | FP8 dinamico | other | Hugging Face |
| nvidia/Nemotron-Cascade-14B-Thinking | 14,77B | no disponible | BF16 (original) | other | Hugging Face |
| Otros modelos de ~14B con modo thinking | no disponible | no disponible | variable | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other" heredada del modelo base de NVIDIA: es imprescindible revisar los terminos originales antes de cualquier uso comercial.
- La cuantizacion FP8 puede introducir degradaciones sutiles en tareas de razonamiento largo o generacion de codigo; conviene validar contra el modelo original.
- En GPUs con compute capability inferior a 8.9, vLLM y TGI descomprimen el modelo, perdiendo las ventajas de memoria y velocidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en modo thinking con cadenas de razonamiento largas.
- No se documentan sesgos conocidos ni limitaciones de idioma por falta de informacion.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que carece de validacion comunitaria.
- El autor de la cuantizacion es un tercero (Liodon AI), no NVIDIA; la trazabilidad y el soporte dependen de ese publicador.

## Enlaces

- Modelo cuantizado: https://huggingface.co/liodon-ai/Nemotron-Cascade-14B-Thinking-FP8
- Modelo base: https://huggingface.co/nvidia/Nemotron-Cascade-14B-Thinking
- Herramienta de cuantizacion: https://github.com/vllm-project/llm-compressor
- Perfil del autor: https://huggingface.co/liodon-ai
