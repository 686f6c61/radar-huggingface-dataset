# lvl12tensorboi/Mistral-7B-Instruct-v0.3-W4A16

## Resumen

Mistral-7B-Instruct-v0.3-W4A16 es una copia cuantizada a 4 bits del modelo mistralai/Mistral-7B-Instruct-v0.3, publicada por el usuario lvl12tensorboi. Se trata de una cuantizacion de solo pesos (weight-only) en formato INT4 con activaciones en BF16, generada con GPTQ mediante la herramienta llm-compressor 0.15.0. El objetivo declarado por el autor no es la distribucion general del modelo, sino servir como material de un estudio sobre como la cuantizacion afecta a la conformidad de los modelos de lenguaje, es decir, a la frecuencia con la que un modelo abandona su propia respuesta cuando otros interlocutores discrepan.

El modelo hereda la arquitectura y capacidades del Mistral-7B-Instruct-v0.3 original: un transformer decoder-only de aproximadamente 7.200 millones de parametros, con una ventana de contexto de 32.768 tokens y soporte de tool calling introducido en la version v0.3. La cuantizacion reduce el peso de los pesos a 4 bits con grupos de 128 pesos por escala, manteniendo la cabeza de salida (lm_head) en su precision original.

Su relevancia practica es doble: por un lado, permite ejecutar un modelo de 7B en hardware mas modesto con una perdida de calidad controlada; por otro, su publicacion forma parte de una coleccion comparativa de copias cuantizadas a distintos numeros de bits, lo que la convierte en una referencia util para estudiar el impacto de la cuantizacion en el comportamiento del modelo. La licencia es Apache 2.0, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral 7B) |
| Parametros totales | Aproximadamente 7.200 millones (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base v0.3) |
| Tipos de cuantizacion | INT4 weight-only (W4A16), GPTQ, escalas por grupo de 128 pesos |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | compressed-tensors (INT4 para pesos, BF16 para activaciones); compatible con vLLM |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Mistral-7B-Instruct-v0.3, que a su vez es un transformer decoder-only denso de aproximadamente 7.200 millones de parametros. La cuantizacion se realizo con GPTQ, un metodo de cuantizacion post-entrenamiento que redondea los pesos uno a uno y ajusta el resto para compensar el error introducido, utilizando texto de calibracion. En concreto, se emplearon 512 conversaciones del split `train_sft` del dataset HuggingFaceH4/ultrachat_200k, cada una formateada con la plantilla de chat del propio modelo y truncada a 2048 tokens. Los pesos se comprimen a enteros de 4 bits con una escala por cada grupo de 128 pesos, mientras que las activaciones permanecen en BF16. La capa `lm_head` se dejo sin cuantizar. La herramienta utilizada fue llm-compressor 0.15.0 y los ajustes exactos estan documentados en el archivo `recipe.yaml` del repositorio.

No se dispone de informacion sobre el proceso de entrenamiento original del modelo base (numero de tokens, composicion del dataset, fases de RLHF o DPO) en la informacion proporcionada. Tampoco se documentan innovaciones adicionales mas alla de la propia cuantizacion GPTQ con escalas por grupo.

## Capacidades

- Generacion de texto conversacional y continuacion de texto, heredadas del modelo Instruct v0.3.
- Razonamiento de multiples pasos y respuesta a instrucciones en formato de chat.
- Soporte de tool calling o function calling, introducido en la version v0.3 del modelo base.
- Capacidades multilingues heredadas del modelo base; el conjunto exacto de idiomas no esta documentado en la informacion disponible.
- Ejecucion eficiente en memoria gracias a la cuantizacion INT4 de solo pesos, con inferencia en BF16 para las activaciones.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion proporcionada.

## Casos de uso

