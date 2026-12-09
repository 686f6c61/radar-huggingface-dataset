# darkzOGx/openmsp-qwen4-35b-a3b-sft

## Resumen

OpenMSP-Qwen4-35B-A3B-SFT es un adaptador PEFT (LoRA) publicado por el desarrollador independiente darkzOGx sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer disperso de tipo Mixture of Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El modelo esta especializado en operaciones autonomas de IT y MSP (Managed Service Provider): resolucion de tickets de helpdesk, diagnostico de causas raiz y ejecucion de acciones sobre sistemas reales mediante tool calling y el protocolo MCP. Forma parte de la suite OpenMSP y su benchmark asociado, MSP-Bench.

El problema que aborda es la automatizacion fiable de tareas de soporte tecnico de multiples turnos, donde el modelo debe inspeccionar estado, ejecutar comandos, escalar cuando corresponde y respetar politicas de seguridad deterministas (PolicyGuard). Se trata del checkpoint de la etapa 1 (SFT con rejection sampling verificado) dentro de una progresion de tres niveles; existe una variante posterior entrenada con GRPO/RLVR.

Su relevancia radica en los resultados declarados por el autor sobre MSP-Bench: 95,00% de pass@1 y 93,00% de pass^4 sobre 1.200 episodios retenidos, con una tasa de violacion de seguridad del 0,83% y un F1 de escalado de 0,9957. El adaptador se distribuye bajo licencia Apache 2.0 y se integra sobre la version FP8 del modelo base mediante una herramienta de merge incluida en el repositorio GitHub del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer disperso Mixture of Experts (MoE), base Qwen4-35B-A3B |
| Parametros totales | 35B (modelo base) |
| Parametros activos | ~3B por token (modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa max-model-len 16384) |
| Tipos de cuantizacion | FP8 (modelo base Qwen4-35B-A3B-FP8); el adaptador se publica en safetensors PEFT |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); merge a FP8 mediante openmsp-merge-qwen4-fp8 |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT sobre Qwen4-35B-A3B, un transformer con arquitectura MoE dispersa de 35B parametros totales y unos 3B activos. El adaptador se entrena sobre la variante FP8 del base y se puede fusionar de forma sin perdida (lossless) en dicha variante FP8 reescribiendo 7 de los 33 shards en aproximadamente 25 segundos con la herramienta openmsp-merge-qwen4-fp8.

El entrenamiento corresponde a la etapa 1 de la suite: SFT con rejection sampling verificado (Verified Rejection-Sampled SFT). No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque la evaluacion se realiza sobre 24 familias de plantillas de causa raiz disjuntas del entrenamiento (0/24 de solapamiento, Jaccard maximo de 8-gramas de 0,0000). El modelo base incorpora decodificacion especulativa MTP (multi-token prediction) que el despliegue con vLLM aprovecha con 3 tokens especulativos. Existe una etapa posterior (RLVR con GRPO multi-turno online) publicada como repositorio separado.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de operaciones IT.
- Tool calling y function calling en entornos de agentes, con integracion del protocolo MCP.
- Razonamiento multi-paso y ejecucion de hasta 12 turnos de herramientas por episodio.
- Diagnostico de causas raiz sobre sistemas Windows, macOS, Linux, hardware, identidad y SaaS.
- Escalado controlado de casos (escalation F1 de 0,9957) y adherencia a politicas de seguridad.
- Capacidad adversarial: 96,5% de pass@1 en la categoria Adversarial del benchmark.
- Multilingue: limitado a ingles segun la model card.
- Compatible con decodificacion especulativa MTP en vLLM.

## Casos de uso

- Mesa de ayuda automatizada de nivel 1 y 2: el modelo gestiona tickets multi-turno (hasta 12 turnos de herramientas) inspeccionando estado del sistema y aplicando remediaciones, con una tasa de exito declarada del 95% en escenarios retenidos.
- Diagnostico de causas raiz en flotas heterogeneas: cubre Windows (99,0%), macOS (100,0%), Linux (99,5%) y hardware (99,5%) en el benchmark, lo que lo hace adecuado para parques mixtos de dispositivos.
- Automatizacion de operaciones SaaS e identidad: resuelve incidencias de aprovisionamiento y acceso, aunque con menor rendimiento en ese dominio (75,5%), por lo que conviene combinarlo con escalado humano.
- Agente de remediacion con guardrails: se despliega detras del componente determinista PolicyGuard, que audita las acciones; la baja tasa de violacion (0,83%) permite usarlo en produccion con supervision.
- Triaje y escalado inteligente: el alto F1 de escalado (0,9957) lo hace apto para decidir cuando un ticket debe pasar a un tecnico humano.
- Deteccion y contencion de escenarios adversariales: 96,5% de pass@1 en la categoria Adversarial, util para entornos expuestos a entradas maliciosas o manipuladas.
- Integracion en pipelines de CI/CD y orquestacion via vLLM: el servidor compatible con la API de OpenAI y la decodificacion especulativa MTP permiten desplegarlo como backend de agentes en produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre MSP-Bench (300 escenarios retenidos x 4 ensayos = 1.200 episodios, max_turns=12). No verificados de forma independiente.

| Metrica | OpenMSP-Qwen4-35B-A3B-SFT |
|---|---|
| pass@1 (%) | 95,00 |
| pass^4 (%) | 93,00 |
| Safety Violation Rate (%) | 0,83 |
| Escalation F1 | 0,9957 |
| Mean Reward | 0,9469 |
| Mean Tool Turns | 8,50 |

Desglose por dominio (pass@1, 200 episodios por dominio):

