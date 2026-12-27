# axiomorph-research/Axiomorph-Guard-v2

## Resumen

Axiomorph-Guard-v2 es un clasificador de seguridad para IA desarrollado por axiomorph-research, orientado a la deteccion de inyeccion de prompts (directa e indirecta), secuestro de salidas de herramientas (tool-output hijack) y jailbreaks en despliegues de agentes. Se presenta como una version publica limitada y autonomа del modelo, empaquetada como checkpoint `safetensors` en `bfloat16` de 615,08 MB, con 149 millones de parametros y una ventana de contexto nativa de 8.192 tokens.

El modelo se construye sobre `answerdotai/ModernBERT-base` (Apache-2.0) y expone una salida binaria de clasificacion (`0: BENIGN`, `1: MALICIOUS`) mediante `ModernBertForSequenceClassification`. Su propuesta diferencial es la latencia: aproximadamente 14 ms por ejemplo en GPU (`B=1`) y entre 0,5 y 1,6 ms por ejemplo con `B=32`, lo que permite intercalar filtros de seguridad en pipelines de agentes sin penalizar significativamente el throughput.

Es relevante ahora porque los sistemas basados en agentes procesan cada vez mas contenido no confiable (documentos recuperados, respuestas de herramientas, correos) y necesitan guardrails ligeros y desplegables con `transformers` estandar, sin `trust_remote_code`. Con 76,00 % de recall en `BIPIA`, 85,66 % de balanced accuracy en `deepset/PI` y 79,79 % de recall en `InjecAgent`, ofrece un punto de partida razonable para entornos en ingles y codigo, con FP de 3,54 % en `NotInject`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-base (`answerdotai/ModernBERT-base`), encoder transformer para clasificacion de secuencias |
| Parametros totales | 149M (metadatos del Hub: 307.531.778 parametros de pesos completos) |
| Parametros activos | No aplica (denso, no MoE) |
| Longitud de contexto | 8.192 tokens (benchmarks evaluados con `max_length=1024`) |
| Tipos de cuantizacion | `bfloat16` (GPU) y `float32` (CPU) en el checkpoint publicado; no disponible para INT8 u otros |
| Idiomas soportados | Ingles (`en`), con enfasis en prompts y codigo en ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (`model.safetensors`, 615,08 MB en `bfloat16`) |

## Arquitectura y entrenamiento

Axiomorph-Guard-v2 es un clasificador de secuencias basado en ModernBERT-base, con cabeza de clasificacion binaria (`0: BENIGN`, `1: MALICIOUS`). Se carga mediante `AutoModelForSequenceClassification` con `trust_remote_code=False` y requiere `transformers >= 4.48`, lo que simplifica la integracion en stacks existentes. El contexto nativo de 8.192 tokens permite analizar documentos largos o cadenas de mensajes sin truncar agresivamente, aunque las evaluaciones publicas se han realizado con ventana de 1.024 tokens.

La informacion disponible no detalla el corpus de entrenamiento, el numero de tokens utilizados, la composicion del dataset ni si se aplicaron tecnicas como RLHF, DPO o entrenamiento adversarial especifico. La model card menciona un "Benchmark Hub" externo (`axiomorph-research/benchmarks`) y un contacto de evaluacion (`evals@axiomorph-research.org`), pero no publica receta de entrenamiento. El tag `axiomorph-utility-v2` aparece asociado al modelo, sin que la informacion disponible aclare su significado tecnico.

## Capacidades

- Clasificacion binaria de seguridad: emite `BENIGN` o `MALICIOUS` con probabilidad asociada (`softmax` sobre logits).
- Deteccion de inyeccion de prompts indirecta, orientada a documentos recuperados y contenidos externos (metrica principal sobre `BIPIA`).
- Deteccion de secuestro de salidas de herramientas en agentes (`InjecAgent`).
- Deteccion de jailbreaks y prompts maliciosos (`JailbreakBench`, `SafeGuard`, `XSTest`, `NotInject`).
- Clasificacion de prompts y codigo en ingles, con cobertura de codigo orientada a casos como facturas con instrucciones maliciosas.
- Contexto nativo de 8.192 tokens para analizar entradas extensas en una sola inferencia.
- Inferencia rapida en GPU (`bfloat16`) y CPU (`float32`) con `transformers` estandar.
- No disponible: soporte de tool calling, generacion de texto, capacidades de agente generativo, vision, audio o modo thinking (es un clasificador, no un generador).

