# Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-2.0bpw-H4

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-2.0bpw-H4 es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario Honkware. El modelo original es un transformer hibrido MoE de NVIDIA Labs orientado a razonamiento, generacion de codigo agentico y uso de herramientas (tool calling). Esta version concreta comprime los pesos a 2,0 bits por peso (bpw) mediante la tecnica SC (self-sampled calibration) de BlockQuant, reduciendo el repositorio a 9,0 GB y permitiendo inferencia en aproximadamente 8,3 GiB de VRAM.

La relevancia de esta ficha radica en que ofrece una alternativa de muy baja huella de memoria para ejecutar un modelo de 30B con activacion de 3B en GPUs de consumo, a costa de una degradacion medible de calidad (perplejidad +15,6% respecto al modelo sin cuantizar). La cuantizacion distribuye los bits de forma no uniforme: atencion y capas Mamba-2 reciben 4-6 bits, mientras que los expertos MoE enrutados se comprimen a 1-2,5 bits, lo que explica tanto el ahorro como el impacto en calidad.

El modelo esta pensado para despliegues locales con TabbyAPI, text-generation-webui o la API Python de ExLlamaV3, y no es compatible con llama.cpp, Ollama ni vLLM. La licencia heredada del modelo base es OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (hibrida: atencion + Mamba-2 + MoE) |
| Parametros totales | 30B (modelo base); 4.462.552.640 parametros en los pesos del repo cuantizado |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3, 2,0 bpw (SC), codebook mul1, head bits 4, out-scales auto |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (heredada del modelo base) |
| Formato de pesos | safetensors (EXL3, requiere ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base Nemotron-Labs-Cascade-3-30B-A3B emplea una arquitectura hibrida Nemotron H que combina capas de atencion con capas Mamba-2 (state space model) y una mezcla de expertos (MoE) con 30B parametros totales y 3B activos por token. La model card de esta cuantizacion desglosa los grupos de modulos: 24 tensores de atencion (q/k/v/o_proj), 46 tensores Mamba-2 (in/out_proj), 46 tensores de expertos compartidos (up/down_proj) y 5888 tensores de expertos MoE enrutados (up/down_proj). Esta distribucion confirma la presencia de expertos compartidos ademas de los enrutados, un patron habitual en MoE modernos para estabilizar el entrenamiento y la inferencia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base, ya que la model card de esta cuantizacion no los detalla. La innovacion tecnica destacable de esta publicacion es el esquema de cuantizacion SC (self-sampled calibration) con asignacion adaptativa de bits por tipo de modulo: atencion a 4-6 bits (media 5,29), Mamba-2 a 3-6 bits (media 4,72), expertos compartidos a 2-6 bits (media 4,51) y expertos enrutados a 1-2,5 bits (media 1,87). La calibracion usa 250 filas x 2048 columnas de una traza auto-muestreada, con ExLlamaV3 1.7.4 y BlockQuant como herramienta de cuantizacion.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline text-generation).
- Razonamiento (tag `reasoning` en el repo) y modo de pensamiento si el modelo base lo soporta; la model card no detalla etiquetas think concretas.
- Generacion de codigo en contexto agentico (tag `agentic-coding`).
- Uso de herramientas y function calling (tag `tool-use`).
- Razonamiento multi-paso orientado a agentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Inferencia exclusivamente via ExLlamaV3 (no compatible con otros runtimes).

## Casos de uso

- Asistente de codigo local en estacion de trabajo: con 8,3 GiB de VRAM el modelo cabe en GPUs de consumo como RTX 4080/4090, permitiendo autocompletado, refactorizacion y explicacion de codigo sin enviar datos a la nube.
- Agente de desarrollo con tool calling: el tag `agentic-coding` y `tool-use` indican soporte para invocar funciones; se integraria en un bucle de agente que edita ficheros, ejecuta tests y consulta APIs mediante function calling.
- Servidor OpenAI-compatible en local: mediante TabbyAPI se expone un endpoint compatible con clientes OpenAI, util para prototipar aplicaciones que luego migraran a un modelo mayor.
- Razonamiento multi-paso en entornos con VRAM limitada: la naturaleza MoE (3B activos) reduce el coste computacional por token, adecuado para tareas de planificacion y descomposicion de problemas en hardware modesto.
- Evaluacion comparativa de cuantizaciones: al existir variantes a 2,5, 3,0, 3,5, 4,0, 5,0 y 6,0 bpw en la misma coleccion, sirve para medir el compromiso calidad/memoria en un pipeline de investigacion.
- Chat local con text-generation-webui: para uso personal o demostraciones, seleccionando el loader ExLlamaV3 en el desplegable de modelos.
- Prototipado de pipelines de codigo en CI: la API Python de ExLlamaV3 permite embeber el modelo en scripts de validacion o generacion de parches, aunque con las cautelas de calidad de una cuantizacion a 2 bits.

## Benchmarks y rendimiento

La model card proporciona metricas de degradacion por cuantizacion evaluadas en `wiki2, 10x2048` frente a la referencia sin cuantizar (PPL 8,36):

