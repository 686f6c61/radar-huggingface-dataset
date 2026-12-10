# AbrarAlam/disasterm3-qwen25vl3b-c-gguf

## Resumen

DisasterM3-Qwen25VL3B-C es un modelo vision-lenguaje de 3.085.938.688 parámetros (aproximadamente 3B) obtenido por ajuste fino de Qwen2.5-VL-3B-Instruct sobre el conjunto de datos DisasterM3. Lo desarrolla el grupo 5 del proyecto CSE499B de la North South University (NSU), bajo el identificador AbrarAlam en Hugging Face. El modelo responde preguntas sobre pares de imágenes satelitales de antes y después de un desastre: cuántos edificios han sido destruidos, qué tipo de desastre ha ocurrido y otras cuestiones similares, dentro de un sistema offline de evaluación de daños en edificios.

La relevancia práctica del modelo está en su empaquetado: se distribuye en formato GGUF en dos ficheros, uno con la parte lingüística cuantizada a 4 bits (Q4_K_M) y otro con el codificador visual y el proyector en 16 bits, pensados para ejecutarse con llama.cpp sobre la CPU de un portátil, sin GPU y sin conexión a internet. El ajuste se realizó durante una época sobre las respuestas de un modelo hermano de 7B del mismo proyecto, re-preguntadas con las opciones de respuesta visibles (variante (c) de su destilación, semilla 42).

El modelo hereda la arquitectura multimodal de Qwen2.5-VL-3B-Instruct y su licencia de investigación Qwen, por lo que su uso queda restringido a fines de investigación y no comerciales. Su interés principal es como demostración de despliegue de un VLM especializado en teledetección sobre hardware de consumo, con resultados medidos en el benchmark de DisasterM3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen2.5-VL), con codificador visual y proyector separados en GGUF |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en la invocación de ejemplo con llama.cpp (`-c 4096`); el contexto nativo de Qwen2.5-VL-3B-Instruct no está indicado en la información disponible |
| Tipos de cuantizacion | Q4_K_M para el modelo lingüístico (1.929.901.152 bytes); F16 para el codificador visual y proyector (1.338.428.096 bytes); el modelo base admite además NF4 (bitsandbytes) según los resultados reportados |
| Idiomas soportados | no disponibles |
| Licencia | qwen-research (Qwen Research License), solo investigación y uso no comercial |
| Formato de pesos | GGUF (llama.cpp), con fichero `mmproj` separado para la parte visual |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un transformer multimodal que procesa imágenes mediante un codificador visual y un proyector que las alinea con el espacio de tokens del modelo lingüístico. En esta distribución GGUF, la parte lingüística se ha cuantizado a Q4_K_M y la parte visual se mantiene en F16 como fichero `mmproj` independiente, que se carga con el flag `--mmproj` de llama.cpp. El contexto configurado en la invocación de referencia es de 4096 tokens y se limita el número de tokens por imagen a 768 (`--image-max-tokens 768`).

El ajuste fino se realizó durante una época sobre el conjunto DisasterM3, utilizando como objetivo las respuestas de un modelo de 7B del mismo proyecto, reformuladas mostrando las opciones de respuesta (variante (c) de la destilación, semilla 42). No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El conjunto de datos DisasterM3, que incluye xBD, está bajo licencia CC BY-NC-SA 4.0.

## Capacidades

- Respuesta a preguntas visuales sobre pares de imágenes satelitales de antes y después de un desastre (conteo de edificios destruidos, tipo de desastre, evaluación de daños).
- Razonamiento multimodal sobre imágenes de teledetección en el dominio específico de evaluación de daños en edificios.
- Generación de texto conversacional en formato chat (etiqueta `conversational`), con soporte de plantilla Jinja (`--jinja`).
- Ejecución totalmente offline sobre CPU, sin GPU ni conexión a internet.
- Capacidades multilingües: no disponibles (heredadas del modelo base, no documentadas para este ajuste).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, audio): no disponibles.

## Casos de uso

- Evaluación de daños en edificios tras un desastre: el modelo recibe un par de imágenes satelitales de antes y después y responde cuántos edificios han sido destruidos, aprovechando su ajuste específico sobre DisasterM3 y xBD.
- Clasificación del tipo de desastre: a partir de las mismas imágenes, el modelo puede indicar qué tipo de evento ha ocurrido (terremoto, inundación, incendio, etc.), útil para triaje inicial en gabinetes de crisis.
- Despliegue en entornos sin conectividad: al ejecutarse con llama.cpp sobre CPU, encaja en operaciones de campo o zonas con infraestructura de red degradada, donde no hay GPU ni acceso a servicios en la nube.
- Asistencia a equipos de respuesta humanitaria: un portátil con el modelo puede responder consultas sobre imágenes satelitales de una zona afectada, reduciendo la dependencia de personal especializado para una primera estimación.
- Prototipado e investigación en teledetección: sirve como base para experimentar con destilación de modelos mayores (7B) a modelos pequeños (3B) en tareas de visión por satélite.
- Docencia y demostraciones: su tamaño (3,3 GB de repositorio) y su ejecución en CPU lo hacen adecuado para mostrar pipelines completos de VLM multimodal en cursos y talleres sin necesidad de hardware especializado.
- Validación de pipelines de cuantización: permite comparar el rendimiento de un mismo modelo en precisión completa, NF4 y Q4_K_M sobre el mismo benchmark, como ya se ha hecho en el proyecto.

