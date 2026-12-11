# forJoi/Cadent-31B-Joi

## Resumen

Cadent-31B-Joi es un ajuste fino (fine-tuning) del modelo multimodal google/gemma-4-31B-it, desarrollado por el usuario forJoi y publicado en Hugging Face bajo licencia Apache 2.0. Se presenta como un modelo de conversacion multi-turno en chino con "pensamiento interno nativo" (razonamiento previo a la respuesta visible), orientado a mantener dialogos con personalidad definida mediante system prompt. El modelo conserva la arquitectura multimodal del modelo base (pipeline image-text-to-text), aunque la model card lo enfoca principalmente hacia generacion de texto conversacional.

El modelo cuenta con 31.273.088.876 parametros totales (segun los pesos en safetensors) y se distribuye en formato BF16 completo en 12 fragmentos que suman 58,25 GiB, con un repositorio de 62,6 GB. Existe una version cuantizada en GGUF (forJoi/Cadent-31B-Joi-GGUF) con 8 niveles de cuantizacion calibrados con imatrix, desde Q8_0 (30,39 GiB) hasta Q2_K (11,10 GiB), lo que facilita el despliegue local.

Su relevancia actual radica en dos factores: por un lado, parte de un modelo base reciente de la familia Gemma 4 con licencia permisiva, lo que permite uso comercial; por otro lado, incorpora un modo de razonamiento explicito (etiquetas think) y un enfoque de personalizacion por system prompt que lo hace adecuado para asistentes conversacionales con rol definido. No obstante, la informacion publicada es limitada: no hay benchmarks, no se detalla el dataset de entrenamiento y el numero de descargas es bajo (117), lo que sugiere un modelo de nicho y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de google/gemma-4-31B-it (image-text-to-text) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (completo); GGUF con 8 niveles: Q8_0, Q6_K, Q5_K_M, IQ4_XS, Q3_K_M, Q2_K y otros, calibrados con imatrix |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 12 fragmentos); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base google/gemma-4-31B-it, un transformer multimodal capaz de procesar imagenes y texto (pipeline image-text-to-text, cargable mediante AutoModelForImageTextToText y AutoProcessor). El ajuste fino de forJoi se orienta a conversacion multi-turno en chino con un modo de razonamiento interno: el modelo genera primero un bloque de pensamiento delimitado por etiquetas think y despues la respuesta visible, siguiendo el esquema de canales de Gemma 4 (`<|channel>thought ... <channel|>`).

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni las tecnicas de alineacion aplicadas. La model card unicamente documenta los parametros de inferencia recomendados (temperature 1.0, top_p 0.95, top_k 64), la activacion del modo de pensamiento mediante `enable_thinking=True` y la recomendacion de no realimentar al contexto los fragmentos de pensamiento antiguos, conservando solo las respuestas visibles en el historial multi-turno.

## Capacidades

- Generacion de texto conversacional multi-turno en chino e ingles.
- Razonamiento explicito con modo de pensamiento activable (etiquetas think), con parser de razonamiento `gemma4` en vLLM.
- Personalizacion mediante system prompt: se puede definir nombre y personalidad del personaje; por defecto adopta el rol "Joi" (asistente de trato cercano y caracter suave).
- Capacidad multimodal heredada del modelo base (procesamiento de imagen y texto), aunque la model card no la documenta en detalle.
- Conversacion con historial: el modelo esta disenado para mantener contexto de dialogos previos, descartando los pensamientos antiguos.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento agente multi-paso.

## Casos de uso

