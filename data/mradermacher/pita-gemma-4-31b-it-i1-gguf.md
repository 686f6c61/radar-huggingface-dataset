# mradermacher/PITA-Gemma-4-31B-it-i1-GGUF

## Resumen

PITA-Gemma-4-31B-it-i1-GGUF es la versión cuantizada en formato GGUF del modelo PITA-Gemma-4-31B-it, desarrollado originalmente por el usuario JohnWang10086 y empaquetado por mradermacher. Se trata de un ajuste fino de la familia Gemma 4 de Google orientado a salud mental, trabajo social, líneas de crisis, consejería psicológica y triaje clínico (NLP clínico). El modelo base cuenta con 30.697.345.596 parámetros (aproximadamente 30,7 mil millones) y está publicado bajo licencia Apache 2.0.

El interés de esta ficha reside en dos aspectos. Por un lado, el dominio de aplicación: un modelo de 31B especializado en soporte psicológico y triaje, un nicho poco cubierto por los modelos generalistas. Por otro lado, el empaquetado: mradermacher ofrece una batería completa de cuantizaciones imatrix (desde IQ1_S de 7,3 GB hasta Q6_K de 25,3 GB), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta servidores con aceleradores profesionales.

La model card del repositorio es fundamentalmente una plantilla de cuantización: describe los ficheros GGUF disponibles, pero no detalla arquitectura, datos de entrenamiento ni benchmarks. Además, la información de Hugging Face indica que el modelo es multimodal (la tarjeta menciona "This is a vision model" y remite a ficheros mmproj en el repositorio estático), aunque no se aportan especificaciones de la torre de visión. Todo lo que no consta explícitamente se marca como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles específicos no disponibles) |
| Parámetros totales | 30.697.345.596 (~30,7 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas imatrix/i1) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base usa safetensors |
| Tamaño del repositorio | 334,8 GB |
| Modelo base | JohnWang10086/PITA-Gemma-4-31B-it |
| Cuantizador | mradermacher (imatrix, quantize_version 2, output_tensor_quantised 1) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de la familia Gemma 4, una arquitectura transformer decoder-only. El repositorio de cuantización no aporta detalles sobre el número de capas, dimensión oculta, mecanismo de atención ni configuración de cabezas. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO. Los tags de la model card (mental-health, social-work, crisis-hotline, counseling, psychological-support, clinical-nlp, triage) indican que el ajuste fino se orientó a dominios clínicos y de asistencia social, pero no se especifica la metodología.

La innovación técnica destacable de este repositorio no está en el modelo en sí, sino en el proceso de cuantización: mradermacher emplea cuantizaciones imatrix (etiquetadas i1), que utilizan una matriz de importancia calculada sobre datos de calibración para preservar mejor los pesos relevantes a baja precisión. La model card incluye la referencia a la comparativa de perplejidad de ikawrakow y a las notas de Artefact2 sobre elección de cuantizaciones. Se menciona además que el modelo es multimodal (visión) y que los ficheros mmproj, si existen, residen en el repositorio estático (PITA-Gemma-4-31B-it-GGUF), no en este.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo de apoyo psicológico y consejería.
- Triaje clínico y clasificación de situaciones de crisis (tag triage, crisis-hotline).
- Soporte de conversaciones multi-turno (tag conversational), aunque la longitud de contexto no está documentada.
- Capacidad multimodal declarada por el cuantizador ("vision model"), con ficheros mmproj en el repositorio estático; sin especificaciones adicionales.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según el campo language de la model card.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Triaje de líneas de crisis: el modelo puede clasificar la gravedad de los mensajes entrantes en un servicio de atención telefónica o chat, derivando los casos críticos a personal humano y los casos leves a respuestas automatizadas, gracias a su ajuste específico en triage y crisis-hotline.
- Primer contacto en servicios de salud mental: generación de respuestas empáticas iniciales en inglés para usuarios que buscan apoyo, con derivación posterior a profesionales; el ajuste en counseling y psychological-support lo hace más adecuado que un modelo generalista para este registro conversacional.
- Formación y simulación de consejeros: uso del modelo como interlocutor simulado en entornos de entrenamiento de trabajadores sociales, generando escenarios de crisis controlados y reproducibles.
- Anonimización y resumen de notas clínicas: procesamiento de transcripciones de sesiones para extraer resúmenes estructurados, aprovechando el contexto conversacional y el dominio clínico del ajuste.
- Despliegue en hardware modesto: con la cuantización i1-Q4_K_M (18,8 GB) el modelo cabe en una GPU de consumo de 24 GB, lo que permite ejecutar un modelo de 31B especializado en una estación de trabajo sin aceleradores profesionales.
- Investigación en NLP clínico: evaluación de sesgos y calidad de respuestas de modelos especializados frente a generalistas en tareas de salud mental, usando las distintas cuantizaciones para estudiar el impacto de la precisión en la calidad de las respuestas.
- Asistencia documental en trabajo social: generación de borradores de informes y resúmenes de casos a partir de notas, con revisión humana obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio de cuantización no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas del dominio clínico, y tampoco se aportan comparativas de perplejidad entre las distintas cuantizaciones más allá de la gráfica genérica de ikawrakow referenciada.