## Benchmarks y rendimiento

| Evaluación | Modelo / precisión | Resultado |
|---|---|---|
| Benchmark DisasterM3 (10.675 preguntas, media de seis tareas) | Precisión completa | 43,74 % |
| Benchmark DisasterM3 (10.675 preguntas, media de seis tareas) | NF4 (bitsandbytes) en T4 | 44,49 % |
| Benchmark DisasterM3 (10.675 preguntas, media de seis tareas) | Precisión completa, segunda semilla de entrenamiento | 46,81 % |
| Subconjunto de 360 preguntas (60 por tarea) | GGUF Q4_K_M en CPU (Intel i9-13900H) | 39,72 % |
| Subconjunto de 360 preguntas (60 por tarea) | NF4 en T4 | 40,83 % |

En el subconjunto de 360 preguntas, la diferencia entre el GGUF en CPU y el modelo NF4 en GPU no es estadísticamente significativa (McNemar exacto, p = 0,60). El consumo máximo de memoria medido en portátil fue de 4,67 GB y el tiempo aproximado por pregunta de 84 segundos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en CPU el pico de memoria medido es de 4,67 GB. En GPU, el modelo NF4 se ejecutó en una T4 (16 GB).
- GPU recomendadas: T4 para la variante NF4; cualquier GPU con al menos 8 GB de VRAM podría alojar la versión Q4_K_M, aunque no se han reportado medidas específicas.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más de VRAM para Q4_K_M, aunque el diseño principal es para CPU.
- Opciones de despliegue: llama.cpp (llama-server), con los flags `-m 3b-c-Q4_K_M.gguf --mmproj mmproj-3b-c-f16.gguf --jinja --image-max-tokens 768`; el modelo base admite bitsandbytes NF4.
- Latencia y throughput: aproximadamente 84 segundos por pregunta en CPU Intel i9-13900H sin GPU, con 4,67 GB de pico de memoria. No se dispone de datos de throughput en GPU para estos ficheros GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en DisasterM3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DisasterM3-Qwen25VL3B-C (este) | 3,09B | 4096 en la invocación de ejemplo | 43,74 % (precisión completa); 39,72 % en subconjunto de 360 con Q4_K_M | qwen-research (no comercial) | GGUF en Hugging Face |
| Qwen2.5-VL-3B-Instruct (base) | 3,09B | no disponible en la información | no disponible para DisasterM3 | qwen-research | Hugging Face |
| Modelo hermano de 7B del proyecto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría (VLMs de 3B para teledetección) en la información proporcionada, por lo que la comparativa queda limitada al modelo base y al modelo de 7B del propio proyecto.

## Limitaciones y advertencias

- Licencia Qwen Research: uso restringido a investigación y fines no comerciales; cualquier despliegue comercial requiere revisar los términos de la licencia del modelo base.
- El conjunto de datos de entrenamiento (DisasterM3, que incluye xBD) está bajo CC BY-NC-SA 4.0, lo que refuerza la restricción de uso no comercial.
- Dominio muy estrecho: el modelo está ajustado para responder preguntas sobre pares de imágenes satelitales de antes y después de un desastre; su rendimiento fuera de ese dominio no está documentado y probablemente sea inferior al del modelo base.
- Riesgo de alucinación: como todo VLM, puede inventar conteos de edificios o tipos de desastre; los resultados de aproximadamente 40-44 % en el benchmark indican un margen de error considerable.
- Contexto limitado a 4096 tokens en la configuración de referencia, insuficiente para conversaciones largas o múltiples imágenes en una misma sesión.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto en castellano.
- Latencia alta en CPU (unos 84 segundos por pregunta), no apta para aplicaciones interactivas en tiempo real sin GPU.
- Los ficheros GGUF no se evaluaron sobre el benchmark completo, solo sobre un subconjunto de 360 preguntas, por lo que las cifras de cuantización tienen menor respaldo estadístico.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbrarAlam/disasterm3-qwen25vl3b-c-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/main/LICENSE
- Repositorio del proyecto (código y resultados): https://github.com/SmashNdashH/CSE499A-B
- Resultados de la segunda semilla: https://github.com/SmashNdashH/CSE499A-B/blob/main/Essential_task_delegation/Champion_Task/L3-results/full/L3/README.md
- Resultados en portátil: https://github.com/SmashNdashH/CSE499A-B/blob/main/Essential_task_delegation/Champion_Task/L3-results/laptop/README.md
- Dataset DisasterM3: https://huggingface.co/datasets/Kingdrone-Junjue/DisasterM3
- llama.cpp: https://github.com/ggml-org/llama.cpp
