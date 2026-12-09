# master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-4bit

## Resumen

Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo denso Jumping-Omni-Qwen3.8-27B-Uncensored, publicado por el usuario master-is-six. Se trata de un modelo de 27.356.728.560 parametros (aproximadamente 27B) de arquitectura densa, derivado de la familia Qwen (tag qwen3_5), que ha sido sometido a un proceso de "abliteration" y post-entrenamiento para eliminar los mecanismos de rechazo, orientado a tareas de codigo, tool calling y conversacion multimodal (image-text-to-text).

La relevancia de esta publicacion radica en que permite ejecutar un modelo denso de 27B de forma nativa en un Mac con memoria unificada de 24-32 GB, algo impensable con pesos en BF16 (que ocuparian unos 54,8 GiB). El autor reporta en su model card un rendimiento de 10/10 en tool calling con JSON estricto, 93,3% en HumanEval y 0/12 en rechazos, ademas de conservar la torre de vision al 100%.

La licencia declarada es Apache-2.0 y los idiomas soportados son ingles y chino. El repositorio tiene un tamano de 16,1 GB y fue creado el 9 de diciembre de 2026. Se distribuye unicamente como pesos MLX cuantizados, no como safetensors completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen, tag qwen3_5); multimodal image-text-to-text con torre de vision |
| Parametros totales | 27.356.728.560 (~27B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (esta variante); el lineup incluye GGUF IQ3_M..Q8_0, W4A16-INT4 g=32, FP8 block-128 y BF16 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors cuantizados a 4 bits); tamano en disco 14,95 GiB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 27B parametros, etiquetado como qwen3_5, lo que indica que deriva de la arquitectura Qwen. Incorpora una torre de vision que, segun la model card, se conserva al 100% tras el proceso de cuantizacion, lo que permite el pipeline image-text-to-text. La variante aqui descrita es una cuantizacion post-entrenamiento a 4 bits en formato MLX, pensada para ejecucion nativa en Apple Silicon mediante mlx-lm y mlx-vlm.

El modelo base (Jumping-Omni-Qwen3.8-27B-Uncensored) ha sido sometido a abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) y a un post-entrenamiento orientado a codigo y tool calling. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan innovaciones como decodificacion especulativa o attention lineal.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento y generacion de codigo; el autor reporta 93,3% en HumanEval.
- Tool calling / function calling con JSON estricto (reportado 10/10 en la model card).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text) con torre de vision preservada.
- Comportamiento "uncensored": la model card reporta 0/12 rechazos en las pruebas del autor.
- Soporte de agentes y razonamiento multi-paso segun los tags (tool-calling, coding).
- Integracion con LM Studio mediante el runtime MLX.

## Casos de uso

- Asistencia de codigo en local sobre Mac: el modelo puede generar y completar codigo en un Mac con 24-32 GB de RAM unificada, sin GPU dedicada, usando mlx-lm para servir el endpoint.
- Automatizacion de tool calling en pipelines: gracias al soporte de JSON estricto reportado, puede integrarse como planificador que emite llamadas a funciones en flujos de agentes.
- Procesamiento de documentos con imagenes: al conservar la torre de vision, puede extraer texto y describir contenido de capturas o imagenes en flujos image-text-to-text.
- Prototipado de agentes multi-paso en estaciones de trabajo Apple: permite iterar sobre logica de agentes sin coste de API, con el modelo corriendo en local.
- Desarrollo de asistentes conversacionales sin filtros de rechazo: util para investigacion sobre comportamiento de modelos abliterated y evaluacion de sesgos.
- Servicio local de inferencia via mlx_lm.server: exposicion de un endpoint HTTP en el puerto 8080 para integrar en herramientas de desarrollo internas.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card del autor y corresponden al modelo base, no a esta cuantizacion especifica:

| Benchmark | Resultado reportado |
|---|---|
| HumanEval | 93,3% |
| Tool calling JSON estricto | 10/10 |
| Tasa de rechazo | 0/12 |

No se han publicado resultados de MMLU, GSM8K ni otras pruebas estandar en la informacion disponible. No se dispone de mediciones de latencia o throughput para la variante MLX 4-bit.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 14,95 GiB en disco para los pesos 4-bit; se recomienda Mac con 24-32 GB de memoria unificada segun la model card.
- GPU recomendadas: Apple Silicon M1/M2/M3/M4 con memoria unificada suficiente; no esta pensado para GPU NVIDIA en este formato.
- Cabe en consumer hardware Apple: si, en Macs con 24 GB o mas de RAM unificada.
- Opciones de despliegue: mlx-lm y mlx-vlm (servidor via `python -m mlx_lm.server`), LM Studio con runtime MLX. Para otras plataformas el autor ofrece variantes GGUF, W4A16, FP8 y BF16.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/licencia | Notas |
|---|---|---|---|---|
| Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-4bit | ~27B denso | no disponible | MLX 4-bit, Apache-2.0 | Variante abliterated multimodal para Apple Silicon |
| Jumping-Omni-Qwen3.8-27B-Uncensored (BF16) | ~27B denso | no disponible | BF16 safetensors, Apache-2.0 | Modelo base completo, ~54,8 GiB |
| Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF | ~27B denso | no disponible | GGUF IQ3_M..Q8_0, Apache-2.0 | Para llama.cpp, LM Studio, Ollama |
| Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16 | ~27B denso | no disponible | W4A16-INT4 g=32, Apache-2.0 | Para GPU de 24 GB con vLLM/SGLang |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: la eliminacion de rechazos puede aumentar la probabilidad de generar contenido danino, sesgado o inapropiado; requiere filtros externos en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible, lo que impide planificar cargas de contexto largo con garantias.
- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo BF16, especialmente en tareas de razonamiento complejo.
- Los benchmarks reportados (HumanEval 93,3%, tool calling 10/10) provienen del autor y no han sido verificados de forma independiente; ademas corresponden al modelo base, no a esta cuantizacion.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo abliterated puede acarrear riesgos reputacionales y de cumplimiento que conviene evaluar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Hugging Face (esta variante MLX 4-bit): https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-4bit
- Modelo base BF16: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF
- Variante W4A16: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16
- Variante FP8: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-FP8
- Checksums: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-4bit/blob/main/SHA256SUMS.txt
- Manifiesto del modelo: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-4bit/blob/main/MODEL_MANIFEST.json
