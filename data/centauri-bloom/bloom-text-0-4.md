# Centauri-Bloom/Bloom-Text-0.4

## Resumen

Bloom-Text-0.4 es un checkpoint de modelo de lenguaje base de tipo texto, preentrenado pero no ajustado para instrucciones ni para uso conversacional, desarrollado por el proyecto Centauri Bloom bajo el identificador Centauri-Bloom/Bloom-Text-0.4. Su propósito es servir como punto de partida para tareas de generación de texto y como base sobre la que aplicar ajuste fino posterior, dado que no incorpora alineación conversacional.

El modelo declara 197.655.552 parámetros según la model card, aunque los metadatos del Hub indican 210.238.464 parámetros en los pesos completos, una discrepancia que conviene tener en cuenta. Se distribuye en formato `safetensors` con configuración y tokenizador incluidos, y su licencia es Apache 2.0. El repositorio ocupa 254,4 GB, un tamaño desproporcionado para el número de parámetros declarado, lo que sugiere la inclusión de checkpoints de entrenamiento con estados de optimizador y RNG.

Su relevancia actual es limitada pero documentada: se trata de un experimento de preentrenamiento transparente, con manifiesto de dataset, receta e historial de sesiones publicados, lo que lo hace útil para estudiar dinámicas de entrenamiento y reproducibilidad más que para despliegue en producción. El checkpoint corresponde a la sesión 15, paso 51.748, con 3.391.356.928 exposiciones acumuladas de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (configuracion incluida en el repositorio) |
| Parametros totales | 197.655.552 segun model card; 210.238.464 segun metadatos del Hub |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con config.json y tokenizer.json) |

Datos adicionales del checkpoint: sesion de entrenamiento 15, paso 51.748, 3.041 pasos en la sesion (de 48.707 a 51.748), 10,00 horas de entrenamiento registradas en una sesion, mezcla de dataset identificada como "s5" y manifiesto de dataset con SHA-256 `66deab762ca171a8596a5e7fddf3a14bace7f3bae06c3c0c905a687e65252435`. El historial de entrenamiento se marca como incompleto (`history complete: False`).

## Arquitectura y entrenamiento

La model card no detalla el tipo de arquitectura (transformer denso, MoE, SSM o híbrida), aunque el pipeline declarado es `transformers` y la configuración completa se incluye en el repositorio, por lo que la arquitectura puede consultarse directamente en `config.json`. Tampoco se especifican el número de capas, dimensiones de atención, mecanismo de atención ni vocabulario.

El entrenamiento acumula 3.391.356.928 exposiciones de tokens sobre la mezcla de datos "s5", con un manifiesto verificable por SHA-256. No se documenta el uso de RLHF, DPO ni ningún otro método de alineación, coherente con la naturaleza de modelo base declarada. Tampoco se mencionan innovaciones técnicas como decodificación especulativa o atención lineal. El repositorio incluye un checkpoint reanudable completo con estado de optimizador, RNG, log de entrenamiento, receta y resumen de sesión, lo que facilita la reproducibilidad del proceso.

## Capacidades

- Generación de texto autoregresiva como modelo base preentrenado.
- Punto de partida para ajuste fino supervisado y otras técnicas de especialización.
- No es un modelo ajustado para instrucciones ni para chat; no se documenta seguimiento de instrucciones.
- Soporte de tool calling ni function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades de visión, audio o modo de razonamiento extendido: no disponibles.

## Casos de uso

- Ajuste fino para clasificación o etiquetado de texto: al ser un modelo base pequeño (en torno a 200 millones de parámetros), puede entrenarse con recursos modestos para tareas específicas de dominio con datasets propios.
- Experimentación en investigación sobre preentrenamiento: el repositorio publica manifiesto de datos, receta, log y checkpoint resumible, lo que permite reproducir y auditar el proceso de entrenamiento.
- Generación de texto en entornos con restricciones de memoria: el tamaño del modelo permite inferencia en GPU de consumo si se dispone de los pesos convertidos a cuantizaciones de 8 o 4 bits, aunque no se publican cuantizaciones oficiales.
- Completado de texto y prototipado de autocompletado: uso directo como modelo de lenguaje base en tareas de continuación de secuencia, evaluando su calidad antes de invertir en modelos mayores.
- Base para destilación o investigación comparativa: sirve como referencia de bajo coste para estudiar escalado, curvas de pérdida y efecto de la mezcla de datos "s5".
- Estudio de reproducibilidad y trazabilidad de entrenamiento: el historial de sesiones y el manifiesto con hash permiten verificar qué datos se usaron en cada paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de ~200 millones de parámetros en fp16 ocuparía aproximadamente 0,4 GB de pesos, y en int8 alrededor de 0,2 GB, sin contar memoria de activaciones ni caché KV, que dependen de la longitud de contexto (no documentada).
- GPU recomendadas: no disponibles. Por tamaño, cualquier GPU con al menos 4 GB de VRAM podría ejecutarlo en precisión completa o media, pero no hay validación publicada.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas como RTX 3060, RTX 4060 o superiores, siempre que se convierta a un formato de inferencia adecuado; no obstante, el repositorio solo contiene safetensors y no cuantizaciones GGUF.
- Opciones de despliegue: `transformers` (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados como soportados al no existir versiones GGUF ni documentación al respecto.
- Latencia y throughput: no disponibles.

Advertencia de almacenamiento: aunque los pesos del modelo ocupan unos pocos cientos de MB, el repositorio completo pesa 254,4 GB por incluir checkpoints de entrenamiento con optimizador. Descargar solo `model.safetensors`, `config.json` y `tokenizer.json` evita ese consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Centauri-Bloom/Bloom-Text-0.4 | ~198-210 M | no disponible | Apache 2.0 | Hugging Face, 164 descargas, 1 like | Modelo base de investigación con trazabilidad de entrenamiento |
| Alternativas de ~200 M | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para una comparativa cuantitativa con modelos de la misma categoría; los benchmarks y el contexto de este modelo no están documentados.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no debe usarse como asistente conversacional sin ajuste previo.
- Riesgo de alucinación no evaluado; no hay benchmarks publicados que permitan estimarlo.
- Idiomas soportados no declarados, por lo que no se puede garantizar calidad multilingüe.
- Longitud de contexto desconocida: no se puede planificar el uso en tareas que requieran ventanas largas.
- Sesgos conocidos no documentados; el dataset "s5" no está descrito en composición ni procedencia más allá del hash del manifiesto.
- Discrepancia entre el recuento de parámetros de la model card (197.655.552) y los metadatos del Hub (210.238.464): conviene verificar en `config.json`.
- Historial de entrenamiento marcado como incompleto, lo que limita la reproducibilidad completa pese a la publicación de la receta.
- Ecosistema muy reducido (164 descargas, 1 like) y sin cuantizaciones oficiales ni integraciones verificadas en motores de inferencia.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación de calidad y seguridad hace desaconsejable su uso en producción sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/Centauri-Bloom/Bloom-Text-0.4
- No se han encontrado otros enlaces relevantes (paper, blog, repositorio de código o demo) en la información proporcionada.