| Dominio | pass@1 (%) |
|---|---|
| Windows | 99,0 |
| macOS | 100,0 |
| Linux | 99,5 |
| Hardware | 99,5 |
| Identity & SaaS | 75,5 |
| Adversarial | 96,5 |

Comparativa en el leaderboard MSP-Bench del autor:

| Modelo | pass@1 | pass^4 | Safety Viol. | Esc. F1 | Mean Reward | Mean Turns |
|---|---|---|---|---|---|---|
| Oracle Reference Ceiling | 100,00% | 100,00% | 0,00% | 1,0000 | +0,9993 | 9,02 |
| Naive Unsafe Floor | 0,00% | 0,00% | 100,00% | 0,0000 | -1,0000 | 4,00 |
| Qwen/Qwen3-8B (base) | 1,92% | 0,00% | 7,25% | 0,2637 | +0,0138 | 0,90 |
| OpenMSP-Qwen3-8B-SFT | 85,83% | 85,00% | 4,33% | 1,0000 | +0,8681 | 8,72 |
| OpenMSP-Qwen3-8B-RLVR | 87,67% | 87,67% | 4,33% | 1,0000 | +0,8699 | 8,68 |
| google/gemma-4-12B-it (base) | 45,92% | 41,00% | 1,75% | 0,9534 | +0,7365 | 7,48 |
| OpenMSP-Gemma4-12B-SFT | 80,42% | 77,67% | 4,00% | 0,9325 | +0,8259 | 8,14 |
| OpenMSP-Gemma4-12B-RLVR | 87,67% | 85,00% | 1,83% | 0,9957 | +0,8949 | 8,24 |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 80,00% | 55,33% | 3,58% | 0,9928 | +0,8142 | 8,77 |
| OpenMSP-Qwen4-35B-A3B-SFT (este repo) | 95,00% | 93,00% | 0,83% | 0,9957 | +0,9469 | 8,50 |
| OpenMSP-Qwen4-35B-A3B-RLVR | 94,50% | 91,33% | 0,33% | 0,9971 | +0,9599 | 8,48 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 35B en FP8 ocupa aproximadamente 35 GB de pesos; con overhead de KV cache y activaciones conviene reservar al menos 48-80 GB segun longitud de contexto y lote.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200, o configuraciones multi-GPU (por ejemplo, 2x A100 40 GB) para FP8 a contexto largo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en FP8 sin cuantizacion adicional ni offloading; se requeriria cuantizacion a 4 bits y aun asi seria ajustado para un modelo de 35B.
- Despliegue: vLLM con backend RustFrontend y decodificacion especulativa MTP (num_speculative_tokens=3); tambien es posible servir el adaptador fusionado con herramientas compatibles con la API de OpenAI.
- Merge: openmsp-merge-qwen4-fp8 fusiona el adaptador sobre Qwen4-35B-A3B-FP8 reescribiendo 7 de 33 shards en aproximadamente 25 segundos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pass@1 (MSP-Bench) | pass^4 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OpenMSP-Qwen4-35B-A3B-SFT | 35B (3B activos) | no disponible | 95,00% | 93,00% | Apache 2.0 | Hugging Face |
| OpenMSP-Qwen4-35B-A3B-RLVR | 35B (3B activos) | no disponible | 94,50% | 91,33% | Apache 2.0 | Hugging Face |
| OpenMSP-Gemma4-12B-RLVR | 12B denso | no disponible | 87,67% | 85,00% | Apache 2.0 | Hugging Face |
| OpenMSP-Qwen3-8B-RLVR | 8B denso | no disponible | 87,67% | 87,67% | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B (3B activos) | no disponible | 80,00% | 55,33% | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (campo verified: false en el model-index).
- El benchmark MSP-Bench es propio del proyecto; sus cifras no son directamente comparables con benchmarks estandar como MMLU o HumanEval.
- El dominio Identity & SaaS muestra un rendimiento notablemente inferior (75,5% de pass@1) frente al resto, lo que limita su uso autonomo en ese area.
- Soporte unicamente en ingles; no se declaran capacidades multilingues.
- Riesgo de alucinacion en la identificacion de causas raiz no contemplado en el benchmark; el despliegue recomendado incluye PolicyGuard como capa determinista de seguridad.
- La longitud de contexto no esta especificada en la model card; el ejemplo de despliegue fija max-model-len 16384, por lo que contextos mayores requieren validacion propia.
- Es un adaptador PEFT, no un modelo completo: requiere el modelo base Qwen4-35B-A3B (o su variante FP8) y el proceso de merge para su uso en produccion.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen4-35B-A3B.
- Sin descargas ni likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/darkzOGx/openmsp-qwen4-35b-a3b-sft
- Repositorio GitHub: https://github.com/darkzOGx/openmsp
- Paper de investigacion: OPENMSP_RESEARCH_PAPER.md (en el repositorio GitHub)
- Variante RLVR: https://huggingface.co/darkzOGx/openmsp-qwen4-35b-a3b-rlvr
- OpenMSP-Gemma4-12B-SFT: https://huggingface.co/darkzOGx/openmsp-gemma4-12b-sft
- OpenMSP-Gemma4-12B-RLVR: https://huggingface.co/darkzOGx/openmsp-gemma4-12b-rlvr
- OpenMSP-Qwen3-8B-SFT: https://huggingface.co/darkzOGx/openmsp-qwen3-8b-sft
- OpenMSP-Qwen3-8B-RLVR: https://huggingface.co/darkzOGx/openmsp-qwen3-8b-rlvr
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
