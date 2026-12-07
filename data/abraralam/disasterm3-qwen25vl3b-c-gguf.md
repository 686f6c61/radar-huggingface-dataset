# AbrarAlam/disasterm3-qwen25vl3b-c-gguf

## Resumen

DisasterM3-Qwen2.5VL3B-C es un modelo vision-lenguaje de 3.085.938.688 parámetros (aproximadamente 3B) especializado en evaluación de daños en edificios a partir de imágenes satelitales de antes y después de un desastre. Lo desarrolla el grupo 5 del proyecto CSE499B de la North South University (NSU), y parte del modelo base Qwen2.5-VL-3B-Instruct de Alibaba, afinado durante una época sobre el conjunto DisasterM3 utilizando las respuestas destiladas de un modelo mayor de 7B del mismo equipo.

El modelo resuelve una tarea concreta: responder preguntas en lenguaje natural sobre un par de fotografías satelitales (por ejemplo, cuántos edificios han quedado destruidos o qué tipo de desastre se observa) dentro de un sistema de evaluación de daños que funciona sin conexión. La variante publicada aquí es la (c) de su proceso de destilación, con semilla 42, y se distribuye cuantizada en 4 bits para llama.cpp, de modo que puede ejecutarse en el procesador de un portátil sin GPU ni acceso a internet.

Su relevancia es doble: por un lado, demuestra que un VLM de 3B cuantizado a Q4_K_M conserva la calidad del modelo en precisión completa en esta tarea (44,49 % frente a 43,74 % en el benchmark de DisasterM3); por otro, ofrece un caso práctico de despliegue en hardware de consumo para análisis de imágenes de teledetección en escenarios con recursos limitados o sin conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen2.5-VL: encoder visual ViT + proyector + LLM decoder) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens en la configuracion de referencia (`-c 4096`); limite nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M para el componente de lenguaje; F16 para el encoder visual y el proyector (mmproj) |
| Idiomas soportados | No disponible (el modelo base Qwen2.5-VL es multilingue, pero la ficha no detalla idiomas) |
| Licencia | Qwen research licence (uso exclusivamente de investigacion y no comercial) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-VL-3B-Instruct: un transformer denso con un encoder visual que procesa las imágenes y un proyector que las alinea con el espacio de tokens del decodificador de lenguaje. El entrenamiento adicional consistió en un ajuste fino de una época sobre el conjunto DisasterM3, usando como objetivos las respuestas generadas por el modelo de 7B del propio equipo, reformuladas con las opciones de respuesta visibles (variante (c) de la destilación, semilla 42). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

La innovación práctica del proyecto es la cadena de destilación y cuantización: se traslada el conocimiento de un modelo de 7B a uno de 3B y después se comprime a 4 bits, con verificación empírica de que la cuantización no degrada el rendimiento en la tarea objetivo. El paquete GGUF separa el componente de lenguaje (Q4_K_M, 1.929.901.152 bytes) del encoder visual y proyector (F16, 1.338.428.096 bytes), que se cargan mediante el parámetro `--mmproj` de llama.cpp.

## Capacidades

- Respuesta a preguntas visuales (VQA) sobre pares de imágenes satelitales de antes y después de un desastre.
- Evaluación de daños en edificios: recuento de edificios destruidos, identificación del tipo de desastre y otras preguntas del benchmark DisasterM3.
- Procesamiento conjunto de imagen y texto en un único turno conversacional, con soporte de plantilla de chat (`--jinja`).
- Ejecución totalmente offline en CPU, sin GPU ni conexión a internet.
- Capacidades generales heredadas del modelo base Qwen2.5-VL-3B-Instruct (comprensión de imágenes, texto y posible soporte de tool calling del base), aunque no se documentan ni garantizan en esta ficha.
- No se documentan modos de razonamiento extendido, audio ni otras capacidades especiales.

## Casos de uso

- Evaluación de daños tras catástrofes en zonas sin conectividad: el modelo responde preguntas sobre pares de imágenes satelitales directamente en un portátil, lo que permite a equipos de respuesta desplegados en campo analizar daños sin depender de infraestructura en la nube.
- Triaje rápido de imágenes de teledetección: dado un par antes/después, el sistema puede estimar cuántos edificios han quedado destruidos y priorizar las zonas que requieren inspección humana.
- Docencia e investigación en teledetección: sirve como referencia reproducible de un pipeline completo (destilación 7B→3B, cuantización y evaluación) para cursos y proyectos universitarios.
- Prototipado de asistentes de análisis geoespacial: al ser compatible con endpoints de llama.cpp, puede integrarse en aplicaciones locales que consulten el modelo mediante API HTTP.
- Clasificación del tipo de desastre: el modelo puede identificar si las imágenes corresponden a un terremoto, inundación u otro evento, lo que ayuda a enrutar los recursos de respuesta.
- Despliegue en hardware de consumo para validación de modelos: con 4,67 GB de pico de memoria y unos 84 s por pregunta en un Intel i9-13900H, es adecuado para pruebas de concepto y demostraciones sin GPU.

