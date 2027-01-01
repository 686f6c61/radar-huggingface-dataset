# Harsha001/medgemma-2-26B-A4B-it-ROCmFPX

## Resumen

Harsha001/medgemma-2-26B-A4B-it-ROCmFPX es una recuantización del modelo médico google/medgemma-2-26B-A4B-it, distribuida en formato GGUF y optimizada con el formato de cuantización propietario ROCmFPX (variantes ROCmFP4) para hardware AMD con ROCm y para plataformas con Vulkan, con especial orientación a equipos con Strix Halo (APUs AMD de memoria unificada). El modelo original es un modelo de la familia Gemma 4 de Google con arquitectura MoE (denominación A4B, parámetros activos reducidos) y modalidad image-text-to-text, es decir, acepta texto e imágenes como entrada.

El problema que resuelve es doble: por un lado, permitir la inferencia de un modelo médico multimodal de gran tamaño en hardware AMD sin depender de CUDA; por otro, reducir el peso del repositorio (43 GB) para que sea viable en equipos consumer con memoria unificada o con GPU AMD de gama alta. Al ser una recuantización de terceros, hereda la licencia y las restricciones del modelo base.

Es relevante ahora porque el ecosistema de cuantización para ROCm y Vulkan está creciendo y este tipo de artefactos facilita evaluar modelos médicos multimodales fuera del stack NVIDIA. El repositorio tiene un alcance muy bajo (10 descargas, 2 likes) y el recuento de parámetros no está verificado, por lo que debe tratarse como un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text), familia Gemma 4; detalles internos no disponibles |
| Parametros totales | No disponible (la denominación 26B-A4B sugiere ~26B totales, pero el recuento no está verificado y no debe inferirse) |
| Parametros activos | No disponible (la denominación A4B sugiere ~4B activos; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ROCmFPX / ROCmFP4 (cuantización propietaria del autor); GGUF |
| Idiomas soportados | No disponibles (no listados en la ficha del repositorio) |
| Licencia | health-ai-developer-foundations (licencia "other" del modelo base) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente, google/medgemma-2-26B-A4B-it, pertenece a la línea MedGemma 2 de Google, orientada a aplicaciones médicas y de atención sanitaria. La nomenclatura A4B indica una arquitectura de mezcla de expertos (MoE) con un subconjunto de parámetros activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamaño total. La modalidad es image-text-to-text, por lo que el modelo procesa entradas conjuntas de imagen y texto (por ejemplo, radiografías o informes con texto asociado).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas específicas del modelo original en la información proporcionada. La cuantización ROCmFPX aplicada por el autor no altera la arquitectura, solo la representación numérica de los pesos para ejecución en ROCm y Vulkan; no se documentan en el repositorio los métodos de calibración ni las pérdidas de precisión asociadas.

## Capacidades

- Generación de texto y razonamiento sobre contenido clínico y médico, por el dominio del modelo base MedGemma.
- Procesamiento multimodal image-text-to-text: interpretación de imágenes junto con texto (la aplicación médica típica incluye radiología y documentos clínicos).
- Uso conversacional con instrucciones (sufijo "-it" del modelo base indica ajuste a instrucciones).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (los idiomas no están listados).
- Capacidades especiales (modo thinking, visión, audio): visión confirmada por la pipeline image-text-to-text; audio y modo thinking no disponibles.

## Casos de uso

- Asistencia en lectura de imágenes médicas: el modelo acepta pares imagen-texto, por lo que puede utilizarse para generar descripciones estructuradas de radiografías o ecografías en entornos de investigación clínica. Adecuado por su dominio médico y su modalidad multimodal.
- Triage y resumen de informes clínicos: generación de resúmenes de historiales o informes con terminología médica, aprovechando el ajuste a instrucciones del modelo base.
- Educación médica y formación: generación de explicaciones y preguntas de repaso a partir de imágenes y texto de casos clínicos en entornos académicos.
- Evaluación de cuantizaciones en hardware AMD: el artefacto sirve como banco de pruebas para medir el rendimiento de ROCmFPX/ROCmFP4 en GPU AMD y APUs Strix Halo frente a cuantizaciones GGUF estándar.
- Despliegue en equipos con memoria unificada: al estar en GGUF y orientado a Strix Halo y Vulkan, permite ejecutar un modelo médico multimodal en estaciones de trabajo AMD sin GPU NVIDIA.
- Investigación en privacidad de datos sanitarios: la inferencia local con llama.cpp o backends Vulkan/ROCm permite procesar datos clínicos sin enviarlos a servicios en la nube, siempre que se cumplan las obligaciones regulatorias.
- Prototipado de pipelines clínicos con restricciones de licencia: útil para equipos que ya aceptan la licencia health-ai-developer-foundations y necesitan un formato ejecutable ligeramente más pequeño que el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. El repositorio ocupa 43,0 GB en GGUF; el tamaño de cada variante de cuantización ROCmFP4/ROCmFPX no está desglosado en la información proporcionada. Como referencia orientativa, la inferencia requiere espacio para los pesos más la caché KV, pero no debe inferirse un valor exacto a partir del tamaño del repositorio.
- GPU recomendadas: hardware AMD con soporte ROCm (por la nomenclatura ROCmFPX) y equipos con Vulkan; APUs AMD Strix Halo (memoria unificada) están explícitamente mencionadas en las etiquetas.
- ¿Cabe en GPU consumer? No disponible. Con 43 GB de repo, es probable que requiera cuantización más agresiva o memoria unificada, pero no se confirma en la información.
- Opciones de despliegue: llama.cpp y otros runtimes GGUF; backends ROCm y Vulkan. vLLM, TGI y Ollama no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Harsha001/medgemma-2-26B-A4B-it-ROCmFPX | No verificado (denominación 26B-A4B) | No disponible | image-text-to-text | health-ai-developer-foundations | Gated en HF; 10 descargas |
| google/medgemma-2-26B-A4B-it | No disponible en la información | No disponible | image-text-to-text | health-ai-developer-foundations | Modelo base en HF (gated) |
| Otras cuantizaciones GGUF del mismo base | No disponibles | No disponibles | image-text-to-text | Heredada del base | No verificadas en la información |

No se dispone de datos de rendimiento comparativos ni de otras alternativas equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Es una recuantización de terceros con 10 descargas y 2 likes: no hay validación comunitaria ni garantías de fidelidad respecto al modelo base.
- El recuento de parámetros no está verificado; no debe asumirse un tamaño exacto ni estimar VRAM a partir de él.
- Riesgo de pérdida de precisión por la cuantización ROCmFP4/ROCmFPX, especialmente relevante en un modelo médico donde pequeños errores pueden tener consecuencias; no se documentan evaluaciones de degradación.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado en dominio clínico; no debe usarse como herramienta diagnóstica sin supervisión profesional.
- Licencia health-ai-developer-foundations: impone condiciones específicas para uso sanitario y comercial; es necesario revisar y aceptar los términos antes de cualquier despliegue.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face para descargar.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto no disponible; limita el diseño de aplicaciones con documentos largos.
- El soporte de tool calling, agentes y modo thinking no está confirmado, por lo que no debe asumirse en producción.
- Al ser un artefacto experimental y reciente (actualizado el 31 de diciembre de 2026), puede cambiar o desaparecer sin aviso.

## Enlaces

- Hugging Face: https://huggingface.co/Harsha001/medgemma-2-26B-A4B-it-ROCmFPX
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