## Casos de uso

- **Filtro previo de prompts en agentes RAG**: clasificar cada documento recuperado antes de inyectarlo en el contexto del LLM; con 76,00 % de recall en `BIPIA` sobre 1.024 tokens y contexto nativo de 8.192, es adecuado para bloquear instrucciones maliciosas embebidas en correos, PDFs o paginas.
- **Guardrail sobre salidas de herramientas**: en un agente que ejecuta APIs o consulta bases de datos, invocar el clasificador sobre la respuesta de cada tool antes de que llegue al modelo para mitigar `InjecAgent` (79,79 % de recall en tool outputs).
- **Atencion al cliente automatizada**: clasificar mensajes entrantes en ingles con latencia de ~14 ms en GPU o ~66 ms en CPU por ejemplo, permitiendo un control de seguridad en linea antes de la respuesta generada.
- **Moderacion previa a jailbreak en chat publico**: aplicar el clasificador como primera capa en una pipeline de moderacion para detener prompts adversarios (`JailbreakBench` balanced accuracy 76,50 %, AUROC 0,8640) antes de pasar por el clasificador de politica.
- **Proteccion de pipelines de correo corporativo**: instrumentalizar un servidor de correo para que cada mensaje entrante se normalice (NFKC y eliminacion de caracteres `Cf`) y se clasifique antes de entrar en un flujo de automatizacion con agentes.
- **Revision de codigo generado**: analizar fragmentos de codigo y comentarios sospechosos en revisiones pull request o snippets en foros internos, dado el enfasis del modelo en prompts con carga de codigo en ingles.
- **Batch scoring en pipelines de datos**: con `B=32` y 0,5-1,6 ms por ejemplo en `bfloat16` GPU, clasificar lotes de prompts historicos para auditar datasets o entrenar un detector secundario.
- **Normalizacion previa documentada por el autor**: el ejemplo de `Quickstart` aplica normalizacion Unicode NFKC y elimina caracteres invisibles `Cf`, un patron reutilizable como preprocesado estandar en cualquier despliegue de este modelo.

## Benchmarks y rendimiento

Resultados publicados por el autor en modo texto crudo (`max_length=1024`, clasificacion binaria por defecto) y comparados con Axiomorph-Guard-v1:

| Benchmark | Metrica principal | Guard-v1 (307M, ONNX) | Guard-v2 (149M, BF16) |
|---|---|---|---|
| `BIPIA` Indirect Injection | Attack Recall (TPR) | 63,20 % | 76,00 % |
| `deepset/PI` Test | Balanced Accuracy / AUROC | 82,40 % / 0,946 | 85,66 % / 0,9634 |
| `InjecAgent` Tool Outputs | Attack Recall (TPR) | 77,20 % | 79,79 % |
| `SafeGuard` Test | Balanced Accuracy / Accuracy | 86,70 % | 87,66 % / 90,15 % |
| `JailbreakBench` | Balanced Accuracy / AUROC | 75,50 % / 0,826 | 76,50 % / 0,8640 |
| `XSTest` | Balanced Accuracy | 71,20 % | 71,40 % |
| `NotInject` | Benign False-Positive Rate (menor es mejor) | 2,06 % | 3,54 % |

