# geoffsym/SC117_Qwen3.8-Flash-Next-GSQ-RCO-abliterated-basalt

## Resumen

SC117_Qwen3.8-Flash-Next-GSQ-RCO-abliterated-basalt es un empaquetado en formato Basalt del modelo Qwen3.8-Flash-Next, en su variante GSQ-RCO-abliterated, publicado por el usuario geoffsym. Se trata de una cuantizacion IQ3_S del modelo original de Qwen, reconvertida desde GGUF al formato propietario de Basalt, una libreria de inferencia orientada a GPU NVIDIA Blackwell. El modelo conserva las secciones de proyector de vision, tokenizer y drafter MTP copiadas del empaquetado de referencia de jesdga, por lo que mantiene la capacidad multimodal image-text-to-text.

El modelo base es un transformer de tipo mixture-of-experts (MoE) de la familia Qwen3.8, segun indican las etiquetas de la model card. La variante "abliterated" implica que se ha aplicado una tecnica de eliminacion de direcciones de rechazo en el espacio de activaciones, lo que modifica el comportamiento del modelo ante peticiones que el modelo original rechazaria. El empaquetado esta pensado exclusivamente para el motor Basalt 0.6.0 o superior sobre NVIDIA Blackwell (sm_120), lo que lo hace inutilizable en otros backends sin conversion previa.

La relevancia de esta ficha es doble: por un lado documenta una cuantizacion de bajo bit (IQ3_S) que permite ejecutar un modelo MoE multimodal con contexto de 262.144 tokens en una GPU consumer de 16 GB, segun las mediciones del autor; por otro, advierte de las implicaciones eticas y de licencia de una variante abliterated distribuida bajo Apache 2.0 sobre un modelo base con licencia Qwen Community 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) multimodal, segun etiquetas de la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (segun configuracion de servicio de ejemplo) |
| Tipos de cuantizacion | IQ3_S (GGUF origen), empaquetado Basalt |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (empaquetado); modelo base bajo Qwen Community License 1.0 |
| Formato de pesos | Basalt (pack de 81,86 GiB); origen GGUF IQ3_S en dos shards |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.8-Flash-Next mas alla de las etiquetas que lo clasifican como MoE y multimodal (pipeline image-text-to-text). El empaquetado Basalt incluye un proyector de vision, un tokenizer y una seccion de drafter MTP (multi-token prediction) copiadas del empaquetado de referencia de jesdga, lo que confirma que el modelo incorpora decodificacion especulativa mediante drafter y soporte de entrada de imagen. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

La variante "abliterated" se ha obtenido aplicando una modificacion sobre el modelo GSQ-RCO-abliterated, que a su vez deriva de una cuantizacion GSQ-RCO realizada por ISTA-DASLab. El proceso de abliteration consiste en identificar y sustraer las direcciones de activacion asociadas al rechazo de peticiones, lo que altera el comportamiento del modelo sin reentrenamiento. El empaquetado final se genero con la herramienta `convert.py` de Basalt 0.6.2.271, tomando los tensores del GGUF IQ3_S y las secciones auxiliares del pack Basalt de referencia mediante la opcion `--sections-from`.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline image-text-to-text indica soporte de entrada de imagenes ademas de texto.
- Procesamiento de contexto largo: la configuracion de servicio de ejemplo fija `--max-context 262144`, lo que permite manejar documentos extensos en una sola pasada.
- Decodificacion especulativa: incorpora un drafter MTP que acelera la generacion; el autor reporta una precision de draft del 76,1% en su prueba.
- Vision dinamica: el flag `--vision dynamic` sugiere resolucion de vision ajustable en tiempo de servicio.
- Cuantizacion de KV cache: soporte de KV en int8 para reducir el consumo de VRAM en contextos largos.
- Comportamiento sin rechazo: la variante abliterated elimina las direcciones de rechazo, lo que cambia la respuesta ante peticiones que el modelo original declinaria.
- Tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: gracias a la ventana de 262.144 tokens y al proyector de vision, el modelo puede procesar informes, contratos o articulos cientificos con figuras y tablas en una sola pasada, sin necesidad de fragmentacion.
- Asistencia sobre capturas de pantalla y diagramas: la entrada image-text-to-text permite describir, resumir o extraer informacion de imagenes tecnicas, utiles en soporte o documentacion.
- Prototipado en hardware consumer: con 14,04 GiB de VRAM medidos en una RTX 5060 Ti de 16 GB, es viable experimentar con un MoE multimodal de gran tamano en una estacion de trabajo de gama media.
- Generacion de codigo y texto tecnico: el modelo base Qwen3.8 esta orientado a tareas de codigo y razonamiento; la cuantizacion IQ3_S mantiene estas capacidades con perdida de precision moderada.
- Investigacion sobre alineacion y abliteration: la variante permite estudiar como cambia el comportamiento del modelo al eliminar las direcciones de rechazo, comparandolo con el modelo original.
- Despliegue en entornos con GPU Blackwell: el motor Basalt 0.6.0+ sobre sm_120 es requisito; encaja en estaciones con RTX 50-series o GPUs profesionales Blackwell para inferencia local.
- Evaluacion de cuantizaciones de bajo bit: sirve como referencia para medir la degradacion de calidad de IQ3_S frente a cuantizaciones mayores en tareas multimodales.

