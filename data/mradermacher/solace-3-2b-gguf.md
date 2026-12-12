# mradermacher/Solace-3-2B-GGUF

## Resumen

Solace-3-2B es un modelo de lenguaje conversacional especializado en apoyo emocional y empatía, desarrollado por proman007 y distribuido en formato GGUF por mradermacher. Con 2.563.946.496 parámetros (aproximadamente 2,56 mil millones), se presenta como una alternativa ligera y de licencia permisiva (Apache 2.0) para aplicaciones de acompañamiento emocional, escucha activa y conversación empática orientada a humanos. La ficha que nos ocupa corresponde concretamente a la cuantización estática publicada por mradermacher, que facilita su ejecución local en hardware modesto.

El modelo se construye sobre una arquitectura tipo Llama con una innovación denominada "layer-expansion" (expansión de capas) y un ajuste posterior mediante DPO (Direct Preference Optimization). Se ha afinado sobre una mezcla de conjuntos de datos de diálogo empático y conversacional en inglés, entre ellos MentalChat16K, empathetic_dialogues_llm, el conjunto de apoyo emocional de VNOVA AI y smoltalk. La orientación declarada es el "human-centered AI", es decir, priorizar respuestas cálidas, validadoras y seguras en contextos de malestar emocional.

Su relevancia actual radica en dos factores: por un lado, el tamaño reducido permite desplegarlo en GPU de consumo e incluso en dispositivos móviles (el tag "pocketpal" sugiere compatibilidad con entornos de inferencia en teléfono); por otro, la licencia Apache 2.0 lo hace apto para uso comercial, algo poco habitual en modelos especializados en salud mental, donde predominan licencias restrictivas. Todo el contenido está en inglés y no se han publicado especificaciones detalladas de contexto ni resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama con expansión de capas (layer-expansion) y ajuste DPO |
| Parametros totales | 2.563.946.496 (aprox. 2,56 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (estáticas); variantes imatrix en el repo i1-GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

Solace-3-2B se basa en un transformer denso de tipo Llama con 2,56 mil millones de parámetros. La model card menciona explícitamente una técnica de "layer-expansion", consistente en ampliar el número de capas respecto a una arquitectura base para incrementar la profundidad efectiva sin disparar el número de parámetros de forma desproporcionada; no se detalla en la información disponible cuántas capas se añadieron ni la arquitectura de partida exacta. El ajuste final se realizó mediante DPO, lo que indica una fase de alineación con pares de preferencias orientada a mejorar la calidad y el tono de las respuestas empáticas.

El entrenamiento combina cuatro conjuntos de datos en inglés: ShenLab/MentalChat16K (conversaciones de salud mental), Estwld/empathetic_dialogues_llm (diálogos empáticos), vnovaai/VNOVA_AI_EMOTIONAL_SUPPORT_DATASET_V1 (apoyo emocional) y HuggingFaceTB/smoltalk (conversación general). No se especifican en la información disponible el número total de tokens de entrenamiento, la composición porcentual exacta del dataset, ni detalles sobre la fase de preentrenamiento o si hubo RLHF adicional más allá del DPO.

## Capacidades

- Generación de texto conversacional en inglés con tono empático, validador y de escucha activa.
- Apoyo emocional y acompañamiento en situaciones de malestar, ansiedad o tristeza, orientado por los datasets de salud mental y diálogo empático.
- Conversación multi-turno con mantenimiento de contexto (longitud de contexto no especificada).
- Estilo human-centered: prioriza la calidez y la validación emocional sobre la corrección técnica o la exhaustividad.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Aplicaciones de acompañamiento emocional: el modelo puede gestionar conversaciones de apoyo en inglés con un tono empático consistente, adecuado para chatbots de bienestar emocional en entornos de baja criticidad y con supervisión humana.
- Primer filtro en líneas de atención psicológica: puede ofrecer respuestas iniciales de contención y derivar a profesionales, gracias a su entrenamiento sobre MentalChat16K y diálogos empáticos.
- Diarios conversacionales y reflexión guiada: integrado en apps de journaling, el modelo puede formular preguntas abiertas y validar emociones en sesiones multi-turno.
- Asistentes de escucha activa en entornos educativos: útil en simulaciones de formación para profesionales que practican técnicas de entrevista empática.
- Despliegue en dispositivos móviles o edge: con cuantizaciones Q4_K_S o Q4_K_M de 1,6-1,7 GB, cabe en teléfonos y equipos de bajos recursos mediante llama.cpp u Ollama, lo que permite apps de apoyo emocional offline.
- Prototipado rápido de productos de salud digital: la licencia Apache 2.0 permite integrarlo en productos comerciales sin las restricciones típicas de modelos de salud mental, facilitando pruebas de concepto y pilotos.
- Investigación en IA centrada en humanos: sirve como modelo de referencia pequeño para estudiar respuestas empáticas, sesgos de validación excesiva y seguridad en dominios sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB con Q2_K, 1,6-1,7 GB con Q4_K_S/Q4_K_M, 2,8 GB con Q8_0 y 5,2 GB con f16 (tamaños de archivo indicados en la model card; la VRAM real añade overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM puede ejecutar las cuantizaciones Q4; una RTX 3060, RTX 4060 o superior ofrece margen holgado. Para f16 se recomienda 8 GB o más (RTX 3070/4070, A10, L4).
- Cabe en GPU de consumo: sí, en todas las cuantizaciones hasta Q8_0; f16 también cabe en GPUs de 8 GB.
- Despliegue: llama.cpp, Ollama, LM Studio, PocketPal (según el tag del modelo) y otros runtimes compatibles con GGUF. La librería declarada es transformers, pero las cuantizaciones están pensadas para motores GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (2,56B) y las cuantizaciones Q4, se espera una inferencia fluida en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Solace-3-2B | 2,56B | no disponible | Apache 2.0 | Apoyo emocional, inglés | GGUF estático e imatrix, safetensors en el base |
| Qwen3-30B-A3B-abliterated (mradermacher) | 30B totales (MoE) | no disponible | según modelo base | Generalista, sin censura | GGUF |
| Modelos de diálogo empático de tamaño similar | no disponible | no disponible | variable | Apoyo emocional | no disponible |

No se dispone en la información proporcionada de benchmarks ni de comparaciones cuantitativas con alternativas de la misma categoría; la comparativa se limita a parámetros, licencia y disponibilidad. El modelo más directamente comparable por tamaño y propósito sería la familia de modelos pequeños de diálogo empático, pero no se han identificado candidatos concretos con datos verificables en la búsqueda realizada.

## Limitaciones y advertencias

- El modelo no es un sustituto de atención psicológica profesional; no debe usarse como herramienta clínica ni para diagnóstico.
- Riesgo de alucinación y de validación excesiva: el ajuste empático puede llevar a reforzar creencias erróneas del usuario o a dar consejos inadecuados en situaciones de crisis.
- Sesgos conocidos: no documentados en la información disponible; los datasets de diálogo empático en inglés pueden introducir sesgos culturales y de género no evaluados.
- Limitación idiomática: solo inglés; no se garantiza un comportamiento adecuado en castellano u otros idiomas.
- Longitud de contexto no especificada: conviene validar empíricamente el contexto efectivo antes de desplegarlo en conversaciones largas.
- Licencia Apache 2.0: permite uso comercial, pero el despliegue en dominios de salud mental exige revisión legal y ética propia, además de salvaguardas y derivación a profesionales.
- Sin datos de benchmarks: no hay evidencia publicada de calidad frente a alternativas, por lo que cualquier decisión de producción debería basarse en evaluación propia.
- El tag "pocketpal" sugiere uso en móvil, pero no se documentan límites de memoria ni rendimiento en esos entornos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Solace-3-2B-GGUF
- Modelo base: https://huggingface.co/proman007/Solace-3-2B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Solace-3-2B-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Solace-3-2B-GGUF
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Perfil de mradermacher en GitHub: https://github.com/mradermacher
