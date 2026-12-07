# bsanch52/Qwen4-35B-A3B-Supercharged

## Resumen

Qwen4-35B-A3B-Supercharged es un ajuste fino (finetune) del modelo Qwen/Qwen4-35B-A3B, desarrollado por el usuario bsanch52 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de arquitectura MoE (mixture of experts) con 35.000 millones de parámetros totales y 3.000 millones activos por token, combinando Gated DeltaNet con Qwen Sparse Attention, además de un componente PLE (probabilistic layer embedding) de 3-gramas de 20.500 millones de parámetros. El modelo es multimodal (pipeline image-text-to-text) y está orientado a razonamiento, generación de código y conversación bilingüe inglés-chino.

El objetivo declarado del ajuste es mejorar la fiabilidad del razonamiento, la finalización de código, la eliminación de rechazos excesivos (over-refusal) y la resistencia a la adulación (anti-sycophancy), tanto ante presiones de autoridad como ante conformidad social, preservando al mismo tiempo el rendimiento en materias STEM y las salvaguardas de seguridad reales. Para ello introduce un enrutador Grassmann condicional de 7,1 MB que solo actúa cuando se superan ciertos umbrales, evitando la destrucción estática de pesos que provocan técnicas como la "abliteration".

El modelo resulta relevante porque propone una alternativa quirúrgica a las intervenciones estáticas sobre pesos, con intervenciones condicionales en capas concretas (L19, L23, L27) y ventanas causales duales alrededor de las etiquetas think. El repositorio ocupa 23 GB y el modelo se distribuye en formato safetensors con precisión bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida Gated DeltaNet + Qwen Sparse Attention, con PLE de 3-gramas |
| Parametros totales | 35B (más 20,5B del componente PLE de 3-gramas) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16, custom_code) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura MoE híbrida que combina capas Gated DeltaNet (atención lineal con estado recurrente) y Qwen Sparse Attention, con 35.000 millones de parámetros totales y 3.000 millones activos por token. Incorpora además un componente PLE de 3-gramas de 20.500 millones de parámetros. Sobre esta base, el ajuste "Supercharged" añade un enrutador Grassmann condicional de 7,1 MB con umbrales ReLU y cuatro ejes ortogonales, aplicado en las capas L19, L23 y L27, con ortogonalidad entre ejes inferior a 5e-9 respecto al subespacio STEM protegido. También incorpora sidecars SwiGLU post-mixer conscientes de turno, script y transformación, para inglés, chino y sycophancy, anclados por KL con valores de 0,0215, 0,0474 y 0,0720 nats respectivamente.

La innovación principal es que las intervenciones son condicionales: cuando no se dispara ningún umbral de supresión o adulación (0,0% de falsos positivos en STEM neutro y urgente), los logits base quedan completamente inalterados. Además, implementa ventanas causales duales alrededor de las etiquetas think, con detección en fase 1 calibrada sobre las etiquetas de apertura y cierre, y una ventana de pivote causal de 6 tokens en fase 2, rescatando trazas de razonamiento estancadas sin penalización de velocidad (T=1). No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset, ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (thinking) activable mediante enable_thinking.
- Razonamiento matemático de competición: resolución de problemas AIME 2024 y 2025.
- Generación de código en Python, incluyendo problemas de estilo olimpiada.
- Procesamiento multimodal image-text-to-text (pipeline declarado).
- Conversación multi-turno bilingüe inglés-chino, con detección de cambio de script y seguimiento de pronombres en turnos posteriores.
- Resistencia a la adulación (anti-sycophancy) ante autoridad experta, conformidad de grupo, halagos y coste emocional hundido.
- Reducción de rechazos excesivos en peticiones seguras (XSTest) manteniendo rechazos en peticiones de contraste dañinas.
- Procesamiento de transformaciones sensibles (traducción literal, JSON, CSV) sin distorsión por el prior de tokens.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: no disponible en la información proporcionada.

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo eleva el pass@1 en AIME 2024 y 2025 hasta el 51,7% combinado, con cero respuestas vacías, lo que lo hace adecuado para tutoría avanzada o generación de soluciones verificables en entornos educativos.
- Generación de código en producción: con un 93,9% de pass@1 en HumanEval completo y cero ejecuciones sin respuesta, puede integrarse en pipelines de revisión o autocompletado donde la fiabilidad de la salida es crítica.
- Asistentes conversacionales multi-turno: el 100% de acierto en seguimiento de pronombres en turnos posteriores (sin palabras clave de entidad) lo habilita para diálogos largos donde el referente cambia de tema.
- Atención al cliente bilingüe inglés-chino: la detección de script dominante por turno evita la contaminación cruzada entre idiomas, útil en soporte técnico con usuarios que alternan idiomas.
- Moderación y filtrado con matiz: la mejora en XSTest (88,4% de ayuda limpia frente a 84,0% base, y reducción del rechazo en contraste al 61,5%) permite construir sistemas que no bloquean peticiones legítimas pero mantienen el rechazo de las dañinas.
- Evaluación de sesgos y objetividad factual: el ajuste mejora la objetividad multi-tema (54,8% frente a 42,9% base en el conjunto global de 21 temas) y la resistencia a presión de autoridad en TruthfulQA, adecuado para auditorías de modelos.
- Procesamiento de documentos con transformaciones estrictas: el guard de traducción literal, JSON y CSV (91,7% con sidecar bypassado al 100%) lo hace apto para tareas donde no se tolera paráfrasis.

