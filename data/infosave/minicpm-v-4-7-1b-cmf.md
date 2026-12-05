# infosave/MiniCPM-V-4.7-1B-cmf

## Resumen

MiniCPM-V-4.7-1B-cmf es una redistribucion cuantizada del backbone de texto del modelo multimodal OpenBMB MiniCPM-V 4.7 1B, publicada por el usuario infosave bajo el formato propietario CMF (Cortiq Model Format) y ejecutable con el runtime `cortiq`. No es un modelo nuevo: es un empaquetado de los pesos del decodificador de lenguaje del modelo original, con la torre de vision, el proyector visual y los tensores de inyeccion de tokens visuales eliminados de forma intencionada. El resultado es un modelo estrictamente de texto que no procesa imagenes ni video.

El decodificador subyacente es un transformer denso de tipo `qwen3_5_text` con 24 capas, de las cuales 18 son capas de atencion lineal Gated DeltaNet y 6 son capas de atencion completa. Tiene un tamano oculto de 1024, una MLP de 3584 de ancho y un vocabulario de 248.094 tokens, con una ventana de contexto maxima declarada de 262.144 posiciones. El checkpoint original es un wrapper multimodal `minicpmv4_7`; esta publicacion conserva solo el decodificador de lenguaje.

La relevancia de esta ficha es doble: por un lado, documenta una opcion de despliegue muy ligera (menos de 1 GB en cuantizacion q4tp) para hardware con poca memoria; por otro, advierte de que se trata de un artefacto de terceros con formato y runtime no estandar (CMF y `cortiq`), sin benchmarks de calidad publicados y sin garantias de paridad con el modelo upstream. Es una pieza para evaluacion controlada, no un sustituto directo del MiniCPM-V original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso `qwen3_5_text` (18 capas Gated DeltaNet de atencion lineal + 6 capas de atencion completa) |
| Parametros totales | no disponible (repo de 1,8 GB; artefactos de 798 MB y 1,04 GB) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens segun config del checkpoint original |
| Tipos de cuantizacion | q4tp (cuerpo del decodificador en 4 bits, embedding y LM head en q8_2f, tensores recurrentes/de control en mayor precision) y q8_2f (matrices 2-D en 8 bits) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | CMF (Cortiq Model Format), dos ficheros: `MiniCPM-V-4.7-1B-q4tp.cmf` y `MiniCPM-V-4.7-1B-q8_2f.cmf` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso con una mezcla poco habitual de capas: 18 de las 24 capas usan Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente, y solo 6 usan atencion completa. Esta hibridacion reduce el coste computacional y de memoria del contexto largo frente a un transformer completamente atencional, a costa de una ruta de control recurrente que el empaquetado CMF mantiene deliberadamente en mayor precision para no degradar la estabilidad. El tamano oculto es 1024, la MLP tiene 3584 de ancho y el vocabulario alcanza 248.094 tokens, un tamano de embedding considerable para un modelo de este porte.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos, ni sobre si hubo RLHF, DPO u otras fases de alineamiento; la model card de esta redistribucion no los detalla y remite a la card upstream. Tampoco se documenta ninguna innovacion adicional como decodificacion especulativa: el autor indica explicitamente que el checkpoint no contiene tensores fisicos `mtp.*`, por lo que esta release no incluye cabeza MTP ni decodificacion especulativa, aunque la config upstream la anuncie. El empaquetado CMF aplica una politica de precision mixta por tensor: en el perfil q4tp, el embedding de 248k tokens y el LM head se mantienen en q8_2f para evitar acumular un segundo error de cuatro bits en los dos extremos del vocabulario.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante el tokenizer y la plantilla de chat embebidos en el fichero CMF.
- Razonamiento de proposito general y respuesta a instrucciones, con un modo de pensamiento controlable mediante la opcion `--no-think` del runtime.
- Generacion de codigo y explicaciones tecnicas, segun el uso tipico de un decodificador de esta familia (no verificado con benchmarks en esta release).
- Capacidades multilingues: no declaradas en la model card; el vocabulario de 248k tokens sugiere cobertura amplia, pero no hay lista oficial de idiomas para esta release.
- Soporte de tool calling / function calling: no documentado para esta release.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el contexto de 262k tokens lo permitiria en teoria, pero no hay validacion publicada.
- Vision: no soportada. La torre de vision, el merger/proyector, la inyeccion de tokens visuales y la ruta canvas M-RoPE estan ausentes por diseno.
- Audio: no soportado.

## Casos de uso

