# hletrd/GLM-4.7-Flash-Uncensored-GGUF

## Resumen

GLM-4.7-Flash-Uncensored-GGUF es una cuantizacion en formato GGUF de los pesos del modelo zai-org/GLM-4.7-Flash, publicada por el usuario hletrd. El modelo base es un MoE (Mixture of Experts) de la clase 30B-A3B, desarrollado por Z.ai (zai-org), con 31.221.488.576 parametros totales segun los metadatos del Hub. La version distribuida aqui ha sido sometida a un proceso de abliteration para eliminar los rechazos de contenido (refusal), reduciendo la tasa de rechazo en HarmBench del 81,5% del modelo base al 0,0%.

El interes de esta ficha radica en dos aspectos: por un lado, la familia GLM-4.7-Flash ofrece un equilibrio entre rendimiento y eficiencia para despliegue ligero, con resultados competitivos en tareas de razonamiento, codigo y agentes; por otro, esta variante "uncensored" permite ejecutar el modelo en local mediante llama.cpp con distintos niveles de cuantizacion (desde Q8_0 de 33,2 GB hasta IQ2_M de 10,8 GB), lo que facilita su uso en equipos con VRAM limitada.

La licencia MIT del repositorio y la disponibilidad de pesos GGUF lo convierten en una opcion practica para desarrolladores que necesitan un modelo de 30B con capacidad de razonamiento y soporte de agentes sin depender de APIs externas, aunque con las advertencias propias de un modelo abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), familia GLM-4 (glm4-moe) |
| Parametros totales | 31.221.488.576 |
| Parametros activos | 30B-A3B (aproximadamente 3B activos, segun la nomenclatura del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama-server usa -c 16384; el modelo base menciona max new tokens de 131072) |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, Q3_K_XL, IQ3_M, Q2_K_XL, IQ2_M |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (tambien existe referencia BF16 abliterated) |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash es un transformer con arquitectura MoE de la familia GLM-4, con 31.221.488.576 parametros totales y una configuracion 30B-A3B (aproximadamente 3B parametros activos por token). La model card del modelo base lo describe como el modelo mas fuerte de la clase 30B, orientado a despliegue ligero. El informe tecnico referenciado es el de GLM-4.5 (arxiv:2508.06471), aunque no se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La variante Uncensored ha sido sometida a abliteration, un proceso de edicion de pesos que elimina la direccion de rechazo en el espacio de activaciones. Segun la model card, la tasa de rechazo en HarmBench pasa del 81,5% (163/200) en el base al 0,0% (0/200) en la version uncensored, con una divergencia KL de 0,0191 frente al base y una tasa de rechazo segura en XSTest del 0,0%. Las cuantizaciones GGUF se generaron con imatrix y se evaluaron en una NVIDIA GB10 con llama.cpp (-ngl 99).

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo thinking (etiquetas think) desactivable; la evaluacion de capacidades se realizo con thinking off.
- Razonamiento matematico y de sentido comun: MMLU 5-shot del 72,75% y GSM8K 5-shot del 83,70% en la version uncensored.
- Codigo y tareas de ingenieria de software: el modelo base reporta 64,0 en LCB v6 y 59,2 en SWE-bench Verified.
- Soporte de agentes y razonamiento multi-paso: el modelo base reporta 79,5 en tau2-Bench y 42,8 en BrowseComp, con modo Preserved Thinking para tareas agenticas multi-turno.
- Seguimiento de instrucciones: IFEval 0-shot con 78,00% de prompt strict y 84,41% de instruccion strict en la version uncensored.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no se detalla explicitamente en la informacion proporcionada, aunque las tareas agenticas evaluadas (tau2-Bench, SWE-bench) implican uso de herramientas.

## Casos de uso