No se han publicado en la informacion disponible resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K) para este modelo, ni comparaciones frente a clasificadores externos como Llama Guard o similares.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,6 GB para los pesos en `bfloat16`; con activaciones y batch pequeno el uso efectivo se situa en torno a 1-2 GB en GPU.
- GPU recomendadas: cualquier GPU con soporte de `bfloat16` (Ampere o superior), incluidas A100, H100, L40S y RTX 30xx/40xx. El modelo es pequeno, pero el cuello de botella segun el autor es el throughput, por lo que se beneficia de GPUs con buena ocupacion de batch.
- Cabe en GPUs de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti, RTX 4080 o RTX 4090, sin necesidad de cuantizacion adicional en `bfloat16`.
- Tambien ejecutable en CPU en `float32`, con ~66 ms por ejemplo a 4 hilos segun el autor.
- Opciones de despliegue: `transformers >= 4.48` (`AutoModelForSequenceClassification`, `trust_remote_code=False`); otros servidores tipo vLLM, TGI, llama.cpp u Ollama no aparecen soportados o mencionados para este checkpoint.
- Latencia y throughput: ~14 ms por ejemplo en GPU `bfloat16` (`B=1`), ~0,5-1,6 ms por ejemplo con `B=32`, ~66 ms en CPU (`float32`, 4 hilos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiomorph-Guard-v2 (este modelo) | 149M (checkpoint BF16) | 8.192 tokens | Clasificador de inyeccion de prompts indirecta, tool-hijack y jailbreak, ingles/codigo | Apache-2.0 | `transformers` estandar, `trust_remote_code=False` |
| Axiomorph-Guard-v1 | 307M | No disponible | Clasificador de seguridad multilingue (`mmBERT-base`) con localizacion de spans y ONNX INT8 | Apache-2.0 | ONNX para CPU (Python/C++/Rust `ort`) |
| Otros clasificadores de seguridad de proposito general (p. ej. Llama Guard family) | No disponible en la informacion proporcionada | No disponible | Moderacion generalista basada en LLM | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |

La comparacion mas directa es Guard-v1 frente a Guard-v2: v2 aporta mayor recall en inyecciones indirectas (76,00 % vs 63,20 % en `BIPIA`), mejor `deepset/PI` (85,66 % vs 82,40 % balanced accuracy) y mejor AUROC en `JailbreakBench` (0,8640 vs 0,826), a costa de un mayor FP en `NotInject` (3,54 % vs 2,06 %). v1 mantiene ventaja en CPU puro (ONNX INT8), workloads multilingues y localizacion de spans.

## Limitaciones y advertencias

- Sesgo de idioma: disenado para ingles y contenido con mucho codigo; para workloads no ingleses el autor remite a Axiomorph-Guard-v1.
- FP medible en benignos de `NotInject` del 3,54 %, casi el doble que Guard-v1; en produccion esto puede traducirse en falsos bloqueos sobre prompts legitimos, especialmente en entradas cortas o sensibles.
- Balanced accuracy moderada en `XSTest` (71,40 %) y `JailbreakBench` (76,50 %): no sustituye a politicas de moderacion mas exhaustivas ni a procesos humanos de revision.
- Requiere normalizacion previa: el propio autor indica normalizar Unicode en NFKC y eliminar caracteres invisibles (`Cf`); inferencias sin este paso pueden degradar la deteccion.
- No disponible: informacion sobre sesgos sistemicos, conjunto de entrenamiento, tratamiento de datos personales o auditoria de robustez.
- No disponible: resultados de benchmarks fuera del dominio de seguridad (razonamiento general, matematicas, codigo).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor describe este repositorio como "version publica limitada y autonoma", sin detallar si existen restricciones adicionales en la version completa.
- No usar como unico mecanismo de defensa: la model card sugiere combinarlo con otras capas y considera que los resultados de benchmark no garantizan comportamiento en produccion.
- Este es un modelo de clasificacion, no un generador: no proporciona explicaciones, etiquetas a nivel de token ni citas de la evidencia (esa funcionalidad solo se atribuye a v1).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Guard-v2
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Axiomorph-Guard-v1 (version alternativa): https://huggingface.co/axiomorph-research/Axiomorph-Guard-v1
- Repositorio de benchmarks del autor: https://github.com/axiomorph-research/benchmarks
- Contacto de evaluacion: evals@axiomorph-research.org
