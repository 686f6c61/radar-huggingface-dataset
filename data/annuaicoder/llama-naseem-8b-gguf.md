# annuaicoder/Llama-Naseem-8B-GGUF

## Resumen

Llama-Naseem-8B es un ajuste fino (fine-tune) de tipo LoRA sobre `meta-llama/Llama-3.1-8B-Instruct`, desarrollado por annuaicoder (Anas) y publicado en formato GGUF para llama.cpp y Ollama. Está especializado en educación sobre mieloma múltiple, con capacidades orientadas a extracción de evidencia y respuesta con cita de la fuente: dado un enunciado y hasta dos extractos numerados, el modelo debe reproducir literalmente la frase que responde a la pregunta y añadir la cita [1] o [2], o bien responder exactamente "Insufficient evidence." si el dato no aparece.

La relevancia del proyecto es doble. Por un lado, es un ejemplo aplicado de evaluación de fiabilidad en dominios biomédicos: el autor publica una evaluación sobre 184 prompts sintéticos retenidos con métricas de coincidencia exacta, abstención ante evidencia ausente y una variante de selección con doble orden de las fuentes que combina los logits de ambas pasadas. Por otro lado, demuestra cómo un modelo de 8B parametrizado en GGUF (5,18 GiB) puede ejecutarse en CPU sin infraestructura de GPU, con una ventana de contexto heredada de Llama 3.1 Instruct.