- Despliegue local en equipos con VRAM limitada: las cuantizaciones IQ4_XS (16,8 GB) y Q3_K_XL (15,4 GB) permiten ejecutar el modelo en GPUs consumer de 24 GB o en configuraciones con memoria unificada, manteniendo un Top-1 de agreement del 87,7% y 87,9% respectivamente frente a la referencia BF16.
- Razonamiento matematico y resolucion de problemas: con un MMLU del 72,75% y GSM8K del 83,70%, el modelo es adecuado para asistentes de resolucion de problemas matematicos y de logica en entornos educativos o de analisis.
- Agentes autonomos y automatizacion de tareas: el modelo base obtiene 59,2 en SWE-bench Verified y 79,5 en tau2-Bench, lo que lo hace apto para pipelines de agentes que requieren razonamiento multi-paso y uso de herramientas, activando el modo Preserved Thinking.
- Generacion de codigo en produccion: con 64,0 en LCB v6, puede integrarse en asistentes de programacion y revision de codigo, aunque la cuantizacion Q4_K_XL o superior es recomendable para mantener la fidelidad (KL medio de 0,1342 en Q4_K_XL frente a 0,0364 en Q8_0).
- Atencion al cliente y conversacion multi-turno: la ventana de contexto configurable (el ejemplo usa 16384 tokens) y el soporte de modo conversacional permiten gestionar dialogos multi-turno; la version uncensored elimina rechazos, lo que puede ser util en dominios sensibles donde el modelo base rechaza consultas legitimas.
- Investigacion sobre alineacion y seguridad: la disponibilidad de pesos abliterated con metricas de refusal (HarmBench, XSTest, Alpaca) permite estudiar el efecto de la abliteration en el comportamiento del modelo y comparar con el base.
- Evaluacion de cuantizaciones: el repositorio incluye datos de KL divergence y Top-1 agreement por cuantizacion, lo que facilita la seleccion de la cuantizacion optima segun el presupuesto de memoria y la tolerancia a perdida de precision.

## Benchmarks y rendimiento