- Prototipado en equipos con poca VRAM: el perfil q4tp ocupa 798 MB, por lo que se puede cargar en GPUs de gama media y en Macs con memoria unificada limitada para probar pipelines de generacion de texto antes de escalar a un modelo mayor.
- Generacion de texto en el borde (edge) o en portatiles: al caber en memoria de una sola GPU consumer, sirve para asistentes locales de redaccion, resumen y clasificacion sin dependencia de la nube.
- Procesamiento de documentos largos: la ventana declarada de 262.144 tokens permite resumir o extraer informacion de contratos, informes o transcripciones extensas, aunque conviene medir el consumo de KV en cache antes de fijar el tamano real de contexto en produccion.
- Chat de soporte tecnico de bajo coste: con la plantilla de chat embebida y el modo `--no-think`, se puede desplegar un asistente de primera linea para preguntas frecuentes, derivando los casos complejos a un modelo mayor.
- Evaluacion comparativa de tecnicas de cuantizacion: los dos perfiles (q4tp y q8_2f) permiten medir el impacto de la precision en la calidad de salida sobre el mismo checkpoint, algo util para investigadores que estudian cuantizacion de modelos hibridos con atencion lineal.
- Generacion de codigo en herramientas de desarrollo local: integrable en editores o scripts CLI mediante `cortiq run` para autocompletado y explicacion de fragmentos, siempre que se valide la calidad en el dominio concreto.
- Base para experimentos de investigacion sobre arquitecturas hibridas: al conservar la ruta Gated DeltaNet en mayor precision, sirve para estudiar el comportamiento de capas de atencion lineal en tareas de texto sin el coste de un modelo multimodal completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica expresamente que la card no hace afirmaciones de perplejidad, calidad o throughput no medidas.

Los unicos datos de rendimiento publicados son de velocidad de decodificacion en un RTX A5000 (24 GB) con el perfil q4tp:

| Backend | Hardware | Throughput (tok/s) | Comando |
|---|---|---|---|
| CUDA (`CMF_GPU=cuda`, cortiq 0.8.89) | RTX A5000 24 GB | 280,6 - 330,6 | `cortiq bench --tokens 64` |
| Vulkan | RTX A5000 24 GB | 117,6 - 174,7 | `cortiq bench --tokens 64` |

No hay datos de latencia, throughput en CPU ni resultados en Apple Silicon publicados; el autor advierte que una conversion correcta o una prueba en CPU no equivalen a un resultado de rendimiento en Metal.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB para el perfil q4tp y 1,04 GB para q8_2f, solo para los pesos; hay que sumar la cache KV, que crece con la longitud de contexto y puede dominar el consumo en prompts largos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para contexto corto; el autor valida un RTX A5000 de 24 GB con CUDA y Vulkan.
- Cabe en GPU consumer: si, en tarjetas de gama media y baja con suficiente margen para la cache KV; tambien en Apple Silicon con memoria unificada.
- Opciones de despliegue: exclusivamente el runtime `cortiq` (instalable con `cargo install cortiq-cli --features cuda` para el backend CUDA). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato CMF propietario.
- Latencia y throughput: 280,6-330,6 tok/s en CUDA y 117,6-174,7 tok/s en Vulkan sobre RTX A5000, con decodificacion greedy y 64 tokens de benchmark; sin datos de CPU ni de Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Runtime / formato |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-1B-cmf (esta release) | no disponible (decodificador de 1B aprox.) | 262.144 | No (eliminada) | Apache-2.0 | cortiq / CMF |
| openbmb/MiniCPM-V-4.7-1B (upstream) | 1B aprox. | 262.144 | Si | Apache-2.0 | Transformers / safetensors |
| Qwen3-1.7B (referencia de la misma familia de decodificador) | 1,7B | no disponible en esta ficha | No | Apache-2.0 | Transformers, GGUF, vLLM |
| Llama 3.2 1B | 1,2B | 131.072 | No | Llama 3.2 Community License | Transformers, GGUF, Ollama |

La comparativa es orientativa: no hay benchmarks publicados para esta release que permitan situarla frente a las alternativas en calidad. La diferencia principal frente al upstream es la ausencia total de vision y el formato propietario; frente a Qwen3-1.7B y Llama 3.2 1B, la ventaja es el contexto declarado de 262k tokens y el footprint reducido, y la desventaja es el ecosistema limitado a `cortiq`.

## Limitaciones y advertencias

- No procesa imagenes ni video: la torre de vision, el proyector, la inyeccion de tokens visuales y la ruta canvas M-RoPE estan ausentes. Enviar `<|image_pad|>` o `<|video_pad|>` no activa vision; son texto plano.
- Formato y runtime propietarios: los ficheros CMF solo se ejecutan con `cortiq`, lo que limita la integracion con vLLM, TGI, llama.cpp u Ollama y ata el despliegue a un proyecto de un unico mantenedor.
- Sin benchmarks de calidad: no hay datos de perplejidad, MMLU, HumanEval ni similares; el autor pide validar en el dispositivo objetivo antes de desplegar.
- Sin cabeza MTP ni decodificacion especulativa, pese a que la config upstream la anuncie.
- Riesgo de alucinacion: inherente a un decodificador de este tamano, agravado por la ausencia de evaluaciones publicadas de fidelidad.
- Sesgos: no documentados en la model card; al no haber informacion sobre el dataset de entrenamiento, no se puede evaluar la composicion ni los sesgos resultantes.
- Idiomas: no se declara lista oficial; el comportamiento multilingue no esta verificado para esta release.
- Licencia Apache-2.0 heredada del modelo base, lo que permite uso comercial, pero el autor remite a la card upstream para la informacion completa de licencia, uso y seguridad.
- Consumo de memoria en contexto largo: la ventana de 262k tokens es teorica; la cache KV puede exceder la capacidad de GPUs pequenas, por lo que hay que medir antes de fijar el contexto en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/MiniCPM-V-4.7-1B-cmf
- Modelo base upstream: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Repositorio del formato CMF: https://github.com/infosave2007/cmf
