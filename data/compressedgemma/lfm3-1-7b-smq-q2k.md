# CompressedGemma/LFM3-1.7B-SMQ-Q2K

## Resumen

LFM3-1.7B-SMQ-Q2K es una cuantización GGUF de 2 bits (Q2_K) del modelo base LFM3-1.7B, publicada por el usuario CompressedGemma. El modelo emplea una técnica de entrenamiento con cuantización consciente (QAT, quantization-aware training) orientada a preservar la información general del modelo original durante la compresión agresiva a 2 bits, con el objetivo declarado de desplegarse en dispositivos de borde (edge devices) con recursos muy limitados.

El modelo cuenta con 1.728.801.600 parámetros totales según los datos de safetensors, y el repositorio ocupa 1,7 GB, lo que refleja el peso reducido de la cuantización Q2_K. La model card es extremadamente escueta: indica que está entrenado para preservar información general, que no es bueno en programación y que solo soporta inglés. No se proporcionan datos sobre arquitectura, contexto, composición del dataset ni proceso de entrenamiento.

La relevancia de esta ficha es limitada pero concreta: se trata de una opción de despliegue en hardware muy restringido donde no cabe un modelo de mayor precisión, con licencia Apache 2.0 que permite uso comercial. La información disponible es escasa y muchos parámetros técnicos quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K (GGUF, 2 bits) |
| Idiomas soportados | ingles unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base LFM3-1.7B en la documentación proporcionada. La model card no especifica si se trata de un transformer denso, un modelo híbrido o cualquier otra variante. Tampoco se detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El único dato técnico relevante es que el modelo fue sometido a un proceso de QAT (quantization-aware training) para preservar la información general durante la cuantización a 2 bits. Esta técnica implica entrenar el modelo simulando la cuantización durante el proceso de ajuste, de modo que los pesos se adapten a la precisión reducida y se minimice la degradación de calidad respecto a una cuantización post-entrenamiento convencional. El autor declara explícitamente que el resultado no es bueno en tareas de programación, lo que sugiere que la preservación de capacidades se centró en conocimiento general y conversación.

## Capacidades

- Generación de texto conversacional en inglés, orientada a preservar información general.
- Capacidad de razonamiento y conocimiento general limitada por la cuantización a 2 bits.
- Rendimiento deficiente en generación de código, según declaración explícita del autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no, solo inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Formato GGUF compatible con motores de inferencia de borde (llama.cpp y derivados).

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: el modelo está diseñado para ejecutarse en hardware con memoria muy limitada (Raspberry Pi, móviles, routers), donde un GGUF de 1,7 GB en Q2_K permite mantener conversaciones básicas en inglés sin conexión a la nube.
- Respuestas a preguntas frecuentes en kioscos o terminales embebidas: el conocimiento general preservado por el QAT permite responder consultas simples de dominio público en inglés con un consumo de memoria mínimo.
- Prototipado rápido de aplicaciones de chat offline: gracias a su tamaño reducido y licencia Apache 2.0, sirve para validar flujos conversacionales en entornos sin GPU antes de escalar a un modelo mayor.
- Clasificación y etiquetado de texto ligero: tareas de extracción de intención o categorización de mensajes cortos en inglés donde la latencia y el consumo importan más que la precisión máxima.
- Filtrado y moderación de contenido en el propio dispositivo: el modelo puede preclasificar texto en el borde para reducir el tráfico hacia servicios centrales, aunque su fiabilidad en 2 bits es limitada.
- Demostraciones educativas de cuantización QAT: útil para mostrar el impacto de la cuantización a 2 bits con entrenamiento consciente frente a cuantización post-entrenamiento, comparando salidas con el modelo base.
- No recomendado para generación de código en producción ni para tareas que requieran contexto largo o multilingüismo, según las propias limitaciones declaradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB para los pesos en Q2_K, más overhead de contexto y KV cache (estimación típica de 2-3 GB en total con contexto moderado; no confirmada por el autor).
- GPU recomendadas: no disponible. Por tamaño, cabe en GPUs consumer con 4 GB o más (GTX 1650, RTX 3050, etc.) y en iGPU con memoria unificada suficiente.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos 4 GB de VRAM; también en CPU y dispositivos ARM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia gestionados.
- Latencia y throughput estimados: no disponibles. En CPU de borde se espera un throughput bajo (del orden de pocos tokens por segundo), aunque no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-SMQ-Q2K | 1,73 B | no disponible | Q2_K | Apache 2.0 | Hugging Face |
| Modelo base LFM3-1.7B | 1,73 B (estimado) | no disponible | safetensors (full precision) | no disponible | no disponible en la informacion |
| Alternativas de ~1-2 B en Q2_K | no disponible | no disponible | Q2_K | variable | no disponible |

No se dispone de información suficiente sobre modelos comparables de la misma familia ni sobre sus resultados de benchmarks para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- La cuantización a 2 bits (Q2_K) degrada de forma notable la calidad respecto al modelo base, incluso con QAT; se esperan errores factuales y coherencia reducida.
- El autor declara explícitamente que el modelo no es bueno en programación.
- Solo soporta inglés; no hay soporte multilingüe.
- Riesgo elevado de alucinación por la compresión agresiva de pesos.
- No se documentan sesgos conocidos, pero al no conocerse el dataset de entrenamiento no se puede evaluar su sesgo.
- Longitud de contexto no documentada; no apto para tareas que requieran ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero la falta de documentación sobre el modelo base y su procedencia debe verificarse antes de desplegar en producción.
- No hay benchmarks publicados que respalden las capacidades declaradas.
- La model card es mínima; no hay garantías de soporte ni mantenimiento del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/CompressedGemma/LFM3-1.7B-SMQ-Q2K
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
