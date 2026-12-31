# Gianloko/apex-coder-1.5b-v2

## Resumen

ApexCoder-1.5B v2 es un modelo de lenguaje especializado en generación de código Apex y desarrollo Salesforce (LWC, SOQL), desarrollado por Gianloko. Se trata de un ajuste fino (fine-tuning) del modelo base Qwen2 de 1.500 millones de parámetros, entrenado en dos fases: SFT sobre un subconjunto limpio de 3.565 filas (tras eliminar 1.643 respuestas inválidas) y DPO sobre 580 pares de respuestas mejores frente a peores.

El modelo resuelve un nicho concreto: la generación de código Apex válido y de calidad, un lenguaje propietario de Salesforce con poca representación en los corpus de entrenamiento generalistas. La versión v2 reporta una tasa de Apex válido del 100% frente al 93,8% de la v1 en un conjunto de evaluación de 32 prompts, con una puntuación de calidad estática de 9,61 (frente a 8,62) y una perplejidad de referencia de 1,854 (frente a 2,399).

Su relevancia actual reside en que ofrece una alternativa ligera y de licencia Apache 2.0 para asistentes de código específicos de Salesforce, desplegable en hardware modesto gracias a sus 1.543.714.304 parámetros totales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parámetros totales | 1.543.714.304 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 3,1 GB |
| Modelo base | Gianloko/apex-coder-1.5b |
| Dataset de entrenamiento | Gianloko/apex-coder-training-data |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer decoder-only con 1.543.714.304 parámetros. No se dispone de información detallada en la model card sobre el número de capas, dimensiones de atención, número de cabezas ni longitud de contexto nativa.

El entrenamiento se realizó en dos etapas sobre el modelo base Gianloko/apex-coder-1.5b. La primera etapa consistió en SFT (supervised fine-tuning) sobre un subconjunto limpio de 3.565 filas, tras eliminar 1.643 respuestas inválidas del dataset original. La segunda etapa aplicó DPO (Direct Preference Optimization) sobre 580 pares de respuestas mejores frente a peores. El proceso se llevó a cabo con la herramienta Unsloth, según las etiquetas de la model card. No se especifican el número total de tokens de entrenamiento, la composición detallada del dataset ni técnicas adicionales como RLHF o decodificación especulativa.

La evaluación reportada emplea un heurístico de expresiones regulares y emparejamiento de llaves (`apex_quality.py`), no un compilador real, lo que constituye una limitación metodológica relevante a la hora de interpretar los resultados.

## Capacidades

- Generación de código Apex para Salesforce, incluyendo clases, triggers y controladores.
- Generación de componentes LWC (Lightning Web Components) y consultas SOQL.
- Razonamiento sobre código y resolución de problemas de programación en el dominio Salesforce.
- Conversación multi-turno (etiqueta `conversational` en el pipeline).
- Ajuste mediante DPO para favorecer respuestas de mayor calidad frente a alternativas peores.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponible.

## Casos de uso

- Asistente de código Apex en el IDE: el modelo puede generar clases, triggers y controladores Apex a partir de descripciones en lenguaje natural, aprovechando su ajuste específico en el dominio Salesforce para producir código sintácticamente válido.
- Generación de consultas SOQL: el modelo puede traducir requisitos de negocio a consultas SOQL correctas, útil en herramientas de análisis de datos sobre orgs de Salesforce.
- Desarrollo de componentes LWC: puede generar el esqueleto de componentes Lightning Web Components (HTML, JS y metadatos) para acelerar el desarrollo de interfaces en Salesforce.
- Revisión y corrección de código Apex: gracias al entrenamiento con DPO, el modelo tiende a preferir respuestas de mayor calidad, lo que lo hace adecuado para tareas de sugerencia de correcciones o refactorización.
- Documentación técnica de código Salesforce: puede generar comentarios y documentación a partir de fragmentos de código Apex o LWC.
- Prototipado rápido en entornos de desarrollo Salesforce: al ser un modelo de 1,5B parámetros con licencia Apache 2.0, puede desplegarse localmente para asistir en tareas de prototipado sin depender de APIs externas.
- Evaluación de código generado en pipelines internos: puede integrarse como generador de candidatos en un flujo de CI/CD para código Salesforce, con validación posterior mediante compilador o linter.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluación sobre un conjunto de 32 prompts held-out, comparando v1 y v2. Las métricas provienen de un heurístico de expresiones regulares y emparejamiento de llaves (`apex_quality.py`), no de un compilador.

| Métrica (held-out, 32 prompts) | v1 | v2 |
|---|---|---|
| Tasa de Apex válido | 93,8% | 100,0% |
| Puntuación de calidad estática | 8,62 | 9,61 |
| Perplejidad de referencia | 2,399 | 1,854 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 1.543.714.304 parámetros, en FP16 se estiman aproximadamente 3,1 GB de pesos; en cuantización de 8 bits, alrededor de 1,5 GB; en 4 bits, alrededor de 0,8 GB (estimaciones basadas en el tamaño de parámetros, no en datos oficiales).
- GPU recomendadas: no disponible. Por tamaño, el modelo es compatible con GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, así como con GPU de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM en cuantizaciones bajas.
- Opciones de despliegue: no se especifican en la model card. Al ser un modelo Qwen2 en safetensors, es compatible con frameworks estándar como vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card únicamente compara la versión v2 con la v1 del mismo modelo. Como referencia de categoría, el modelo base Qwen2 de 1,5B parámetros es un transformer decoder-only de tamaño similar, pero no se aportan datos de rendimiento comparativo en esta ficha.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ApexCoder-1.5B v2 | 1.543.714.304 | no disponible | Apache 2.0 | Hugging Face |
| ApexCoder-1.5B v1 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen2-1.5B (base) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La evaluación de calidad se basa en un heurístico de expresiones regulares y emparejamiento de llaves, no en un compilador de Apex, por lo que la tasa de "Apex válido" del 100% no garantiza que el código compile ni sea semánticamente correcto.
- El conjunto de evaluación es muy reducido (32 prompts), lo que limita la significación estadística de los resultados.
- Riesgo de alucinación en APIs, nombres de clases y métodos específicos de Salesforce no presentes en el dataset de entrenamiento.
- No se especifican los idiomas soportados; el entrenamiento parece centrado en código y probablemente en inglés, pero no hay confirmación.
- No se dispone de información sobre sesgos conocidos.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen2 y del dataset de entrenamiento.
- El modelo no ha sido validado con un compilador real de Apex, por lo que en producción se recomienda validar el código generado antes de su despliegue.
- El tamaño reducido (1,5B parámetros) implica menor capacidad de razonamiento complejo frente a modelos de mayor escala.

## Enlaces

- Hugging Face: https://huggingface.co/Gianloko/apex-coder-1.5b-v2
- Modelo base: https://huggingface.co/Gianloko/apex-coder-1.5b
- Dataset de entrenamiento: https://huggingface.co/datasets/Gianloko/apex-coder-training-data
