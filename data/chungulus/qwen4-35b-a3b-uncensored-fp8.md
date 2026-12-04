# Chungulus/Qwen4-35B-A3B-Uncensored-FP8

## Resumen

Qwen4-35B-A3B-Uncensored-FP8 es una cuantizacion en FP8 (formato E4M3FN, weight-only) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario Chungulus. Se trata de una variante multimodal de la familia Qwen4 con arquitectura de mezcla de expertos (MoE), disenada para tareas de imagen-a-texto (pipeline `image-text-to-text`). El checkpoint conserva el esqueleto de la familia Qwen4 (tag `qwen4_exp`) y anade la capa de "descensurado" del modelo base, orientada a reducir los rechazos en generacion de contenido.

La relevancia de esta publicacion es doble: por un lado, demuestra el flujo de cuantizacion FP8 con GPTQModel aplicado a un MoE multimodal con expertos empaquetados individualmente; por otro, ofrece una version de 8 bits que reduce el peso del repositorio a 80,2 GB frente a los aproximadamente 113 GB que ocuparia el checkpoint original en BF16. El dato de parametros reales en safetensors es de 56.823.261.843, superior a los 35B que sugiere el nombre, lo que apunta a que el nombre comercial no refleja el total real de parametros almacenados.

El modelo no cuenta con descargas ni likes en el momento de la ficha (0 y 0 respectivamente) y fue creado el 4 de diciembre de 2026. La licencia declarada es Apache 2.0, tanto para el modelo fuente como para la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (familia Qwen4, tag `qwen4_exp`); vision tower incluido |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3FN weight-only con escalas inversas FP32 por fila de salida; pesos no seleccionados conservan dtype original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (gptqmodel), 8-bit |
| Tamano del repositorio | 80,2 GB |
| Libreria de carga | gptqmodel (funcion `load_model` de `qwen4_vision_runtime.py`) |

## Arquitectura y entrenamiento

La model card indica que se trata de una conversion de pesos de OpenUncensored/Qwen4-35B-A3B-Uncensored, un modelo de la familia Qwen4 con arquitectura MoE y capacidad multimodal (pipeline image-text-to-text). El checkpoint cuantizado contiene expertos empaquetados individualmente, lo que obliga a usar la funcion `load_model` incluida en el script `qwen4_vision_runtime.py` junto con GPTQModel para seleccionar correctamente la torre de vision liberada. La cuantizacion aplica FP8 E4M3FN solo a los pesos, con escalas inversas en FP32 por fila de salida, siguiendo el esquema de la release previa del mismo autor (Chungulus Qwen3.8-27B-FP8).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base paso por RLHF, DPO u otras fases de alineamiento. Tampoco se detalla la innovacion tecnica del "descensurado" aplicado por OpenUncensored. El inventario de tensores y las sumas de verificacion de la subida fueron validados segun la model card.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, por lo que acepta imagenes junto con texto.
- Procesamiento de vision: incluye una torre de vision que debe cargarse mediante el runtime especifico (`qwen4_vision_runtime.py`).
- Generacion de codigo y matematicas: no confirmado explicitamente en la informacion disponible, aunque es esperable en la familia Qwen4.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta poblado).
- Modo "uncensored": el modelo base esta disenado para reducir rechazos y filtros de contenido, lo que afecta al comportamiento en prompts sensibles.
- Etiquetas think: la model card no las menciona.

## Casos de uso

- Procesamiento de documentos con imagenes: el modelo puede recibir capturas, escaneos o diagramas y generar descripciones o extracciones de texto, aprovechando su torre de vision y el pipeline image-text-to-text.
- Analisis de imagenes tecnicas: interpretacion de esquemas, planos o graficos en entornos de ingenieria, con salida textual estructurada.
- Generacion de contenido sin filtros editoriales: para aplicaciones de escritura creativa o roleplay donde se requiere baja tasa de rechazos, gracias a la variante uncensored del modelo base.
- Despliegue en infraestructura con VRAM limitada: la cuantizacion FP8 reduce el peso a 80,2 GB, lo que permite servir el modelo en una unica GPU de 80 GB (A100/H100) en lugar de requerir dos.
- Investigacion sobre cuantizacion de MoE multimodales: util como referencia para estudiar el impacto del FP8 weight-only en modelos con expertos empaquetados.
- Evaluacion comparativa de alineamiento: permite contrastar el comportamiento del modelo censurado frente al uncensored en tareas de seguridad y moderacion.
- Prototipado de asistentes visuales: integracion en demos con GPTQModel para tareas de pregunta-respuesta sobre imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 80,2 GB en FP8, por lo que se necesita al menos una GPU con 80 GB de VRAM (A100 80GB, H100 80GB) para cargar el modelo completo sin offloading.
- GPU recomendadas: A100 80GB, H100 80GB, H200. No cabe en GPUs de consumo (RTX 4090 24GB, RTX 5090 32GB) sin tecnicas de offloading a CPU o sharding multi-GPU.
- Despliegue: la model card especifica el uso de GPTQModel con la funcion `load_model` del script `qwen4_vision_runtime.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como soportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-FP8 | 56,8B (safetensors) | no disponible | FP8 E4M3FN | Apache 2.0 | Hugging Face (0 descargas) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | BF16 (original) | Apache 2.0 | Hugging Face (modelo base) |
| Chungulus Qwen3.8-27B-FP8 | ~27B (por nombre) | no disponible | FP8 | no disponible | Hugging Face (release previa del autor) |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El nombre comercial (35B-A3B) no coincide con el recuento real de parametros en safetensors (56,8B), lo que puede inducir a error al planificar recursos.
- Al ser una variante "uncensored", el modelo puede generar contenido sensible, ofensivo o inapropiado; no es adecuado para produccion orientada al publico sin una capa de moderacion externa.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a los modelos generativos multimodales.
- La carga requiere un runtime especifico (`qwen4_vision_runtime.py`) y GPTQModel; no es compatible con cargadores genericos sin adaptacion.
- No se especifican idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base uncensored puede conllevar riesgos legales o reputacionales segun el contexto de despliegue.
- El modelo tiene 0 descargas y 0 likes, sin validacion comunitaria ni reportes de calidad.
- La fecha de creacion (diciembre de 2026) y la ausencia de benchmarks publicados impiden verificar su rendimiento real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-FP8
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Release previa del autor: https://huggingface.co/Chungulus/Qwen3.8-27B-FP8
- GPTQModel: https://github.com/ModelCloud/GPTQModel
