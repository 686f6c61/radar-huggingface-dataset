# kjarni-ai/DeepSeek-R1-Distill-Llama-8B

## Resumen

DeepSeek-R1-Distill-Llama-8B es un modelo de razonamiento de 8.030.261.248 parámetros desarrollado originalmente por DeepSeek, obtenido mediante ajuste fino de Llama-3.1-8B sobre 800.000 muestras generadas por DeepSeek-R1 y publicado en enero de 2025. El modelo escribe su cadena de razonamiento entre etiquetas think antes de emitir la respuesta final, lo que lo hace especialmente adecuado para matemáticas y código dentro de su rango de tamaño.

El repositorio analizado, kjarni-ai/DeepSeek-R1-Distill-Llama-8B, es un rehosting del modelo original sin modificaciones en los pesos: los ficheros safetensors, la configuración y el tokenizador son idénticos byte a byte a los de deepseek-ai/DeepSeek-R1-Distill-Llama-8B en la revisión 6a6f4aa4197940add57724a7707d069478df56b1. Su valor añadido es la integración con Kjarni, una librería nativa (Rust, con bindings para Python, C#, C++ y Go) que ejecuta el modelo localmente sin runtime de Python, servidor ni servicio en la nube.

El repositorio incluye además los pesos completos en precisión original (16,1 GB) y una cuantización Q4_K_M de 4,9 GB procedente de Unsloth, copiada sin cambios, lo que permite ejecución en CPU. Es relevante ahora porque ofrece un modelo de razonamiento de 8B con licencia MIT (sujeta además a la licencia de Llama 3.1) desplegable en hardware de consumo mediante una única librería nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B ajustado por DeepSeek) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | safetensors (precision original) y GGUF Q4_K_M (Unsloth) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT, sujeta adicionalmente a Llama 3.1 Community License y Acceptable Use Policy de Meta |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 8B parámetros con la arquitectura de Llama-3.1-8B. DeepSeek lo obtuvo mediante ajuste fino supervisado sobre 800.000 muestras de razonamiento escritas por DeepSeek-R1, el modelo de razonamiento grande de la misma familia. No se trata de un modelo MoE ni de una arquitectura híbrida: todos los parámetros se activan en cada token.

La innovación principal es el formato de salida: el modelo genera primero una cadena de razonamiento extensa entre etiquetas think y después la respuesta final, lo que mejora el rendimiento en tareas que requieren varios pasos. No se dispone en la información proporcionada de detalles sobre el número total de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO adicionales; la model card remite a la ficha original de DeepSeek para esos datos. El rehosting de kjarni-ai no introduce ningún cambio en pesos, configuración ni tokenizador.

## Capacidades

- Generación de texto conversacional con modo de razonamiento explícito previo a la respuesta.
- Razonamiento multi-paso: la cadena de pensamiento entre etiquetas think permite resolver problemas descompuestos.
- Matemáticas: el modelo original destaca en tareas aritméticas y de razonamiento cuantitativo para su tamaño.
- Generación de código: buen rendimiento relativo en tareas de programación según la ficha original.
- Separación de razonamiento y respuesta: la salida puede dividirse en el cierre de la etiqueta think para conservar solo la respuesta final.
- Ejecución local nativa mediante Kjarni en Rust, Python, C#, C++, Go y línea de comandos.
- Soporte de GPU (flag --gpu o device="gpu") y de CPU con los pesos de 4 bits.
- Tool calling, function calling, uso como agente autónomo, visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de razonamiento en local para desarrolladores: ejecutar el modelo con Kjarni en una estación de trabajo sin servidor ni Python, usando los pesos Q4_K_M de 4,9 GB para consultas de diseño de algoritmos y depuración conceptual.
- Tutoría de matemáticas y ciencias: el modo de razonamiento explícito permite mostrar al estudiante el proceso de resolución paso a paso, no solo el resultado, lo que encaja con el ajuste sobre muestras de DeepSeek-R1.
- Generación y revisión de código en entornos con requisitos de privacidad: al ejecutarse íntegramente en local mediante una librería nativa, el código del usuario no sale de la máquina, algo crítico en sectores regulados.
- Integración en aplicaciones de escritorio multiplataforma: los bindings de Kjarni para C#, C++ y Go permiten incrustar el modelo en aplicaciones nativas sin desplegar infraestructura de servidor.
- Prototipado rápido de pipelines de razonamiento: la salida estructurada con etiquetas think facilita el parseo del razonamiento y de la respuesta por separado en herramientas de evaluación.
- Educación y experimentación académica: un modelo de razonamiento de 8B con licencia permisiva y cuantización de 4 bits es adecuado para laboratorios con GPUs de consumo o solo CPU.
- Automatización de tareas de análisis que requieren cadena de pensamiento auditable: conservar el bloque de razonamiento permite revisar cómo llegó el modelo a una conclusión en entornos de cumplimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del rehosting elimina explícitamente la cifra de benchmark del modelo original y remite a la ficha de deepseek-ai/DeepSeek-R1-Distill-Llama-8B para consultar los datos de evaluación, que no se incluyen en la información proporcionada.

