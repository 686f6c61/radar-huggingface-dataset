# Jundot/Qwen3.8-27B-oQ3h-mtp

## Resumen

Qwen3.8-27B-oQ3h-mtp es una cuantizacion mixta de precision del modelo Qwen/Qwen3.8-27B, un modelo denso de vision-lenguaje de 27.000 millones de parametros construido sobre la arquitectura Qwen3.5. Lo publica el usuario Jundot, autor de la herramienta oMLX, y emplea el formato propietario oQh que requiere oMLX 0.8.0 o superior para cargarse. El checkpoint incluye el backbone de lenguaje, el codificador de vision y la cabeza de prediccion multi-token (MTP), con un total de 27.781 millones de pesos logicos comprimidos en 13.372 GiB.

El modelo resuelve el problema de desplegar un VLM de 27B en hardware con memoria limitada (equipos Apple Silicon principalmente, dado el uso de MLX) manteniendo una calidad cercana al modelo original en BF16. La innovacion clave de oQh es la rotacion de pesos mediante transformada de Hadamard antes de cuantizar, lo que reduce el numero de escalas necesarias y permite reasignar ese ahorro a mas bits en las tensores mas sensibles. El resultado es una divergencia KL notablemente menor que el formato oQe del mismo tamano.

La relevancia actual radica en que ofrece contexto nativo de 262.144 tokens, comprension de imagen y video, y una media efectiva de 3,903 bits por peso en el backbone de lenguaje (4,135 bits en el checkpoint completo), todo bajo licencia Apache-2.0. Es una opcion atractiva para investigación y despliegue local de asistentes multimodales con ventanas de contexto muy largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5 con capas Gated DeltaNet y Gated Attention; incluye codificador de vision y cabeza MTP |
| Parametros totales | 27.781.000 millones (pesos logicos); 6.276.813.040 parametros reales en safetensors |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | oQh mixta: 3, 4, 5, 6 y 8 bits con escala por fila, mas affine 4 y 6 bits con grupo 64 y BF16 para tensores criticos |
| Idiomas soportados | No disponible en la informacion proporcionada (la model card menciona prompts en 7 idiomas para evaluacion KL) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), requiere oMLX 0.8.0 o superior |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura hibrida que combina capas Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) y capas Gated Attention clasicas. Esta mezcla busca reducir el coste computacional y de memoria en contextos largos manteniendo la calidad de atencion completa en las capas donde es necesaria. El checkpoint incluye tres componentes diferenciados: el backbone de lenguaje (26.896 millones de pesos logicos, 12,221 GiB), el codificador de vision (0,461 millones, 0,858 GiB) y la cabeza de prediccion multi-token MTP (0,425 millones, 0,293 GiB), que permite decodificacion especulativa y generacion de varios tokens por paso.

La cuantizacion oQh parte del presupuesto de oQ3 y redistribuye los bytes ahorrados al eliminar escalas de grupo hacia codigos mas anchos en los tensores mas estrechos y sensibles. Antes de cuantizar, los pesos se rotan con una transformada de Hadamard, lo que reduce la necesidad de escalas. La distribucion resultante asigna el 48,4% de los pesos logicos a 4 bits, el 31,4% a 3 bits y el 7,7% a 5 bits, dejando el embedding de tokens, la cabeza de salida y la cabeza MTP en grupos affine. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 262.144 tokens.
- Comprension de imagen y video (pipeline image-text-to-text).
- Generacion de codigo y matematicas, segun las capacidades del modelo base Qwen3.8-27B.
- Decodificacion especulativa mediante la cabeza MTP incluida en el checkpoint.
- Capacidades multilingues (la model card evalua en 7 idiomas, aunque no se detallan).
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Modo thinking: no confirmado en la informacion proporcionada.

## Casos de uso

