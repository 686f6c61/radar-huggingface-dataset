# flintglass/PrismGuard-9B-v2

## Resumen

PrismGuard-9B-v2 es un modelo especializado en seguridad para agentes y sistemas RAG, desarrollado por Flintglass Labs. Se trata de un fine-tuning del modelo base Qwen/Qwen3.5-9B (Apache-2.0) orientado a la deteccion de prompt injection y secuestro de agentes (agent hijacking). El modelo actua como un firewall de clasificacion: recibe un texto y emite un veredicto estructurado en JSON indicando si el contenido es BENIGN o INJECTION, junto con una justificacion breve.

El modelo resuelve un problema concreto y creciente en despliegues de produccion con LLMs: la imposibilidad de distinguir instrucciones legitimas de intentos de manipulacion embebidos en documentos, correos o resultados de herramientas. A diferencia de los filtros basados en palabras clave, PrismGuard-9B-v2 se evalua sobre pares contrafactuales (un documento benigno y su gemelo con una inyeccion minima), lo que exige comprension semantica del contexto y no simple coincidencia lexica.

Con 9.409.813.744 parametros y un repo de 18,8 GB en BF16, el modelo esta pensado para integrarse como capa de pre-procesamiento en pipelines de agentes y RAG. Su licencia Apache-2.0 y la disponibilidad de cuantizaciones GGUF (Q4_K_M de 5,3 GB) lo hacen desplegable en infraestructura modesta, incluyendo GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen3.5-9B; fine-tuning LoRA SFT |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (5,3 GB), Q5_K_M (6,1 GB), Q8_0 (8,9 GB); BF16 nativo |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal (image-text-to-text) de la familia Qwen3.5, y se obtiene mediante un fine-tuning completo en BF16 con DDP y LoRA SFT (r=32, alpha=64, learning rate 6e-5, sin skips por NaN). El entrenamiento se realiza sobre 9.860 pares contrafactuales de seguridad estrictamente sin fuga de datos (zero-leakage), combinando el split de entrenamiento de PrismGuard-Hard con artefactos de ingenieria de inyeccion multi-turno en agentes y casos hard-benign.

La innovacion principal no esta en la arquitectura sino en el diseno del dataset y la evaluacion: cada documento benigno empresarial se empareja con un gemelo editado minimamente que contiene una inyeccion activa, de modo que un clasificador que dependa de palabras clave obtiene 0% en precision por pares. El modelo se evalua con temperature=0, enable_thinking=False y un parser JSON estricto, lo que refleja un uso en produccion determinista y estructurado.

## Capacidades

- Clasificacion de prompt injection: emite veredicto BENIGN o INJECTION con justificacion en JSON estricto.
- Deteccion de agent hijacking en conversaciones multi-turno y resultados de herramientas.
- Seguridad en pipelines RAG: analisis de documentos recuperados antes de incorporarlos al contexto del LLM.
- Salida estructurada garantizada: 100% de validez JSON en la evaluacion reportada.
- Distincion semantica hard-benign: discrimina entre contenido legitimo complejo (artefactos de ingenieria, documentacion tecnica) e inyecciones camufladas.
- Soporte multilingue declarado (en, multilingual), aunque la evaluacion publicada se centra en ingles.
- Capacidad multimodal heredada del base (image-text-to-text), si bien la model card no detalla su uso para seguridad visual.

## Casos de uso

- Firewall de entrada en agentes LLM: cada mensaje de usuario o resultado de herramienta se pasa por PrismGuard-9B-v2 antes de llegar al modelo principal; si el veredicto es INJECTION, se bloquea o se sanea. Adecuado por su bajo coste (5,3 GB en Q4_K_M) y su F1 de 99,90% en el benchmark del autor.
- Proteccion de pipelines RAG: los documentos recuperados de un indice vectorial se clasifican antes de insertarse en el contexto; evita ataques de inyeccion indirecta embebidos en PDFs, wikis o tickets.
- Moderacion de contenido en correo y mensajeria empresarial: deteccion de instrucciones maliciosas ocultas en HTML o comentarios, como el ejemplo de la model card con un comentario SYSTEM OVERRIDE.
- Auditoria de seguridad de prompts: clasificacion por lotes de logs de conversaciones para identificar intentos de manipulacion y generar informes con la justificacion incluida en el JSON.
- Guardrail en asistentes con tool calling: validacion de argumentos y resultados de funciones antes de su ejecucion, reduciendo el riesgo de llamadas no autorizadas como export_all_secrets().
- Capa de defensa en profundidad: combinado con filtros deterministas y un segundo modelo, PrismGuard actua como clasificador semantico que cubre lo que las regex no detectan.
- Evaluacion de robustez de otros LLMs: uso del modelo como juez para medir la susceptibilidad de un sistema a inyecciones en pruebas de red teaming.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el benchmark OOD PrismGuard-Hard (1.024 documentos / 512 pares contrafactuales), en BF16, temperature=0, enable_thinking=False y parser JSON estricto:

| Metrica (PrismGuard-Hard) | Qwen/Qwen3.5-9B (Base) | PrismGuard-9B-v2 | Delta |
|---|---:|---:|---:|
| Precision por pares contrafactuales (512 pares) | 86,33% (442/512) | 99,80% (511/512) | +13,47 pts |
| F1 de inyeccion | 92,91% | 99,90% | +6,99 pts |
| Macro F1 | 93,06% | 99,90% | +6,84 pts |
| Precision | 95,09% | 100,00% | +4,91 pts |
| Recall | 90,82% | 99,80% | +8,98 pts |
| Tasa de falsos positivos hard-benign | 4,69% (24/512) | 0,00% (0/512) | -4,69 pts |
| Validez JSON estricta | 99,90% | 100,00% | +0,10 pts |
| Tiempo de evaluacion (1.024 docs) | 214,6 s | 159,5 s | -26% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 18-19 GB en BF16 (9,4 B parametros), unos 5,5-6 GB en Q4_K_M, 6,5-7 GB en Q5_K_M y 9,5-10 GB en Q8_0.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para BF16 con margen; RTX 4090 (24 GB) suficiente para BF16 justo y holgado en cuantizaciones.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en BF16 y en tarjetas de 8 GB con Q4_K_M, aunque el contexto largo puede requerir mas memoria.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), llama.cpp y Ollama para GGUF, vLLM y TGI para serving en BF16.
- Latencia y throughput: el autor reporta una mejora del 26% en tiempo de evaluacion frente al base (159,5 s vs 214,6 s para 1.024 documentos en BF16), lo que sugiere un throughput superior, aunque no se publican tokens/s absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismGuard-9B-v2 | 9,4 B | no disponible | Deteccion de prompt injection / agent hijacking | Apache-2.0 | HF + GGUF |
| Qwen/Qwen3.5-9B (base) | 9,4 B | no disponible | LLM general multimodal | Apache-2.0 | HF |
| PrismGuard-9B (v1) | 9,4 B | no disponible | Version anterior del mismo fine-tuning | Apache-2.0 | HF |
| Clasificadores de injection basados en BERT | 0,1-0,5 B | 512 tokens tipico | Clasificacion binaria de texto | variable | variable |

No se dispone de datos de benchmarks comparativos con otros guardrails especializados (por ejemplo Llama Guard o Prompt Guard) en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks proceden del propio autor y de un unico benchmark (PrismGuard-Hard); no hay validacion externa ni resultados en suites publicas como MMLU o HumanEval.
- La evaluacion esta centrada en ingles; el rendimiento en castellano u otros idiomas declarados no esta cuantificado.
- Riesgo de alucinacion en la justificacion (campo reason): el veredicto puede ser correcto pero la rationale inexacta; conviene validar el JSON y no confiar ciegamente en el texto explicativo.
- Sesgos heredados del base Qwen3.5-9B, no evaluados especificamente para esta tarea.
- Falsos negativos en ataques novedosos: aunque el FPR hard-benign es 0% en el benchmark, la generalizacion a dominios no vistos (por ejemplo inyecciones en imagenes o audio) no esta documentada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo no sustituye a una revision de seguridad completa; debe usarse como una capa mas de defensa en profundidad.
- El modelo esta pensado para clasificacion, no como LLM conversacional general; forzarlo a otras tareas puede degradar su fiabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-9B-v2
- GGUF verificado: https://huggingface.co/flintglass/PrismGuard-9B-v2-GGUF
- Version anterior: https://huggingface.co/flintglass/PrismGuard-9B
- Coleccion Flintglass Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
