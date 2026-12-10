# gtedgeai/Kenya-Schools

## Resumen

Kenya-Schools (publicado también como Chantilly Schools Tutor v2) es un ajuste fino del modelo google/gemma-4-12B-it orientado a tutoría educativa para estudiantes de secundaria de Kenia. Lo desarrolla GT Edge AI para Chantilly Schools y cubre asignaturas STEM, Humanidades y kiswahili, con respuestas en el idioma en que escribe el alumno. Se distribuye exclusivamente en formato GGUF, cuantizado con matriz de importancia (imatrix), lo que lo hace desplegable en hardware de consumo mediante llama.cpp u Ollama.

El modelo parte de una base de aproximadamente 11.900 millones de parámetros y se publica bajo licencia Apache 2.0, heredada del modelo base. Su relevancia actual reside en su especialización: en lugar de competir en capacidades generales, optimiza el formato de respuesta escolar (claro, breve y correcto) y el bilingüe inglés-kiswahili, un nicho poco cubierto por los modelos generalistas.

Se trata de una versión temprana pensada para pruebas docentes, no para producción final. El autor advierte explícitamente de posibles errores factuales, especialmente en geografía de Kenia, y recomienda revisión humana de las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de google/gemma-4-12B-it; detalles internos no disponibles) |
| Parametros totales | 11.907.350.576 (~11,9 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 16.384 tokens (configuración recomendada) |
| Tipos de cuantizacion | Q4_K_M (7,38 GB), Q5_K_M (8,55 GB), Q6_K (9,79 GB); todas con imatrix |
| Idiomas soportados | Inglés (en), kiswahili (sw) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp/Ollama); no se publican safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint instructivo google/gemma-4-12B-it, por lo que hereda la arquitectura transformer decoder-only del modelo base. No se han publicado detalles sobre la composición del dataset de ajuste fino, el número de tokens empleados ni si se aplicaron técnicas de RLHF o DPO; la model card solo indica el dominio (STEM, Humanidades y kiswahili para secundaria en Kenia) y el objetivo de formato de respuesta.

La innovación práctica está en el pipeline de cuantización: las tres variantes GGUF se generaron con matriz de importancia (imatrix), lo que preserva mejor la calidad en cuantizaciones bajas como Q4_K_M. El repositorio incluye además un `Modelfile` de Ollama con la plantilla, los parámetros y el system prompt exactos usados en las pruebas, lo que facilita reproducir el comportamiento evaluado.

## Capacidades

- Generación de texto conversacional con formato de respuesta escolar: claro, breve y correcto.
- Tutoría en STEM (matemáticas, ciencias), Humanidades y kiswahili.
- Respuesta en el idioma del alumno (inglés o kiswahili).
- Mantenimiento del formato de respuesta en el 97 % de los casos según la evaluación interna.
- Conversación multi-turno dentro de una ventana de 16.384 tokens.
- Despliegue local vía llama.cpp, llama-server y Ollama.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Tutoría de deberes en secundaria: el modelo responde dudas de matemáticas, ciencias y humanidades manteniendo el formato escolar breve, adecuado para alumnos de Grade 9.
- Apoyo bilingüe inglés-kiswahili: un estudiante puede plantear la pregunta en kiswahili y recibir la respuesta en ese idioma, lo que reduce la barrera lingüística en aulas mixtas.
- Despliegue en laboratorios escolares con hardware modesto: la cuantización Q4_K_M (7,38 GB) permite ejecutar el modelo en GPU de consumo o incluso en CPU con llama.cpp, sin depender de la nube.
- Pilotos docentes y evaluación en aula: al ser una versión temprana para pruebas con profesorado, encaja en programas de validación antes de un despliegue definitivo.
- Generación de material de repaso: el profesor puede pedir explicaciones cortas y correctas de un concepto para distribuirlas como apuntes, revisando previamente la salida.
- Asistente de refuerzo fuera del horario lectivo: integrado en una interfaz de chat local (Ollama), ofrece respuestas inmediatas cuando no hay docente disponible.
- Evaluación comparativa de ajustes finos educativos: sirve como referencia para equipos que investigan la especialización de modelos base en dominios curriculares concretos.

## Benchmarks y rendimiento

Evaluación interna del autor con 70 preguntas, puntuadas sobre 5 por un único juez LLM; los datos son indicativos.

| Modelo | STEM | Humanidades | Kiswahili | Global |
|---|---|---|---|---|
| Chantilly tutor v2 (este modelo) | 4,87 | 4,78 | 4,67 | 4,78 |
| Gemma 4 12B sin ajustar | no disponible | no disponible | no disponible | 4,66 |
| Qwen3.5 9B | no disponible | no disponible | no disponible | 4,38 |

Formato de respuesta mantenido: 97 % de los casos. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~8 GB para Q4_K_M, ~9 GB para Q5_K_M, ~10-11 GB para Q6_K, sumando overhead de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070/4080, RTX 4090; A100 o H100 para servir a varios usuarios.
- Cabe en GPU de consumo: sí, Q4_K_M en tarjetas de 8-12 GB; Q6_K requiere 12 GB o más.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (`ollama run hf.co/gtedgeai/Kenya-Schools:Q4_K_M`), y cualquier runtime compatible con GGUF.
- Parámetros de inferencia recomendados: temperatura 0,4, top_p 0,9, repeat_penalty 1,05, contexto 16.384.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Kenya-Schools (este modelo) | ~11,9 B | 16.384 | Tutoría secundaria Kenia, en/sw | Apache 2.0 | GGUF |
| google/gemma-4-12B-it | ~11,9 B | no disponible | Propósito general, instruct | Apache 2.0 (según este repo) | safetensors y otros |
| Qwen3.5 9B | ~9 B | no disponible | Propósito general | no disponible | no disponible |

La comparación de rendimiento solo existe en la evaluación interna del autor, donde este ajuste supera ligeramente a su base (4,78 frente a 4,66) y a Qwen3.5 9B (4,38), con la salvedad de que la muestra es pequeña y el juez único.

## Limitaciones y advertencias

- Versión temprana para pruebas docentes; no es una release final.
- Puede cometer errores factuales, en especial en detalles de geografía de Kenia; se recomienda revisión del profesorado.
- El benchmark interno es de 70 preguntas con un único juez LLM: baja fiabilidad estadística y posible sesgo del juez.
- Cobertura lingüística limitada a inglés y kiswahili; no se documenta soporte de otros idiomas.
- Solo se distribuyen pesos GGUF; no hay safetensors para reentrenamiento o ajuste adicional a partir de este checkpoint.
- No se documentan salvaguardas específicas frente a sesgos; al ser un ajuste educativo, conviene monitorizar respuestas sensibles en aula.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus condiciones deben verificarse antes de un despliegue productivo.
- No consta soporte de tool calling ni de agentes multi-paso, lo que limita su integración en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gtedgeai/Kenya-Schools
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio llama.cpp (runtime compatible): https://github.com/ggml-org/llama.cpp
- Ollama (runtime compatible): https://ollama.com
- Papers, blogs o demos adicionales: no disponibles en la información proporcionada.
