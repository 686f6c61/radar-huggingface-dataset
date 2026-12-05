# Harsha001/medgemma-2-26B-A4B-it-ROCmFPX

## Resumen

MedGemma-2-26B-A4B-it-ROCmFPX es una cuantización del modelo multimodal médico google/medgemma-2-26B-A4B-it, publicada por el usuario Harsha001 en Hugging Face. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 26 mil millones de parámetros totales y aproximadamente 4 mil millones de parámetros activos por token, especializado en tareas de imagen-texto a texto en el dominio sanitario. Esta versión concreta emplea el formato de cuantización propietario ROCmFPX (variantes rocmfp4) orientado a hardware AMD con ROCm y Vulkan, incluyendo mención explícita al acelerador Strix Halo.

El interés de esta publicación radica en su enfoque de despliegue: permite ejecutar un modelo médico multimodal de gran tamaño en GPUs de consumo y en plataformas AMD integradas, algo poco habitual en el ecosistema de cuantización, dominado por formatos GGUF genéricos y kernels CUDA. El paquete se distribuye en formato GGUF con metadatos específicos de ROCmFPX, lo que sugiere compatibilidad con runners basados en llama.cpp adaptados o con toolchains propias del autor.

La licencia del modelo base es Health AI Developer Foundations de Google, con acceso restringido (gated) en Hugging Face, lo que implica que cualquier uso requiere aceptar las condiciones del modelo original. La información pública disponible sobre esta cuantización es muy limitada: no se detallan composición del dataset, resultados de benchmarks ni idiomas soportados de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), multimodal imagen-texto a texto |
| Parametros totales | 26 mil millones (26B) |
| Parametros activos | aproximadamente 4 mil millones (4B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ROCmFPX (rocmfp4) sobre formato GGUF |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (acceso restringido) |
| Formato de pesos | GGUF con cuantización ROCmFPX |

## Arquitectura y entrenamiento

El modelo base google/medgemma-2-26B-A4B-it emplea una arquitectura transformer con capas de mezcla de expertos (MoE), en la que 26B parámetros totales se activan de forma dispersa, activando aproximadamente 4B por token. Esta configuración busca mantener la capacidad de un modelo grande con el coste computacional de inferencia de uno mediano, algo especialmente relevante en dominios especializados como el médico, donde la precisión importa y los presupuestos de despliegue suelen ser ajustados. El sufijo "it" indica ajuste por instrucciones, y el pipeline image-text-to-text confirma su naturaleza multimodal, capaz de procesar imágenes médicas junto con texto.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se especifican innovaciones técnicas concretas del modelo base más allá de su naturaleza MoE y multimodal. La contribución de esta publicación es exclusivamente la cuantización: el autor aplica el formato ROCmFPX (rocmfp4) sobre los pesos originales, orientado a aceleración en hardware AMD vía ROCm y Vulkan, con mención a Strix Halo (APU de AMD). No se documentan metodologías de calibración, pérdida de calidad asociada ni procedimiento de cuantización.

## Capacidades

- Generación de texto y razonamiento en el dominio médico, heredado del modelo base ajustado por instrucciones.
- Procesamiento de imagen-texto a texto: entrada conjunta de imágenes (potencialmente radiografías, histología u otras modalidades) y texto para producir respuestas descriptivas o diagnósticas.
- Ajuste por instrucciones (it), lo que permite interacción conversacional y seguimiento de consignas.
- Naturaleza MoE con activación dispersa, que reduce el coste de inferencia frente a un modelo denso de 26B.
- Cuantización ROCmFPX orientada a despliegue en hardware AMD (ROCm, Vulkan) y plataformas integradas tipo Strix Halo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Idiomas soportados: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistencia en radiología de apoyo: el modelo puede recibir una imagen radiológica junto con una pregunta en lenguaje natural y generar una descripción estructurada, gracias a su pipeline image-text-to-text y a su ajuste instruccional en dominio médico.
- Triaje documental clínico: integrado en un pipeline que procese informes escaneados e imágenes asociadas, el modelo puede resumir y extraer hallazgos relevantes para revisión humana.
- Formación médica interactiva: al ser un modelo ajustado por instrucciones con capacidad multimodal, puede emplearse en entornos educativos para explicar hallazgos en imágenes de apoyo, siempre con supervisión experta.
- Despliegue en estaciones de trabajo AMD: la cuantización ROCmFPX permite ejecutar el modelo en GPUs AMD y APUs Strix Halo, habilitando prototipos locales en entornos hospitalarios con hardware no NVIDIA.
- Investigación en cuantización multimodal: sirve como caso de estudio para evaluar la degradación de calidad de rocmfp4 frente a otras cuantizaciones en tareas médicas sensibles.
- Preprocesamiento de imagen médica en pipelines de investigación: el modelo puede generar descripciones preliminares de imágenes para su indexación o búsqueda semántica en repositorios clínicos, con revisión posterior.
- Evaluación comparativa de hardware: útil para medir throughput y latencia de un MoE de 26B/4B activos en plataformas AMD frente a alternativas CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No se dispone de datos de MMLU, HumanEval, GSM8K ni métricas específicas del dominio médico (por ejemplo, MedQA o VQA-RAD) para esta cuantización ni para el modelo base en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia orientativa, un modelo MoE de 26B en cuantización de 4 bits requiere del orden de 13-16 GB para los pesos, más overhead de contexto y del codificador visual; sin embargo, esta cifra no está confirmada en la información proporcionada.
- GPU recomendadas: hardware AMD con soporte ROCm (por ejemplo, Radeon RX 7000/9000, Instinct MI series) y plataformas con Vulkan; mención explícita a Strix Halo (APU AMD).
- Compatibilidad con GPU de consumo: probable en GPUs AMD de gama alta con suficiente VRAM, dado el tamaño de la cuantización; no confirmado para modelos NVIDIA.
- Opciones de despliegue: runners basados en llama.cpp con soporte ROCmFPX, toolchain ROCm, y backends Vulkan. No se documenta compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MedGemma-2-26B-A4B-it-ROCmFPX (esta ficha) | 26B totales / ~4B activos | no disponible | health-ai-developer-foundations | GGUF + ROCmFPX | Cuantización para AMD |
| google/medgemma-2-26B-A4B-it (base) | 26B totales / ~4B activos | no disponible | health-ai-developer-foundations | safetensors | Modelo original sin cuantizar |
| Otras cuantizaciones GGUF del mismo base | 26B totales / ~4B activos | no disponible | según autor | GGUF | Sin aceleración ROCm específica |

No se dispone de datos de rendimiento comparado con alternativas médicas multimodales (por ejemplo, variantes de LLaVA-Med o Med-Flamingo) en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar las condiciones de la licencia health-ai-developer-foundations; el uso comercial está sujeto a los términos del modelo base de Google.
- Riesgo de alucinación: como todo modelo generativo en dominio médico, puede producir afirmaciones plausibles pero incorrectas; no debe usarse como dispositivo médico ni para decisiones clínicas sin validación profesional.
- Sesgos: no documentados en la información disponible; el modelo base puede heredar sesgos de sus datos de entrenamiento, especialmente en poblaciones subrepresentadas.
- Degradación por cuantización: rocmfp4 puede introducir pérdida de precisión frente a los pesos originales, especialmente crítica en tareas médicas; no se han publicado evaluaciones de esta degradación.
- Cobertura de idiomas: no disponible; se desconoce si mantiene competencia multilingüe tras la cuantización.
- Madurez del ecosistema: ROCmFPX es un formato poco extendido; la compatibilidad con herramientas estándar (vLLM, TGI, Ollama) no está garantizada.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.
- Longitud de contexto no documentada, lo que impide planificar casos de uso con documentos largos.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Harsha001/medgemma-2-26B-A4B-it-ROCmFPX
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales asociados a esta publicación.
