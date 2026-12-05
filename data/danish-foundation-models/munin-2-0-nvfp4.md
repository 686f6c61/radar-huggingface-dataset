# danish-foundation-models/munin-2.0-nvfp4

## Resumen

Munin 2.0 NVFP4 es la version cuantizada a 4 bits en formato NVFP4 del modelo Munin 2.0, desarrollado por Danish Foundation Models. Se trata de un modelo de generacion de texto de gran escala con 123.611 millones de parametros totales, construido sobre la arquitectura Nemotron 3 (tag `nemotron_h`), que combina capas transformer con componentes de estado recurrente (SSM). La cuantizacion reduce el peso de 247 GB en BF16 a 80 GB, manteniendo la mayor parte de los pesos de expertos y lineales en 4 bits, mientras que las capas sensibles y las capas de prediccion multi-token (MTP) permanecen en BF16.

El modelo esta especializado en danes e ingles, con un enfoque claro hacia el ecosistema linguistico danes, y esta disenado para tareas conversacionales, razonamiento y uso agentico. La relevancia de esta version radica en que permite desplegar un modelo de 123B parametros en hardware mas asequible, especialmente en GPUs Blackwell que ejecutan FP4 de forma nativa, con una perdida de calidad medida muy baja respecto a BF16 (divergencia KL media de 0.0097 y 98,7% de acuerdo en el token top-1).

