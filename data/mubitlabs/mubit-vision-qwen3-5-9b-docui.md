# MubitLabs/Mubit-Vision-Qwen3.5-9B-DocUI

## Resumen

Mubit-Vision-Qwen3.5-9B-DocUI es un modelo multimodal de tipo image-text-to-text desarrollado por MubitLabs mediante una tecnica que el autor denomina "weight-space programming" (programacion en el espacio de pesos). El modelo se compila a partir de Qwen/Qwen3.5-9B de Alibaba Cloud y esta especializado en comprension de documentos, graficos, diagramas y en la abstención ante campos redactados (redacted fields). No se trata de un fine-tuning clasico con datos supervisados, sino de una intervencion directa sobre los pesos que el autor presenta como matematicamente acotada y con cero olvido (zero forgetting).

El modelo resuelve un problema concreto: la alucinacion en documentos con informacion tachada o redactada, donde los modelos base tienden a inventar contenido ausente. Segun la model card, reduce la tasa de alucinacion en documentos redactados del 90,0 % al 25,0 %, y mejora la extraccion estructurada JSON estricta en CORD-v2 del 44,4 % al 69,4 %. Ademas, mantiene una deriva de logits nula en texto puro (KL = 0,000000), lo que implica que el comportamiento text-only del modelo base se preserva de forma bit-exacta.

Con 9.653.104.368 parametros totales y un checkpoint BF16 fusionado de 19,4 GB, se distribuye como un `Qwen3_5ForConditionalGeneration` autonomo que no requiere `trust_remote_code`. La licencia Apache-2.0 y la compatibilidad con vLLM y transformers >= 5.0 lo hacen desplegable en entornos de produccion sin dependencias propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal vision-language) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint BF16 fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con torre de vision y modelo de lenguaje, y se publica como un checkpoint `Qwen3_5ForConditionalGeneration` fusionado en BF16. La innovacion tecnica declarada no es un pipeline de entrenamiento convencional (no se documentan tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO), sino la "weight-space programming" de Mubit: una modificacion directa de los pesos que el autor presenta como acotada matematicamente y con cero olvido del comportamiento original en texto puro.

La evidencia de esa preservacion es explicita: la model card reporta `max |Δlogits_text_only| = 0.0` y `KL = 0.000000` frente al modelo base en evaluaciones text-only, es decir, deriva bit-exacta. El modelo se construye y evalua exclusivamente sobre datasets de licencia permisiva (Apache-2.0, MIT y CC-BY-4.0), incluyendo ChartQAPro, CORD-v2 y ScreenSpot-Pro. No se detalla la composicion exacta del conjunto de datos ni el volumen de ejemplos usados en la compilacion.

## Capacidades

- Comprension de documentos: extraccion de campos estructurados en JSON estricto, con mejora notable en CORD-v2.
- Abstención ante informacion redactada: el modelo identifica campos tachados o ausentes y se abstiene de inventar contenido, con 0,0 % de falsa abstención en documentos no redactados.
- Comprension de graficos: extraccion numerica en ChartQAPro y flamegraphs con tolerancia del 5 %.
- Generacion de diagramas: conversion de arquitecturas a Mermaid con Graph F1 de 1,0000 y tasa de compilacion del 100 %.
- Razonamiento multimodal image-text-to-text heredado del modelo base Qwen3.5-9B.
- Despliegue compatible con vLLM y transformers (>= 5.0) sin `trust_remote_code`.
- Capacidades de tool calling, agentes y multilingues: no documentadas en la informacion disponible.

## Casos de uso

- Extraccion de datos de recibos y facturas: el modelo convierte imagenes de tickets en JSON estricto con un 69,4 % de exact match en CORD-v2, adecuado para pipelines de contabilidad automatizada donde la estructura del output es critica.
- Procesamiento de documentos legales o medicos con datos redactados: al abstenerse ante campos tachados en lugar de alucinar, evita que informacion inventada entre en sistemas de gestion documental sensibles.
- Digitalizacion de diagramas de arquitectura: la conversion a Mermaid con Graph F1 de 1,0000 permite generar documentacion tecnica versionable a partir de imagenes de diagramas.
- Analisis de graficos financieros y dashboards: la extraccion numerica con tolerancia del 5 % en ChartQAPro y flamegraphs sirve para monitorizacion automatizada de paneles e informes visuales.
- Auditoria de documentos escaneados: la combinacion de extraccion estructurada y abstención controlada permite marcar automaticamente documentos incompletos para revision humana.
- Integracion en pipelines RAG multimodales: el checkpoint BF16 con soporte nativo en vLLM y transformers >= 5.0 facilita su despliegue como servicio de ingesta documental en arquitecturas de recuperacion aumentada.

