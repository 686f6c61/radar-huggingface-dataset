# Jundot/Qwen3.8-27B-oQ2h-mtp

## Resumen

Qwen3.8-27B-oQ2h-mtp es una cuantizacion mixta de precision del modelo Qwen/Qwen3.8-27B, un modelo denso de vision-lenguaje de 27.000 millones de parametros construido sobre la arquitectura Qwen3.5. Lo desarrolla el usuario Jundot mediante la herramienta oQ (omlx), un pipeline de cuantizacion de precision mixta orientado al ecosistema MLX de Apple. El checkpoint incluye el backbone de lenguaje, el codificador visual y la cabeza de prediccion multi-token (MTP), y esta empaquetado en el formato propietario oQh, que aplica una transformada de Hadamard a los pesos antes de cuantizarlos.

El objetivo del modelo es ofrecer una version de muy baja precision (3,407 bits por peso de media en el checkpoint completo, 3,152 en el backbone de lenguaje) que mantenga una divergencia KL reducida respecto al modelo BF16 original. Segun la model card, en el nivel oQ2 la divergencia KL baja un 41-47% frente al formato oQe del mismo tamano. El checkpoint ocupa 11,02 GiB en disco y esta pensado para ejecutarse en oMLX 0.8.0 o superior.

Es relevante porque permite desplegar un modelo de 27B con comprension de imagen y video y contexto nativo de 262.144 tokens en hardware Apple Silicon con un consumo de almacenamiento y memoria muy contenido, a costa de depender de una version concreta del motor oMLX y de un formato de cuantizacion no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas Gated DeltaNet y Gated Attention (arquitectura Qwen3.5), con codificador visual y cabeza MTP |
| Parametros totales | 27,781B (26,896B backbone de lenguaje, 0,461B codificador visual, 0,425B cabeza MTP) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | oQh mixta: 2, 3, 4 y 5 bits con escala por fila; affine 3, 4 y 5 bits con grupo 64; tensores en BF16 |
| Idiomas soportados | No disponible (la model card menciona prompts en 7 idiomas para evaluacion, sin listarlos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato oQh (MLX), requiere oMLX 0.8.0 o superior |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de la familia Qwen3.5 con un diseno hibrido que combina capas Gated DeltaNet (mecanismo de atencion lineal recurrente) con capas de Gated Attention clasica. Incorpora un codificador visual para comprension de imagen y video, y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa y generacion de varios tokens por paso. El contexto nativo es de 262.144 tokens.

Sobre el entrenamiento del modelo base no se aporta informacion en la model card (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se detalla es el proceso de cuantizacion: oQh aplica una transformada de Hadamard a los pesos antes de cuantizarlos, lo que reduce el numero de escalas necesarias y permite reasignar el espacio ahorrado a mas bits en los tensores mas sensibles. La distribucion resultante concentra el 70,8% de los pesos en 3 bits con escala por fila, el 10,9% en 2 bits, y deja en BF16 solo el 1,86% (0,516B parametros). El embedding de tokens, la cabeza de salida y la cabeza MTP se mantienen en grupos affine. La model card indica que se trata de un checkpoint legacy (oQh v1) que se actualizara al formato oQh v2 (trellis).

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 262.144 tokens.
- Comprension de imagen y video (pipeline image-text-to-text).
- Razonamiento y matematicas heredados del modelo base Qwen3.8-27B.
- Generacion de codigo (la model card evalua la cuantizacion con fuentes Python).
- Prediccion multi-token (MTP) para decodificacion especulativa y mayor velocidad de generacion.
- Capacidades multilingues: la evaluacion usa prompts en 7 idiomas (FLORES+ y Aya), aunque la lista concreta no se detalla.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos con imagenes en local: el modelo acepta entradas image-text y un contexto de 262.144 tokens, lo que permite procesar informes extensos con graficos y tablas en un solo paso sobre un Mac con Apple Silicon.
- Asistente de codigo en el editor: el checkpoint de 11 GiB cabe en la memoria unificada de un MacBook Pro de gama alta y permite autocompletado y explicacion de codigo sin conexion a servicios externos.
- Transcripcion y resumen de video: al soportar video, se puede usar para generar descripciones, resumenes o indices de contenido audiovisual en flujos de trabajo locales.
- Procesamiento por lotes de documentacion multilingue: la evaluacion con FLORES+ y Aya sugiere un comportamiento razonable en traduccion y generacion en varios idiomas, adecuado para pipelines de localizacion.
- Prototipado de agentes conversacionales: la ventana de contexto larga permite mantener historiales extensos de conversacion y documentos de referencia en memoria.
- Investigacion sobre cuantizacion de baja precision: el checkpoint sirve como referencia para medir la perdida de calidad (KL) de tecnicas como la rotacion de Hadamard en modelos de 27B.
- Inferencia en entornos con restricciones de memoria: con 11 GiB en disco y 3,4 bits por peso, permite ejecutar un modelo de 27B donde un checkpoint BF16 no cabria.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Solo incluye medidas de divergencia KL respecto al modelo BF16, que miden la perdida de calidad introducida por la cuantizacion:

| Nivel | Tamano | FLORES+ KL, oQe -> oQh | Aya KL, oQe -> oQh | Codigo KL, oQe -> oQh |
|---|---|---|---|---|
| oQ2 | 9,9 GiB | 0,19 -> 0,10 (-47%) | 0,21 -> 0,11 (-46%) | 0,13 -> 0,078 (-41%) |
| oQ3 | 12,2 GiB | 0,066 -> 0,040 (-39%) | 0,082 -> 0,040 (-51%) | 0,052 -> 0,037 (-28%) |
| oQ4 | 15,2 GiB | 0,016 -> 0,012 (-26%) | 0,018 -> 0,013 (-27%) | 0,013 -> 0,012 (-13%) |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 11,8 GB de repositorio (11,02 GiB de pesos).
- Memoria: al ser un checkpoint MLX, los pesos se cargan en memoria unificada; se necesita al menos el tamano del checkpoint mas el overhead del motor y la cache KV. Para contexto largo, la cache KV crece de forma significativa y puede requerir decenas de GB adicionales.
- GPU: no aplica GPU dedicada; esta disenado para Apple Silicon (M-series) con memoria unificada. No se especifican modelos concretos de chip en la informacion proporcionada.
- Cabe en consumer GPU: no es un formato para GPU NVIDIA/AMD; requiere el motor oMLX.
- Despliegue: exclusivamente oMLX 0.8.0 o superior con soporte oQh. No es compatible con llama.cpp, Ollama, vLLM ni TGI, que no reconocen el formato oQh.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor |
|---|---|---|---|---|---|
| Qwen3.8-27B-oQ2h-mtp | 27,781B | 262.144 | oQh (MLX) | Apache-2.0 | oMLX >= 0.8.0 |
| Qwen/Qwen3.8-27B (BF16) | 27,781B | 262.144 | safetensors | Apache-2.0 | MLX, vLLM, TGI, etc. |
| oQe del mismo modelo (referencia de la model card) | 27,781B | 262.144 | MLX estandar | Apache-2.0 | Cualquier motor MLX compatible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento en tareas con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Formato propietario: requiere oMLX 0.8.0 o superior; versiones anteriores no pueden cargar el checkpoint. No funciona en llama.cpp, Ollama, vLLM ni TGI.
- Checkpoint legacy: la model card advierte que es oQh v1 y que se actualizara a oQh v2 (trellis), por lo que puede quedar obsoleto.
- Cuantizacion agresiva: 3,407 bits por peso de media implican perdida de calidad respecto al BF16; la divergencia KL medida es de 0,10-0,11 en oQ2, lo que puede traducirse en degradacion en tareas complejas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Idiomas: no se lista el conjunto exacto de idiomas soportados; solo se mencionan 7 idiomas en la evaluacion.
- Uso comercial: la licencia Apache-2.0 lo permite, pero la dependencia del motor oMLX y del formato oQh puede condicionar el despliegue en produccion.
- Tool calling y agentes: no se confirma su soporte en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jundot/Qwen3.8-27B-oQ2h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio oQ / omlx: https://github.com/jundot/omlx
- Pull request del formato oQh: https://github.com/jundot/omlx/pull/5317