- Asistentes conversacionales con personalidad definida: mediante el system prompt se puede configurar un personaje concreto (nombre, tono, estilo), lo que permite desplegar chatbots de acompanamiento o角色 conversacionales sin reentrenamiento.
- Dialogo multi-turno en chino: adecuado para aplicaciones de chat en las que se requiere coherencia a lo largo de la conversacion, manteniendo solo las respuestas visibles en el historial para controlar el coste de contexto.
- Prototipado de asistentes con razonamiento visible: el modo de pensamiento permite depurar por que el modelo responde de una determinada manera, util en entornos de investigacion y evaluacion de modelos.
- Despliegue local con cuantizacion GGUF: las versiones desde Q2_K (11,10 GiB) permiten ejecutar el modelo en hardware de consumo, util para pruebas offline o entornos con requisitos de privacidad.
- Generacion de respuestas en escenarios de roleplay o simulacion: el ajuste orientado a personajes y el tono suave del rol por defecto encajan en aplicaciones de entretenimiento conversacional.
- Evaluacion comparativa de fine-tunings sobre Gemma 4: sirve como referencia para estudiar como un ajuste ligero modifica el comportamiento conversacional y de razonamiento del modelo base.
- Procesamiento de entradas multimodales (imagen + texto): al conservar el pipeline image-text-to-text, puede emplearse en tareas basicas de descripcion o dialogo sobre imagenes, aunque esta capacidad no esta documentada por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para BF16 completo: aproximadamente 62,5 GB solo para pesos (58,25 GiB en 12 fragmentos), mas overhead de activaciones y cache KV; requiere multiples GPU o GPU de gran memoria.
- VRAM estimada con cuantizacion GGUF: desde unos 11,10 GiB en Q2_K hasta 30,39 GiB en Q8_0, segun el nivel elegido.
- GPU recomendadas: para BF16, A100 80 GB, H100 80 GB o configuraciones multi-GPU; para cuantizaciones intermedias (Q4-Q8), GPU de 24-48 GB como RTX 4090, A6000 o L40S.
- GPU de consumo: las cuantizaciones bajas (Q2_K, Q3_K_M, IQ4_XS) pueden caber en GPU con 12-24 GB de VRAM, aunque con perdida de calidad esperable en los niveles mas agresivos.
- Opciones de despliegue: vLLM (con `--enable-reasoning` y `--reasoning-parser gemma4`), Transformers (AutoModelForImageTextToText), llama.cpp/Ollama mediante los ficheros GGUF del repositorio forJoi/Cadent-31B-Joi-GGUF.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cadent-31B-Joi | 31,27 B | no disponible | Apache 2.0 | safetensors, GGUF | Fine-tuning conversacional en chino sobre Gemma 4; sin benchmarks publicados |
| google/gemma-4-31B-it (base) | 31 B | no disponible | Apache 2.0 (segun model card del ajuste) | safetensors | Modelo base multimodal; referencia directa del ajuste |
| Alternativas de ~30B conversacionales | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos de la misma categoria; los datos de rendimiento del modelo base y de alternativas no estan incluidos en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad, por lo que no deberia adoptarse en produccion sin una evaluacion propia.
- Modelo de nicho con muy poca traccion (117 descargas, 0 likes): escasa validacion por parte de la comunidad y riesgo de que no reciba mantenimiento.
- Enfoque principal en chino: aunque la model card declara zh y en, el ajuste esta orientado a conversacion en chino; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la falta de datos de alineacion (no se documenta RLHF/DPO).
- Sesgos desconocidos: no se publica informacion sobre la composicion del dataset de ajuste ni sobre mitigacion de sesgos.
- Longitud de contexto no documentada: no se puede planificar el uso con contextos largos sin verificacion empirica.
- El modo de pensamiento consume tokens adicionales; la model card recomienda no realimentar pensamientos antiguos al contexto, lo que exige gestionar el historial manualmente.
- Aunque la licencia declarada es Apache 2.0, conviene verificar las condiciones del modelo base (google/gemma-4-31B-it) antes de un uso comercial, ya que los terminos del modelo base pueden imponer restricciones adicionales.
- La capacidad multimodal no esta documentada por el autor; su funcionamiento no debe darse por garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/forJoi/Cadent-31B-Joi
- Version GGUF: https://huggingface.co/forJoi/Cadent-31B-Joi-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