## Benchmarks y rendimiento

Resultados de evaluacion held-out reportados por el autor (202 evaluaciones en 5 suites):

| Suite / metrica | Base (Qwen3.5-9B) | Mubit-Vision-DocUI | Delta |
|---|---|---|---|
| Overall Composite Verifier Reward | 0,5520 | 0,6674 | +0,1154 |
| CORD-v2 strict JSON EM (n=36) | 44,4 % | 69,4 % | +25,0 pp |
| CORD-v2 mean field F1 (n=36) | 0,7824 | 0,9051 | +0,1227 |
| Redacted document abstention acc (n=20) | 10,0 % | 75,0 % | +65,0 pp |
| Redacted document hallucination rate (n=20) | 90,0 % | 25,0 % | -65,0 pp |
| Unredacted false abstention rate (n=20) | 0,0 % | 0,0 % | 0,0 pp |
| ChartQAPro + flamegraph 5%-tol acc (n=52) | 57,7 % | 61,5 % | +3,9 pp |
| Architecture to Mermaid compile rate (n=26) | 100,0 % | 100,0 % | 0,0 pp |
| Architecture to Mermaid Graph F1 (n=26) | 0,9840 | 1,0000 | +0,0160 |
| ScreenSpot-Pro point-in-box (n=48) | 18,8 % | 14,6 % | -4,2 pp |
| ScreenSpot-Pro mean IoU (n=48) | 0,0933 | 0,0789 | -0,0144 |
| Text-only KL drift y max-abs logit drift | 0,000000 | 0,000000 | bit-exact |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19,4 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 24 GB para contexto corto.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para produccion; en consumer, RTX 4090 (24 GB) puede alojar el modelo en BF16 con margen limitado.
- Cabe en GPU consumer: si, en RTX 4090 y GPUs con 24 GB o mas, siempre que se controle la longitud de contexto.
- Opciones de despliegue: vLLM (`vllm serve ... --dtype bfloat16`) y transformers >= 5.0 con `AutoModelForImageTextToText` y `trust_remote_code=False`. No se documentan opciones GGUF ni llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Mubit-Vision-Qwen3.5-9B-DocUI | 9,65 B | no disponible | Documentos, graficos, abstención | Apache-2.0 |
| Qwen/Qwen3.5-9B (base) | 9 B aprox. | no disponible | Multimodal general | Apache-2.0 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa documentada es contra el modelo base Qwen3.5-9B, sobre el que el Mubit mejora en CORD-v2, abstención y Mermaid, pero empeora en ScreenSpot-Pro (point-in-box de 18,8 % a 14,6 %). No se aportan datos frente a otros modelos especializados en documentos.

## Limitaciones y advertencias

- El rendimiento empeora en localizacion de elementos de interfaz (ScreenSpot-Pro), con una caida de 4,2 pp en point-in-box y menor IoU; no es adecuado para tareas de grounding de UI.
- La tasa de alucinacion en documentos redactados se reduce al 25,0 %, pero no desaparece: uno de cada cuatro casos sigue generando contenido ante campos ausentes.
- Los benchmarks son de autoria propia y con tamanos de muestra pequenos (n entre 20 y 52), por lo que la robustez estadistica es limitada.
- No se documentan sesgos, cobertura idiomatica ni longitud de contexto; el uso multilingue no esta garantizado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo hereda las condiciones del Qwen3.5-9B base y depende de la correccion de las afirmaciones del autor sobre la "weight-space programming".
- Requiere transformers >= 5.0; versiones anteriores no soportan nativamente la clase `Qwen3_5ForConditionalGeneration`.
- Al ser un modelo recien publicado (0 descargas, 0 likes), no existe validacion independiente de los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Vision-Qwen3.5-9B-DocUI
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Plataforma Mubit (beta): https://beta.mubit.ai
- Resumen de benchmarks: benchmark_summary.json (en el repositorio del modelo)
- Manifiesto de checksums: sha256_manifest.json (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
