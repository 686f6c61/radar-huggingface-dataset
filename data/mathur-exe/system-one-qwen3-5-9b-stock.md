# mathur-exe/system-one-qwen3.5-9b-stock

## Resumen

`mathur-exe/system-one-qwen3.5-9b-stock` es un checkpoint derivado de `Qwen/Qwen3.5-9B` en el que el autor ha eliminado la torre de vision y ha conservado unicamente los pesos de texto sin modificar. No hay fine-tuning: se trata de un baseline "stock" publicado como referencia para el reto Interfaze System-1 Extraction Challenge, de modo que otros participantes puedan comparar sus ajustes contra el modelo original en igualdad de condiciones.

El modelo conserva la arquitectura y el entrenamiento del Qwen3.5-9B original (familia Qwen de Alibaba), con 8.953.803.264 parametros en formato safetensors y un repositorio de 17,9 GB. Al ser una extraccion de pesos, hereda las capacidades del modelo base: generacion de texto, razonamiento, codigo y conversacion multi-turno, pero pierde cualquier funcionalidad multimodal.

Su relevancia es acotada: no es un modelo nuevo ni una mejora, sino una pieza de referencia reproducible. Resulta util para quien necesite el backbone de texto puro de Qwen3.5-9B sin el overhead del codificador visual, o para replicar la linea base del reto mencionado. La model card recomienda decodificacion greedy con el modo de razonamiento desactivado mediante la opcion `enable_thinking: false` de la plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, backbone de texto; torre de vision eliminada) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo no lista variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en la ficha; la model card indica que sigue la licencia del modelo base (Qwen/Qwen3.5-9B) |
| Formato de pesos | safetensors |
| Revision del modelo base | c202236235762e1c871ad0ccb60c8ee5ba337b9a |
| Tamano del repositorio | 17,9 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El checkpoint es una extraccion directa de los pesos de texto de `Qwen/Qwen3.5-9B` en la revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`, con la torre de vision suprimida. No se ha aplicado ningun proceso de fine-tuning, RLHF ni DPO adicional sobre estos pesos: el autor lo describe explicitamente como baseline sin modificar. Por tanto, la arquitectura subyacente, los datos de preentrenamiento y las tecnicas de alineacion son las del modelo Qwen3.5-9B original, sobre las que esta ficha no dispone de detalle en la informacion proporcionada.

La unica intervencion tecnica documentada es la eliminacion del modulo de vision, lo que reduce el modelo a su backbone de texto. La model card prescribe decodificacion greedy y desactivar el modo de razonamiento mediante la opcion de plantilla de chat `enable_thinking: false`, lo que sugiere que el modelo base incorpora etiquetas think y un modo de pensamiento que aqui se recomienda no usar para la tarea de extraccion.

## Capacidades

- Generacion de texto conversacional y continuacion de texto en general, heredadas del modelo base.
- Razonamiento y matematicas: capacidades propias de la familia Qwen3.5, aunque no se documentan cifras en esta ficha.
- Generacion de codigo: no verificable en la informacion disponible, pero esperable por herencia del modelo base.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la ficha no lista idiomas.
- Capacidades especiales: el modelo base parece incluir un modo de razonamiento con etiquetas think, desactivable via `enable_thinking: false`. La vision queda eliminada en este checkpoint.
- Tarea objetivo declarada: extraccion de informacion estructurada (System-1 Extraction Challenge), segun el proposito del baseline.

## Casos de uso

- Baseline reproducible para evaluacion comparativa: sirve como referencia contra la que medir fine-tunings en el Interfaze System-1 Extraction Challenge, garantizando que las diferencias de rendimiento se deben al ajuste y no a variaciones en los pesos.
- Extraccion de informacion estructurada: el checkpoint esta pensado para tareas de extraccion (entidades, campos, relaciones) sobre texto, con decodificacion greedy y sin modo de razonamiento, lo que da salidas deterministas y faciles de parsear.
- Pipeline de generacion de texto puro sin componentes multimodales: al haberse eliminado la torre de vision, el modelo ocupa menos y simplifica el despliegue cuando solo se necesita texto.
- Prototipado e investigacion: util para estudiar el comportamiento del backbone Qwen3.5-9B aislado del modulo visual en experimentos controlados.
- Servicio de inferencia via `transformers`: al estar en safetensors y con `library_name: transformers`, se puede cargar directamente con la API de Hugging Face y servir con frameworks compatibles (vLLM, TGI) si estos soportan la arquitectura `qwen3_5_text`.
- Generacion de datos sinteticos de texto: puede emplearse para producir corpus de entrenamiento o aumentacion de datos en dominios textuales, dado su tamano de 9B y su naturaleza de modelo generalista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en precision completa (bf16/fp16): aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 9-10 GB para pesos; en 4 bits, en torno a 5-6 GB, aunque el repositorio no publica variantes cuantizadas y habria que generarlas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para produccion; RTX 4090 (24 GB) para bf16 ajustado o cuantizacion.
- GPU de consumo: cabe en RTX 4090 y en GPUs de 24 GB en bf16 con margen limitado; en tarjetas de 16 GB seria necesario cuantizar.
- Opciones de despliegue: `transformers` de forma nativa; vLLM, TGI o llama.cpp/Ollama quedan supeditados al soporte de la arquitectura `qwen3_5_text`, no confirmado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| mathur-exe/system-one-qwen3.5-9b-stock | 8,95B | no disponible | No (eliminada) | hereda la del base (no detallada) | Baseline sin fine-tuning para extraccion |
| Qwen/Qwen3.5-9B | no disponible | no disponible | Si | no disponible | Modelo base original completo |
| Otros modelos ~9B de texto | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

La comparativa se limita al modelo base, ya que la ficha no aporta datos de alternativas equivalentes ni cifras de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo afinado: al ser pesos stock, no incorpora ninguna mejora especifica para extraccion ni para otros dominios; su valor es exclusivamente como referencia.
- Sesgos conocidos: no documentados en la informacion disponible; al heredar los del modelo base, pueden aparecer sesgos de generacion tipicos de modelos generalistas.
- Riesgo de alulcinacion: no cuantificado; como todo modelo generativo de 9B, puede producir contenido inventado, especialmente en tareas de extraccion sin validacion posterior.
- Modo de razonamiento: la model card recomienda desactivarlo (`enable_thinking: false`); usarlo con la configuracion contraria puede alterar el formato de salida esperado.
- Idiomas y contexto: no se especifican en la ficha; conviene consultar la model card del modelo base antes de asumir cobertura multilingue o ventanas largas.
- Licencia: no disponible de forma explicita; la model card remite a la licencia de Qwen/Qwen3.5-9B, por lo que el uso comercial depende de los terminos de dicho modelo base.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria; conviene verificar la integridad de los pesos antes de usarlo en produccion.
- La eliminacion de la torre de vision impide cualquier tarea multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mathur-exe/system-one-qwen3.5-9b-stock
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Revision del modelo base: c202236235762e1c871ad0ccb60c8ee5ba337b9a