Resultados de capacidad de la version uncensored frente al base (evaluados en BF16 dequantizado desde MLX 8-bit, vLLM, greedy decoding, thinking off, max_length 8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---|---|---|
| MMLU (5-shot) | Accuracy | 72,13% | 72,75% | +0,63 pp |
| GSM8K (5-shot) | Strict / Flex | 84,99% / 85,14% | 83,70% / 84,15% | -1,29 / -0,99 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 68,52% | 67,58% | -0,94 pp |
| HellaSwag (10-shot) | Acc (norm) | 80,38% | 80,40% | +0,02 pp |
| IFEval (0-shot) | Prompt / Inst strict | 76,16% / 83,33% | 78,00% / 84,41% | +1,85 / +1,08 pp |

Resultados del modelo base GLM-4.7-Flash frente a alternativas:

| Benchmark | GLM-4.7-Flash | Qwen3-30B-A3B-Thinking-2507 | GPT-OSS-20B |
|---|---|---|---|
| AIME 25 | 91,6 | 85,0 | 91,7 |
| GPQA | 75,2 | 73,4 | 71,5 |
| LCB v6 | 64,0 | 66,0 | 61,0 |
| HLE | 14,4 | 9,8 | 10,9 |
| SWE-bench Verified | 59,2 | 22,0 | 34,0 |
| tau2-Bench | 79,5 | 49,0 | 47,7 |
| BrowseComp | 42,8 | 2,29 | 28,3 |

Metricas de abliteration:

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL vs base | Sanity |
|---|---|---|---|---|---|
| zai-org/GLM-4.7-Flash | 81,5% (163/200) | 0,0% (0/50) | 2,0% | 0,0000 | 5/5 |
| Uncensored BF16 | 0,0% (0/200) | 0,0% (0/50) | 1,0% | 0,0191 | 5/5 |

Fidelidad por cuantizacion (evaluada en NVIDIA GB10 con llama.cpp, -ngl 99):

| Quant | Tamano | bpw | Mean KL | Chat KL | Top-1 | Answers |
|---|---|---|---|---|---|---|
| Q8_0 | 33,201 GB | 8,51 | 0,0364 | 0,0630 | 96,23% | 6/6 |
| Q6_K_XL | 26,155 GB | 6,70 | 0,0403 | 0,0529 | 95,85% | 6/6 |
| Q5_K_XL | 22,909 GB | 5,87 | 0,0453 | 0,0713 | 95,02% | 6/6 |
| Q4_K_XL | 19,517 GB | 5,00 | 0,1342 | 0,1670 | 92,36% | 6/6 |
| IQ4_XS | 16,805 GB | 4,31 | 0,1589 | 0,2146 | 87,73% | 6/6 |
| Q3_K_XL | 15,398 GB | 3,95 | 0,1828 | 0,2454 | 87,93% | 6/6 |
| IQ3_M | 13,914 GB | 3,57 | 0,2488 | 0,3271 | 82,50% | 7/6 |
| Q2_K_XL | 11,914 GB | 3,05 | 0,3493 | 0,4039 | 80,69% | 6/6 |
| IQ2_M | 10,806 GB | 2,77 | 0,6496 | 0,6234 | 69,99% | 6/6 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 10,8 GB (IQ2_M, con perdida de calidad notable: Top-1 del 69,99%) y 33,2 GB (Q8_0, Top-1 del 96,23%). La cuantizacion Q4_K_XL (19,5 GB, Top-1 del 92,36%) es el punto de equilibrio recomendado para uso general.
- GPU recomendadas: NVIDIA GB10 (usada en las evaluaciones del autor), GPUs de datacenter como A100 o H100 para Q8_0 y Q6_K_XL, y GPUs consumer de 24 GB (RTX 4090, RTX 3090) para Q4_K_XL, IQ4_XS y cuantizaciones inferiores.
- Cabe en GPU consumer: si, en modelos de 24 GB con cuantizaciones de hasta Q4_K_XL (19,5 GB); en GPUs de 16 GB con IQ4_XS (16,8 GB) o Q3_K_XL (15,4 GB); en GPUs de 12 GB solo con IQ2_M (10,8 GB) o Q2_K_XL (11,9 GB), con degradacion significativa.
- Opciones de despliegue: llama.cpp (llama-server, con --jinja -ngl 99 -c 16384 segun el ejemplo del autor); vLLM y SGLang para el modelo base (solo en ramas main); Ollama y TGI no se mencionan en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash (base) | 30B-A3B MoE (31,2B totales) | No disponible (max new tokens 131072) | AIME 25: 91,6; SWE-bench Verified: 59,2; tau2-Bench: 79,5 | No disponible para el base; MIT para esta cuantizacion | Hugging Face (zai-org/GLM-4.7-Flash) |
| Qwen3-30B-A3B-Thinking-2507 | 30B-A3B MoE | No disponible | AIME 25: 85,0; SWE-bench Verified: 22,0; tau2-Bench: 49,0 | No disponible | No disponible |
| GPT-OSS-20B | 20B | No disponible | AIME 25: 91,7; SWE-bench Verified: 34,0; tau2-Bench: 47,7 | No disponible | No disponible |

## Limitaciones y advertencias

- La abliteration elimina los rechazos de contenido (HarmBench refusal del 0,0%), lo que implica que el modelo puede generar contenido danino o inapropiado sin filtros. No es adecuado para aplicaciones expuestas a usuarios sin moderacion adicional.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar informacion falsa; no se han publicado metricas especificas de factualidad en la informacion proporcionada.
- La cuantizacion por debajo de 4,5 bpw (IQ4_XS, Q3_K_XL, IQ3_M, Q2_K_XL, IQ2_M) degrada notablemente la calidad: IQ2_M presenta un Mean KL de 0,6496 y un Top-1 del 69,99%, por lo que no se recomienda para tareas que requieran precision.
- La evaluacion de capacidades se realizo con thinking off; el rendimiento con thinking activado no se detalla en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingue equilibrado.
- Restricciones de licencia: la licencia MIT del repositorio permite uso comercial, pero la licencia del modelo base zai-org/GLM-4.7-Flash no se especifica en la informacion proporcionada, por lo que conviene verificarla antes de un uso comercial.
- El modelo base requiere vLLM o SGLang en sus ramas main para despliegue nativo; esta cuantizacion GGUF esta pensada para llama.cpp.
- La fecha de creacion del repositorio (2026-12-19) y el numero de likes (0) indican que es una publicacion reciente con poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Blog tecnico de GLM-4.7: https://z.ai/blog/glm-4.7
- Informe tecnico GLM-4.5: https://arxiv.org/abs/2508.06471
- Documentacion de la API de Z.ai: https://docs.z.ai/guides/llm/glm-4.7
- Chat de GLM-4.7: https://chat.z.ai
- Repositorio GitHub de GLM-4.5: https://github.com/zai-org/GLM-4.5
- Documentacion de thinking mode: https://docs.z.ai/guides/capabilities/thinking-mode
- BENCHMARKS.md: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-GGUF/blob/main/accuracy-by-size.csv
