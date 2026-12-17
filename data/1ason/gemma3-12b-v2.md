# 1ason/Gemma3-12B-v2

## Resumen

Gemma3-12B-v2 es un ajuste fino del modelo multimodal google/gemma-3-12b-it, publicado por el usuario 1ason en Hugging Face. Se distribuye en formato GGUF, pensado para su ejecución con llama.cpp y Ollama, y declara soporte para la tarea image-text-to-text (entrada de imagen y texto, salida de texto). El modelo cuenta con 11.766.034.176 parámetros según los metadatos del Hub y un repositorio de 44,2 GB, coherente con la publicación de múltiples cuantizaciones GGUF del modelo base de 12B.

Según las etiquetas de la model card, el ajuste se ha realizado mediante DPO con un objetivo declarado de debiasing, partiendo del modelo instructivo oficial de Google. El modelo está etiquetado únicamente con el idioma chino (zh), lo que sugiere que el ajuste se ha orientado a ese idioma, aunque no se detalla la composición del dataset ni el alcance real del entrenamiento.

Su relevancia es limitada y experimental: se trata de una publicación con cero descargas y cero likes en el momento de la consulta, con acceso restringido (gated) y sin documentación técnica detallada más allá de las etiquetas. Resulta útil como ejemplo de cuantización GGUF de Gemma 3 12B con ajuste DPO, pero no hay evidencia publicada de mejoras medibles frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada del modelo base google/gemma-3-12b-it; no se detalla en la informacion proporcionada) |
| Parametros totales | 11.766.034.176 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no detalladas; el repo de 44,2 GB sugiere varios niveles) |
| Idiomas soportados | Chino (zh) segun la etiqueta del Hub; no se detallan otros |
| Licencia | Gemma (licencia de Google para la familia Gemma) |
| Formato de pesos | GGUF |
| Modelo base | google/gemma-3-12b-it |
| Libreria | gguf (llama.cpp) |
| Acceso | Restringido (gated) en Hugging Face |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna del modelo en la información disponible. Al tratarse de un ajuste de google/gemma-3-12b-it, la arquitectura subyacente corresponde a la del modelo base de Google, pero esta ficha no puede detallar capas, tipo de atención ni configuración de visión sin datos adicionales.

Respecto al entrenamiento, las etiquetas indican que se ha aplicado DPO (Direct Preference Optimization) con un propósito declarado de debiasing sobre el modelo instructivo base. No se especifica el número de tokens de entrenamiento, la composición del dataset de preferencias, ni si hubo fases adicionales de SFT. Tampoco se documenta ninguna innovación técnica propia del ajuste (por ejemplo, decodificación especulativa o atención lineal). El pipeline declarado es image-text-to-text, lo que implica que el modelo conserva la capacidad multimodal del base, aunque no se detalla si el ajuste DPO afectó a la torre de visión o solo al componente de lenguaje.

## Capacidades

- Generación de texto conversacional, heredada de google/gemma-3-12b-it (etiqueta "conversational").
- Procesamiento multimodal de entrada: imagen y texto (pipeline image-text-to-text).
- Ajuste DPO orientado a reducción de sesgos según la model card.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Ejecución en llama.cpp y Ollama gracias al formato GGUF.
- Capacidades de tool calling, agentes, matemáticas o razonamiento avanzado: no disponibles en la información proporcionada.
- Capacidades multilingües: solo se declara chino (zh) en las etiquetas; no se confirma el resto de idiomas del modelo base.

## Casos de uso

- Inferencia local multimodal en chino: el modelo puede ejecutarse con llama.cpp u Ollama en equipos con GPU de consumo, recibiendo una imagen y una pregunta en chino para generar una descripción o respuesta textual, aprovechando el formato GGUF y el tamaño de 12B.
- Evaluación de técnicas de debiasing con DPO: investigadores interesados en medir el efecto de un ajuste DPO sobre sesgos en un modelo multimodal pueden usar este checkpoint como caso de estudio reproducible frente a google/gemma-3-12b-it.
- Prototipado de asistentes conversacionales en chino: la etiqueta "conversational" y el pipeline image-text-to-text permiten montar un chatbot con entrada de imagen en entornos de desarrollo sin infraestructura de servidor.
- Experimentación con cuantizaciones GGUF: el repositorio de 44,2 GB y la librería gguf lo convierten en un punto de partida para comparar calidad y latencia entre cuantizaciones de un modelo de 12B en hardware limitado.
- Integración en pipelines con endpoints compatibles: la etiqueta "endpoints_compatible" permite desplegarlo detrás de APIs compatibles con el ecosistema de Hugging Face para pruebas internas.
- Docencia y formación en ajuste fino: sirve como ejemplo práctico de publicación de un ajuste DPO sobre un modelo base multimodal con licencia Gemma y acceso restringido.
- Análisis de imágenes con salida textual en entornos sin conexión: al ser GGUF y ejecutable en local, puede usarse para tareas de captioning o VQA en chino donde no se permite enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 11,77B parámetros en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 7-8 GB de VRAM y las de 8 bits alrededor de 12-13 GB, pero estos valores son estimaciones generales y no datos publicados en la ficha.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 12 GB o más para cuantizaciones de 4 bits, aunque no se confirma en la documentación.
- Opciones de despliegue: llama.cpp y Ollama (declarados en las etiquetas); vLLM, TGI u otros no se mencionan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Acceso |
|---|---|---|---|---|---|
| 1ason/Gemma3-12B-v2 | 11,77B | No disponible | GGUF | Gemma | Restringido (gated) |
| google/gemma-3-12b-it | 12B (modelo base) | No disponible en esta ficha | Safetensors y otros | Gemma | Disponible en Hugging Face |
| Otras cuantizaciones GGUF de Gemma 3 12B | 12B | No disponible | GGUF | Gemma | Variable según autor |

La comparativa se limita al modelo base y a cuantizaciones equivalentes, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- No hay benchmarks publicados que respalden mejoras del ajuste DPO frente al modelo base; el efecto del debiasing no está cuantificado.
- El modelo está etiquetado solo en chino (zh); el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación: no evaluado en la información disponible, pero aplicable a cualquier modelo generativo de 12B sin datos de evaluación.
- Sesgos conocidos: el ajuste declara un objetivo de debiasing, pero no se especifican los sesgos mitigados ni su magnitud residual.
- Licencia Gemma: impone condiciones de uso comercial y restricciones específicas de Google; es necesario revisar los términos antes de un despliegue en producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad automática en pipelines.
- Publicación con cero descargas y cero likes: no hay evidencia comunitaria de calidad ni mantenimiento.
- El repositorio de 44,2 GB incluye presumiblemente múltiples cuantizaciones; no se detalla cuáles ni su calidad relativa.
- No se documenta la longitud de contexto efectiva, dato crítico para aplicaciones de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/1ason/Gemma3-12B-v2
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- Licencia Gemma: no se proporciona enlace directo en la información disponible.
