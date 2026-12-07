# Mia-AiLab/Cyber-Frost-35B-EXL3-2.0bpw

## Resumen

Cyber-Frost-35B-EXL3-2.0bpw es una cuantizacion de 2 bits por peso (2.00 bpw) en formato EXL3 del modelo Blackfrost-AI/Cyber-Frost-35B, a su vez derivado del modelo base Qwen/Qwen4-35B-A3B. La publica Mia-AiLab y emplea el formato ExLlamaV3 (EXL3) desarrollado por turboderp, pensado para servir modelos grandes en GPUs de consumo con un consumo de VRAM reducido. El resultado son aproximadamente 10,46 GiB de pesos residentes en GPU para un modelo que declara 26.607.289.875 parametros reales en safetensors, pese a la nomenclatura comercial de "35B".

El modelo es de arquitectura MoE (tag qwen4_moe) y pipeline image-text-to-text, lo que indica capacidades multimodales de entrada imagen y texto. La relevancia de esta publicacion radica en la agresividad de la cuantizacion: bajar a 2.00 bpw mantiene un 92,41% de acuerdo Top-1 frente al BF16 y una divergencia KL global de 0,05549 sobre 59.937 tokens de evaluacion, lo que permite ejecutar un modelo de esta categoria en tarjetas con 12-16 GB de VRAM.

La model card esta orientada a la evaluacion de la cuantizacion (comparativa de seis variantes EXL3 de 2,0 a 4,0 bpw) y no documenta en detalle el entrenamiento del modelo base ni sus capacidades funcionales mas alla de los dominios evaluados: math, code, tools, chat y cyber. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 26.607.289.875 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2.00 bpw (esta variante); serie completa de 2.0, 2.5, 2.67, 3.0, 3.5 y 4.0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, runtime ExLlamaV3 / TensorFold) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) heredada de Qwen/Qwen4-35B-A3B y posteriormente ajustada por Blackfrost-AI como Cyber-Frost-35B, con un enfoque declarado en ciberseguridad y "derisking" (mitigacion de riesgos). Esta variante no reentrena el modelo: aplica cuantizacion de precision mixta EXL3 con calibracion especifica sobre una carga de trabajo multidominio centrada en ciberseguridad, generada por Mia-AiLab.

La innovacion tecnica principal es el propio formato EXL3 de ExLlamaV3, que combina cuantizacion de pesos y activaciones con un esquema de empaquetado orientado a inferencia de baja latencia en GPU. La model card no detalla el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO; esos datos deben consultarse en las fichas de Qwen4-35B-A3B y Cyber-Frost-35B.

## Capacidades

- Generacion de texto conversacional multi-turno (tag conversational).
- Procesamiento de entrada multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento matematico, evaluado en el dominio math de la model card.
- Generacion de codigo, evaluado en el dominio code.
- Uso de herramientas y function calling, evaluado en el dominio tools con el mejor acuerdo Top-1 de la serie (97,83%).
- Capacidades orientadas a ciberseguridad y analisis de riesgo, evaluadas en el dominio cyber.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Modo thinking explicito, soporte de agentes o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de consumo: con 10,46 GiB de pesos, el modelo cabe en tarjetas de 12 GB (RTX 3060 12 GB, RTX 4070) y de 16 GB (RTX 4060 Ti 16 GB, RTX 4080), permitiendo inferencia local de un MoE multimodal sin infraestructura de datacenter.
- Asistente conversacional de bajo coste: el dominio chat mantiene un 89,42% de acuerdo Top-1 frente a BF16, suficiente para dialogos multi-turno donde no se requiere precision absoluta.
- Automatizacion de soporte tecnico en seguridad: el modelo esta calibrado sobre carga cyber y puede emplearse para triaje de alertas, resumen de incidentes y explicacion de hallazgos, aceptando el mayor deterioro en ese dominio (KL 0,12468).
- Generacion de codigo en pipelines de desarrollo: con 91,38% de Top-1 en code, es viable para autocompletado, generacion de tests y refactorizacion asistida en entornos con VRAM limitada.
- Razonamiento matematico y resolucion de problemas: 94,72% de acuerdo Top-1 en math sobre 22.844 tokens, adecuado para tutoria o verificacion de calculos.
- Orquestacion de herramientas y agentes ligeros: el dominio tools alcanza 97,83% de Top-1, por lo que el modelo es apropiado para function calling en flujos automatizados donde la fidelidad de la llamada es critica.
- Prototipado e investigacion de cuantizacion: sirve como referencia practica para medir el impacto de 2 bpw frente a BF16 en tareas reales, con metricas KL y Top-1 publicadas por dominio.

## Benchmarks y rendimiento

Evaluacion de la cuantizacion frente al modelo BF16 de referencia, sobre 59.937 tokens asistente retenidos:

