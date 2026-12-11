# Mia-AiLab/Cyber-Frost-35B-EXL3-v2-24GB

## Resumen

Cyber-Frost-35B-EXL3-v2-24GB es una cuantizacion EXL3 v2 del modelo base Blackfrost-AI/Cyber-Frost-35B, publicada por Mia-AiLab. Se trata de un checkpoint orientado a inferencia en GPUs de 24 GB de VRAM, con pesos cuantizados a 4.0 bits por peso (bpw) que ocupan 17,65 GiB en GPU y una tabla Engram cuantizada de 9,84 GiB en RAM del host. El modelo base es un transformer de tipo MoE (etiquetado como qwen4_moe) especializado en ciberseguridad, aunque el checkpoint cuantizado conserva las capacidades generales de generacion de texto, codigo, matematicas y vision del original.

La relevancia de esta ficha reside en que demuestra una cuantizacion de alta fidelidad: segun la model card, mantiene un 96,55% de acuerdo Top-1 y una divergencia KL global de 0,0118 frente al modelo BF16 de referencia, medido sobre 59.937 tokens de asistente en 60 conversaciones reservadas. Ademas, incluye la torre de vision en BF16 (0,83 GiB) y una cabeza MTP de borrador cuantizada (0,42 GiB) para decodificacion especulativa, lo que permite desplegar un modelo multimodal y con aceleracion de decodificacion en hardware de consumo profesional.

El checkpoint esta pensado para el motor ExLlamaV3 (version 1.7.1 o superior) y TabbyAPI, no para llama.cpp ni Ollama. Su licencia es Apache 2.0 y el repositorio tiene un tamano de 31,3 GB, con 10.339.633.648 parametros reportados en los safetensors. Es, por tanto, una opcion practica para entornos de inferencia local con GPUs de 24 GB que necesiten un modelo especializado en seguridad y con buen rendimiento en decodificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta qwen4_moe), con torre de vision y cabeza MTP |
| Parametros totales | 10.339.633.648 (reportado en safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 v2 a 4.0 bpw (pesos de texto); torre de vision en BF16; cabeza MTP cuantizada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 v2), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) etiquetado como qwen4_moe, del que no se detallan en la informacion disponible el numero de expertos, la proporcion de parametros activos ni la composicion del dataset de entrenamiento. La model card del checkpoint cuantizado no describe el proceso de entrenamiento del modelo original (tokens, RLHF/DPO, etc.), por lo que esos datos deben consultarse en la ficha de Blackfrost-AI/Cyber-Frost-35B.

La innovacion tecnica destacable de esta publicacion es el pipeline de cuantizacion EXL3 v2 de MiaAI Lab, que produce pesos de 4.0 bpw con una fidelidad cercana a BF16 (KL global de 0,0118, Top-1 del 96,55%, delta de perplejidad de +0,25%). Ademas, el checkpoint incluye una cabeza MTP (multi-token prediction) cuantizada de 0,42 GiB que actua como borrador para decodificacion especulativa, y una tabla Engram cuantizada a 9,84 GiB (frente a 40,96 GiB en BF16), mapeada en RAM del host por ExLlamaV3. La torre de vision se mantiene en BF16 para preservar la calidad multimodal.

## Capacidades

- Generacion de texto general y conversacion multi-turno.
- Razonamiento matematico (dominio evaluado con 22.844 tokens en la validacion de fidelidad).
- Generacion de codigo (14.798 tokens evaluados, con KL de 0,0164).
- Capacidades de ciberseguridad, dominio de especializacion del modelo base (KL de 0,0344, el dominio con mayor divergencia respecto a BF16).
- Tool calling / function calling en modo single (dominio "Tools (Single)" evaluado con KL de 0,0052 y Top-1 del 98,80%).
- Capacidades multimodales mediante torre de vision en BF16 incluida en el paquete.
- Decodificacion especulativa mediante cabeza MTP cuantizada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de codigo y deteccion de vulnerabilidades: el modelo esta especializado en ciberseguridad y conserva generacion de codigo, por lo que puede revisar fragmentos, sugerir parches y explicar fallos de seguridad en pipelines de revision.
- Asistente de operaciones de seguridad (SOC): puede resumir alertas, clasificar incidentes y redactar respuestas a partir de contexto textual, con la ventaja de ejecutarse en una unica GPU de 24 GB.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en flujos de CI/CD para autocompletar funciones, generar tests o documentar APIs, con 236 tok/s en decodificacion de un solo usuario.
- Atencion al cliente tecnica: la ventana de contexto no esta documentada, pero el modelo puede gestionar conversaciones multi-turno y consultas sobre seguridad y configuracion; conviene validar la longitud de contexto en el modelo base antes de desplegarlo.
- Procesamiento de documentacion con imagenes: gracias a la torre de vision en BF16, puede extraer informacion de capturas, diagramas de red o documentacion escaneada en flujos de analisis.
- Despliegue local en estaciones de trabajo con GPU de 24 GB: al ocupar 17,65 GiB en GPU y requerir 16 GB de RAM del host, es adecuado para entornos de desarrollo o laboratorio con una RTX 4090 o RTX PRO 6000.
- Evaluacion y experimentacion en investigacion de seguridad: permite reproducir experimentos de clasificacion y generacion de texto malicioso o defensivo en hardware asequible, con fidelidad cercana al BF16.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son metricas de fidelidad de cuantizacion y de throughput, que se presentan a continuacion.

