# mradermacher/Aphelion-Judge-3.8B-GGUF

## Resumen

Aphelion-Judge-3.8B es un modelo de lenguaje especializado en tareas de evaluación automática (LLM-as-a-judge), desarrollado originalmente por el usuario knss12 y cuantizado a formato GGUF por mradermacher. Su propósito principal es la detección de alucinaciones y la verificación de fundamentación (groundedness) en sistemas de generación aumentada por recuperación (RAG), evaluando si las respuestas generadas están respaldadas por el contexto recuperado.

El modelo se construye sobre la arquitectura Phi-3.5, con 3.821.079.648 parámetros totales, lo que lo sitúa en la categoría de modelos compactos aptos para despliegue en hardware de consumo. Incorpora técnicas de razonamiento denominadas "micro-cot" (micro chain-of-thought) y "first-principles", orientadas a producir juicios estructurados y razonados sobre la calidad de respuestas generadas por otros modelos.

Esta ficha cubre específicamente la versión cuantizada GGUF publicada por mradermacher, que ofrece múltiples niveles de cuantización (desde Q2_K hasta f16) para facilitar su ejecución en entornos con recursos limitados mediante llama.cpp y herramientas compatibles. La licencia MIT permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basada en Phi-3.5) |
| Parametros totales | 3.821.079.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones estáticas); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base knss12/Aphelion-Judge-3.8B se construye sobre la arquitectura Phi-3.5, un transformer denso de aproximadamente 3.800 millones de parámetros. La model card del repositorio cuantizado no detalla la composición exacta del dataset de entrenamiento ni el número de tokens utilizados, aunque sí referencia dos conjuntos de datos: wandb/RAGTruth-processed (derivado de RAGTruth, un corpus para evaluación de alucinaciones en RAG) y knss12/aphelion-judge-eval-v1 (un conjunto de evaluación propio).

Las innovaciones técnicas destacadas en las etiquetas del modelo incluyen "micro-cot" (micro chain-of-thought), que sugiere un razonamiento breve y estructurado antes de emitir el juicio, y "first-principles", que apunta a un enfoque de evaluación basado en principios fundamentales de verificación. No se especifica en la información disponible si se aplicaron técnicas de RLHF, DPO u otros métodos de alineación, ni detalles sobre la composición del corpus de entrenamiento más allá de las referencias a RAGTruth.

## Capacidades

- Evaluación de fundamentación (groundedness): determina si una respuesta generada está respaldada por el contexto proporcionado.
- Detección de alucinaciones: identifica afirmaciones no soportadas por las fuentes en pipelines RAG.
- LLM-as-a-judge: actúa como evaluador automático de respuestas de otros modelos.
- Razonamiento micro-cot: produce cadenas de razonamiento breves antes de emitir un veredicto.
- Evaluación basada en primeros principios: aplica criterios estructurados de verificación.
- Formato conversacional: compatible con plantillas de chat de transformers.
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible; el modelo emplea micro-cot según las etiquetas.

## Casos de uso

- Verificación de respuestas en pipelines RAG: el modelo recibe la pregunta, el contexto recuperado y la respuesta generada, y emite un juicio sobre si la respuesta está fundamentada en el contexto. Es adecuado por su entrenamiento específico sobre RAGTruth y su tamaño compacto, que permite ejecutarlo como paso de validación en cada consulta.

- Detección de alucinaciones en producción: integrado como filtro posterior a la generación, marca respuestas con afirmaciones no respaldadas antes de mostrarlas al usuario final. Su licencia MIT y su reducido tamaño facilitan el despliegue en infraestructura propia.

- Evaluación automatizada de calidad de modelos: sirve como juez en procesos de benchmarking interno, puntuando respuestas de modelos candidatos contra un conjunto de referencia. El formato conversacional y la licencia permisiva lo hacen adecuado para pipelines de evaluación continua.

