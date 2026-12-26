# Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.0bpw

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.0bpw es una cuantizacion EXL3 (formato propietario de ExLlamaV3) del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, realizada por Honkware. El modelo base es un modelo de 30.000 millones de parametros con arquitectura y capacidad image-text-to-text orientado a coding agentico, tool use y conversacion. El trabajo de Honkware reduce el peso a 2,0 bits por peso (2.0 SC bpw) con un codebook mul1 y un suelo de atencion completa NoPE de >= 4 bits, logrando un repositorio de 11,4 GB que cabe en torno a 6,8 GiB de VRAM. La relevancia actual radica en que permite ejecutar localmente un modelo multimodal de 30B en GPUs de consumo y entornos con restricciones de memoria, a cambio de una degradacion medible de perplejidad (+23,38 % frente a la referencia sin cuantizar). Es una opcion practica para despliegues en local con herramientas de la familia ExLlamaV3 y TabbyAPI, si bien la perdida de precision es significativa en este punto de la escala.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Muse-Glimmer; detalles completos no disponibles en la ficha) |
| Parametros totales | ~30B nominales (metadatos del Hub: 5.675.948.416; el valor de 30B corresponde a la denominacion del modelo base) |
| Parametros activos | no disponible (no es un MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 2.0 bits por peso (SC), codebook mul1, tasas semi-enteras, Q/K/V/G fusionado y suelo de atencion completa NoPE >= 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, exllamav3) |

## Arquitectura y entrenamiento
El modelo base sigue la arquitectura de la familia Muse-Glimmer, un transformer multimodal destinado a tareas image-text-to-text, coding agentico y tool use. Esta version no es un finetuning nuevo: Honkware aplica una cuantizacion post-entrenamiento con ExLlamaV3 v1.7.5 sobre el checkpoint OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored. La receta EXL3 utiliza un codebook mul1 con tasas semi-enteras, fusiona la vinculacion Q/K/V/G en la atencion y mantiene un minimo de 4 bits en las capas de atencion completa NoPE, lo que preserva la estabilidad numerica en las partes mas sensibles de la red. No se han publicado detalles sobre corpus de entrenamiento, numero de tokens, proceso de alineacion (RLHF/DPO) ni innovaciones de decodificacion especulativa nativas del modelo base.

## Capacidades
- Generacion de texto en modalidad conversacional multimodal (entrada imagen-texto, salida texto).
- Procesamiento de imagenes como entrada (pipeline image-text-to-text).
- Coding agentico y soporte de tool use, segun las etiquetas del modelo base.
- Razonamiento multi-turno en conversaciones, con ventana de contexto no especificada.
- Capacidades multilingues: no confirmadas por la informacion disponible.
- Modo thinking o etiquetas think: no documentado en esta ficha.
- Despliegue en servidores compatibles con OpenAI via TabbyAPI y en text-generation-webui con el cargador ExLlamaV3.

## Casos de uso
- Asistente de programacion local: el modelo puede integrarse en un flujo de coding agentico con tool calling para autocompletar, revisar y refactorizar codigo en un entorno de desarrollo sin conexion, usando la cuantizacion de 2,0 bits para caber en GPUs de 8-12 GB.
- Analisis de capturas y diagramas: al aceptar imagenes como entrada, resulta util para transcribir diagramas de arquitectura, revisiones de codigo en capturas de pantalla y extraccion de informacion de interfaces.
- Prototipado rapido de agentes: con TabbyAPI exponiendo una API compatible con OpenAI, se puede conectar el modelo a frameworks de agentes (LangChain, LlamaIndex) para pruebas de razonamiento multi-paso.
- Atencion al cliente en local: conversaciones multi-turno con datos que no deben salir del entorno, apoyandose en el despliegue local que evita APIs externas.
- Evaluacion comparativa de cuantizaciones: por las metricas KL y PPL publicadas en la ficha, es util para investigadores que quieran medir el impacto real de 2,0 bits por peso frente a alternativas de 2,5 a 6,0 bpw.
- Docencia y demostraciones: el espacio de VRAM de 6,8 GiB facilita ejecutar un modelo de 30B en portatiles con RTX 3060 de 12 GB o similar, lo que lo hace apropiado para demostraciones de cuantizacion e inferencia local.
- Generacion asistida con decodificacion especulativa: combinado con los drachers Muse-Glimmer-1.5-30B-assistant de 1,4-3,0 GB, permite reducir la latencia en GPUs de 12-16 GB.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card publica unicamente metricas de cuantizacion frente a la referencia sin cuantizar (PPL 6,09):