| Metrica | Valor |
|---|---|
| KL global vs BF16 | 0,0118 |
| Acuerdo Top-1 vs BF16 | 96,55% |
| Delta de perplejidad | +0,25% |
| Tokens evaluados | 59.937 |
| KL en Tools (Single) | 0,0052 (Top-1 98,80%) |
| KL en Mathematics | 0,0085 (Top-1 97,51%) |
| KL en General Chat | 0,0086 (Top-1 96,42%) |
| KL en Code Generation | 0,0164 (Top-1 95,30%) |
| KL en Cybersecurity | 0,0344 (Top-1 93,58%) |

Rendimiento en 1x RTX PRO 6000 con ExLlamaV3 v1.7.1:

| Carga | Throughput |
|---|---|
| Decodificacion 1 usuario | 236,0 tok/s |
| Decodificacion 4 usuarios | 628,5 tok/s (157,1 tok/s por usuario) |
| Decodificacion 8 usuarios | 918,6 tok/s (114,8 tok/s por usuario) |
| Prefill 2K | 19.121 tok/s |
| Prefill 8K | 21.781 tok/s |

## Requisitos de hardware

- VRAM: 17,65 GiB de pesos de texto en GPU, mas cache KV; cabe en GPUs de 24 GB.
- RAM del host: 16 GB o mas recomendados; la tabla Engram cuantizada de 9,84 GiB se mapea automaticamente en RAM.
- GPU recomendadas: RTX PRO 6000 (mediciones oficiales), RTX 4090 y GPUs de 24 GB en general; A100 y H100 son compatibles pero no se han publicado mediciones especificas.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y modelos equivalentes.
- Despliegue: ExLlamaV3 1.7.1 o superior y TabbyAPI construido sobre ExLlamaV3 1.7.1 o superior. No es compatible con llama.cpp, Ollama ni TGI segun la informacion disponible.
- Latencia y throughput: 236 tok/s en decodificacion de un usuario y 21.781 tok/s en prefill de 8K sobre RTX PRO 6000; tiempo de carga de 36,7 s.

## Comparativa con modelos similares

La informacion disponible solo permite comparar con las otras variantes de la misma serie EXL3 v2.

| Modelo | bpw | Pesos GPU | Disco total | KL global | Top-1 | Decodificacion 1u / 8u |
|---|---|---|---|---|---|---|
| Cyber-Frost-35B-EXL3-v2-12GB | 2,0 | 10,15 GiB | 21,70 GiB | 0,0556 | 92,28% | 240 / 1.070 tok/s |
| Cyber-Frost-35B-EXL3-v2-16GB | 2,5 | 12,03 GiB | 23,57 GiB | 0,0320 | 94,14% | 240 / 1.033 tok/s |
| Cyber-Frost-35B-EXL3-v2-24GB (este) | 4,0 | 17,65 GiB | 29,20 GiB | 0,0118 | 96,55% | 236 / 919 tok/s |

No se dispone de datos de benchmarks estandar para comparar con modelos de otras familias o tamanos.

## Limitaciones y advertencias

- La longitud de contexto no esta documentada en la informacion disponible; debe verificarse en el modelo base antes de usarlo en produccion.
- Los idiomas soportados no estan indicados; no se puede garantizar calidad multilingue.
- El dominio de ciberseguridad presenta la mayor divergencia respecto a BF16 (KL de 0,0344, Top-1 del 93,58%), por lo que es el area donde la cuantizacion introduce mas degradacion.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de veracidad.
- No se han publicado datos sobre sesgos del modelo base.
- Requiere ExLlamaV3 1.7.1 o superior; no funciona con llama.cpp, Ollama ni TGI, lo que limita las opciones de despliegue.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base Blackfrost-AI/Cyber-Frost-35B, que no se detalla en la informacion disponible.
- El checkpoint tiene solo 2 descargas y 0 likes en el momento de la consulta; conviene validar su comportamiento en el caso de uso concreto antes de adoptarlo.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-v2-24GB
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Variante 12GB: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-v2-12GB
- Variante 16GB: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-v2-16GB
- Repositorio de ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Perfil del autor: https://huggingface.co/Mia-AiLab