## Requisitos de hardware

- Pesos completos en safetensors: 16,1 GB, por lo que la inferencia en precisión original requiere del orden de 16-20 GB de VRAM o memoria unificada según el backend.
- Pesos cuantizados Q4_K_M: 4,9 GB, aptos para CPU y para GPUs de consumo con 6-8 GB de VRAM.
- GPU recomendadas: no especificadas en la información proporcionada; por tamaño, una RTX 4090 (24 GB) aloja los pesos completos y cualquier GPU de 8 GB o más aloja la versión de 4 bits.
- Cabe en GPU de consumo: sí, con la cuantización Q4_K_M en GPUs de 8 GB o superiores; los pesos completos requieren una GPU de gama alta con 24 GB o más.
- Opciones de despliegue: la vía documentada es Kjarni (CLI, Python, Rust, C#, C++, Go) con soporte de safetensors y GGUF; al ser pesos estándar de Llama 3.1, también son compatibles con otros runtimes de GGUF, aunque no se documentan en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada; la model card solo indica que los pesos de 4 bits generan más rápido en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento explicito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/DeepSeek-R1-Distill-Llama-8B | 8.030.261.248 | no disponible | Si (etiquetas think) | MIT + Llama 3.1 | Hugging Face, via Kjarni |
| deepseek-ai/DeepSeek-R1-Distill-Llama-8B | 8.030.261.248 | no disponible | Si (etiquetas think) | MIT + Llama 3.1 | Hugging Face (original) |
| Llama-3.1-8B (base) | 8.030.000.000 aprox. | no disponible | No | Llama 3.1 Community License | Hugging Face |

La comparativa se limita a los modelos directamente relacionados porque la información proporcionada no incluye datos de rendimiento que permitan contrastar con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Riesgo de alucinación: como todo modelo generativo, puede producir razonamientos plausibles pero incorrectos; la cadena de pensamiento no garantiza la veracidad de la conclusión.
- Sesgos: no se documentan sesgos específicos en la información proporcionada; al derivar de Llama 3.1 y de datos generados por DeepSeek-R1, hereda los sesgos de ambas fuentes.
- Idioma: los idiomas soportados no están disponibles en la información proporcionada; no se garantiza un rendimiento uniforme fuera del inglés.
- Longitud de contexto: no disponible; conviene consultar la ficha original antes de diseñar aplicaciones con contextos largos.
- Licencia: aunque el repositorio declara MIT, el modelo está sujeto además a la Llama 3.1 Community License y a la Acceptable Use Policy de Meta, con las obligaciones que ello implica para uso comercial a gran escala.
- Coste de razonamiento: el modelo genera cadenas de pensamiento de hasta aproximadamente mil palabras, lo que incrementa los tokens de salida, la latencia y el coste computacional frente a un modelo sin modo de razonamiento.
- Parseo necesario: la respuesta incluye razonamiento y respuesta final en el mismo texto; en producción hay que dividir la salida en el cierre de la etiqueta think.
- Mantenimiento: el repositorio es un rehosting de terceros (kjarni-ai) no afiliado a DeepSeek ni a Meta; las actualizaciones dependen del mantenedor del rehosting.

## Enlaces

- Repositorio analizado: https://huggingface.co/kjarni-ai/DeepSeek-R1-Distill-Llama-8B
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- Cuantización GGUF de Unsloth: https://huggingface.co/unsloth/DeepSeek-R1-Distill-Llama-8B-GGUF
- Documentación de Kjarni: https://kjarni.ai
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni (binarios C++): https://github.com/kjarni-ai/kjarni/releases/latest
- Bindings de Go: https://github.com/kjarni-ai/kjarni-go