| BPW | Tamano | VRAM | med KL | mean KL | p95 KL | PPL | ΔPPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2,0 (SC) | 9,0 GB | 8,3 GiB | 0,1455 | 0,3067 | 1,1501 | 9,66 | +15,6% |
| 2,5 (SC) | 10,9 GB | 10,2 GiB | 0,0849 | 0,1775 | 0,6509 | 8,98 | +7,43% |
| 3,0 (SC) | 13,0 GB | 12,1 GiB | 0,0423 | 0,0917 | 0,3292 | 8,62 | +3,08% |
| 3,5 (SC) | 15,0 GB | 13,9 GiB | 0,0254 | 0,0560 | 0,1950 | 8,55 | +2,32% |
| 4,0 (SC) | 17,0 GB | 15,8 GiB | 0,0146 | 0,0333 | 0,1160 | 8,42 | +0,76% |
| 5,0 (SC) | 21,0 GB | 19,5 GiB | 0,0072 | 0,0168 | 0,0581 | 8,38 | +0,28% |
| 6,0 (SC) | 24,9 GB | 23,1 GiB | 0,0045 | 0,0119 | 0,0389 | 8,37 | +0,16% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores son exclusivamente de perplejidad y divergencia KL frente al modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,3 GiB para los pesos a 2,0 bpw; hay que anadir espacio para KV cache y overhead del runtime, por lo que en la practica se recomienda al menos 10-12 GiB.
- GPU recomendadas: RTX 4080 (16 GB), RTX 4090 (24 GB), RTX 3090 (24 GB), A6000 (48 GB), A100/H100 si se busca mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080, RTX 4090). En 8 GB es ajustado y dependera de la longitud de contexto.
- Opciones de despliegue: ExLlamaV3 (API Python), TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3). No es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (base) | 30B totales / 3B activos | no disponible | safetensors (BF16/FP16) | OpenMDW 1.1 | Referencia sin cuantizar, PPL 8,36 |
| Este modelo (2,0 bpw SC) | 30B / 3B activos | no disponible | EXL3 safetensors | OpenMDW 1.1 | 9,0 GB, PPL 9,66 (+15,6%) |
| Variante 4,0 bpw SC (misma coleccion) | 30B / 3B activos | no disponible | EXL3 safetensors | OpenMDW 1.1 | 17,0 GB, PPL 8,42 (+0,76%) |
| Variante 6,0 bpw SC (misma coleccion) | 30B / 3B activos | no disponible | EXL3 safetensors | OpenMDW 1.1 | 24,9 GB, PPL 8,37 (+0,16%) |

La comparativa mas directa es con las demas variantes de la misma coleccion de cuantizaciones EXL3 del mismo modelo base: a 2,0 bpw se gana aproximadamente la mitad de VRAM frente a 4,0 bpw, pero se pierde calidad de forma notable (ΔPPL +15,6% frente a +0,76%). No se dispone de datos de benchmarks de tareas para comparar con modelos de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion a 2,0 bpw introduce una degradacion medible: perplejidad +15,6% y KL media 0,3067 frente al modelo base; puede afectar a tareas sensibles como razonamiento complejo o generacion de codigo precisa.
- Los expertos MoE enrutados se comprimen a 1-2,5 bits, lo que puede degradar la especializacion de expertos y la coherencia en dominios minoritarios.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser una cuantizacion agresiva, es previsible un aumento respecto al modelo base.
- Sesgos conocidos: no disponibles en la informacion proporcionada; deben consultarse en la model card del modelo base.
- Idiomas soportados: no disponibles; no se puede garantizar un buen rendimiento multilingue.
- Restricciones de licencia: OpenMDW 1.1 (heredada del modelo base); la cuantizacion no anade restricciones, pero las condiciones de uso comercial dependen del modelo base y deben revisarse en su repositorio.
- Compatibilidad limitada: solo funciona con ExLlamaV3 y sus frontends (TabbyAPI, text-generation-webui); no es portable a llama.cpp, Ollama ni vLLM.
- Longitud de contexto: no disponible; el dimensionamiento de VRAM para contextos largos no esta documentado.
- Repositorio con muy pocas descargas (31) y 0 likes en el momento de la consulta; conviene validar la calidad de la cuantizacion en el caso de uso concreto antes de llevarla a produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-2.0bpw-H4
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Coleccion de cuantizaciones SC: https://huggingface.co/collections/Honkware/nemotron-labs-cascade-3-30b-a3b-exl3-sc-6b26d2fb240dc30859631da2
- Coleccion de cuantizaciones EXL3 estandar: https://huggingface.co/collections/Honkware/nemotron-labs-cascade-3-30b-a3b-exl3-6b26d2fbb00bd45ef861e713
- Variante 2,5 bpw SC: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-2.5bpw-H4
- Variante 3,0 bpw SC: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-3.0bpw-H5
- Variante 3,5 bpw SC: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-3.5bpw-H5
- Variante 4,0 bpw SC: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-4.0bpw-H6
- Variante 5,0 bpw SC: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-5.0bpw-H6
- Variante 6,0 bpw SC: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-6.0bpw-H6
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- BlockQuant: https://github.com/Honkware/blockquant
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
