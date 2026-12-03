# Aule14/Qwen3.8-27B-super-adapter-oQ4e-mtp

## Resumen

Qwen3.8-27B super-adapter oQ4e MTP es un checkpoint cuantizado del modelo Qwen3.8-27B de Qwen, publicado por el usuario Aule14. Integra en los pesos base el super-adapter PEFT de harness-hub, que combina tres adaptadores LoRA entrenados con refuerzo (RL) en entornos de agente como pi, Hermes Agent y OpenCode. El resultado es un modelo autónomo listo para inferencia local en el runtime oMLX, sin necesidad de cargar el adaptador por separado.

El checkpoint está cuantizado con el esquema propietario `oQ4e` de oMLX (4 bits con grupo de 64 y tensores sensibles a 5 bits), conserva los tensores MTP nativos y se distribuye en cuatro shards safetensors de aproximadamente 16 GiB. Está pensado para Apple Silicon (probado en M3 Ultra con oMLX 0.8.2) y no es compatible con llama.cpp ni con el formato GGUF.

Su relevancia práctica es que reduce la trayectoria de agente: en una prueba local con Hermes Agent completó más intentos correctos con un 16,7 % menos de llamadas al modelo, un 25,8 % menos de llamadas a herramientas y un 17,7 % menos de tokens totales que la base limpia cuantizada con la misma receta. El modelo base tiene 27.781.427.952 parámetros (unos 27,8 mil millones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5), con tensores MTP nativos para decodificación especulativa |
| Parametros totales | 27.781.427.952 (~27,8 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | oQ4e (4 bits, grupo 64, tensores sensibles a 5 bits); pesos base originales en BF16 |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (4 shards, ~16 GiB); no compatible con GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de la familia Qwen3.5 con 27,8 mil millones de parámetros. Sobre esa base, el super-adapter de harness-hub fusiona tres adaptadores LoRA entrenados con aprendizaje por refuerzo en tres entornos de agente distintos (pi, Hermes Agent y OpenCode). El merge se realizó en PEFT sobre los pesos BF16 originales y se verificó numéricamente comparando un tensor `q_proj` fusionado contra la expresión `base + (B @ A) * scale`, con error cero en esa comprobación. Se revisaron 256 módulos objetivo del LoRA.

La cuantización oQ4e de oMLX aplica 4 bits con grupo de 64 y eleva a 5 bits los tensores sensibles, preservando los 29 tensores MTP nativos que habilitan decodificación especulativa multi-token. El checkpoint final contiene 2.209 tensores, de los cuales 505 son escalas de cuantización. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y ruso.
- Razonamiento y resolución de tareas de codificación multi-paso (evaluado en tareas de código, datos y documentación).
- Uso de herramientas y function calling, optimizado por el entrenamiento RL en entornos de agente.
- Comportamiento agéntico con trayectorias más cortas: menos llamadas al modelo y a herramientas por tarea completada.
- Modo de razonamiento configurable (la evaluación usó `thinking=medium`).
- Decodificación especulativa mediante tensores MTP nativos, que acelera la generación por token.
- Integración con Hermes Agent, pi y OpenCode según los adaptadores que componen el super-adapter.

## Casos de uso

- Automatización de tareas de codificación en agentes: el modelo está entrenado con RL en OpenCode y Hermes Agent, por lo que encaja en pipelines donde un agente edita código, ejecuta pruebas y consulta herramientas con pocos pasos intermedios.
- Asistente de documentación técnica: en la evaluación local resolvió tareas de documentación dentro de la misma batería de código y datos, con contratos de salida verificables por graders ocultos.
- Agente de análisis de datos: las tareas evaluadas incluyen manipulación de datos; el modelo puede encadenar lectura de ficheros, transformación y generación de informes con menos iteraciones.
- Despliegue local en Apple Silicon: al estar cuantizado en oQ4e y ocupar ~16 GiB, cabe en un Mac con memoria unificada suficiente (probado en M3 Ultra) y permite inferencia privada sin GPU dedicada.
- Reducción de coste en bucles agénticos: al recortar un 17,7 % los tokens totales y un 25,8 % las llamadas a herramientas, es adecuado para flujos con muchas iteraciones donde el coste por trayectoria importa.
- Prototipado de agentes multilingües inglés-ruso: los idiomas declarados permiten construir asistentes para esos dos mercados sin ajuste adicional.
- Evaluación comparativa de adaptadores: sirve como referencia para medir el efecto de un super-adapter frente a la base limpia en el mismo runtime y receta de cuantización.

## Benchmarks y rendimiento

Los únicos datos publicados son la evaluación local del autor con Hermes Agent (3 tareas, 2 intentos por tarea y modelo, 6 intentos por modelo, `thinking=medium`, máximo 12 turnos, ejecución secuencial en el mismo servidor oMLX).

| Métrica (6 intentos) | Qwen limpio oQ4e MTP | Super-adapter oQ4e MTP | Cambio |
|---|---:|---:|---:|
| Grader PASS | 4/6 | 5/6 | +1 intento |
| Llamadas al modelo | 36 | 30 | -16,7 % |
| Llamadas a herramientas | 31 | 23 | -25,8 % |
| Tokens de prompt | 2.778.505 | 2.293.441 | -17,5 % |
| Tokens de completion | 27.296 | 16.491 | -39,6 % |
| Tokens totales | 2.805.801 | 2.309.932 | -17,7 % |
| Tiempo total | 1.111,178 s | 893,126 s | -19,6 % |
| Velocidad de decodificación agregada | 62,31 tok/s | 65,95 tok/s | similar |

Frente a la base BF16 limpia en el mismo harness, la ruta completa de BF16 limpio a super-adapter oQ4e MTP redujo el tiempo total de 1.943,954 s a 893,126 s. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~16 GiB para los pesos cuantizados en oQ4e; se necesita memoria adicional para el contexto y el runtime.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; probado en Apple M3 Ultra con oMLX 0.8.2.
- Cabe en GPU de consumo: no hay datos de soporte en GPUs NVIDIA consumer; el checkpoint está empaquetado para oMLX (Apple Silicon) y no es GGUF, por lo que no se puede usar en llama.cpp.
- Opciones de despliegue: oMLX (runtime objetivo); para llama.cpp existe la conversión GGUF del autor original en harness-hub. No se menciona soporte de vLLM o TGI para este checkpoint cuantizado.
- Latencia y throughput: ~62-66 tok/s de decodificación agregada en la prueba local con otros modelos residentes en el servidor; el tiempo total por trayectoria de agente fue de 893 s frente a 1.111 s de la base limpia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B super-adapter oQ4e MTP (este) | ~27,8 mil M | no disponible | oQ4e + MTP | Apache-2.0 | Hugging Face, formato oMLX |
| Qwen3.8-27B base limpio oQ4e MTP | ~27,8 mil M | no disponible | oQ4e + MTP | Apache-2.0 | Requiere cuantizar el base |
| Qwen3.8-27B super-adapter GGUF (harness-hub) | ~27,8 mil M | no disponible | GGUF (varias) | Apache-2.0 | Hugging Face, para llama.cpp |
| Qwen3.8-27B BF16 base | ~27,8 mil M | no disponible | BF16 | Apache-2.0 | Hugging Face |

La comparación directa con otras familias de modelos del mismo tamaño no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La evaluación se basa en 6 intentos por modelo: suficiente como prueba de ingeniería, no como ranking de calidad estadísticamente estable.
- Una de las tareas de inventario tenía un contrato de salida ambiguo y concentró la diferencia de calidad entre ambos modelos.
- La latencia absoluta se midió con otros modelos residentes en el mismo servidor, por lo que no es representativa de un despliegue dedicado.
- Los resultados locales solo aplican a Hermes Agent; no se evaluó localmente bajo pi ni OpenCode.
- La cuantización puede alterar el comportamiento del modelo; los números locales no sustituyen a los resultados BF16 y vLLM de los autores del adaptador.
- El checkpoint no es GGUF ni compatible con llama.cpp; requiere una versión compatible de oMLX y sus metadatos de cuantización.
- Solo se declaran los idiomas inglés y ruso; el rendimiento en castellano no está verificado.
- Licencia Apache-2.0, pero se recomienda revisar los repositorios upstream antes de redistribuir o desplegar comercialmente.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones específicas en la información disponible.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/Aule14/Qwen3.8-27B-super-adapter-oQ4e-mtp
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Super-adapter PEFT original: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Conversión GGUF del autor original: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter-GGUF
- Artículo en Hermes Agent: https://hermes-agent.ru/news/qwen38-super-adapter-hermes/
- Espejo en Telegra.ph: https://telegra.ph/Qwen38-s-adapterom-pod-Hermes-Agent-11-28
