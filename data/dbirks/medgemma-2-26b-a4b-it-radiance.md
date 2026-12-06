# dbirks/medgemma-2-26b-a4b-it-radiance

## Resumen

MedGemma 2 26B A4B IT Radiance es una cuantización GPTQ del modelo multimodal médico MedGemma 2 26B A4B IT de Google, publicada por el usuario dbirks en Hugging Face. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 26 mil millones de parámetros totales y aproximadamente 4 mil millones de parámetros activos por token, diseñado específicamente para tareas de imagen-texto a texto en el ámbito sanitario. Esta variante concreta ha sido optimizada para su ejecución sobre hardware AMD mediante ROCm, según indican las etiquetas del repositorio (radiance, rad, amd, rocm).

El modelo resuelve el problema de desplegar un modelo médico multimodal de gran tamaño en infraestructura AMD, un ecosistema con menos soporte de cuantización que el de NVIDIA. Al aplicar cuantización GPTQ sobre los pesos originales, se reduce el espacio en disco y la memoria necesaria para inferencia, manteniendo la capacidad de procesar imágenes médicas junto con texto. El repositorio ocupa 61,5 GB, lo que sugiere una cuantización relativamente conservadora (probablemente de 4 u 8 bits) dado el tamaño del modelo base.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo médico especializado, una arquitectura MoE con activación dispersa y una orientación explícita a hardware AMD. Sin embargo, la información pública disponible es muy limitada: el repositorio no incluye model card detallada, no tiene descargas ni likes, y el acceso está restringido. Todos los datos que no aparecen en la información proporcionada se marcan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal imagen-texto a texto |
| Parámetros totales | 26 mil millones (según nombre del modelo base) |
| Parámetros activos | aproximadamente 4 mil millones (según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GPTQ (según etiquetas); bits exactos no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | health-ai-developer-foundations (licencia "other" en Hugging Face) |
| Formato de pesos | no disponible (repo de 61,5 GB; presumiblemente safetensors cuantizados, no confirmado) |

## Arquitectura y entrenamiento

El modelo base MedGemma 2 26B A4B IT es un transformer multimodal con arquitectura de mezcla de expertos. El sufijo "A4B" indica que, pese a tener 26 mil millones de parámetros totales, solo se activan aproximadamente 4 mil millones por token, lo que reduce el coste computacional de la inferencia manteniendo una capacidad de representación elevada. La modalidad es imagen-texto a texto, es decir, acepta imágenes (presumiblemente médicas, dado el nombre y las etiquetas) junto con instrucciones textuales y genera respuestas en lenguaje natural.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO en el modelo base. Tampoco se documenta en la información proporcionada ninguna innovación técnica específica más allá de la propia arquitectura MoE y la cuantización GPTQ aplicada en esta variante. La etiqueta "radiance" y "rad" sugiere un pipeline de cuantización orientado a ROCm/AMD, pero no se especifican los detalles del proceso.

## Capacidades

- Generación de texto y razonamiento sobre contenido médico, tanto textual como visual.
- Procesamiento de imágenes médicas en combinación con texto (pipeline image-text-to-text).
- Respuesta a instrucciones conversacionales (sufijo IT, instruction-tuned).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Interpretación asistida de radiografías: el modelo puede recibir una imagen radiológica junto con una pregunta en texto y generar una descripción o respuesta estructurada, gracias a su pipeline image-text-to-text y a su especialización médica.
- Triaje de informes de imagen: integrado en un flujo de trabajo hospitalario, puede resumir hallazgos visuales y priorizar casos según la descripción generada, reduciendo la carga de revisión inicial.
- Formación médica interactiva: permite a estudiantes plantear preguntas sobre imágenes clínicas y recibir explicaciones en inglés, aprovechando el ajuste por instrucciones del modelo.
- Documentación clínica asistida: generación de borradores de informes a partir de una imagen y una indicación textual, que el profesional revisa y corrige.
- Investigación en visión médica: servir como modelo de referencia cuantizado para experimentos de evaluación en hardware AMD, comparando el rendimiento de la versión GPTQ frente al modelo original.
- Despliegue en infraestructura AMD/ROCm: al estar etiquetado para radiance y ROCm, es adecuado para entornos con GPUs AMD donde no se dispone de CUDA, permitiendo inferencia multimodal médica en dicha plataforma.
- Prototipado de asistentes clínicos multturno: aunque el contexto no está documentado, el modelo puede gestionar diálogos con imágenes adjuntas en inglés para pruebas de concepto internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. Con 26 mil millones de parámetros totales y cuantización GPTQ de 4 bits, se estimarían aproximadamente 13-16 GB solo para pesos, más overhead de activaciones y caché KV; con 8 bits, alrededor de 26-30 GB. Estas cifras son estimaciones, no datos confirmados.
- GPU recomendadas: orientado a hardware AMD con ROCm (etiquetas radiance, amd, rocm). GPUs AMD como MI250, MI300 o Radeon Pro W7900 serían candidatas; en NVIDIA, A100 o H100 por capacidad de memoria, aunque la cuantización está pensada para ROCm.
- ¿Cabe en GPU de consumo? Posiblemente en GPUs con 24 GB o más (RTX 4090, RX 7900 XTX) si la cuantización es de 4 bits y el contexto es moderado, pero no está confirmado.
- Opciones de despliegue: no disponibles en la información proporcionada; se desconoce si el formato es compatible con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedGemma 2 26B A4B IT Radiance (esta ficha) | 26B totales / ~4B activos | no disponible | health-ai-developer-foundations | Hugging Face, acceso restringido |
| MedGemma 2 26B A4B IT (base) | 26B totales / ~4B activos | no disponible | health-ai-developer-foundations | Hugging Face, acceso restringido |
| Alternativas médicas multimodales de otros proveedores | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de especificaciones de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que limita su uso directo y su reproducibilidad.
- Licencia health-ai-developer-foundations: es una licencia específica de Google para modelos de salud; es imprescindible revisar sus términos antes de cualquier uso comercial o clínico. No es una licencia open source estándar.
- Uso clínico: se trata de un modelo de asistencia, no de un dispositivo médico certificado; no debe emplearse para diagnóstico autónomo sin supervisión profesional.
- Riesgo de alucinación: como todo modelo generativo, puede producir afirmaciones médicas incorrectas o inventar hallazgos; la verificación humana es obligatoria.
- Idioma: solo inglés, lo que excluye su uso directo en castellano sin traducción o ajuste adicional.
- Sesgos: no documentados en la información disponible; los modelos médicos pueden heredar sesgos de los datos de entrenamiento (demográficos, de equipamiento, etc.).
- Cuantización: la versión GPTQ puede degradar ligeramente la precisión respecto al modelo original, especialmente en tareas visuales finas; no se han publicado evaluaciones de esta variante.
- Documentación escasa: sin model card detallada, sin benchmarks y sin instrucciones de uso, el despliegue en producción requiere validación propia.
- Hardware: la orientación a ROCm/AMD implica que el soporte en otros ecosistemas puede no estar garantizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dbirks/medgemma-2-26b-a4b-it-radiance
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
