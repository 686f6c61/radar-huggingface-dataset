# medievalo/Llama-3.2-3B-Clinical-CAC-Extractor

## Resumen

Llama-3.2-3B-Clinical-CAC-Extractor es un ajuste fino del modelo instructivo Llama-3.2-3B-Instruct de Meta, especializado en codificación clínica asistida por ordenador (Computer-Assisted Coding, CAC). Lo desarrolla el usuario medievalo y resuelve un problema muy concreto: transformar notas clínicas en texto libre en JSON estrictamente parseable con diagnósticos mapeados a categorías ICD-10-CM de tres caracteres, evidencias textuales literales (evidence spans) y procedimientos en inglés llano para su posterior mapeo a CPT/HCPCS.

El modelo parte de una arquitectura transformer decoder-only de 3.212.749.824 parámetros y se ha adaptado mediante QLoRA sobre un corpus de 3.813 notas clínicas de entrenamiento, 350 de validación y 150 de test, ancladas a la terminología CMS FY2026 ICD-10-CM. La relevancia actual reside en que ofrece una salida estructurada y verificable (cada diagnóstico va acompañado de una cita literal de la nota) en un tamaño que cabe en GPU de consumo, lo que facilita prototipar flujos de codificación médica sin depender de APIs externas.

Es importante subrayar que se trata de un modelo de investigación y prototipado, no certificado para facturación clínica autónoma ni para toma de decisiones médicas, y que solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino QLoRA fusionado en pesos FP16 |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama-3.2-3B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | safetensors FP16 y GGUF (según tags del repositorio); niveles GGUF concretos no disponibles |
| Idiomas soportados | en (inglés) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3.2, inicializado desde meta-llama/Llama-3.2-3B-Instruct. El ajuste se realizó con QLoRA con rango r=16, lora_alpha=32, lora_dropout=0.05 y target_modules="all-linear", y posteriormente los adaptadores se fusionaron en pesos FP16 independientes mediante merge_and_unload(), de modo que el repositorio contiene un modelo completo y no un adaptador PEFT.

El dataset de entrenamiento (medievalo/clinical-cac-icd10-extraction) consta de 3.813 notas clínicas de entrenamiento, 350 de validación y 150 de test, con anotaciones ancladas a la terminología CMS FY2026 ICD-10-CM. La tarea entrenada es de extracción estructurada: el modelo aprende a emitir JSON con diagnósticos (categoría ICD-10-CM de tres caracteres, descripción, cita literal y estado de aserción clínica: confirmed, historical o ruled_out) y procedimientos con sus citas literales. No se documentan en la información disponible detalles sobre volumen total de tokens, composición lingüística del corpus ni uso de RLHF/DPO adicional.

## Capacidades

- Generación de JSON estricto y parseable a partir de notas clínicas en texto libre.
- Extracción de diagnósticos mapeados a categorías ICD-10-CM de tres caracteres con descripción asociada.
- Clasificación de aserciones clínicas por estado: confirmed, historical y ruled_out.
- Grounding mediante evidence_span: cada diagnóstico y procedimiento incluye una cita literal extraída de la nota de origen.
- Extracción de procedimientos y pruebas diagnósticas en inglés llano, pensada para un mapeo posterior a CPT/HCPCS mediante búsqueda vectorial modular.
- Formato conversacional con plantilla de chat (apply_chat_template) y mensaje de sistema específico de codificación clínica.
- Capacidades generales heredadas de Llama-3.2-3B-Instruct (generación de texto, razonamiento básico, código), aunque no están validadas en esta ficha.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking explícito: no disponible.

## Casos de uso

- Prototipado de flujos de codificación asistida: dado un conjunto de notas de alta hospitalaria, el modelo genera JSON con diagnósticos ICD-10-CM y evidencias literales que un codificador humano puede revisar y aprobar. Es adecuado porque la salida está diseñada para ser parseable y auditable.
- Auditoría de documentación clínica: comparar los evidence_span devueltos con la nota original permite detectar diagnósticos sin respaldo textual o mal codificados antes de la facturación.
- Precodificación en pipelines ETL sanitarios: integrar el modelo como paso previo a un motor de reglas o a un buscador vectorial de CPT/HCPCS, usando los procedimientos en inglés llano como consulta.
- Investigación en NLP clínico: el dataset de 150 notas de test y la terminología CMS FY2026 permiten reproducir experimentos de extracción de entidades y normalización a ICD-10-CM en entornos controlados.
- Generación de borradores de resúmenes estructurados para revisión por codificadores certificados, reduciendo el tiempo de lectura inicial de notas largas.
- Clasificación de estado de diagnóstico (confirmed/historical/ruled_out) en estudios retrospectivos, por ejemplo para excluir diagnósticos descartados en cohortes de investigación.
- Despliegue local en entornos con requisitos de privacidad: al ser un modelo de 3B con pesos abiertos, puede ejecutarse on-premise sin enviar datos de pacientes a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 6,4 GB solo para pesos (3,21B parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para inferencia cómoda.
- VRAM estimada en cuantización GGUF de 4 bits: del orden de 2 a 3 GB para pesos, más overhead; cabe en GPUs de consumo con 6-8 GB.
- GPU recomendadas: NVIDIA RTX 4090, RTX 3090, A100 o H100 para FP16 con throughput alto; RTX 3060/4060 Ti o superiores para cuantizaciones GGUF.
- Cabe en GPU de consumo: sí, especialmente en GGUF 4-bit; en FP16 requiere al menos 8 GB de VRAM.
- Opciones de despliegue: transformers (código de ejemplo en la model card), llama.cpp y Ollama mediante los GGUF del repositorio; vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Clinical-CAC-Extractor | 3,21B | no disponible | CAC / ICD-10-CM con evidence spans | llama3.2 | Hugging Face (234 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | no disponible en esta ficha | Instrucciones generales | llama3.2 | Hugging Face |
| Modelos clínicos de 3B basados en Llama 3.2 | no disponible | no disponible | NLP clínico genérico | variable | no disponible |

La comparación cuantitativa con alternativas especializadas en codificación clínica no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo declara soporte para inglés; las notas clínicas en castellano u otros idiomas quedan fuera de su ámbito documentado.
- No está certificado para facturación clínica autónoma ni para toma de decisiones médicas; la model card lo restringe a investigación y prototipado de flujos CAC.
- Riesgo de alucinación en códigos ICD-10-CM y en evidence_span: aunque el diseño exige citas literales, no hay garantía formal de que la cita exista en la nota, por lo que se recomienda validación automática contra el texto fuente.
- Mapeo limitado a categorías ICD-10-CM de tres caracteres; no genera códigos de mayor especificidad (cuatro o más caracteres).
- Los procedimientos se entregan en inglés llano sin código CPT/HCPCS; el mapeo a facturación requiere un componente adicional.
- Sesgos clínicos y demográficos heredados del corpus de 3.813 notas y del modelo base Llama 3.2; no se documenta análisis de sesgo.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue en producción.
- El repositorio ocupa 8,5 GB y contiene tanto safetensors como GGUF; conviene seleccionar solo el formato necesario para el despliegue.
- No se documentan resultados de benchmarks ni evaluaciones clínicas independientes, lo que impide estimar su precisión real frente a codificadores humanos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medievalo/Llama-3.2-3B-Clinical-CAC-Extractor
- Dataset de entrenamiento: https://huggingface.co/datasets/medievalo/clinical-cac-icd10-extraction
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
