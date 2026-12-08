# juanml82/Qwen4-35B-A3B-StyleTune-ninfer

## Resumen

Qwen4-35B-A3B-StyleTune-ninfer es un artefacto de pesos cuantizados en Q8 derivado de Gryphe/Qwen4-35B-A3B-StyleTune, publicado por el usuario juanml82. No se trata de un modelo entrenado desde cero ni de un fine-tuning original: es un empaquetado en formato ninfer del modelo base, pensado para ser ejecutado con la herramienta ninfer-all de iamwavecut. El modelo subyacente pertenece a la familia Qwen4 en su variante MoE de 35B de parámetros totales con 3B activos, según se deduce del identificador "35B-A3B".

La relevancia de esta ficha es acotada: el repositorio no aporta información técnica propia más allá del formato de empaquetado y la separación de ficheros. La model card remite explícitamente a los repositorios del modelo base y de la herramienta de inferencia para cualquier detalle sobre arquitectura, entrenamiento o uso. Cualquier dato no presente en la información disponible se marca como tal.

El modelo base es un style-tune orientado a escritura creativa, conversación y roleplay, en inglés, con licencia Apache 2.0. El artefacto ninfer conserva esa licencia y ese alcance lingüístico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el identificador sugiere MoE de la familia Qwen4; no confirmado en la información) |
| Parámetros totales | 35B (según el identificador del modelo; no confirmado en la model card) |
| Parámetros activos | 3B (según el identificador "A3B"; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8 (artefacto ninfer); el modelo base admite otras cuantizaciones no especificadas |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ninfer (expertos y tabla n-gram separados en dos ficheros); no es safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, los datos de entrenamiento ni el proceso de ajuste del modelo base en la información proporcionada. El identificador "Qwen4-35B-A3B" sugiere una arquitectura de mezcla de expertos (MoE) con 35B de parámetros totales y 3B activos por token, pero este dato no está confirmado en la model card ni en los metadatos del repositorio.

El artefacto en sí es un empaquetado Q8 para ninfer-all. La model card indica que los expertos y la tabla n-gram se distribuyen en dos ficheros distintos, y sugiere que la tabla n-gram podría intercambiarse con otros ficheros compatibles con ninfer. No se documenta el proceso de style-tune aplicado por Gryphe sobre el modelo Qwen4 original.

## Capacidades

- Generación de texto conversacional en inglés.
- Escritura creativa y style-tune orientado a prosa estilizada.
- Roleplay y diálogo multi-turno (etiquetas del repositorio: conversational, creative-writing, roleplay).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés según el campo language de la model card.

## Casos de uso

- Roleplay y narrativa interactiva: el style-tune del modelo base está orientado a mantener personajes y tono consistente en conversaciones largas; el artefacto Q8 permite ejecutarlo con ninfer-all en entornos de escritorio.
- Generación de ficción y prosa creativa: adecuado para borradores de relatos, descripciones y diálogos con estilo marcado, dado el ajuste específico de estilo del modelo base.
- Prototipado de asistentes conversacionales en inglés: útil para pruebas de concepto donde prime el tono y la fluidez sobre el razonamiento técnico.
- Experimentación con el formato ninfer: el repositorio sirve como ejemplo práctico de empaquetado Q8 con expertos y tabla n-gram separados, útil para quien quiera replicar el flujo con otros modelos compatibles.
- Intercambio de tablas n-gram: según la model card, la tabla n-gram podría sustituirse por otras compatibles con ninfer, lo que abre experimentos de decodificación especulativa o sesgo de estilo sin recargar los expertos.
- Evaluación local de modelos MoE de gran tamaño en hardware de consumo: la cuantización Q8 y el formato ninfer buscan reducir los requisitos de memoria frente a los pesos originales, aunque no se especifican cifras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Un modelo de 35B en Q8 requeriría del orden de 35 GB solo para pesos, pero este cálculo es una estimación genérica y no está confirmado para este artefacto.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño en Q8 probablemente exceda la VRAM de GPU de consumo de 24 GB, pero no hay dato oficial.
- Opciones de despliegue: ninfer-all (https://github.com/iamwavecut/ninfer-all). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| juanml82/Qwen4-35B-A3B-StyleTune-ninfer | 35B (3B activos, según identificador) | no disponible | Apache 2.0 | ninfer Q8 | Hugging Face, 0 descargas |
| Gryphe/Qwen4-35B-A3B-StyleTune (modelo base) | 35B (3B activos, según identificador) | no disponible | no disponible en esta ficha | safetensors presumiblemente | Hugging Face |
| Otros style-tune de la familia Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día: no hay evidencia de validación por parte de la comunidad.
- Es un artefacto de empaquetado, no un modelo original: cualquier problema de calidad, sesgo o alucinación proviene del modelo base Gryphe/Qwen4-35B-A3B-StyleTune, cuyas características no se detallan aquí.
- Solo soporta inglés; no es adecuado para producción en castellano ni otros idiomas.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es apto para pipelines automatizados que requieran function calling.
- El formato ninfer es específico de la herramienta ninfer-all; no es portable a vLLM, llama.cpp u otros runners sin conversión.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y de los datos de entrenamiento originales antes de desplegarlo.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible.
- La sustitución de la tabla n-gram por otras compatibles se menciona como posibilidad, no como función garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/juanml82/Qwen4-35B-A3B-StyleTune-ninfer
- Modelo base: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Herramienta de inferencia ninfer-all: https://github.com/iamwavecut/ninfer-all