La cuantizacion se realizo con NVIDIA ModelOpt 0.47.1, usando busqueda de escalas basada en MSE y calibracion sobre aproximadamente 2,5 millones de tokens, combinando trazas de rollout del entrenamiento por RL de Munin 2.0 y prompts en danes. El resultado es un modelo que mantiene practicamente el rendimiento del original en benchmarks como GPQA-Diamond (67,2 frente a 69,7) y Terminal-Bench Lite (65,0 frente a 63,6).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron 3 (nemotron_h), hibrida transformer + SSM |
| Parametros totales | 123.611.033.088 (~123,6B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (segun configuracion de servicio) |
| Tipos de cuantizacion | NVFP4 (4 bits), con capas sensibles en mayor precision y MTP en BF16; KV cache en FP8 |
| Idiomas soportados | danes (da), ingles (en) |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors (cuantizado NVFP4, config en `hf_quant_config.json`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Nemotron 3, identificada en los tags como `nemotron_h`, que corresponde a un diseno hibrido que combina capas de atencion transformer con capas de estado recurrente (SSM). El modelo incorpora capas de prediccion multi-token (MTP), que permiten decodificacion especulativa nativa y se mantienen en BF16 tras la cuantizacion. El contexto maximo configurado en el ejemplo de servicio es de 131.072 tokens, con cache KV en FP8 y cache de estado SSM en float32.

El proceso de cuantizacion empleo NVIDIA ModelOpt 0.47.1 con busqueda de escalas basada en MSE y calibracion sobre unos 2,5 millones de tokens, compuestos por trazas de rollout del entrenamiento por RL de Munin 2.0 y prompts de texto en danes. Se reutilizo el mismo mapa de precision mixta por capas que la release oficial de NVIDIA Nemotron 3 Super NVFP4. Los detalles completos sobre datos de entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada y se remiten a la model card de Munin 2.0.

## Capacidades

- Generacion de texto conversacional multi-turno en danes e ingles.
- Razonamiento con modo de pensamiento activado por defecto (reasoning parser `nemotron_v3`).
- Razonamiento cientifico y de dominio evaluado en GPQA-Diamond.
- Ejecucion de tareas agenticas y de terminal, evaluado en Terminal-Bench Lite con harness bash.
- Soporte de tool calling / function calling (parser `qwen3_coder` en vLLM).
- Decodificacion especulativa mediante capas MTP (hasta 3 tokens especulativos).
- Capacidades multilingues limitadas a danes e ingles.
- Evaluacion en benchmarks daneses (EuroEval Danish, subconjunto de 6 datasets).

## Casos de uso

- Atencion al cliente automatizada en danes: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 131.072 tokens, adecuado para historiales extensos y documentacion de soporte en empresas danesas.
- Generacion de codigo y tareas de terminal en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD o agentes de automatizacion de shell, con un rendimiento medido de 65,0 en Terminal-Bench Lite.
- Razonamiento cientifico asistido: util para responder preguntas de nivel experto en dominios como fisica, quimica o biologia, con un resultado de 67,2 en GPQA-Diamond, adecuado para herramientas de investigacion asistida.
- Procesamiento de documentacion juridica o administrativa danesa: la combinacion de contexto largo y especializacion en danes permite resumir y consultar expedientes extensos sin perder coherencia.
- Despliegue agentico multi-paso: la decodificacion especulativa MTP y el soporte de tool calling lo hacen apto para agentes que encadenan llamadas a herramientas y razonamiento intermedio.
- Evaluacion linguistica y benchmarks nordicos: util como modelo de referencia para tareas de EuroEval Danish y para investigacion en PLN danes, dado su ajuste al idioma.
- Servicio en infraestructura Blackwell: al ejecutar FP4 de forma nativa, permite ofrecer inferencia de un modelo de 123B con menor huella de memoria en GPUs B200, GB200 o RTX PRO 6000 Blackwell.

## Benchmarks y rendimiento

| Benchmark | Munin 2.0 BF16 | Munin 2.0 NVFP4 |
|---|---:|---:|
| GPQA-Diamond (ejecucion unica) | 69,7 | 67,2 |
| Terminal-Bench Lite (harness bash, ejecucion unica) | 63,6 | 65,0 |
| Divergencia KL media respecto a BF16 | — | 0,0097 |
| Acuerdo en token top-1 con BF16 (vLLM) | — | 98,7% |
| Tasa de aceptacion del draft MTP | 0,65 | 0,58 |
| EuroEval Danish (subconjunto de 6 datasets) | — | dentro del ruido respecto a BF16 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 80 GB de pesos en NVFP4; con cache KV en FP8 y estado SSM en float32, el consumo total depende de la longitud de contexto y del numero de peticiones concurrentes.
- GPUs recomendadas: B200, GB200 y RTX PRO 6000 Blackwell (ejecutan FP4 de forma nativa); H100 y H200 (ejecutan los pesos como 4 bits con activaciones de 16 bits mediante kernels Marlin, ahorrando memoria pero sin ganancia de velocidad).
- Cabe en GPU de consumo: no en GPUs consumer convencionales por el tamano de 80 GB; RTX PRO 6000 Blackwell es la opcion profesional mas cercana.
- Opciones de despliegue: vLLM 0.28.0 probado, con `--tensor-parallel-size` segun numero de GPUs, `--enable-expert-parallel`, `--kv-cache-dtype fp8`, `--mamba-ssm-cache-dtype float32`, `--async-scheduling`, `--enable-chunked-prefill` y configuracion especulativa MTP.
- Latencia y throughput: no disponibles en la informacion proporcionada; la tasa de aceptacion del draft MTP de 0,58 sugiere una aceleracion moderada en decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Munin 2.0 NVFP4 | ~123,6B | 131.072 | NVIDIA Nemotron Open Model License | Hugging Face, vLLM |
| Munin 2.0 (BF16) | ~123,6B | 131.072 | NVIDIA Nemotron Open Model License | Hugging Face |
| NVIDIA Nemotron 3 Super 120B-A12B NVFP4 | ~120B (12B activos) | no disponible | NVIDIA Nemotron Open Model License | Hugging Face |

La comparacion con otros modelos de la misma categoria (mismo tamano o misma tarea) no esta disponible en la informacion proporcionada. El modelo base BF16 y la release de NVIDIA Nemotron 3 Super NVFP4 son las referencias directas mas cercanas, ya que comparten mapa de cuantizacion y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado principalmente en danes e ingles, puede presentar sesgos culturales y linguisticos propios de esos corpus.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; los benchmarks de ejecucion unica (GPQA-Diamond, Terminal-Bench Lite) no garantizan consistencia en produccion.
- Limitaciones de contexto e idioma: solo soporta danes e ingles; el rendimiento fuera de estos idiomas no esta garantizado.
- Restricciones de licencia: la NVIDIA Nemotron Open Model License puede imponer condiciones para uso comercial; es necesario revisar los terminos antes de desplegar en produccion.
- Caveat de hardware: en GPUs Hopper se ahorra memoria pero no se gana velocidad; la version BF16 con cuantizacion FP8 en linea suele ser mejor opcion salvo que la memoria sea limitada.
- Perdida de calidad por cuantizacion: aunque baja (KL 0,0097), existe; la tasa de aceptacion MTP cae de 0,65 a 0,58, lo que reduce la aceleracion especulativa.
- Los resultados de benchmarks son ejecuciones unicas y deben interpretarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/danish-foundation-models/munin-2.0-nvfp4
- Modelo base Munin 2.0: https://huggingface.co/danish-foundation-models/munin-2.0
- NVIDIA Nemotron 3 Super NVFP4: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-NVFP4
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
