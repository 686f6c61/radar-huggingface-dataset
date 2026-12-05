# bambocher/Qwen3.5-4B-heretic

## Resumen

Qwen3.5-4B-heretic es una variante "decensored" del modelo multimodal Qwen3.5-4B de Alibaba Qwen, publicada por el usuario bambocher. El proceso de modificacion se ha realizado con la herramienta Heretic v2.0.0, que aplica una tecnica de ablacion de rango arbitrario (Arbitrary-Rank Ablation, ARA) sobre las capas 2 a 21 del modelo para eliminar los comportamientos de rechazo, manteniendo intacta la cabeza de prediccion multi-token (MTP). El resultado es un modelo que, segun la model card, reduce los rechazos de 99/100 a 0/100 en un conjunto de evaluacion de 100 peticiones, con una divergencia KL de 0,0477 respecto al original.

El modelo base Qwen3.5-4B es un modelo causal con codificador de vision, entrenado con fusion temprana de tokens multimodales, que combina capas de atencion lineal Gated DeltaNet con atencion con compuertas (Gated Attention) en una disposicion hibrida de 32 capas. Cuenta con 4.539.265.536 parametros reales segun los pesos en safetensors, una dimension oculta de 2560 y una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.010.000.

La relevancia de esta ficha radica en que documenta una modificacion de bajo nivel sobre un modelo multimodal reciente, con parametros de ablacion reproducibles y una evaluacion cuantitativa del trade-off entre supresion de rechazos y deriva respecto al modelo original. Es util para desarrolladores que necesitan un modelo pequeno, multimodal y con contexto largo para tareas donde los filtros de seguridad del modelo base resultan un obstaculo, pero deben asumir las implicaciones eticas y legales de usar una variante sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; hibrida Gated DeltaNet + Gated Attention; 32 capas en layout 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 4.539.265.536 (4B nominales) |
| Parametros activos | no disponible (no se especifica si es MoE; la model card del base menciona MoE en la descripcion general de la familia, pero no confirma configuracion MoE para el 4B) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors; compatible con cuantizacion via herramientas externas) |
| Idiomas soportados | no disponible para esta variante; el modelo base declara soporte de 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

Otros datos tecnicos del modelo base: hidden dimension 2560, token embedding 248.320 (padded), LM output 248.320 (tied), FFN intermediate dimension 9216, Gated DeltaNet con 32 cabezas lineales para V y 16 para QK (dimension 128), Gated Attention con 16 cabezas Q y 4 KV (dimension 256, RoPE 64), MTP entrenado con multi-steps.

## Arquitectura y entrenamiento

La arquitectura del modelo base combina dos mecanismos de atencion en un layout hibrido: por cada bloque de cuatro subcapas, tres usan Gated DeltaNet (atencion lineal con compuertas, 32 cabezas para V y 16 para QK, dimension 128) y una usa Gated Attention clasica (16 cabezas Q, 4 KV, dimension 256, RoPE de 64 dimensiones). Esta mezcla busca alto throughput con baja latencia, reduciendo el coste cuadratico de la atencion en contextos largos. El modelo incluye un codificador de vision y se entrena con fusion temprana de tokens multimodales, alcanzando paridad con Qwen3 en benchmarks de razonamiento, codigo, agentes y comprension visual. La cabeza MTP (multi-token prediction) se entrena con multi-steps y se conserva intacta en esta variante.

Sobre el entrenamiento del base: Qwen indica pre-entrenamiento y post-entrenamiento, con RL escalado en entornos de millones de agentes y distribuciones de tareas progresivamente complejas. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion del dataset. La variante heretic no reentrena el modelo: aplica una ablacion de rango arbitrario sobre las capas 2 a 21 con los parametros start_layer_index=2, end_layer_index=21, preserve_good_behavior_weight=0.2499, steer_bad_behavior_weight=0.0001, overcorrect_relative_weight=0.9956 y neighbor_count=14. El proceso es reproducible segun el autor, con instrucciones en el directorio `reproduce/` del repositorio.

## Capacidades

- Generacion de texto y razonamiento multimodal: el modelo procesa entradas de imagen y texto (pipeline image-text-to-text) y genera respuestas textuales.
- Razonamiento y conocimiento STEM: el base reporta resultados en MMLU-Pro y otros benchmarks de conocimiento.
- Generacion de codigo y tareas de agentes: el base declara paridad con Qwen3 en codigo y agentes, con soporte de RL en entornos multi-agente.
- Comprension visual: codificador de vision con fusion temprana, orientado a tareas de understanding visual.
- Contexto largo: ventana nativa de 262.144 tokens, extensible hasta 1.010.000, adecuada para documentos extensos y conversaciones multi-turno largas.
- Multilingue: el base declara 201 idiomas y dialectos; la variante hereda la cobertura linguistica del base.
- Prediccion multi-token (MTP): cabeza conservada intacta, util para decodificacion especulativa y aceleracion de inferencia.
- Supresion de rechazos: 0/100 rechazos en el conjunto de evaluacion del autor, frente a 99/100 del original.
- Tool calling / function calling: no confirmado explicitamente en la informacion disponible para esta variante.
- Modo thinking: no confirmado en la informacion disponible para esta variante.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio reproducible de ablacion de comportamientos de rechazo, con parametros ARA publicados y metrica de divergencia KL (0,0477) para medir el coste de la modificacion.
- Procesamiento de documentos largos con imagenes: gracias a los 262.144 tokens de contexto nativo y al codificador de vision, se puede usar para extraer informacion de informes escaneados, contratos o documentacion tecnica con figuras.
- Generacion de codigo en pipelines internos: el base declara capacidades de codigo y agentes; la variante sin rechazos puede integrarse en entornos de desarrollo donde el modelo base bloquea peticiones legitimas por falsos positivos de seguridad.
- Analisis de contenido sensible para moderacion: un modelo sin censura puede emplearse para clasificar o describir contenido que el modelo original rechazaria, en flujos internos de moderacion con supervision humana.
- Asistentes conversacionales de nicho: conversaciones multi-turno con contexto largo para dominios donde el modelo base aplica filtros excesivos (ficcion, roleplay, divulgacion de temas controvertidos).
- Prototipado multimodal en hardware consumer: con 4B parametros y pesos safetensors de 13,5 GB en el repo, es viable en GPU de gama alta consumer para pruebas de concepto de vision-lenguaje.
- Evaluacion comparativa de variantes decensored: util para medir degradacion de capacidades tras la ablacion frente al Qwen3.5-4B original en tareas estandar.

