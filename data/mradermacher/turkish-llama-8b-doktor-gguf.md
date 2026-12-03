# mradermacher/Turkish-Llama-8b-Doktor-GGUF

## Resumen

Turkish-Llama-8b-Doktor-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo kayrab/Turkish-Llama-8b-Doktor, un ajuste fino de Llama 3 de 8 mil millones de parámetros especializado en dominio médico y en idioma turco. El trabajo de cuantización lo firma mradermacher, un conocido publicador de versiones GGUF de modelos open source, y permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo base se entrenó mediante fine-tuning con Unsloth sobre el dataset kayrab/patient-doctor-qa-tr-297929, compuesto por pares de pregunta-respuesta entre pacientes y médicos en turco. La tarea declarada es question-answering conversacional en el ámbito sanitario, lo que lo hace útil para prototipos de asistentes clínicos, triaje informativo o generación de respuestas a consultas médicas frecuentes en turco.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo de 8B con licencia Llama 3, un dominio vertical sanitario y un idioma de bajos recursos como el turco. Las cuantizaciones disponibles abarcan desde Q2_K (3,3 GB) hasta f16 (16,2 GB), lo que permite desplegarlo desde portátiles modestos hasta estaciones de trabajo con GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3), ajuste fino supervisado con Unsloth |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3, sin confirmar) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Turco (tr) |
| Licencia | Llama 3 (license: other, license_name: llama3) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un Llama 3 de 8B parámetros con arquitectura transformer decoder-only estándar. El ajuste fino se realizó con Unsloth, una librería de entrenamiento optimizada que reduce el consumo de memoria y acelera el fine-tuning mediante kernels personalizados y técnicas de ahorro de VRAM. El dataset utilizado, kayrab/patient-doctor-qa-tr-297929, contiene diálogos de pregunta-respuesta médicos en turco, lo que orienta el modelo hacia la generación de respuestas conversacionales en ese dominio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron etapas de RLHF o DPO posteriores al fine-tuning supervisado. Tampoco se documentan innovaciones técnicas adicionales más allá del uso de Unsloth. Esta ficha describe exclusivamente el paquete de cuantizaciones GGUF generado por mradermacher a partir del modelo base, sin modificaciones adicionales en los pesos más allá de la propia cuantización.

## Capacidades

- Generación de texto conversacional en turco, orientada a preguntas y respuestas.
- Respuesta a consultas de índole médica dentro del dominio del dataset de entrenamiento.
- Mantenimiento de diálogos multi-turno (pipeline declarado: question-answering, tag conversational).
- Formato compatible con endpoints de Hugging Face (tag endpoints_compatible).
- Capacidad de razonamiento general limitada al conocimiento heredado de Llama 3 y al ajuste específico.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso.
- No se documenta soporte de visión, audio ni modo de razonamiento extendido (thinking mode).
- Capacidades multilingües: únicamente se declara turco; el comportamiento en otros idiomas no está garantizado.

## Casos de uso

- Asistente de triaje informativo en turco: el modelo puede gestionar conversaciones multi-turno con pacientes que describen síntomas y generar respuestas orientativas, siempre bajo supervisión médica y con avisos legales claros.
- Generación de FAQ sanitarias: a partir de un corpus de preguntas frecuentes, el modelo puede redactar respuestas en turco para portales de salud, clínicas o aseguradoras.
- Prototipado de chatbots clínicos: gracias a las cuantizaciones Q4_K_M (5,0 GB), es posible desplegar un prototipo funcional en una GPU de consumo para validar flujos conversacionales antes de invertir en infraestructura mayor.
- Investigación en NLP médico de bajos recursos: sirve como baseline para experimentos de fine-tuning adicional, evaluación de sesgos o comparación con otros modelos en turco.
- Soporte a la formación de personal sanitario: puede emplearse para simular diálogos paciente-médico en entornos de entrenamiento, con revisión humana obligatoria.
- Traducción asistida de consultas médicas: aunque no está entrenado para traducción, puede ayudar a reformular preguntas de pacientes en turco hacia un registro más clínico, siempre con validación profesional.
- Despliegue en entornos con recursos limitados: las versiones Q2_K y Q3_K permiten ejecución en CPU o GPUs con poca VRAM para pruebas internas o demos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: Q2_K ~3,3 GB; Q3_K_S ~3,8 GB; Q3_K_M ~4,1 GB; Q3_K_L ~4,4 GB; IQ4_XS ~4,6 GB; Q4_K_S ~4,8 GB; Q4_K_M ~5,0 GB; Q5_K_S ~5,7 GB; Q5_K_M ~5,8 GB; Q6_K ~6,7 GB; Q8_0 ~8,6 GB; f16 ~16,2 GB (más overhead de contexto).
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M y Q5_K_M; RTX 4090 para Q8_0 o f16 con contexto amplio; A100/H100 para despliegues concurrentes con vLLM o TGI (aunque el formato GGUF está más orientado a llama.cpp).
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más usando Q4_K_M o inferiores; las versiones Q2_K y Q3_K pueden ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. Para el modelo base en safetensors se puede usar transformers, vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Turkish-Llama-8b-Doktor (este) | 8B | no disponible | Médico, turco | Llama 3 | GGUF y safetensors en HF |
| Llama 3 8B Instruct | 8B | 8K (estándar Llama 3) | Generalista, multilingüe | Llama 3 | Amplia, múltiples formatos |
| Turkish-Llama-8b (base) | 8B | no disponible | Turco generalista | Llama 3 | HF |
| Modelos médicos en inglés (p. ej. Meditron, BioMistral) | 7B-8B | variable | Médico, inglés | variable | HF |

La comparación directa con modelos médicos en otros idiomas es limitada porque el ajuste está restringido al turco. Frente a Llama 3 8B Instruct, este modelo pierde generalidad pero gana especialización en dominio y idioma. No se dispone de benchmarks comparativos publicados.

## Limitaciones y advertencias

- Riesgo elevado de alucinación en un dominio sensible como la medicina: las respuestas deben validarse siempre por profesionales sanitarios.
- Sesgos potenciales derivados del dataset patient-doctor-qa-tr-297929, cuya composición y calidad no están documentadas.
- Limitación idiomática: solo se declara turco; el rendimiento en castellano u otros idiomas no está garantizado.
- Licencia Llama 3: uso comercial permitido con condiciones (atribución, política de uso aceptable), pero requiere revisión legal antes de producción.
- No se documenta contexto máximo; asumir el de Llama 3 8B (8K) salvo confirmación, lo que limita conversaciones muy largas.
- No hay soporte documentado de tool calling ni agentes, lo que restringe su integración en pipelines automatizados complejos.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan la calidad; para uso médico se recomienda Q4_K_M o superior.
- El repositorio tiene 71,8 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.
- No hay garantía de actualización ni mantenimiento del modelo base por parte del autor original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Turkish-Llama-8b-Doktor-GGUF
- Modelo base: https://huggingface.co/kayrab/Turkish-Llama-8b-Doktor
- Dataset: https://huggingface.co/datasets/kayrab/patient-doctor-qa-tr-297929
- Página de descargas del autor: https://hf.tst.eu/model#Turkish-Llama-8b-Doktor-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