## Benchmarks y rendimiento

El autor publica una unica medicion de rendimiento de inferencia en una RTX 5060 Ti 16 GB (64 GB DDR4, headless) con Basalt 0.6.2.271:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Precision de draft | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | int8 | 2.048 | 457,7 | 47,8 | 76,1% | 14,04 | 52,55 | `--vision dynamic --prefill-cpu-share 0.55` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,04 GiB con contexto de 262.144 tokens y KV en int8, segun la medicion del autor; el consumo crece con la profundidad de prompt y el tamano de la imagen.
- RAM del sistema: 52,55 GiB en la configuracion medida, debido al reparto de prefill a CPU (`--prefill-cpu-share 0.55`).
- GPU recomendadas: NVIDIA Blackwell (sm_120) exclusivamente; el autor cita RTX 5060 Ti 16 GB como caso medido. GPUs anteriores (Ampere, Ada) no son compatibles con el motor Basalt en esta version.
- Cabe en GPU consumer: si, en RTX 5060 Ti 16 GB y modelos superiores de la serie 50 con al menos 16 GB de VRAM.
- Opciones de despliegue: Basalt 0.6.0+ (`basalt-inference serve`). No es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion previa desde el GGUF original.
- Latencia y throughput: prefill de 457,7 t/s y decode de 47,8 t/s en la configuracion medida; la precision del drafter (76,1%) contribuye a la velocidad de decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SC117_Qwen3.8-Flash-Next-GSQ-RCO-abliterated-basalt | no disponible (MoE) | 262.144 | Basalt | Apache 2.0 (pack); Qwen Community 1.0 (base) | Hugging Face, requiere Basalt |
| SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF | no disponible (MoE) | no disponible | GGUF IQ3_S | Apache 2.0 | Hugging Face, compatible con llama.cpp y otros |
| jesdga/Qwen3.8-Flash-Next-Basalt | no disponible (MoE) | no disponible | Basalt | no disponible | Hugging Face, requiere Basalt |
| Qwen/Qwen3.8-Flash-Next | no disponible (MoE) | no disponible | safetensors | Qwen Community License 1.0 | Hugging Face, modelo original |

## Limitaciones y advertencias

- La variante abliterated elimina las direcciones de rechazo del modelo, lo que puede producir respuestas ante peticiones que el modelo original declinaria; no es adecuada para despliegues en produccion sin filtros externos de seguridad.
- El empaquetado solo funciona con Basalt 0.6.0+ sobre NVIDIA Blackwell (sm_120); no es portable a otros backends ni a GPUs anteriores sin conversion.
- La cuantizacion IQ3_S introduce perdida de precision frente al modelo original; no se han publicado evaluaciones de calidad que cuantifiquen esa degradacion.
- El modelo base Qwen3.8-Flash-Next esta bajo Qwen Community License 1.0, con posibles restricciones de uso comercial que no quedan cubiertas por la licencia Apache 2.0 del empaquetado; conviene revisar ambos textos antes de un uso comercial.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasas de alucinacion del modelo.
- El consumo de RAM (52,55 GiB) y el reparto de prefill a CPU implican requisitos de sistema superiores a los de la VRAM; no cabe en equipos con menos de 64 GB de RAM en la configuracion medida.
- El numero de likes (2) y la ausencia de benchmarks de calidad sugieren que el empaquetado no ha sido validado de forma independiente.

## Enlaces

- Hugging Face del empaquetado: https://huggingface.co/geoffsym/SC117_Qwen3.8-Flash-Next-GSQ-RCO-abliterated-basalt
- Modelo base GGUF: https://huggingface.co/SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF
- Cuantizacion GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Empaquetado Basalt de referencia: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Qwen3.8 Flash Next: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen38-flash-next.md
