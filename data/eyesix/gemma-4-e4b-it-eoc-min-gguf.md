# Eyesix/gemma-4-E4B-it-eoc-min-GGUF

## Resumen

`Eyesix/gemma-4-E4B-it-eoc-min-GGUF` es una cuantización GGUF compacta del modelo `google/gemma-4-E4B-it`, publicada por el usuario Eyesix dentro de su serie EoC-Min, orientada a reducir al mínimo la huella de memoria manteniendo generación coherente en hardware local restringido. Se distribuye como un único archivo `gemma-4-E4B-it-eoc-min.gguf` de 2,61 GB (2.612,7 MB), compatible con `llama.cpp` y Ollama.

El modelo base es de Google (familia Gemma 4, variante E4B en su versión instruction-tuned) y los metadatos del Hub indican 7.518.069.290 parámetros en los pesos completos. La ficha de Hugging Face no publica detalles sobre arquitectura interna, longitud de contexto, idiomas ni dataset de entrenamiento, por lo que esos datos se marcan como no disponibles.

Su relevancia práctica es acotada pero concreta: ofrece un empaquetado de baja huella (2,6 GB) para ejecutar un modelo tipo 7,5B en CPU o GPU consumer, con licencia declarada Apache-2.0 en los metadatos y derivación explícitamente sujeta a la Gemma 4 License original. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que conviene tener en cuenta al evaluar su mantenimiento y soporte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, no especificada en detalle en la información disponible) |
| Parametros totales | 7.518.069.290 (pesos completos del modelo base, según metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado (EoC-Min); el nivel de cuantización concreto (Q4, Q3, etc.) no está indicado en la información disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 en metadatos del Hub; la model card indica que deriva de `google/gemma-4-E4B-it` y se redistribuye bajo la Gemma 4 License original |
| Formato de pesos | GGUF (archivo único `gemma-4-E4B-it-eoc-min.gguf`, 2,61 GB) |

## Arquitectura y entrenamiento

No disponible en la información proporcionada. La model card únicamente indica que se trata de una build GGUF compacta derivada de `google/gemma-4-E4B-it` y que su propósito es minimizar la huella de memoria manteniendo generación coherente en múltiples dominios sobre hardware local con recursos limitados. No se detallan la arquitectura concreta, el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineamiento.

Tampoco se especifica qué método de compresión emplea la serie EoC-Min (por ejemplo, poda más cuantización, calibración personalizada o cuantización estándar en `llama.cpp`). El autor remite a un repositorio hermano, `gemma-4-E4B-it-eoc-GGUF`, descrito como la build equilibrada por defecto de la serie, lo que sugiere que la variante Min prioriza tamaño sobre fidelidad de cuantización.

## Capacidades

- Generación de texto conversacional (pipeline declarado: `text-generation`).
- Capacidad declarada de generación coherente en múltiples dominios según el autor, orientada a equipos con memoria limitada.
- Uso como modelo base cuantizado para ejecución con `llama.cpp` (`llama-cli`) y Ollama (`ollama run hf.co/Eyesix/gemma-4-E4B-it-eoc-min-GGUF`).
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- El modelo base es una versión instruct (`-it`), por lo que se espera soporte de instrucciones; el alcance exacto (chat, código, matemáticas, tool calling, agentes, multimodalidad) no está documentado en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan modos de razonamiento extendido, visión, audio ni etiquetas think.

## Casos de uso

- Asistentes de texto en local para portátiles y equipos de sobremesa: con 2,61 GB de archivo GGUF, el modelo puede cargarse en CPU o en GPU consumer y atender tareas conversacionales y de redacción sin depender de servicios en la nube.
- Prototipado rápido de aplicaciones de chat con Ollama: el comando de ejecución documentado permite levantar un endpoint conversacional en minutos, útil para validar ideas antes de invertir en un modelo mayor.
- Procesamiento por lotes de textos en máquinas con poca VRAM: la reducción de huella permite ejecutar generación en entornos donde un 7,5B sin cuantizar no cabría, sacrificando algo de calidad a cambio de viabilidad.
- Integración en pipelines de `llama.cpp` para entornos de desarrollo: la CLI (`llama-cli -m ... -ngl 99 -fa on`) encaja en scripts y flujos automatizados de generación de borradores o resúmenes.
- Evaluación de calidad de compresión en investigación: el repositorio permite comparar la build Min con la build equilibrada (`gemma-4-E4B-it-eoc-GGUF`) para medir el coste de calidad de la compresión agresiva.
- Despliegue en entornos con restricciones regulatorias de residencia de datos: al ejecutarse localmente, evita enviar contenido sensible a APIs externas.
- Punto de partida para cuantizaciones propias: los pesos GGUF sirven como base para conversiones adicionales o integraciones en herramientas que consuman GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 2,61 GB; con punteros y buffer de contexto, una carga típica requiere aproximadamente 3-4 GB de memoria para el modelo, más el espacio del contexto (variable según la longitud de contexto, que no está documentada).
- GPU recomendadas: no hay recomendaciones del autor. Por tamaño, encaja en GPUs consumer como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB) con capas descargadas a GPU mediante `-ngl 99`, tal como sugiere el comando de ejemplo.
- Cabe en GPU consumer: sí, por tamaño; la VRAM exacta depende de la longitud de contexto no documentada.
- Opciones de despliegue documentadas: `llama.cpp` (`llama-cli`) y Ollama. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado en la informacion disponible |
|---|---|---|---|---|---|
| `Eyesix/gemma-4-E4B-it-eoc-min-GGUF` | 7.518.069.290 (base) | No disponible | GGUF, 2,61 GB | Apache-2.0 en Hub / Gemma 4 License en model card | Disponible, 0 descargas, 0 likes |
| `Eyesix/gemma-4-E4B-it-eoc-GGUF` (build equilibrada) | No disponible | No disponible | GGUF | No indicada en la información | Disponible según referencia del autor |
| `google/gemma-4-E4B-it` (base) | No disponible | No disponible | No disponible | Gemma 4 License | Disponible como modelo origen |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a disponibilidad, formato y licencia.

## Limitaciones y advertencias

- Calidad degradada por compresión: la propia model card indica que la serie busca el "memoria footprint viable más pequeño", lo que implica un compromiso explícito de fidelidad frente al modelo base.
- Metadatos incompletos: se desconoce el nivel de cuantización exacto, la longitud de contexto y los idiomas soportados, lo que dificulta planificar su uso en producción.
- Licencia ambigua en la documentación: los metadatos del Hub declaran Apache-2.0, pero la model card remite a la Gemma 4 License original del modelo base. Conviene verificar los términos aplicables antes de un uso comercial.
- Repositorio con 0 descargas y 0 likes: sin evidencia pública de validación comunitaria ni de mantenimiento continuado.
- Modelo base de terceros: cualquier problema de sesgo, alucinación o limitación del modelo de Google se hereda; el autor no documenta evaluaciones propias de sesgo ni de tasa de alucinación.
- Riesgo de alucinación: no se han publicado métricas de fiabilidad, por lo que no hay garantías cuantitativas sobre la precisión factual.
- Sin datos de rendimiento: no hay benchmarks que permitan estimar la pérdida de calidad respecto al modelo base.
- Autoría comunitaria: la cuantización la publica un usuario individual, no Google, por lo que no cuenta con aval oficial del fabricante del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Eyesix/gemma-4-E4B-it-eoc-min-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Build equilibrada de la serie: https://huggingface.co/Eyesix/gemma-4-E4B-it-eoc-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
