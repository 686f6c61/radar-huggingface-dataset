# axom-ai/AxomAI-Sarkar

## Resumen

AxomAI-Sarkar es un modelo de lenguaje de 630 millones de parámetros desarrollado por axom-ai, un proyecto orientado a la creación de IA soberana para el estado de Assam (India). Se trata de un ajuste fino (fine-tuning) del modelo base Qwen/Qwen2.5-0.5B-Instruct, especializado en dominio cívico y administrativo: servicios gubernamentales de Assam, el programa Sewa Setu, la misión Basundhara y el sistema ARTPS (Assam Right to Public Services). El modelo se distribuye en formato GGUF y está pensado para su despliegue con llama.cpp u Ollama en entornos de recursos limitados.

El modelo aborda un problema concreto: la falta de asistentes conversacionales que comprendan el contexto administrativo y lingüístico de Assam, incluyendo el asamés (as) y el bodo (brx), además del inglés y el hindi. Su tamaño reducido (0,63 mil millones de parámetros) lo hace apto para inferencia en CPU o GPUs de consumo, lo que encaja con despliegues en administraciones públicas con infraestructura modesta.

Es relevante en el contexto de los proyectos de "IA soberana" regionales, donde administraciones subnacionales buscan modelos adaptados a su lengua y trámites. El acceso está restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 630.167.424 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2.5-0.5B soporta hasta 32.768 tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | GGUF (variantes concretas no especificadas en la informacion disponible) |
| Idiomas soportados | as (asames), en (ingles), hi (hindi); tag adicional brx (bodo) |
| Licencia | other (terminos personalizados; acceso gated) |
| Formato de pesos | GGUF (libreria gguf, llama.cpp/Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only con atención de múltiples cabezas, RoPE y normalización RMSNorm, al que se ha aplicado un ajuste fino supervisado (SFT) sobre corpus específicos del dominio. Los datasets referenciados en la model card son `axom-ai/axomai-sarkar-assam-gov-dataset` y `axom-ai/axomai-assamese-sft-corpus`, orientados a contenido gubernamental de Assam y a corpus conversacional en asamés respectivamente. No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron etapas de RLHF o DPO.

La innovación principal no es arquitectónica sino de dominio y despliegue: un modelo pequeño, cuantizado a GGUF y optimizado para RAG sobre trámites y servicios públicos de Assam, con soporte para lenguas de la región nororiental de India. El tag `rag` sugiere que el modelo está pensado para integrarse en pipelines de recuperación aumentada, más que para conocimiento factual cerrado.

## Capacidades

- Generación de texto conversacional multi-turno en asamés, inglés e hindi.
- Respuesta sobre servicios y trámites del gobierno de Assam (Sewa Setu, Mission Basundhara, ARTPS).
- Soporte de recuperación aumentada (RAG): etiquetado explícitamente para integrarse con bases de conocimiento externas.
- Comprensión de asamés (as) y presencia de etiqueta para bodo (brx) en los metadatos del repositorio.
- Despliegue ligero vía llama.cpp y Ollama gracias al formato GGUF.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Atención ciudadana sobre trámites: el modelo puede responder preguntas sobre solicitudes de Sewa Setu o ARTPS, apoyándose en RAG para recuperar los procedimientos vigentes y evitando depender de conocimiento memorizado.
- Asistente de ventanilla en asamés: conversación multi-turno en lengua local para guiar al ciudadano en la presentación de documentos, adecuado por su soporte nativo del asamés y su bajo coste de inferencia.
- Portal web de servicios con RAG: integración en un backend que combine el modelo con una base vectorial de normativa y formularios, desplegado con Ollama en servidores modestos.
- Traducción asistida de comunicados administrativos: borradores de avisos oficiales del asamés al inglés y viceversa, con revisión humana posterior.
- Despliegue en infraestructura pública de bajos recursos: al caber en CPU o en GPUs de consumo, permite ejecutar el asistente en dependencias sin clústeres dedicados.
- Prototipado rápido de asistentes regionales: base para experimentos de IA soberana en lenguas del noreste de India, con posibilidad de seguir ajustando sobre el checkpoint.
- Formación y demostraciones: entorno de bajo coste para mostrar capacidades de IA cívica en asamés a equipos técnicos y responsables públicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 0,63 mil millones de parámetros, una cuantización Q4 ronda los 0,4-0,5 GB de pesos; Q8 en torno a 0,7 GB; FP16 aproximadamente 1,3 GB. Estas cifras son estimaciones por tamaño y no proceden de la model card.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 lo ejecutan con holgura.
- GPU de consumo: sí, cabe en prácticamente cualquier GPU consumer moderna e incluso en iGPU con memoria compartida suficiente.
- CPU: viable en inferencia por CPU con llama.cpp, dado el reducido número de parámetros.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta explícita en el repositorio), y servidores compatibles con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| AxomAI-Sarkar | 630 M | no disponible | as, en, hi | other (gated) | GGUF |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens | multilingue (incluye en, hi) | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-1.5B-Instruct | 1.540 M | 32.768 tokens | multilingue | Apache 2.0 | safetensors, GGUF |
| Gemma 2 2B | 2.600 M | 8.192 tokens | multilingue | Gemma Terms | safetensors, GGUF |

AxomAI-Sarkar se diferencia del Qwen2.5-0.5B-Instruct original por su especialización en dominio cívico de Assam y por el soporte declarado de asamés y bodo, a costa de una licencia restrictiva y acceso condicionado. Frente a modelos de mayor tamaño como Qwen2.5-1.5B o Gemma 2 2B, pierde capacidad general pero gana en adecuación al dominio y en requisitos de hardware. No se dispone de comparaciones de rendimiento medidas.

## Limitaciones y advertencias

- Sesgos: al estar entrenado sobre corpus gubernamental y conversacional de Assam, puede reflejar sesgos lingüísticos y administrativos de esas fuentes; no se documentan evaluaciones de sesgo.
- Alucinación: con 630 M de parámetros y un ajuste de dominio, el riesgo de inventar procedimientos, plazos o requisitos legales es alto; el uso con RAG y verificación humana es imprescindible en contextos administrativos.
- Contexto e idioma: la longitud de contexto efectiva no está documentada; el soporte de bodo aparece solo como etiqueta y no está confirmado funcionalmente.
- Licencia: licencia "other" con acceso gated; es necesario revisar los términos antes de cualquier uso comercial o institucional, ya que no se garantiza permiso de redistribución.
- Producción: sin benchmarks publicados, sin datos de latencia y con 0 descargas registradas en el momento de la consulta; conviene tratarlo como modelo experimental y validarlo antes de desplegarlo.
- Dependencia del modelo base: hereda las limitaciones de Qwen2.5-0.5B-Instruct en razonamiento complejo, matemáticas y código.

## Enlaces

- Hugging Face: https://huggingface.co/axom-ai/AxomAI-Sarkar
- Dataset de dominio: https://huggingface.co/datasets/axom-ai/axomai-sarkar-assam-gov-dataset
- Corpus SFT en asamés: https://huggingface.co/datasets/axom-ai/axomai-assamese-sft-corpus
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Organización: https://huggingface.co/axom-ai