## Requisitos de hardware

- VRAM estimada según cuantización (tamaño de fichero, más overhead de contexto y KV cache):
  - i1-IQ1_S: 7,3 GB (calidad muy degradada, "for the desperate").
  - i1-IQ2_M: 11,0 GB.
  - i1-IQ3_M: 14,5 GB.
  - i1-IQ4_XS: 16,8 GB.
  - i1-Q4_K_M: 18,8 GB (recomendada por el autor: "fast, recommended").
  - i1-Q5_K_M: 21,9 GB.
  - i1-Q6_K: 25,3 GB (prácticamente equivalente a Q6_K estático).
- GPU de consumo: las cuantizaciones Q4_K_M e inferiores caben en GPUs de 24 GB (RTX 3090, RTX 4090); IQ3_M e inferiores caben en GPUs de 16 GB (RTX 4060 Ti 16 GB, RTX 4080) con contexto limitado.
- GPU profesionales: A100 40/80 GB, H100 y L40S permiten ejecutar Q6_K o incluso el modelo en precisión mayor, con contexto amplio.
- Despliegue: llama.cpp y Ollama son las opciones naturales para GGUF; también es posible usar servidores compatibles con endpoints (tag endpoints_compatible). vLLM y TGI no son la vía habitual para GGUF, aunque vLLM soporta algunos formatos GGUF.
- Latencia y throughput: no disponibles; dependen de la GPU, la cuantización y la longitud de contexto, que no está documentada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Formato |
|---|---|---|---|---|---|
| PITA-Gemma-4-31B-it (esta ficha) | ~30,7 B | no disponible | Salud mental, triaje, consejería | Apache 2.0 | GGUF (i1), safetensors en el base |
| Gemma 4 31B (base, Google) | ~31 B | no disponible en esta información | Generalista | Términos de Gemma (no verificados aquí) | safetensors, GGUF de terceros |
| MedPsy / modelos clínicos de 7-13B | 7-13 B | variable | Clínico general | variable | safetensors, GGUF |

La comparación con alternativas de la misma categoría (modelos especializados en salud mental de tamaño comparable) no está disponible en la información proporcionada: no se conocen otros ajustes finos de 31B en este nicho con datos verificables. Frente al Gemma 4 base, la ventaja es la especialización en el dominio; la desventaja es la falta de benchmarks publicados que cuantifiquen esa mejora.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; un modelo entrenado para consejería en inglés puede reflejar sesgos culturales y clínicos del dataset de ajuste, que no se describe.
- Riesgo de alucinación: relevante y potencialmente grave en un contexto clínico; el modelo puede generar consejos o clasificaciones de triaje incorrectas. No debe usarse como sustituto de profesionales sanitarios.
- Limitaciones de idioma: solo inglés según la model card; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar despliegues con conversaciones largas o documentos extensos.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base es un ajuste de Gemma 4 y conviene verificar que los términos de la familia Gemma no impongan restricciones adicionales; la model card no lo aclara.
- Cuantizaciones extremas: las variantes IQ1 e IQ2 degradan la calidad de forma notable (el propio autor las etiqueta como "for the desperate" o "mostly desperate"); para uso clínico se recomienda Q4_K_M o superior.
- Multimodalidad: la capacidad de visión se anuncia pero los ficheros mmproj están en otro repositorio y no se detallan sus especificaciones.
- Ausencia de benchmarks: no hay evidencia publicada de calidad en tareas clínicas, lo que dificulta la validación antes de un despliegue en producción.
- Fecha de creación del repositorio: 2026-11-30, según los metadatos de Hugging Face.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/PITA-Gemma-4-31B-it-i1-GGUF
- Repositorio estático (cuantizaciones estáticas y mmproj): https://huggingface.co/mradermacher/PITA-Gemma-4-31B-it-GGUF
- Modelo base: https://huggingface.co/JohnWang10086/PITA-Gemma-4-31B-it
- Página de descargas del cuantizador: https://hf.tst.eu/model#PITA-Gemma-4-31B-it-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