- Estudio del efecto de la cuantizacion en la conformidad: el modelo forma parte de una coleccion de copias cuantizadas a distintos numeros de bits, disenada para medir con que frecuencia el modelo abandona su respuesta ante la presion social simulada. Es su proposito declarado y el uso para el que fue construido.
- Despliegue de un asistente conversacional en hardware con VRAM limitada: al ocupar aproximadamente 4 GB en pesos INT4, permite servir un modelo de 7B en GPUs de consumo como la RTX 3060 de 12 GB o la RTX 4070, con vLLM como servidor compatible.
- Generacion de codigo asistida en entornos de desarrollo: el soporte de tool calling del modelo base permite integrarlo en flujos donde el modelo invoca funciones externas, como ejecutar tests o consultar documentacion.
- Procesamiento de documentos largos: la ventana de contexto de 32.768 tokens permite resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada.
- Clasificacion y extraccion de informacion estructurada: el modelo puede transformar texto libre en JSON u otros formatos estructurados mediante prompting, con la ventaja del bajo coste de memoria de la version cuantizada.
- Experimentacion academica con modelos cuantizados: sirve como punto de comparacion en estudios sobre degradacion de calidad por cuantizacion, ya que comparte receta de calibracion con el resto de copias de la coleccion.
- Prototipado rapido en local: con llama.cpp u Ollama, si se dispone de una conversion a GGUF, o directamente con vLLM, permite iterar sobre prompts y plantillas de chat sin depender de infraestructura en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB solo para pesos en INT4; con overhead de activaciones, cache KV y runtime, el consumo real se situa en torno a 6-8 GB para contextos moderados y crece con la longitud de contexto.
- GPU recomendadas: A100, H100 o L40S para despliegues de produccion con alta concurrencia; RTX 4090, RTX 4080 o RTX 3090 para desarrollo y cargas medias.
- GPU de consumo: cabe en tarjetas con 8 GB o mas de VRAM, como RTX 3060 Ti, RTX 3070, RTX 4060 Ti o RTX 4070, siempre que se controle la longitud de contexto.
- Opciones de despliegue: vLLM es el soporte principal documentado por el autor (`vllm serve lvl12tensorboi/Mistral-7B-Instruct-v0.3-W4A16`); el formato compressed-tensors es compatible con el ecosistema vLLM. No se documenta soporte directo en llama.cpp u Ollama sin conversion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3-W4A16 (este modelo) | Aprox. 7,2B | 32.768 tokens | INT4 W4A16, GPTQ | Apache 2.0 | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.3 (base) | Aprox. 7,2B | 32.768 tokens | BF16 | Apache 2.0 | Hugging Face |
| Otras copias de la coleccion "Conformity under quantization" | Aprox. 7,2B | 32.768 tokens | Distintos numeros de bits | Apache 2.0 | Hugging Face |

La comparativa con alternativas de otros autores no esta disponible en la informacion proporcionada. La referencia mas directa es el modelo base sin cuantizar, que ofrece mayor fidelidad numerica a cambio de aproximadamente cuatro veces mas memoria para los pesos.

## Limitaciones y advertencias

- La cuantizacion INT4 introduce degradacion de calidad respecto al modelo base; el grado exacto de perdida no esta documentado con benchmarks en la informacion disponible.
- El modelo esta pensado como material de estudio sobre conformidad y cuantizacion, no como un modelo afinado para produccion; su comportamiento en tareas criticas debe validarse antes de desplegarlo.
- Riesgo de alucinacion inherente al modelo base, que puede verse agravado por la cuantizacion en tareas de razonamiento complejo.
- El conjunto de idiomas soportados no esta documentado; conviene verificar el rendimiento en castellano antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones y avisos del modelo base.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, y fue creado y actualizado el mismo dia; no hay evidencia de validacion por parte de la comunidad.
- No se documenta soporte para llama.cpp, Ollama u otros runtimes fuera del ecosistema vLLM y compressed-tensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lvl12tensorboi/Mistral-7B-Instruct-v0.3-W4A16
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Herramienta de cuantizacion: https://github.com/vllm-project/llm-compressor
- Coleccion "Conformity under quantization": https://huggingface.co/collections/lvl12tensorboi/conformity-under-quantization-6b1d0fc96855ccb4f70abeca