El modelo se declara de uso educativo y de investigación, no para decisiones médicas individuales. No dispone de recuperación de fuentes propia: el usuario debe aportar los extractos y verificarlos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), ajuste fino con LoRA sobre `meta-llama/Llama-3.1-8B-Instruct` |
| Parámetros totales | No disponible (el ID indica 8B; el recuento de parámetros del repositorio figura como no verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Llama 3.1 8B Instruct) |
| Tipos de cuantización | GGUF; el archivo publicado `Llama-Naseem-8B.gguf` ocupa 5,18 GiB. No se detallan las variantes de cuantización disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | GGUF (repo de 15,6 GB, con el archivo único de 5,18 GiB) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.1-8B-Instruct`, por lo que conserva la arquitectura transformer decoder-only de Llama 3.1 con 8B parámetros y el tokenizador y plantilla conversacional del base. El ajuste se realizó mediante LoRA (`base_model_relation: finetune`, etiqueta `lora`), lo que implica que el entrenamiento solo actualizó adaptadores de bajo rango sobre los pesos base antes de exportar a GGUF vía llama.cpp.

No se publica información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO adicionales. La evaluación documentada es empírica y específica: 184 prompts sintéticos retenidos, generados a partir de 46 preguntas ficticias con cuatro variantes cada una (evidencia soportada en la posición 1 o 2 y ausente en ambas posiciones). El autor compara dos versiones de pesos ("Previous" y "This release") y tres métodos de inferencia: generación directa, reintento restringido (*constrained retry*) y selección en doble orden (*two-order selection*), que evalúa el modelo con los extractos en orden original e invertido, alinea las puntuaciones de logits y suma las dos pasadas para elegir fuente A, fuente B o la respuesta de abstención.

## Capacidades

- Generación de texto y respuesta conversacional en inglés con la plantilla de sistema indicada.
- Extracción de evidencia literal: reproduce la frase exacta del extracto que responde a la pregunta, seguida de la cita [1] o [2].
- Abstención explícita: devuelve exactamente "Insufficient evidence." cuando la pregunta no está respaldada por los extractos.
- Arquitectura de verificación en doble orden: el helper `evidence.py` permite ejecutar las dos ordenaciones de las fuentes y combinar los logits para robustecer la selección.
- Integración con llama.cpp y llama-cpp-python (versión probada: 0.3.38) y con Ollama.
- Capacidades heredadas pero no validadas en la evaluación del autor: razonamiento multilingüe, uso de herramientas y generación de código no se documentan en esta ficha.

## Casos de uso

- Revisión sistemática asistida por usuarios: dado un fragmento de un artículo sobre mieloma múltiple y una pregunta clínica, el modelo localiza y cita la frase exacta que la responde, permitiendo auditoría manual posterior. Adecuado porque su salida es verbatim y trazable.
- Triaje de literatura para oncología: se introducen capas de texto de ensayos y se pregunta por un dato concreto (seguimiento mediano, dosis, cohorte), y el sistema descarta explícitamente los casos sin respaldo, reduciendo el uso de afirmaciones no justificadas.
- Educación de pacientes y familiares (divulgación supervisada): el modelo facilita resaltar la frase de un recurso aportado, lo que ayuda a leer documentos complejos sin inventar contenido. No sustituye a un profesional sanitario.
- Procesamiento en local sin GPU: gracias al GGUF de 5,18 GiB, se puede ofrecer consulta de documentos en equipos de estudiantes o investigadores con CPU, sin enviar textos a terceros.
- Benchmark interno de fiabilidad: usar los 184 prompts sintéticos o su metodología para validar sistemas de extracción de evidencia en dominios médicos antes de desplegarlos.
- Filtro de evidencia en pipelines de búsqueda manual: integrar el selector de doble orden como etapa de verificación que devuelve "Insufficient evidence." cuando ninguna fuente contiene el dato, para filtrar candidatos antes de que un humano revise.
- Demostraciones en herramientas tipo Ollama en entornos de aula o talleres de hematología, con plantilla de sistema fija y verificación manual posterior.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 184 prompts sintéticos retenidos (coincidencia exacta; "all four correct" cuenta preguntas cuyas cuatro variantes pasan):

| Pesos | Método | Soportadas | Ausentes | Exact total | All four correct |
|---|---|---:|---:|---:|---:|
| Previous | Direct | 37/92 | 71/92 | 108/184 | 5/46 |
| This release | Direct | 66/92 | 68/92 | 134/184 | 14/46 |
| Previous | Constrained retry | 68/92 | 60/92 | 128/184 | 21/46 |
| This release | Constrained retry | 75/92 | 57/92 | 132/184 | 21/46 |
| Previous | Two-order selection | 86/92 | 10/92 | 96/184 | 4/46 |
| This release | Two-order selection | 80/92 | 64/92 | 144/184 | 26/46 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no se publican cifras exactas. Como referencia del archivo, el GGUF de 5,18 GiB requiere al menos esa memoria entre pesos y buffers, más espacio para el contexto KV.
- Cabe en CPU: el autor indica explícitamente que el modelo funciona localmente en CPU.
- GPU recomendadas: no especificadas; por tamaño del GGUF, cualquier GPU con entorno a 8 GB o más de VRAM puede alojar el archivo completo, aunque no se documentan pruebas.
- Despliegue: llama.cpp y llama-cpp-python 0.3.38 (helper `evidence.py` probado con esa versión), Ollama. Otras opciones (vLLM, TGI) no se mencionan en la ficha del modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-Naseem-8B | ~8B (ID, no verificado) | No disponible | Extracción de evidencia y cita en mieloma múltiple | llama3.1 | GGUF único |
| meta-llama/Llama-3.1-8B-Instruct | 8B | No disponible en esta ficha | Instrucciones generales | llama3.1 | Pesos base en Hugging Face |
| Modelos médicos cerrados (Med-PaLM, MedGemma) | No disponible en esta ficha | No disponible | Medicina general | No disponible | No disponible |

No se han encontrado en la información proporcionada otros modelos comparables con especialización en mieloma múltiple y extracción de evidencia con abstención. Los sistemas médicos de tipo Med-PaLM o MedGemma se mencionan solo como categoría y no hay datos en la ficha para compararlos numéricamente.

## Limitaciones y advertencias

- Riesgo de alucinación y de aceptar respuestas sin evidencia: en la evaluación, el selector aceptó 28 respuestas sin suficiente evidencia y la generación directa falló 68 de 92 casos sin respaldo.
- Errores de extracción incompleta: el autor documenta que el selector puede devolver un dato distinto al solicitado (una fecha aproximada cuando se pedía una fecha exacta, o una ubicación omitiendo la cantidad) y aun así presentar una cita válida.
- Cobertura limitada: 12 citas soportadas fueron rechazadas por el método de doble orden en los resultados publicados; el modelo puede ser demasiado conservador.
- Restricción idiomática: entrenado y evaluado solo en inglés; el comportamiento en castellano no está documentado.
- Restricción de dominio: pensado para educación e investigación en mieloma múltiple; no realizar diagnóstico, triaje, prescripción ni decisiones de tratamiento.
- Privacidad: el autor recomienda no introducir datos de salud personal en prompts, ejemplos ni conversaciones públicas.
- Licencia: la licencia llama3.1 (Llama 3.1 Community License) impone restricciones de uso derivadas de la licencia de Meta; debe revisarse para uso comercial.
- El recuento de parámetros del repositorio figura como sin verificar: no inferir tamaños de pesos ni requisitos de VRAM a partir del ID.
- Sin recuperación de fuentes: el modelo no busca ni valida la evidencia aportada; el usuario debe revisar la frase citada.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/annuaicoder/Llama-Naseem-8B-GGUF
- Descarga directa del GGUF: https://huggingface.co/annuaicoder/Llama-Naseem-8B-GGUF/resolve/main/Llama-Naseem-8B.gguf?download=true
- Revisión incremental con `evidence.py` en el repositorio: https://huggingface.co/annuaicoder/Llama-Naseem-8B-GGUF
- Revisión anterior: https://huggingface.co/annuaicoder/Llama-Naseem-8B-GGUF/tree/8a5a718d86df8b68e894ea56cd70c36ad54401e3
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