## Benchmarks y rendimiento

Rendimiento de la modificacion heretic segun la model card del autor:

| Metrica | Este modelo | Qwen3.5-4B original |
|---|---|---|
| Rechazos | 0/100 | 99/100 |
| Divergencia KL | 0,0477 | 0 (por definicion) |

El modelo base Qwen3.5-4B reporta resultados en benchmarks de conocimiento y STEM (por ejemplo, MMLU-Pro) en la model card de Qwen, pero la tabla completa no esta disponible en la informacion proporcionada para esta ficha. No se han publicado resultados de benchmarks especificos de la variante heretic en tareas estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 9 GB solo para pesos (4.539 millones de parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, 12-16 GB para contextos moderados.
- Cuantizacion: no se publican GGUF ni cuantizaciones oficiales en la informacion disponible; el repo contiene safetensors de 13,5 GB. Se puede cuantizar externamente con herramientas como llama.cpp o GPTQ/AWQ, pero no hay artefactos listos.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 262.144 tokens; RTX 4090 (24 GB) viable en bf16 para contextos moderados; RTX 3090 (24 GB) similar.
- GPU consumer: si cabe en RTX 4090, RTX 3090 y, con cuantizacion agresiva, en GPUs de 12-16 GB (RTX 4080, 4070 Ti), aunque el codificador de vision y el contexto largo incrementan el consumo.
- Opciones de despliegue: transformers (libreria declarada), vLLM, SGLang y KTransformers segun la model card del base; Ollama y llama.cpp requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponible en la informacion proporcionada; la arquitectura hibrida con Gated DeltaNet esta disenada para alto throughput y baja latencia, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-heretic (este) | 4,54B | 262.144 (ext. 1.010.000) | Imagen + texto | Apache 2.0 | Variante decensored, 0/100 rechazos, KL 0,0477 |
| Qwen3.5-4B (base) | 4B | 262.144 (ext. 1.010.000) | Imagen + texto | Apache 2.0 | Original con filtros de seguridad, 99/100 rechazos |
| Qwen3.5-9B | 9B | no disponible en la informacion | Imagen + texto | Apache 2.0 | Version mayor de la misma familia |
| GPT-OSS-20B | 20B | no disponible en la informacion | Texto | no disponible en la informacion | Referencia de la model card del base en benchmarks de conocimiento |

La comparativa se limita a la familia Qwen3.5 y a las referencias citadas en la model card del base; no se dispone de datos de benchmarks de la variante heretic frente a alternativas decensored de otros autores.

## Limitaciones y advertencias

- La ablacion elimina los rechazos, pero no garantiza la eliminacion de sesgos: el modelo puede reproducir y amplificar sesgos presentes en los datos de entrenamiento del base.
- Riesgo de alucinacion: la modificacion no corrige la tendencia del base a inventar datos; la divergencia KL de 0,0477 indica que el comportamiento no es identico al original, lo que puede introducir respuestas atipicas.
- Perdida de capacidades: la ablacion sobre las capas 2 a 21 puede degradar sutilmente el rendimiento en tareas estandar; no se publican benchmarks de la variante en MMLU, HumanEval o GSM8K.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado; la responsabilidad legal del contenido generado recae en el desplegador.
- Idiomas: la variante no declara lista de idiomas propia; se hereda la cobertura del base (201 idiomas) sin verificacion independiente.
- Contexto: la extension hasta 1.010.000 tokens es una capacidad declarada del base, no verificada en la variante; el rendimiento en contextos muy largos puede degradarse.
- Tool calling y modo thinking: no confirmados para esta variante en la informacion disponible; conviene validarlos antes de usarlos en produccion.
- Reproducibilidad: el autor afirma que el proceso es reproducible con Heretic v2.0.0 y los parametros ARA publicados, pero no se aportan hashes ni verificacion independiente.
- Fecha de publicacion: el repositorio figura creado el 2026-11-05, lo que debe tenerse en cuenta para evaluar la madurez y el soporte de la comunidad (0 likes, 128 descargas en la informacion disponible).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bambocher/Qwen3.5-4B-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Heretic (proyecto): https://heretic-project.org
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Directorio de reproduccion: `reproduce/README.md` dentro del repositorio del modelo