- Auditoría de bases de conocimiento: al procesar pares de contexto y respuesta, permite identificar secciones de documentación que generan respuestas no fundamentadas, ayudando a mejorar la calidad del corpus recuperado.

- Control de calidad en generación de documentación técnica: verifica que las respuestas generadas por asistentes de documentación estén respaldadas por las fuentes citadas, reduciendo el riesgo de afirmaciones inventadas en manuales y guías.

- Filtrado en sistemas de atención al cliente con base de conocimiento: valida que las respuestas del chatbot estén fundamentadas en los artículos de ayuda recuperados antes de enviarlas, mejorando la fiabilidad del servicio.

- Evaluación de resúmenes extractivos y abstractivos: comprueba si un resumen generado contiene información presente en el documento original, detectando extrapolaciones no soportadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye métricas de rendimiento (MMLU, HumanEval, GSM8K ni métricas específicas de detección de alucinaciones) ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB (Q2_K), 2,3-2,5 GB (Q4_K_S / Q4_K_M), 2,9 GB (Q5_K_M), 3,2 GB (Q6_K), 4,2 GB (Q8_0) y 7,7 GB (f16).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para cuantizaciones superiores o mayor throughput.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más de VRAM para cuantizaciones Q4 y superiores; las cuantizaciones Q2_K y Q3 caben en GPUs con 2 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada. Al ser un modelo de 3.800 millones de parámetros, se espera un throughput alto en GPUs modernas, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aphelion-Judge-3.8B | 3.821 M | no disponible | Juez RAG / detección de alucinaciones | MIT | GGUF y safetensors |
| Phi-3.5-mini-instruct | 3.800 M | 128K (según model card de Microsoft) | Propósito general | MIT | safetensors, GGUF |
| Llama-3.2-3B-Instruct | 3.210 M | 128K (según model card de Meta) | Propósito general | Llama 3.2 Community License | safetensors, GGUF |
| Qwen2.5-3B-Instruct | 3.090 M | 32K (según model card de Qwen) | Propósito general | Apache 2.0 | safetensors, GGUF |

La comparativa con modelos de propósito general es aproximada: Aphelion-Judge está especializado en evaluación de fundamentación, por lo que su rendimiento en tareas generales no es directamente comparable. No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas especializadas en detección de alucinaciones.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre RAGTruth y un conjunto de evaluación propio, puede heredar sesgos de esos corpus.
- Riesgo de alucinación: el modelo es un evaluador, pero puede emitir juicios incorrectos, especialmente en dominios no representados en su entrenamiento o con contextos ambiguos.
- Limitaciones de idioma: soporta únicamente inglés según la model card; su uso en castellano u otros idiomas no está validado.
- Limitaciones de contexto: la longitud máxima de contexto no está documentada en la información disponible, lo que dificulta planificar su uso con documentos largos.
- Restricciones de licencia: la licencia MIT permite uso comercial, modificación y redistribución sin restricciones significativas, pero se recomienda verificar la licencia del modelo base original.
- Caveat para producción: al ser una cuantización estática, las versiones Q2_K y Q3 pueden degradar la calidad de los juicios; se recomienda Q4_K_M o superior para uso en producción.
- No se han publicado métricas de calibración ni de acuerdo inter-evaluador, lo que limita la confianza en sus veredictos sin validación adicional.

## Enlaces

- Repositorio Hugging Face (cuantización GGUF): https://huggingface.co/mradermacher/Aphelion-Judge-3.8B-GGUF
- Modelo base: https://huggingface.co/knss12/Aphelion-Judge-3.8B
- Página de descargas del cuantizador: https://hf.tst.eu/model#Aphelion-Judge-3.8B-GGUF
- Dataset RAGTruth-processed: https://huggingface.co/datasets/wandb/RAGTruth-processed
- Dataset de evaluación: https://huggingface.co/datasets/knss12/aphelion-judge-eval-v1
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
