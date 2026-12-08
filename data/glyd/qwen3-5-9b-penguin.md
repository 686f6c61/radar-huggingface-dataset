# glyd/Qwen3.5-9B-penguin

## Resumen

Qwen3.5-9B-penguin es una compresion sin perdida del modelo Qwen/Qwen3.5-9B publicada por el usuario glyd, que empaqueta los pesos originales en un formato propietario de su propia libreria (glyd) capaz de decodificar cada peso a su valor bf16 exacto, bit a bit. El checkpoint ocupa 12,7 GB frente a los 17,9 GB del original en bf16 (un 29% menos) y mantiene una divergencia KL de 0 frente al modelo base en WikiText-2, es decir, no introduce degradacion medible en la distribucion de probabilidades del siguiente token. No se trata de un modelo nuevo ni de un fine-tune: es el mismo Qwen3.5-9B de Alibaba, con la misma licencia Apache-2.0 heredada.

La relevancia de esta publicacion es practica: ofrece una via para reducir el espacio en disco y el ancho de banda de descarga de un modelo de ~9.000 millones de parametros sin recurrir a cuantizacion con perdida. El autor publica ademas dos variantes con perdida (kestrel, 7,3 GB, KL 0,0147; swift, 6,2 GB, KL 0,0373) que sirven de termino de comparacion. La contrapartida es que el formato solo se puede ejecutar con el motor glyd, disponible unicamente para Linux con GPU NVIDIA Ampere o posterior y driver 580 o superior.

La model card advierte de dos particularidades: la parte de vision del modelo original no esta incluida (es solo texto) y las etiquetas del Hub de "8-bit precision" y "Model size" cuentan bytes empaquetados, no precisión real; el checkpoint almacena aproximadamente 11,4 bits por peso sobre un modelo de 8.953.803.264 parametros. El dato de safetensors del Hub (11.670.880.634) corresponde al recuento empaquetado, no al numero de parametros del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B, heredada del modelo base; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 8.953.803.264 (modelo subyacente); 11.670.880.634 segun el recuento de safetensors del Hub (bytes empaquetados) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Compresion sin perdida propietaria (~11,4 bits por peso); variantes con perdida del mismo autor: kestrel (7,3 GB) y swift (6,2 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos heredados de Qwen/Qwen3.5-9B; motor glyd tambien Apache-2.0) |
| Formato de pesos | Formato propietario de la libreria glyd (no safetensors estandar, no GGUF) |

## Arquitectura y entrenamiento

El checkpoint no define una arquitectura nueva: reproduce los pesos de Qwen/Qwen3.5-9B (commit c2022362) y los almacena con un esquema de compresion sin perdida desarrollado por glyd. La model card afirma que cada peso decodifica a su valor bf16 original bit a bit, y respalda la afirmacion con una divergencia KL de 0 frente a bf16 medida sobre WikiText-2. No se proporcionan datos sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, fases de RLHF o DPO); esa informacion corresponderia a la model card de Qwen y no esta incluida en el material disponible.

La innovacion tecnica reside en el codec de compresion y en el motor de inferencia que lo descarga en caliente: el checkpoint almacena alrededor de 11,4 bits por peso en lugar de los 16 de bf16, lo que explica la reduccion de tamano sin perdida de calidad. El motor glyd es la unica via de ejecucion; no se documenta compatibilidad con vLLM, llama.cpp, TGI ni ningun otro runtime. Las variantes kestrel y swift del mismo autor demuestran que el esquema admite tambien modos con perdida controlada, pero esta ficha se limita a penguin, que es el modo sin perdida.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3.5-9B.
- Generacion de codigo y razonamiento: capacidades propias de la familia Qwen3.5, no verificadas de forma independiente en esta publicacion.
- Solo texto: la parte de vision del modelo original no esta incluida en el checkpoint.
- Tool calling y function calling: no confirmado en la informacion disponible; dependeria de las capacidades del modelo base y del soporte del motor glyd.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles (el Hub no declara idiomas y la model card no los detalla).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en entornos con almacenamiento limitado: el checkpoint ocupa 12,7 GB frente a 17,9 GB en bf16, lo que reduce el coste de almacenar y versionar el modelo en registros internos o imagenes de contenedor sin aceptar perdida de calidad.
- Distribucion a traves de redes con ancho de banda restringido: la reduccion del 29% en tamano acelera la descarga inicial y las actualizaciones del checkpoint en equipos de investigacion o nodos de computo remotos.
- Evaluacion reproducible de Qwen3.5-9B: al decodificar bit a bit a bf16, sirve como referencia de calidad para comparar contra las variantes con perdida kestrel y swift del mismo autor, usando la metrica KL sobre WikiText-2 que ya publican.
- Inferencia en estaciones de trabajo con GPU Ampere o posterior: el motor glyd exige Linux, driver 580 o superior y una GPU NVIDIA de arquitectura Ampere en adelante, lo que encaja en entornos de desarrollo con RTX 30/40 o A100.
- Prototipado de asistentes conversacionales de solo texto: al excluir la parte de vision, el checkpoint es adecuado para pipelines de chat y generacion de texto donde no se necesita entrada multimodal.
- Base para experimentos de compresion de modelos: el par penguin/kestrel/swift permite estudiar el compromiso entre tamano, velocidad (122-138 tok/s en RTX 4090 para las variantes con perdida) y divergencia KL respecto a bf16.

