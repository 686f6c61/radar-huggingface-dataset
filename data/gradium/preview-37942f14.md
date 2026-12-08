# gradium/preview-37942f14

## Resumen

Gradium es una startup francesa especializada en IA vocal que desarrolla APIs de síntesis y transcripción de voz de baja latencia para agentes conversacionales. El repositorio `gradium/preview-37942f14` es un artefacto de vista previa publicado en Hugging Face bajo acceso restringido (gated), con un total de 92.107.968 parámetros y un tamaño de repo de 0,6 GB, lo que sugiere un modelo compacto orientado a tareas de voz más que a generación de texto general.

La información pública disponible es muy limitada: no se especifican la arquitectura, los idiomas soportados ni los datos de entrenamiento. El identificador "preview" y la licencia propietaria `gradium-preview` indican que se trata de una publicación preliminar, probablemente destinada a evaluación interna o a socios, no a un uso general en producción.

Por tanto, esta ficha recoge únicamente los datos verificables del repositorio y contextualiza el modelo dentro del ecosistema de Gradium, marcando explícitamente como "no disponible" todo aquello que no ha sido publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 92.107.968 |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors y GGUF) |
| Idiomas soportados | no disponible |
| Licencia | gradium-preview (licencia propietaria, acceso restringido) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo. El tamaño de 92,1 millones de parámetros y la presencia de pesos en formato GGUF apuntan a un modelo compacto, compatible con inferencia en CPU o GPU de gama baja, pero no se confirma si se trata de un transformer, un modelo convolucional, un encoder de audio o un componente vocacional específico dentro del stack de Gradium.

Tampoco se dispone de datos sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La única información contextual es que Gradium se presenta como una empresa centrada en voz (síntesis y transcripción de baja latencia), por lo que es plausible que este artefacto esté relacionado con esa línea de producto, aunque no puede confirmarse.

## Capacidades

- No se han documentado capacidades específicas en la información disponible.
- No se confirma soporte de generación de texto, razonamiento, código, matemáticas o visión.
- No se confirma soporte de tool calling ni function calling.
- No se confirma soporte de agentes o razonamiento multi-paso.
- No se confirma capacidad multilingüe.
- No se confirma ningún modo especial (thinking, audio, visión).
- El contexto de la empresa sugiere una posible orientación a tareas de voz, pero no hay evidencia técnica publicada que lo confirme para este checkpoint concreto.

## Casos de uso

No es posible detallar casos de uso concretos sin información sobre las capacidades del modelo. A continuación se indican escenarios plausibles únicamente a nivel de ecosistema, no verificados para este checkpoint:

- Evaluación interna por parte de socios de Gradium: el acceso gated y la etiqueta "preview" sugieren un uso controlado para pruebas de integración antes de un lanzamiento público.
- Integración en pipelines de voz: si el modelo forma parte del stack de síntesis o transcripción de Gradium, podría emplearse en aplicaciones de agentes conversacionales, aunque no hay confirmación técnica.
- Investigación comparativa: el tamaño compacto (92 M de parámetros) y la disponibilidad de GGUF permiten experimentación en entornos con recursos limitados, siempre que se acepten las condiciones de acceso.
- Despliegue en local: el formato GGUF facilita pruebas con llama.cpp u Ollama, aunque se desconoce si el modelo es compatible con esos runners.
- Fine-tuning específico: no se confirma que la licencia permita entrenamiento adicional.
- Uso comercial: la licencia `gradium-preview` y el acceso restringido hacen inviable el uso comercial sin autorización expresa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. Con 92,1 M de parámetros, en FP16 el peso ronda los 0,18 GB; en cuantización de 4 bits, aproximadamente 0,05 GB, aunque estas cifras son estimaciones teóricas y no confirman que el modelo sea desplegable en esos formatos.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) podría albergarlo, pero se desconoce si el modelo requiere hardware específico.
- Compatibilidad con GPU consumer: probable por tamaño, no confirmada.
- Opciones de despliegue: el repo incluye GGUF, lo que sugiere compatibilidad potencial con llama.cpp u Ollama; no se confirma compatibilidad con vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables de la misma categoría con información pública suficiente para establecer una comparación rigurosa. El contexto de Gradium (IA vocal) sugiere posibles comparaciones con otros modelos de voz compactos, pero no se dispone de datos verificables de este checkpoint.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face; no es un modelo de descarga libre.
- Licencia propietaria `gradium-preview`: no se conocen los términos exactos de uso comercial, redistribución o modificación.
- Ausencia total de documentación técnica: no se puede verificar arquitectura, contexto, idiomas ni capacidades.
- Riesgo de alucinación: no evaluable sin información sobre el entrenamiento y las tareas objetivo.
- Sesgos: no evaluables por falta de datos.
- Estado "preview": el artefacto puede cambiar o desaparecer sin aviso; no es apto para producción.
- Fecha de creación en 2026: el repositorio presenta una marca temporal futura respecto a la información contextual disponible, lo que refuerza su carácter preliminar o de prueba.
- No se debe asumir que el modelo realiza tareas de voz solo por la actividad de la empresa; la evidencia es insuficiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gradium/preview-37942f14
- Sitio web de Gradium: https://gradium.ai/
- Blog de lanzamiento: https://gradium.ai/blog/gradium
- Documentación de la API: https://docs.gradium.ai/fr/index
- Gradium Studio: https://studio.gradium.ai/
- Artículo en Le Monde sobre Gradium: https://www.lemonde.fr/economie/article/2025/12/02/gradium-nouvelle-start-up-francaise-specialiste-d-ia-vocale_6655699_3234.html