## Benchmarks y rendimiento

| Benchmark | Condicion | Resultado |
|---|---|---|
| DisasterM3 (10.675 preguntas, media de seis tareas) | 4 bits en GPU T4 | 44,49 % |
| DisasterM3 (10.675 preguntas, media de seis tareas) | Precisión completa | 43,74 % |
| DisasterM3 (10.675 preguntas, media de seis tareas) | Segunda semilla de entrenamiento | 46,81 % |
| DisasterM3 (360 preguntas) | CPU Intel i9-13900H, mismo archivo GGUF | 39,72 % |
| DisasterM3 (360 preguntas) | GPU T4, mismo archivo GGUF | 40,83 % (McNemar exacto p = 0,60) |

El consumo de memoria en CPU alcanza un pico de 4,67 GB y el tiempo por pregunta en el portátil es de aproximadamente 84 segundos. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en CPU el pico de memoria es de 4,67 GB.
- GPU recomendadas: el autor valida el modelo en una NVIDIA T4; cualquier GPU con al menos 6-8 GB de VRAM debería poder cargarlo, aunque no se documentan pruebas en otras tarjetas.
- Cabe en GPU de consumo: sí, por tamaño (los dos archivos GGUF suman unos 3,27 GB en disco), aunque las pruebas publicadas se centran en CPU y T4.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--mmproj`, `-c 4096`, `-np 1`, `--jinja` y `--image-max-tokens 768`; compatible con endpoints HTTP.
- Latencia y throughput: aproximadamente 84 s por pregunta en un Intel i9-13900H; no se dispone de datos de throughput en GPU más allá del benchmark de precisión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en DisasterM3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DisasterM3-Qwen2.5VL3B-C (este) | 3,09B | 4096 (config. de referencia) | 44,49 % (4 bits, T4) | Qwen research (no comercial) | GGUF en Hugging Face |
| Qwen2.5-VL-3B-Instruct (base) | 3,09B | No disponible | No disponible | Qwen research | Pesos originales en Hugging Face |
| Modelo 7B del mismo equipo (destilador) | No disponible | No disponible | No disponible en esta ficha | No disponible | No disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa se limita al resultado del modelo frente a su versión en precisión completa.

## Limitaciones y advertencias

- Licencia Qwen research: uso exclusivamente de investigación y no comercial; el uso en producción comercial requiere verificar los términos de la licencia del modelo base.
- Los datos de entrenamiento (DisasterM3, que incluye xBD) están bajo CC BY-NC-SA 4.0, lo que refuerza la restricción de uso no comercial.
- El modelo está especializado en una única tarea (evaluación de daños en edificios con imágenes satelitales); su rendimiento fuera de ese dominio no está documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en recuentos de edificios y clasificación de desastres; se recomienda validación humana en decisiones críticas.
- La ventana de contexto en la configuración de referencia es de 4096 tokens, adecuada para pares de imágenes con un número limitado de tokens visuales (`--image-max-tokens 768`), pero no para conversaciones largas.
- La latencia en CPU (unos 84 s por pregunta) limita su uso interactivo en portátiles.
- No se documentan sesgos específicos ni cobertura multilingüe; el modelo se ha evaluado únicamente en el benchmark DisasterM3.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de uso comunitario ni de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbrarAlam/disasterm3-qwen25vl3b-c-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/main/LICENSE
- Repositorio del proyecto (código y resultados): https://github.com/SmashNdashH/CSE499A-B
- Resultados completos: https://github.com/SmashNdashH/CSE499A-B/blob/main/Essential_task_delegation/Champion_Task/L3-results/full/L3/README.md
- Resultados en portátil: https://github.com/SmashNdashH/CSE499A-B/blob/main/Essential_task_delegation/Champion_Task/L3-results/laptop/README.md
- Dataset DisasterM3: https://huggingface.co/datasets/Kingdrone-Junjue/DisasterM3
- llama.cpp: https://github.com/ggml-org/llama.cpp
