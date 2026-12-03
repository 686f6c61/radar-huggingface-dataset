# fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e

## Resumen

Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e es una cuantización de 4 bits en formato MLX de un modelo de lenguaje de tipo mezcla de expertos (MoE) de 26.388.646.400 parámetros, publicado por el usuario fritskarl en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una combinación apilada de tres mejoras publicadas sobre el modelo base de Thinking Machines: la eliminación de rechazos de Unbound v3 (nokeepai), el razonamiento conciso de Fast (Lucebox) y un adaptador LoRA entrenado por refuerzo para el agente de programación pi (harness-hub). El resultado se cuantiza con oQ4e de oMLX para ejecutarse en Apple Silicon.

El modelo está orientado a su uso como agente de programación local, con capacidades de visión (pipeline image-text-to-text) y una ventana de contexto que, según la model card, permite ejecutar sesiones de agente realistas. Su relevancia actual radica en que combina un modelo MoE de 26B con cuantización de 4 bits en un repositorio de 16,9 GB, lo que lo hace desplegable en un MacBook Pro con chip M3 Max alcanzando 58 tok/s según el autor.

La ficha se basa exclusivamente en la información disponible en Hugging Face y en la model card del autor. Muchos datos técnicos (idiomas, contexto exacto, composición del entrenamiento, benchmarks estándar) no están publicados y se indican como no disponibles. El propio autor advierte de que las pruebas son limitadas (un Mac, un proyecto de agente pequeño y un subconjunto de 40 problemas de HumanEval) y de que el modelo está "superseded" por una versión final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con bucle (looped MoE), según tags y model card |
| Parametros totales | 26.388.646.400 (26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona pruebas con 64K de contexto en una RTX 5060 Ti para la variante GGUF) |
| Tipos de cuantizacion | 4 bits (oQ4e de oMLX); existe variante IQ3_M GGUF de 12 GiB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); variante GGUF disponible por separado |

## Arquitectura y entrenamiento

El modelo base es un MoE con bucle de 26,4B parámetros de Thinking Machines (Inkling-2-Mini). Sobre él se apilan tres modificaciones publicadas: Unbound v3 de nokeepai, que elimina los rechazos y añade un complemento "Prime" que hace que el modelo deje de deliberar y actúe, actuando sobre atención y expertos; Fast de Lucebox, que reduce aproximadamente a la mitad los tokens de razonamiento y actúa únicamente sobre `attn.wo_ud`; y un LoRA de harness-hub entrenado con RL como modelo detrás del agente de programación pi, que reduce el número de llamadas a herramientas para un mismo resultado y actúa sobre las proyecciones q/k/v/o de atención. El checkpoint combinado se cuantiza después con oQ4e de oMLX.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base, más allá de que el adaptador pi fue entrenado con RL. La model card menciona el uso de un drafter DFlash2 para decodificación especulativa a través de oMLX → Splash, lo que explica parte del rendimiento en tokens por segundo reportado.

## Capacidades

- Generación de texto y razonamiento, con modos de "thinking" configurables (`off` y `high` según las pruebas del autor).
- Capacidades de visión: el pipeline es image-text-to-text y la model card menciona uso de navegador y análisis de imágenes en el test de agente.
- Programación y agentes: entrenado específicamente como modelo detrás del agente de programación pi, con soporte de tool calling y ejecución de tareas multi-paso.
- Reducción de bucles en llamadas a herramientas: el autor reporta cero bucles de llamadas idénticas en 8 ejecuciones del test de agente.
- Razonamiento conciso gracias a la modificación Fast (aproximadamente la mitad de tokens de pensamiento).
- Modelo sin censura (uncensored): elimina rechazos y sigue instrucciones dañinas, según advierte el autor.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agente de programación local en Apple Silicon: el modelo está ajustado con el LoRA de pi para reducir llamadas a herramientas y tiempo hasta un resultado correcto; en el test del autor completó un proyecto Python + Pillow en una media de 3,9 minutos con 38 llamadas a herramientas.
- Automatización de tareas de mantenimiento de repositorios: dado un `NOTES.md` con elementos abiertos, el modelo puede retomar el trabajo, ejecutar tests y corregir código, como demuestra el test de la galería de fotos.
- Asistencia en tareas que requieren navegador: el test del autor incluye el uso del navegador de Orca para verificar el sitio generado, lo que indica capacidad de integración en flujos con herramientas externas.
- Procesamiento de imágenes en flujos de agente: al ser image-text-to-text, puede analizar capturas o imágenes dentro de una sesión de agente, por ejemplo para verificar resultados visuales.
- Despliegue en hardware de consumo: con 16,9 GB en oQ4e cabe en un MacBook Pro M3 Max y, en la variante IQ3_M GGUF de 12 GiB, en tarjetas NVIDIA de 16 GB como la RTX 5060 Ti con 64K de contexto.
- Generación de código en local sin conexión: al ejecutarse con MLX u oMLX en Apple Silicon, permite trabajar con un agente de código sin depender de APIs externas.
- Experimentación con modelos sin censura: para investigadores que necesiten estudiar el comportamiento de modelos sin rechazos, con la advertencia de responsabilidad que ello implica.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son pruebas propias de agente y un subconjunto de HumanEval de 40 problemas. No hay resultados de MMLU, GSM8K ni otros benchmarks estándar.

