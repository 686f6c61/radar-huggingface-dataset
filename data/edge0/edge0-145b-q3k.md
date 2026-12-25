# Edge0/Edge0-145B-q3k

## Resumen

Edge0-145B-q3k es una cuantización en 4 bits (GGUF q3k) de un modelo de tipo Mixture-of-Experts (MoE) con arquitectura "latent MoE", publicada por el usuario Edge0 y derivada del modelo base Qwen/Qwen3.8-Flash-Next. El modelo está etiquetado para inferencia en el borde (edge inference), con soporte para agentes y generación de código, y se distribuye bajo la licencia comunitaria propia edge0-community-model-1.0.

El repositorio ocupa 106,3 GB y acumula más de 70.000 descargas y 112 likes en el Hub de Hugging Face, lo que indica una adopción notable pese a ser una build derivada. El identificador del modelo sugiere 145.000 millones de parámetros en su versión completa, aunque los metadatos del Hub solo reportan 4.947.698.560 parámetros de pesos completos, una discrepancia que conviene tener en cuenta al planificar el despliegue.

La relevancia actual del modelo radica en su enfoque de cuantización agresiva (4 bits, formato q3k) combinada con una arquitectura MoE latente orientada a reducir el coste de inferencia en hardware limitado, un patrón cada vez más habitual para llevar modelos de gran escala a entornos de producción con presupuesto de VRAM restringido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE latente (latent MoE), transformer disperso |
| Parámetros totales | 145B (según el identificador del modelo); los metadatos del Hub reportan 4.947.698.560 parámetros de pesos completos |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits, formato q3k (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | edge0-community-model-1.0 (etiqueta `license: other`) |
| Formato de pesos | GGUF (cuantización q3k de 4 bits) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con una variante denominada "latent MoE" en las etiquetas del autor, lo que sugiere que el enrutamiento o la representación de los expertos se realiza en un espacio latente comprimido en lugar de sobre las activaciones completas. Esta aproximación busca reducir el coste computacional y de memoria del enrutamiento de expertos, algo coherente con la orientación a inferencia en el borde declarada en las etiquetas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. El modelo es una cuantización derivada de Qwen/Qwen3.8-Flash-Next, por lo que hereda las características del modelo base, pero la model card no detalla el proceso de cuantización ni los posibles ajustes posteriores. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Orientación explícita a tareas de agente (`agent`) y razonamiento multi-paso.
- Generación y asistencia de código (`coding`).
- Soporte de inferencia en el borde (`edge-inference`) mediante CUDA.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su integración en servicios de inferencia.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistencia de código en entornos locales: el modelo puede integrarse en IDE o editores mediante CUDA y el formato GGUF, ofreciendo autocompletado y generación de funciones sin depender de APIs externas, gracias a su orientación a `coding` y su compatibilidad con endpoints.
- Agentes autónomos de múltiples pasos: las etiquetas `agent` y `conversational` lo hacen adecuado para orquestar cadenas de herramientas y razonamiento secuencial en flujos de automatización, siempre que se valide el soporte real de tool calling en la práctica.
- Despliegue en el borde con VRAM limitada: la cuantización q3k de 4 bits reduce el footprint de memoria, permitiendo ejecutar el modelo en GPUs de consumo o estaciones de trabajo con presupuesto de VRAM restringido.
- Prototipado de pipelines de CI/CD: su compatibilidad con endpoints permite conectarlo a servicios de generación de tests o revisión de código en integración continua, aunque requiere validación previa de latencia y estabilidad.
- Investigación en arquitecturas MoE latentes: el modelo sirve como caso de estudio para evaluar el compromiso entre calidad y eficiencia de cuantizaciones agresivas sobre arquitecturas dispersas.
- Servicios de chat conversacional autoalojados: la etiqueta `conversational` y el formato GGUF facilitan su despliegue en infraestructura propia con herramientas tipo llama.cpp u Ollama, aunque la licencia comunitaria debe revisarse antes de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 106,3 GB, lo que sugiere que la inferencia completa requiere hardware de gama alta o bien una carga parcial con offloading.
- GPU recomendadas: no disponible; el modelo está etiquetado con `cuda`, por lo que se espera soporte en GPUs NVIDIA.
- Cabe en GPU de consumo: no confirmado; la cuantización de 4 bits sugiere que podría ejecutarse en GPUs de consumo de gama alta (por ejemplo, RTX 4090) solo si el tamaño efectivo de pesos tras la cuantización lo permite, dato no disponible.
- Opciones de despliegue: formato GGUF, compatible con llama.cpp y Ollama; también con endpoints compatibles con la librería `edge0`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Edge0-145B-q3k | 145B (según nombre); 4,95B en metadatos | no disponible | no disponible | edge0-community-model-1.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas MoE de 4 bits | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Discrepancia entre el nombre del modelo (145B) y los parámetros reportados en los metadatos del Hub (4,95B), lo que puede indicar que se trata de un subconjunto, una cuantización parcial o un error de etiquetado; conviene verificarlo antes de planificar el despliegue.
- La licencia edge0-community-model-1.0 es una licencia comunitaria propia; es imprescindible revisar sus términos antes de cualquier uso comercial.
- No se documentan idiomas soportados, por lo que el rendimiento multilingüe es incierto.
- No se dispone de benchmarks públicos, lo que impide evaluar su calidad frente a alternativas.
- Al ser una cuantización agresiva de 4 bits, es esperable cierta degradación de calidad respecto al modelo base, aunque no se cuantifica en la información disponible.
- Riesgo de alucinación no evaluado; se recomienda validación en producción.
- La longitud de contexto no está especificada, lo que limita la planificación de aplicaciones con ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Edge0/Edge0-145B-q3k
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