| Dominio | Tokens | PPL BF16 | PPL EXL3 | KL vs BF16 | Top-1 |
|---|---:|---:|---:|---:|---:|
| tools | 3.918 | 1,332 | 1,323 | 0,01855 | 97,83% |
| math | 22.844 | 1,566 | 1,581 | 0,03583 | 94,72% |
| code | 14.798 | 2,308 | 2,298 | 0,05531 | 91,38% |
| chat | 14.812 | 2,785 | 2,799 | 0,07911 | 89,42% |
| cyber | 3.565 | 5,454 | 5,572 | 0,12468 | 88,33% |
| Overall | 59.937 | 2,117 | 2,127 | 0,05549 | 92,41% |

Comparativa interna de la serie EXL3 (calidad frente a VRAM):

| Variante | bpw | VRAM GPU | KL asistente | Top-1 | KL cyber / Top-1 |
|---|---:|---:|---:|---:|---:|
| 2.0bpw (esta) | 2,00 | 10,46 GiB | 0,05549 | 92,41% | 0,12468 / 88,33% |
| 2.5bpw | 2,50 | 12,37 GiB | 0,03443 | 93,99% | 0,08665 / 89,99% |
| 16GB | 2,67 | 12,99 GiB | 0,02917 | 94,41% | 0,07566 / 90,91% |
| 3.0bpw | 3,00 | 14,71 GiB | 0,02063 | 95,45% | 0,05596 / 91,92% |
| 3.5bpw | 3,50 | 16,64 GiB | 0,01577 | 96,15% | 0,04691 / 92,96% |
| 24GB | 4,00 | 18,51 GiB | 0,01196 | 96,62% | 0,03388 / 93,88% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 10,46 GiB solo para pesos; anadir KV cache y overhead del runtime segun contexto y tamano de lote.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 / 4070 Ti, RTX 4060 Ti 16 GB, RTX 4080, RTX 4090; en datacenter, A100, H100 o L40S con amplio margen para contexto largo.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas de VRAM; en 8 GB no es viable sin offload a CPU/RAM.
- Opciones de despliegue: ExLlamaV3 y TensorFold (runtimes nativos del formato EXL3). No es compatible directamente con llama.cpp, Ollama, vLLM o TGI sin conversion a otro formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bpw | VRAM | Licencia |
|---|---|---|---|---|---|
| Cyber-Frost-35B-EXL3-2.0bpw | 26,6 B (MoE) | no disponible | EXL3, 2,00 bpw | 10,46 GiB | Apache 2.0 |
| Cyber-Frost-35B-EXL3-3.0bpw | 26,6 B (MoE) | no disponible | EXL3, 3,00 bpw | 14,71 GiB | Apache 2.0 |
| Cyber-Frost-35B-EXL3-24GB | 26,6 B (MoE) | no disponible | EXL3, 4,00 bpw | 18,51 GiB | Apache 2.0 |
| Cyber-Frost-35B (BF16) | ~35 B (nominal) | no disponible | BF16 | no disponible | Apache 2.0 |

No se dispone de datos de benchmarks estandar para comparar con modelos de otras familias; la comparacion disponible se limita a las variantes de cuantizacion de la misma serie.

## Limitaciones y advertencias

- La cuantizacion a 2,00 bpw introduce degradacion medible: 7,59% de desacuerdo Top-1 global y hasta 11,67% en el dominio cyber, el mas afectado.
- El dominio cyber presenta la mayor divergencia (KL 0,12468) y la PPL mas alta en BF16 (5,454), lo que indica alta perplejidad incluso en el modelo sin cuantizar; no es un dominio de alta fiabilidad.
- Riesgo de alucinacion no cuantificado en la model card; al ser un modelo conversacional y de ciberseguridad, requiere validacion humana en produccion.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera del ingles sin evaluacion propia.
- Longitud de contexto no documentada; el KV cache puede exceder la VRAM disponible en contextos largos sobre GPU de 12 GB.
- El formato EXL3 limita el ecosistema de despliegue: no funciona con llama.cpp, Ollama, vLLM ni TGI, solo con ExLlamaV3 y TensorFold.
- La model card no documenta el entrenamiento del modelo base ni los ajustes de "derisking"; no hay garantia de que los filtros de seguridad del modelo original se conserven tras el ajuste de Blackfrost-AI.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento del modelo cuantizado recae en el desplegador.

## Enlaces

- Hugging Face: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-2.0bpw
- Modelo base ajustado: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Formato ExLlamaV3 (EXL3): https://github.com/turboderp-org/exllamav3
- Variante 2.5bpw: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-2.5bpw
- Variante 16GB (2.67bpw): https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-16GB
- Variante 3.0bpw: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-3.0bpw
- Variante 3.5bpw: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-3.5bpw
- Variante 24GB (4.0bpw): https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-24GB
- Perfil del autor: https://huggingface.co/Mia-AiLab
