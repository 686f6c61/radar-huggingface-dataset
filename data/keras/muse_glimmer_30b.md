# keras/muse_glimmer_30b

## Resumen

Muse Glimmer 30B es un modelo de lenguaje causal multimodal de 30.000 millones de parámetros publicado por Meta Superintelligence Lab y distribuido en formato KerasHub por el equipo de Keras. Se trata de un destilado de Muse Spark, disenado especificamente para tareas agenticas autonomas en hardware de consumo, lo que lo posiciona como una alternativa orientada a despliegues locales frente a modelos de escala similar que requieren infraestructura de servidor.

Arquitectonicamente es un decoder denso de 52 capas con un patron de atencion repetido [Local, Local, Local, Global] y ventana deslizante de 2048 tokens, atencion grouped-query con 32 cabezas de consulta y 2 de clave/valor, bloques SwiGLU y RoPE solo en las capas locales. Incorpora un encoder de percepcion ViT-G/14 de aproximadamente 1.800 millones de parametros que le permite procesar texto e imagenes intercalados, con una longitud de contexto de 131.072 tokens o mas.

El modelo se acompana de DFlash, un drafter de difusion por bloques de 5 capas y 2.560 millones de parametros que propone bloques de 16 tokens para decodificacion especulativa, siempre invocado desde el bucle de generacion del modelo objetivo y nunca de forma autonoma. La relevancia actual del modelo radica en su combinacion de contexto largo, capacidad multimodal y soporte de decodificacion especulativa en un paquete pensado para ejecucion local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso con atencion hibrida local/global (52 capas) y encoder ViT-G/14 |
| Parametros totales | 29,78B (modelo principal); 2,56B adicionales del drafter DFlash |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072+ tokens |
| Tipos de cuantizacion | No disponible (la model card recomienda carga en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos); codigo Keras bajo Apache 2.0 |
| Formato de pesos | Pesos KerasHub (preset `muse_glimmer_30b`); tamano del repo 59,6 GB |

## Arquitectura y entrenamiento

El modelo principal es un decoder causal denso de 52 capas que alterna tres capas de atencion local con ventana deslizante de 2048 tokens por cada capa de atencion global, lo que reduce el coste cuadratico en secuencias largas manteniendo acceso a contexto completo de forma periodica. Emplea atencion grouped-query con 32 cabezas de consulta y solo 2 cabezas de clave/valor, lo que disminuye la memoria de la cache KV. Las capas locales usan RoPE para codificacion posicional, mientras que las globales no lo aplican. Los bloques feed-forward son SwiGLU. El encoder de percepcion ViT-G/14 (aproximadamente 1.800 millones de parametros) procesa imagenes y las integra como parches en la secuencia de texto mediante el marcador `<|patch|>`.

El modelo se presenta como destilado de Muse Spark, aunque la model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La innovacion tecnica mas destacable es el drafter DFlash: una red companera de 5 capas y 2,56B de parametros que genera bloques de 16 tokens mediante difusion por bloques, condicionada por los estados ocultos del modelo objetivo. Este drafter acelera la decodificacion especulativa y, con muestreo greedy, produce exactamente la misma salida que la decodificacion greedy convencional.

## Capacidades