| Prueba | Resultado | Contexto |
|---|---|---|
| HumanEval (subconjunto de 40) en RTX 5060 Ti (IQ3_M GGUF) | 37/40 | Según model card |
| HumanEval (subconjunto de 40) en M3 Max con Splash | 38/40 | Según model card |
| Throughput en M3 Max (oQ4e, oMLX + Splash + DFlash2) | 58 tok/s | Según model card |
| Throughput en RTX 5060 Ti (IQ3_M GGUF) | 61 tok/s | Según model card |
| Throughput en M3 Max con Splash (variante GGUF) | 62,6 tok/s | Según model card |
| Test de agente en pi/Orca (8 ejecuciones) | 0 bucles, 38 llamadas a herramientas de media, 3,9 min de media (3,2 min con thinking `high`) | Según model card |
| Test de agente, 6 de 8 ejecuciones | 10/10 tests superados | Según model card |

El autor indica que la versión final del adaptador (Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e) completó el mismo test en 2,7 y 2,4 minutos frente a 3,3 y 3,7 de esta versión, sin bucles.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio oQ4e ocupa 16,9 GB; la variante IQ3_M GGUF ocupa 12 GiB.
- Apple Silicon: probado en MacBook Pro M3 Max con oMLX → Splash y drafter DFlash2, alcanzando 58 tok/s (62,6 tok/s en la variante GGUF con Splash).
- NVIDIA: la variante IQ3_M GGUF se probó en una RTX 5060 Ti con 64K de contexto completamente en GPU y 61 tok/s.
- GPU de consumo: cabe en tarjetas de 16 GB con la cuantización IQ3_M; para la oQ4e de 16,9 GB se requiere al menos 24 GB de memoria unificada o VRAM, aunque no se detalla en la información disponible.
- Opciones de despliegue: MLX y oMLX para Apple Silicon; llama.cpp y LM Studio para la variante GGUF.
- Latencia y throughput: 58 tok/s en M3 Max (oQ4e) y 61-62,6 tok/s en las configuraciones probadas; no hay datos de latencia por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e (este) | 26,4B (MoE) | no disponible | 58 tok/s en M3 Max; 38/40 HumanEval (subconjunto) | Apache 2.0 | Hugging Face, MLX |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e | 26,4B (MoE) | no disponible | 2,7 y 2,4 min en el test de agente (mejor que este) | Apache 2.0 | Hugging Face, MLX |
| Inkling-2-Mini-Unbound-v3-Fast-pi-IQ3_M-GGUF | 26,4B (MoE) | 64K en RTX 5060 Ti | 61 tok/s en RTX 5060 Ti; 37/40 HumanEval | Apache 2.0 | Hugging Face, GGUF |
| Inkling-2-Mini base (thinkingmachines) | 26B (MoE) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de comparación con modelos de otros autores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: Unbound elimina los rechazos y sigue instrucciones dañinas; el usuario es responsable del uso y del filtrado necesario en su aplicación.
- Pruebas limitadas: un solo Mac, un proyecto de agente pequeño ejecutado 8 veces y un subconjunto de 40 problemas de HumanEval; los resultados no son concluyentes.
- Versión obsoleta: el autor recomienda usar Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e, que usa el adaptador final y es más rápida; este repositorio se mantiene solo por reproducibilidad.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; el test del autor incluye un caso de honestidad sobre una imagen inexistente, pero no es una medida sistemática.
- Idiomas soportados: no disponible, por lo que no se puede garantizar un rendimiento multilingüe.
- Longitud de contexto: no disponible para esta cuantización; la referencia a 64K corresponde a la variante GGUF en una GPU concreta.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento sin censura puede implicar riesgos legales y de reputación que deben evaluarse.
- Dependencia de herramientas específicas: el rendimiento reportado depende de oMLX, Splash y el drafter DFlash2, no de un stack estándar.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e)
- [Versión final recomendada](https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e)
- [Variante IQ3_M GGUF](https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-IQ3_M-GGUF)
- [Unbound v3 (nokeepai)](https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound)
- [Fast (Lucebox)](https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF)
- [Adaptador pi (harness-hub)](https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview)
- [Modelo base (thinkingmachines)](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Agente pi (GitHub)](https://github.com/earendil-works/pi)
- [Orca (GitHub)](https://github.com/stablyai/orca)
