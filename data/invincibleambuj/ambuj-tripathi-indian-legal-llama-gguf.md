# invincibleambuj/Ambuj-Tripathi-Indian-Legal-Llama-GGUF

## Resumen

Ambuj-Tripathi Indian Legal Llama GGUF es una adaptacion de Llama 3.2 1B Instruct afinada con QLoRA de 4 bits sobre 14.543 pares de preguntas y respuestas de derecho indio (Constitucion, IPC y CrPC) y distribuida en formato GGUF con cuantizacion Q4_K_M. La desarrolla Ambuj Kumar Tripathi como prueba de concepto educativa de la version 0.1 Alpha, con el objetivo de validar el pipeline completo QLoRA a GGUF sobre infraestructura gratuita y permitir inferencia local en CPU sin GPU.

El modelo cuenta con 1.235.814.432 parametros (aproximadamente 1,24 mil millones) y hereda la arquitectura transformer densa de Llama 3.2 1B, con una ventana de contexto no documentada en la informacion disponible. Su relevancia actual es limitada pero ilustrativa: demuestra como adaptar un modelo pequeno a un dominio juridico concreto con recursos minimos y como empaquetarlo para herramientas de escritorio como LM Studio o Jan.

Conviene subrayar que el propio autor advierte de que el entrenamiento se detuvo a los 100 pasos (alrededor del 5,5 % del dataset y menos de una epoca), por lo que el modelo presenta underfitting y alucinaciones factuales en numeros de articulo y seccion. Es un artefacto de investigacion, no una herramienta juridica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.2 1B, base unsloth/llama-3.2-1b-instruct) |
| Parametros totales | 1.235.814.432 (aproximadamente 1,24 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); la model card no documenta otras variantes publicadas |
| Idiomas soportados | Ingles (en); ejemplos de la model card incluyen consultas en hindi romanizado (hinglish) para IPC 302 |
| Licencia | Llama 3.2 Community License (license: llama3.2) |
| Formato de pesos | GGUF (archivo llama-3.2-1b-instruct.Q4_K_M.gguf, aproximadamente 808 MB) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/llama-3.2-1b-instruct`, un transformer denso de 1,24 B de parametros. Sobre esa base se aplico un ajuste fino supervisado con QLoRA: cuantizacion de 4 bits del modelo base mas adaptadores LoRA de bajo rango. El dataset de entrenamiento consta de 14.543 ejemplos de pares pregunta-respuesta en tres bloques: preguntas sobre la Constitucion india, el Indian Penal Code (IPC) y el Criminal Procedure Code (CrPC). Los datos proceden, segun el autor, de recursos publicos de aprendizaje juridico y de un dataset de Kaggle usado con fines no comerciales.

La innovacion tecnica principal no es arquitectonica, sino de flujo de trabajo: se valida la cadena completa QLoRA a GGUF sobre infraestructura de coste cero. El entrenamiento se limito a 100 pasos, lo que equivale a unos 800 de los 14.543 ejemplos vistos (menos de una epoca), y la model card incluye un plan de reentrenamiento hasta aproximadamente 1.820 pasos en GPU de Kaggle. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El repositorio incluye ademas `model.yaml` (autoconfiguracion para LM Studio) y `Must-Final-Fixed.preset.json` (preset manual con system prompt, temperatura y penalizacion de repeticion).

## Capacidades

- Generacion de texto conversacional orientada al dominio juridico indio, con bloqueo de consultas fuera de dominio (el modelo responde que solo atiende preguntas legales indias).
- Comprension del formato de consulta sobre IPC, CrPC y Constitucion india, y del tono y estructura propios del discurso juridico indio.
- Capacidad multilingue limitada: idioma declarado en ingles, con algun ejemplo en la model card de consulta en hindi romanizado ("IPC 302 kya hai?").
- Inferencia local en CPU mediante llama.cpp y herramientas compatibles con GGUF (LM Studio, Jan), sin necesidad de GPU.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni modo de razonamiento extendido. El pipeline de Hugging Face figura como no disponible y los tags incluyen `endpoints_compatible` y `conversational`, pero no se acreditan capacidades adicionales.

## Casos de uso

- Experimentacion educativa con QLoRA y GGUF: permite a estudiantes reproducir un ajuste fino de dominio completo, desde el dataset hasta la cuantizacion y la ejecucion en local, con coste practicamente nulo.
- Evaluacion comparativa de cuantizacion Q4_K_M: sirve para medir la perdida de calidad de un modelo de 1,24 B al pasar de pesos completos a GGUF de 4 bits en tareas de recuperacion de terminologia juridica.
- Prototipado de asistentes de estudio del derecho indio: aunque no es fiable para casos reales, puede usarse en demos academicas de preguntas sobre IPC o CrPC con revision humana obligatoria de las respuestas.
- Pruebas de bloqueo de dominio (guardrails): el comportamiento de rechazo ante preguntas no juridicas lo convierte en un banco de pruebas para evaluar filtros tematicos en asistentes verticales.
- Despliegue de demostraciones offline en portatiles sin GPU: los 808 MB del GGUF permiten ejecutar el modelo en equipos de 4-8 GB de RAM en aulas o talleres sin acceso a internet.
- Integracion en pipelines RAG de bajo coste como generador de respuestas con recuperacion externa, escenario que el propio autor propone para versiones de produccion con capacidades agenticas y MCP.
- Evaluacion de system prompts y presets en LM Studio o Jan: el repositorio incluye configuracion automatica y un preset de respaldo, util para probar tecnicas de prompt systems estrictos con temperatura baja.
- Base para ajustes posteriores de dominio: los adaptadores LoRA y el dataset sirven como punto de partida para un reentrenamiento completo de una epoca sobre GPU de Kaggle, segun la hoja de ruta del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-1,5 GB con cuantizacion Q4_K_M (archivo de 808 MB mas overhead de contexto y KV cache). El requisito practico es de unos 2 GB de RAM en CPU.
- GPU recomendadas: no se documentan requisitos de GPU porque el modelo se disena para CPU. Cualquier GPU consumer con 2-4 GB de VRAM (por ejemplo, integradas o GTX/RTX de gama de entrada) es suficiente en la practica.
- Compatibilidad con GPU consumer: si, cabe en practicamente cualquier GPU consumer actual y tambien en CPU sin acelerador.
- Opciones de despliegue: llama.cpp, LM Studio (recomendado por el autor gracias a `model.yaml`), Jan (con `Must-Final-Fixed.preset.json`) y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints, aunque no hay documentacion adicional.
- Latencia y throughput estimados: no disponible. La model card no publica cifras de tokens por segundo ni de latencia por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| Ambuj-Tripathi Indian Legal Llama GGUF | 1,24 B | No disponible | Ajuste legal indio (QLoRA, 100 pasos) | Llama 3.2 Community License | GGUF Q4_K_M publicado |
| Llama 3.2 1B Instruct (modelo base) | 1,24 B | No disponible en esta ficha | Proposito general instruct | Llama 3.2 Community License | Pesos oficiales en safetensors y GGUF |
| Llama 3.2 3B Instruct | 3,2 B (aproximadamente) | No disponible en esta ficha | Proposito general instruct | Llama 3.2 Community License | Pesos oficiales |
| Qwen2.5 1.5B Instruct | 1,5 B (aproximadamente) | No disponible en esta ficha | Proposito general instruct | Apache 2.0 | Pesos oficiales y GGUF comunitarios |

La comparativa se apoya solo en el conocimiento publico general de estos modelos; la informacion suministrada no incluye datos de rendimiento comparativos. La diferencia clave frente al base es la especializacion de dominio y el bloqueo de consultas no legales; la diferencia frente a modelos mas grandes es el menor coste de inferencia y la mayor tendencia a errores factuales.

## Limitaciones y advertencias

- Underfitting severo: el entrenamiento se detuvo a los 100 pasos, con unos 800 de los 14.543 ejemplos vistos (aproximadamente el 5,5 % del dataset y menos de una epoca).
- Alucinacion factual: el propio autor advierte de que los numeros de articulo y seccion pueden ser incorrectos. No debe usarse para investigacion juridica real ni para casos judiciales.
- Sin valoraciones de benchmarks ni evaluacion independiente de calidad de las respuestas.
- Ocasionales artefactos de atribucion: el modelo puede referirse a otros creadores por sesgos heredados de los datos de entrenamiento; la atribucion correcta es Ambuj Kumar Tripathi.
- Artefactos de formato: la model card advierte de que pueden aparecer tokens especiales sin procesar en algunos runtimes GGUF.
- Sesgos y dominio: el dataset es exclusivamente indio y en ingles; no se ha evaluado el comportamiento en otros sistemas juridicos ni el sesgo de los datos de origen.
- Restricciones de licencia: la Llama 3.2 Community License impone sus terminos de uso, politica de uso aceptable y requisitos de atribucion; el autor limita adicionalmente el uso a fines educativos, de investigacion y de desarrollo de habilidades, y declara que no es un producto legal comercial.
- Caveat de produccion: el modelo no debe desplegarse en un servicio juridico sin supervision humana, sin RAG con fuentes verificadas y sin un prompt system estricto y temperatura baja, segun recomienda el propio autor.
- Ventana de contexto: no disponible en la documentacion, lo que limita el diseno de conversaciones largas o de procesamiento de documentos extensos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/invincibleambuj/Ambuj-Tripathi-Indian-Legal-Llama-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/invincibleambuj
- Portfolio del creador: https://ambuj-ai-portfolio.vercel.app/
- Repositorio GitHub del autor: https://github.com/Ambuj123-lab/agentic-rag-financial-parser
- Demo Indian Legal AI Expert (RAG): https://indian-legal-ai-expert.onrender.com
- Demo Agentic Financial Intelligence Parser (RAG): https://agentic-rag-financial-parser.onrender.com
- LM Studio: https://lmstudio.ai/