- Generacion de texto autoregresiva con contexto de 131.072+ tokens.
- Razonamiento multi-paso y descomposicion de tareas complejas.
- Uso de herramientas (tool calling / function calling) orientado a flujos agenticos.
- Codificacion agentica: generacion de codigo dentro de bucles de ejecucion y correccion.
- Comprension multimodal de texto e imagenes intercalados mediante el encoder ViT-G/14.
- Decodificacion especulativa acelerada mediante el drafter DFlash (bloques de 16 tokens).
- Muestreo configurable: greedy, top-k con temperatura, y samplers personalizados en KerasHub.
- Procesamiento por lotes de multiples prompts en una sola llamada a `generate()`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes autonomos locales: el modelo puede ejecutar bucles de razonamiento multi-paso con tool calling sobre hardware de consumo, adecuado para asistentes personales que orquestan APIs y sistemas de archivos sin depender de la nube.
- Analisis de documentos e imagenes combinados: gracias al encoder ViT-G/14 y al contexto de 131.072 tokens, puede procesar informes extensos con graficos o capturas intercaladas y responder preguntas sobre el conjunto completo.
- Asistencia a la programacion en local: su orientacion a codificacion agentica permite integrarlo en editores o terminales para generar, revisar y corregir codigo con acceso al contexto del repositorio.
- Automatizacion de soporte tecnico multi-turno: la ventana de contexto larga permite mantener historiales de conversacion extensos con documentacion adjunta sin truncar informacion relevante.
- Procesamiento de imagenes en pipelines de datos: el marcador `<|patch|>` permite insertar imagenes en prompts por lotes para tareas de descripcion, extraccion de informacion o clasificacion visual combinada con texto.
- Investigacion en decodificacion especulativa: el par modelo + drafter DFlash sirve como banco de pruebas reproducible para estudiar difusion por bloques y decodificacion especulativa en Keras, JAX, TensorFlow y Torch.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente con pesos Apache 2.0, encaja en escenarios donde los datos no pueden salir de la infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en bfloat16 ocupan aproximadamente 59,6 GB, por lo que la inferencia en precision nativa requiere del orden de 60-70 GB de VRAM contando cache KV y overhead. El drafter DFlash anade unos 5 GB adicionales en bfloat16.
- GPU recomendadas para bfloat16: A100 80 GB, H100 80 GB o configuraciones multi-GPU. Una RTX 4090 (24 GB) no puede alojar los pesos sin cuantizacion.
- GPU de consumo: cabe en tarjetas de 24 GB o menos solo mediante cuantizacion agresiva (no documentada en la model card); en ese caso se pierde la carga directa en bfloat16 que recomienda el autor.
- Opciones de despliegue: KerasHub con backend JAX, TensorFlow o Torch mediante `keras_hub.models.MuseGlimmerCausalLM.from_preset`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Aceleracion: el drafter `muse_glimmer_30b_assistant` reduce la latencia de decodificacion mediante bloques especulativos de 16 tokens; no se publican cifras de throughput ni de latencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con modelos de la misma categoria.

## Limitaciones y advertencias

- La model card indica explicitamente que el modelo no esta pensado para desplegarse como endpoint por si solo sin guardrails adicionales a nivel de sistema.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan tasas de error ni evaluaciones de fidelidad.
- No se especifican sesgos conocidos, composicion del dataset de entrenamiento ni procesos de alineacion (RLHF/DPO), lo que dificulta evaluar riesgos de sesgo.
- Idiomas soportados no documentados; el rendimiento fuera del ingles es desconocido.
- El drafter DFlash no debe usarse de forma autonoma: solo funciona correctamente invocado desde el bucle de generacion del modelo objetivo.
- La licencia Apache 2.0 permite uso comercial, pero el aviso de la model card sobre guardrails debe tenerse en cuenta en produccion.
- El tamano del repo (59,6 GB) y la ausencia de formatos cuantizados documentados complican el despliegue en hardware de consumo pese a la orientacion "local" del modelo.
- Los checkpoints se estaban subiendo en el momento de publicacion de la model card; la disponibilidad de todos los presets puede ser parcial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keras/muse_glimmer_30b
- Model card original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Licencia de pesos: https://huggingface.co/meta-models/Muse-Glimmer-30B/blob/main/LICENSE
- Documentacion de la API en Keras: https://keras.io/keras_hub/api/models/muse_glimmer/
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos KerasHub: https://keras.io/guides/keras_hub/upload/
- Codigo KerasHub (licencia Apache 2.0): https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Notebook de inicio rapido: proximamente (segun la model card)