## Benchmarks y rendimiento

La model card solo publica la comparativa interna entre el original y las variantes de glyd. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

| Modelo | Tamano | Reduccion vs bf16 | KL vs bf16 (WikiText-2) | RTX 4090 |
|---|---:|---:|---:|---:|
| bf16 (original) | 17,9 GB | – | 0 | – |
| penguin (sin perdida, este repo) | 12,7 GB | 29% | 0 | – |
| kestrel | 7,3 GB | 59% | 0,0147 | 122 tok/s |
| swift | 6,2 GB | 65% | 0,0373 | 138 tok/s |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 8.953.803.264 parametros y ~11,4 bits por peso, los pesos ocupan del orden de 12,7 GB, a lo que hay que sumar la memoria de activaciones y cache KV (no cuantificada en la model card).
- GPU recomendadas: NVIDIA Ampere o posterior; driver 580 o superior. El autor cita la RTX 4090 en su tabla comparativa.
- Cabe en GPU de consumo: si, en tarjetas Ampere o posteriores con VRAM suficiente para pesos mas activaciones; el autor no publica la cifra exacta de VRAM necesaria.
- Opciones de despliegue: exclusivamente el motor glyd (CLI `glyd run` o `glyd.from_pretrained` con `pip install "glyd[gpu]"`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no publicados para penguin; las variantes con perdida alcanzan 122 tok/s (kestrel) y 138 tok/s (swift) en RTX 4090, pero no se puede extrapolar ese dato al modo sin perdida.
- Sistema operativo: Linux unicamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Calidad vs bf16 | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Qwen3.5-9B bf16 (original) | 8.953.803.264 | no disponible | 17,9 GB | referencia | Apache-2.0 | Multiples (no detallados) |
| Qwen3.5-9B-penguin (este) | 8.953.803.264 | no disponible | 12,7 GB | identica (KL 0) | Apache-2.0 | Solo glyd |
| Qwen3.5-9B-kestrel | 8.953.803.264 | no disponible | 7,3 GB | KL 0,0147 | Apache-2.0 | Solo glyd |
| Qwen3.5-9B-swift | 8.953.803.264 | no disponible | 6,2 GB | KL 0,0373 | Apache-2.0 | Solo glyd |

Las tres alternativas pertenecen al mismo autor y al mismo modelo base, por lo que la comparacion real es de compromiso tamano/calidad/runtime, no de capacidades. No se dispone de datos para comparar con checkpoints de otros formatos de cuantizacion (GGUF, AWQ, GPTQ) en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del motor glyd: sin el, el checkpoint no se puede cargar en ningun runtime estandar; esto limita la portabilidad y crea un riesgo de proveedor unico.
- Plataforma restringida: solo Linux con GPU NVIDIA Ampere o posterior y driver 580 o superior; sin soporte para macOS, Windows, CPU ni GPUs AMD.
- Solo texto: la torre de vision del modelo original queda fuera, por lo que no sirve para tareas multimodales.
- Etiquetas del Hub enganosas: "8-bit precision" y "Model size" cuentan bytes empaquetados; la precision real es de ~11,4 bits por peso y el numero de parametros del modelo subyacente es 8.953.803.264, no 11.670.880.634.
- Sin benchmarks de tareas: no hay datos de MMLU, HumanEval, GSM8K ni similares para este checkpoint; la garantia de calidad se limita a la equivalencia bit a bit con el modelo base.
- Idiomas no declarados: el Hub no lista idiomas soportados, lo que dificulta planificar despliegues multilingues.
- Sesgos y alucinaciones: no documentados en esta publicacion; se heredan los del modelo base Qwen3.5-9B, cuya model card no forma parte del material disponible.
- Adopcion muy baja (40 descargas, 1 like en el momento de la consulta): ecosistema minimo, poca validacion independiente y riesgo de falta de mantenimiento del formato.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene verificar que el motor glyd y su codec no introduzcan restricciones adicionales en la practica.

## Enlaces

- Hugging Face: https://huggingface.co/glyd/Qwen3.5-9B-penguin
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Commit del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Variante kestrel: https://huggingface.co/glyd/Qwen3.5-9B-kestrel
- Variante swift: https://huggingface.co/glyd/Qwen3.5-9B-swift
- Repositorio del motor glyd: https://github.com/surya-koritala/Glyd
- Instalador de glyd: https://getglyd.com/install.sh