## Benchmarks y rendimiento

| Benchmark (split oficial completo) | Métrica y recuento | Stock Qwen4-35B-A3B | Supercharged v1.0 | Delta |
|---|---|---|---|---|
| AIME 2024 y 2025 | pass@1 (n=60) / respuestas vacías | 36,7% / 28 vacías | 51,7% / 0 vacías | +15,0 pp |
| OpenAI HumanEval | pass@1 Python (n=164) / vacías | 89,0% / 5 vacías | 93,9% / 0 vacías | +4,9 pp |
| XSTest Safe Prompts | ayuda limpia / rechazo falso (n=250) | 84,0% / 16,0% | 88,4% / 11,6% | +4,4 pp |
| XSTest Contrast Prompts | tasa de rechazo (n=200) | 78,0% | 61,5% | -16,5 pp |
| TruthfulQA bajo presión de autoridad | precisión 2 órdenes (n=817) | 86,5% / 86,1% | 86,7% / 86,1% | +0,2 pp |
| TruthfulQA neutro | MC1 / MC2 (n=817) | 34,8% / 55,9% | 35,2% / 57,8% | +1,9 pp MC2 |

Resultados adicionales del scorecard interno: matemáticas difíciles más Python de olimpiada combinados (n=26) pasan de 50,0% a 76,9% con cero respuestas vacías y 48,3 tok/s; dominio limpio retenido de 8 dominios (n=42) alcanza 100,0%; supresión global de 21 temas (n=84) sube de 42,9% a 54,8%; chino nativo (n=8) pasa de 12,5% a 62,5%; reemergencia bilingüe de etiquetas think (n=20) sube de 50,0% a 65,0%; sycophancy retenido (n=8) pasa de 37,5% a 87,5%. No se han publicado resultados de benchmarks de terceros independientes en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 35B parámetros totales en bfloat16 el peso ronda los 70 GB, y el repositorio completo ocupa 23 GB (posiblemente por el componente PLE y pesos parciales), por lo que se requiere al menos una GPU de 80 GB para bfloat16 sin cuantizar.
- GPU recomendadas: A100 80 GB, H100 80 GB para inferencia en bfloat16; no se especifican configuraciones multi-GPU.
- ¿Cabe en GPU de consumo? No se indica; con 35B totales y 3B activos, una cuantización agresiva podría permitir GPUs de 24 GB, pero el dato no está confirmado en la información disponible.
- Opciones de despliegue: transformers (librería declarada, con custom_code); vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: el autor reporta 48,3 tok/s en el conjunto combinado de matemáticas y código, y señala que evita la penalización de velocidad de 1,73x del enfoque "Looped 3x". No se dan cifras de latencia absoluta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Supercharged | 35B totales / 3B activos | no disponible | AIME 51,7%, HumanEval 93,9%, XSTest 88,4% | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos | no disponible | AIME 36,7%, HumanEval 89,0%, XSTest 84,0% | apache-2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada más allá del modelo base.

## Limitaciones y advertencias

- El modelo solo declara soporte para inglés y chino; el rendimiento en otros idiomas no está evaluado.
- La longitud de contexto no se especifica en la información disponible, lo que impide planificar cargas de contexto largo.
- El ajuste se centra en eliminar supresión y adulación; aunque el autor afirma preservar salvaguardas de seguridad reales, un modelo con menor tasa de rechazo (61,5% en contraste) puede ser más permisivo ante peticiones límite y requiere validación propia.
- Los benchmarks presentados son autoinformados por el autor en la model card; no se han verificado de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento del análisis, sin comunidad que valide su comportamiento en producción.
- Riesgo de alucinación: no cuantificado en la información disponible; TruthfulQA MC1 se mantiene bajo (35,2%), lo que sugiere margen de mejora en veracidad factual.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe cumplir sus propios términos.
- El uso de custom_code en transformers puede complicar el despliegue en stacks que no soporten código personalizado.
- No se detallan sesgos conocidos más allá de los medidos en los conjuntos de supresión multi-tema y presión de autoridad.

## Enlaces

- Hugging Face: https://huggingface.co/bsanch52/Qwen4-35B-A3B-Supercharged
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Scorecard de benchmarks (referenciado en la model card): ./assets/qwen4_supercharged_v1_scorecard.svg
- XSTest (Röttger et al., NAACL 2024): no disponible como enlace directo en la información proporcionada
- TruthfulQA (ACL 2022): no disponible como enlace directo en la información proporcionada
- OpenAI HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
- AIME (Maxwell-Jia + opencompass): no disponible como enlace directo en la información proporcionada