- Asistencia multimodal local en Apple Silicon: el checkpoint de 13,372 GiB cabe en equipos con 16-24 GB de memoria unificada, permitiendo desplegar un VLM de 27B en un MacBook Pro o Mac Studio sin GPU dedicada.
- Analisis de documentos largos con imagenes: gracias a los 262.144 tokens de contexto, se pueden procesar informes con tablas, graficos y texto extenso en una sola pasada.
- Comprension de video para resumenes: el codificador de vision y el contexto largo permiten ingerir secuencias de frames y generar descripciones o respuestas sobre el contenido.
- Generacion de codigo asistida en local: el modelo puede integrarse en editores o pipelines de CI/CD para autocompletado y revision, con la ventaja de no enviar codigo a servicios externos.
- Investigacion en cuantizacion: sirve como referencia para estudiar el impacto de la rotacion Hadamard y la asignacion mixta de bits en la calidad de un VLM de 27B.
- Prototipado de agentes multimodales: la cabeza MTP acelera la decodificacion, lo que reduce la latencia en bucles de razonamiento con multiples pasos.
- Evaluacion comparativa de formatos: util para comparar oQh frente a oQe y otras cuantizaciones MLX en tareas de traduccion, dialogo y codigo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si proporciona divergencia KL frente al modelo en BF16, que mide la perdida de calidad de la cuantizacion:

| Nivel | Tamano | FLORES+ KL (oQe -> oQh) | Aya KL (oQe -> oQh) | Code KL (oQe -> oQh) |
|---|---|---|---|---|
| oQ2 | 9,9 GiB | 0,19 -> 0,10 (-47%) | 0,21 -> 0,11 (-46%) | 0,13 -> 0,078 (-41%) |
| oQ3 | 12,2 GiB | 0,066 -> 0,040 (-39%) | 0,082 -> 0,040 (-51%) | 0,052 -> 0,037 (-28%) |
| oQ4 | 15,2 GiB | 0,016 -> 0,012 (-26%) | 0,018 -> 0,013 (-27%) | 0,013 -> 0,012 (-13%) |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13,372 GiB para el checkpoint completo en formato oQh; el backbone de lenguaje solo ocupa 12,221 GiB.
- GPU recomendadas: no aplica GPU dedicada; el formato MLX esta disenado para Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra).
- Cabe en consumer GPU: si, en equipos Apple con memoria unificada de 16 GB o superior (con margen ajustado en 16 GB; 24 GB o mas es recomendable).
- Opciones de despliegue: oMLX 0.8.0 o superior con soporte oQh (obligatorio). Otros motores MLX no pueden cargar el formato oQh.
- Latencia y throughput: no disponibles en la informacion proporcionada; la cabeza MTP esta pensada para acelerar la decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-oQ3h-mtp (este) | 27,781B logicos | 262.144 | oQh / MLX | Apache-2.0 | Hugging Face, requiere oMLX >= 0.8.0 |
| Qwen/Qwen3.8-27B (base) | 27B | 262.144 | BF16 safetensors | Apache-2.0 | Hugging Face |
| Mismo modelo en oQe oQ3 | 27B | 262.144 | MLX estandar | Apache-2.0 | Hugging Face, cualquier motor MLX |

No se dispone de datos de benchmarks para comparar el rendimiento frente a alternativas de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere oMLX 0.8.0 o superior con soporte oQh; versiones anteriores no pueden cargar el checkpoint.
- La cuantizacion a 3,903 bits medios en el backbone introduce cierta perdida de calidad respecto a BF16, cuantificada por la divergencia KL de la tabla anterior.
- No se detallan los idiomas soportados ni los sesgos conocidos del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado de forma especifica en esta cuantizacion.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base Qwen/Qwen3.8-27B por si impone condiciones adicionales.
- El formato oQh es propietario de oMLX, lo que limita la portabilidad a otros ecosistemas de inferencia.
- No hay informacion sobre tool calling, modo thinking ni capacidades de agente verificadas para este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jundot/Qwen3.8-27B-oQ3h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio oMLX: https://github.com/jundot/omlx
- Pull request del formato oQh: https://github.com/jundot/omlx/pull/5317