| Version | Tamano | VRAM estimada | med KL | mean KL | p95 KL | PPL | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2.0 (SC) (esta repo) | 11,4 GB | 6,8 GiB | 0,1015 | 0,2701 | 1,0544 | 7,52 | +23,38 % |
| 2.5 (SC) | 13,1 GB | 8,3 GiB | 0,0395 | 0,1217 | 0,4812 | 6,63 | +8,72 % |
| 3.0 (SC) | 14,6 GB | 9,8 GiB | 0,0195 | 0,0626 | 0,2333 | 6,33 | +3,90 % |
| 3.5 (SC) | 16,2 GB | 11,4 GiB | 0,0101 | 0,0350 | 0,1347 | 6,20 | +1,79 % |
| 4.0 (SC) | 17,8 GB | 12,7 GiB | 0,0057 | 0,0249 | 0,1017 | 6,12 | +0,49 % |
| 5.0 (SC) | 20,9 GB | 15,7 GiB | 0,0018 | 0,0082 | 0,0316 | 6,12 | +0,34 % |
| 6.0 (SC) | 24,1 GB | 18,6 GiB | 0,0005 | 0,0149 | 0,0342 | 6,03 | -1,00 % |

Evaluacion realizada sobre wiki2, 10x2048, frente a la referencia sin cuantizar.

## Requisitos de hardware
- VRAM estimada para inferencia: 6,8 GiB con la cuantizacion 2,0 bpw (segun la model card), mas overhead del cargador y de la cache KV.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070/4070 Ti, RTX 4080, RTX 4090, y GPUs de datacenter como A100 o H100 con amplio margen.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM (con margen para contexto y overhead), y con comodidad en 12 GB o superior.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible OpenAI), text-generation-webui con el loader ExLlamaV3, y API Python directa de ExLlamaV3 >= 1.7.6; no es compatible con llama.cpp, Ollama ni TGI porque el formato EXL3 requiere ExLlamaV3.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card sugiere usar decodificacion especulativa con los drachers Muse-Glimmer-1.5-30B-assistant (1,4 a 3,0 GB segun version) para reducir latencia.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | VRAM | Licencia | Notas |
|---|---|---:|---|---:|---|---|
| Este modelo (Muse-Glimmer-1.5-30B-Uncensored EXL3 2.0bpw) | 30B nominales | no disponible | EXL3 2.0bpw | 6,8 GiB | Apache 2.0 | Cuantizacion agresiva, PPL 7,52 (+23,38 %) |
| Muse-Glimmer-1.5-30B-Uncensored EXL3 4.0bpw | 30B nominales | no disponible | EXL3 4.0bpw | 12,7 GiB | Apache 2.0 | Mismo modelo, PPL 6,12 (+0,49 %), mucho mas fiel |
| Muse-Glimmer-1.5-30B-Uncensored (base sin cuantizar) | 30B nominales | no disponible | safetensors BF16 | no disponible | Apache 2.0 | Referencia PPL 6,09 |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B nominales | no disponible | safetensors | no disponible | no disponible | Modelo base sobre el que se cuantiza |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion a 2,0 bpw degrada la perplejidad un 23,38 % respecto a la referencia y eleva el KL medio a 0,2701, lo que implica una perdida perceptible de calidad en tareas exigentes.
- Es una cuantizacion de un modelo etiquetado como "Uncensored"; conviene revisar el comportamiento en dominios sensibles y aplicar filtros propios si el caso de uso lo requiere.
- El formato EXL3 solo es ejecutable con ExLlamaV3 (>= 1.7.6) y herramientas compatibles (TabbyAPI, text-generation-webui); no funciona con llama.cpp, Ollama ni TGI.
- La ficha no documenta idiomas soportados, longitud de contexto ni composicion del dataset de entrenamiento, lo que limita la evaluacion de riesgos de sesgo y alucinacion.
- Al ser un modelo de 30B cuantizado a 2 bits, puede mostrar inestabilidad en generaciones largas y en razonamiento complejo en comparacion con cuantizaciones de 4,0 bpw o superiores.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base (OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored) por si impone restricciones adicionales.
- Uso en produccion: se recomienda validar con evaluaciones propias antes de desplegar, y considerar las versiones de 3,5-4,0 bpw si la calidad es prioritaria sobre el ahorro de VRAM.

## Enlaces
- Repo Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.0bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Coleccion SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-uncensored-exl3-sc-6b273fa211a248fd09b9e3ba
- Coleccion Base SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Version 2.5bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.5bpw
- Version 3.0bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-3.0bpw
- Version 3.5bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-3.5bpw
- Version 4.0bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-4.0bpw
- Version 5.0bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-5.0bpw
- Version 6.0bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-6.0bpw
- Drafter 3.0bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter 4.0bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Drafter 6.0bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Drafter 8.0bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Drafter BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
