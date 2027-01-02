# BH-Language-AI/gama-9b-tools-det1-GGUF

## Resumen

gama-9b-tools-det1-GGUF es la distribucion en formato GGUF del modelo gama-9b-tools-det1, un especialista en invocacion de herramientas (tool calling) de 9.000 millones de parametros (8.814.958.848 pesos segun los metadatos del Hub) desarrollado por BH-Language-AI. El modelo base se entrena desde cero con una arquitectura propia denominada `bs_llm` y esta orientado al bosnio, croata y serbio (bs, hr, sr), un nicho con escasa cobertura de modelos abiertos de calidad.

La relevancia practica de esta publicacion reside en que traduce el modelo a un formato ejecutable con llama.cpp y Ollama, con cuantizaciones Q4_K_M (aproximadamente 5,4 GB para la variante de 9B) y Q8_0 (aproximadamente 9,5 GB), lo que permite desplegarlo en equipos de consumo. El autor reporta un 200/200 (100,0%) de acierto en un benchmark determinista de 200 tareas con 6 familias de herramientas sobre el modelo base evaluado en transformers, si bien advierte que estas cifras no se han recalculado sobre los pesos cuantizados.

El modelo tiene una ventana de contexto maxima de 1024 tokens, un vocabulario BPE de 65.536 tokens y 136 capas, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer propio desde cero (`bs_llm`): RoPE, RMSNorm, SwiGLU, embeddings atados (tied embeddings), 136 capas |
| Parametros totales | 8.814.958.848 (aproximadamente 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (maximo) |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (exportacion intermedia f16) |
| Idiomas soportados | Bosnio (bs), croata (hr), serbio (sr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con `convert_hf_to_gguf.py` y `llama-quantize` a partir de pesos en layout HF Llama) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo decoder-only disenada desde cero por BH-Language-AI bajo el nombre `bs_llm`. Incluye embeddings rotatorios (RoPE), normalizacion RMSNorm, activacion SwiGLU y embeddings atados entre entrada y salida, con 136 capas y un vocabulario BPE de 65.536 tokens propietario (`bs-65k`). Para la exportacion a GGUF, los pesos se convirtieron primero al layout de Llama de Hugging Face (desdoblando la proyeccion `qkv` en q/k/v, manteniendo RMSNorm y MLP sin cambios) y despues se exportaron con la herramienta de llama.cpp.

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni de si se emplearon tecnicas de alineacion como RLHF o DPO. El autor indica que el modelo esta especializado en invocacion de herramientas mediante SFT sobre `BH-Language-AI/gama-det-tool-sft`, con un prompt de sistema concreto que incluye 6 firmas de herramientas y un formato `<tool_call>...</tool_call>`. El tokenizador configura `add_bos_token=false` y usa `</s>` como token de fin de secuencia.

## Capacidades

- Generacion de texto en bosnio, croata y serbio.
- Invocacion de herramientas (tool calling) con formato estructurado `<tool_call>...</tool_call>` y soporte para 6 familias de herramientas segun el dataset SFT del autor.
- Especializacion determinista: con temperatura 0 (`--temp 0`) y el prompt de sistema exacto del dataset SFT, el autor reporta un comportamiento reproducible.
- Razonamiento en tareas de seleccion de herramienta de un solo paso.
- No se documentan capacidades de vision, audio, generacion de codigo generalista ni modo de razonamiento explicito (thinking) en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en bosnio, croata o serbio: el modelo cubre las tres variantes estandar del serbocroata con un unico checkpoint, lo que evita mantener modelos separados por idioma en productos dirigidos a la region.
- Automatizacion de tareas con herramientas locales: al ejecutarse en llama.cpp u Ollama con la cuantizacion Q4_K_M (aproximadamente 5,4 GB), puede desplegarse en portatiles para invocar herramientas de calendario, busqueda, ficheros o calculo sin salida a la nube.
- Prototipado rapido de pipelines de function calling: el formato de prompt `Korisnik: ... / Asistent:` y el prompt de sistema fijo permiten integrar el modelo en un bucle de agente sencillo con llamadas deterministas (temperatura 0).
- Regresion de calidad en cuantizacion: el autor sugiere usar el benchmark de herramientas como comprobacion de regresion al comparar f16, Q8_0 y Q4_K_M, dado que la estructura de la llamada a herramienta se mantiene entre cuantizaciones.
- Clasificacion y enrutado de peticiones hacia APIs: con 6 familias de herramientas, el modelo puede actuar como router que decide que endpoint invocar a partir de una instruccion en serbocroata.
- Investigacion en modelos from-scratch para idiomas de bajos recursos: el codigo, recetas y benchmarks publicados en `gamai-io/gama-models` permiten reproducir el entrenamiento y comparar con modelos multilingues genericos.
- Educacion y demos locales: al caber en GPU de consumo con Q4_K_M, sirve para talleres y demostraciones sin infraestructura dedicada.

## Benchmarks y rendimiento

Datos reportados por el autor sobre el modelo base (evaluados en transformers, no en llama.cpp):

| Benchmark | Resultado |
|---|---|
| Benchmark determinista retenido (200 tareas, 6 herramientas) | 200/200 = 100,0% validas y exactas (todas las familias perfectas) |
| Benchmark general retenido | 218/360 = 60,6% (60,6) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de evaluaciones de llama.cpp sobre los pesos cuantizados. El autor advierte explicitamente que estas cifras corresponden al modelo base en transformers y no a una reevaluacion tras la cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M aproximadamente 5,4 GB de pesos (variante 9B); Q8_0 aproximadamente 9,5 GB. Hay que sumar la cache KV, acotada por la ventana de 1024 tokens, por lo que el overhead adicional es pequeno.
- GPU recomendadas: cualquier GPU con 8 GB o mas para Q4_K_M (RTX 3060 12 GB, RTX 4070, RTX 4090); 12 GB o mas para Q8_0. En A100/H100 el modelo queda muy sobredimensionado en VRAM y solo tiene sentido por concurrencia.
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 8-12 GB; Q8_0 requiere 12 GB o mas.
- Opciones de despliegue: llama.cpp (`llama-cli`, servidor), Ollama (`ollama run hf.co/BH-Language-AI/gama-9b-tools-det1-GGUF`) y cualquier runtime compatible con GGUF. No se mencionan recetas para vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. La ventana de 1024 tokens limita la longitud de prompt y respuesta y, por tanto, el coste por peticion.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible; la tabla siguiente recoge unicamente los datos del modelo descrito y marca como no disponible el resto.

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gama-9b-tools-det1-GGUF | 8,81B | 1024 tokens | 200/200 en benchmark determinista de herramientas (base, transformers) | Apache 2.0 | GGUF en Hugging Face |
| Alternativas de la misma categoria (tool calling en lenguas eslavas del sur) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Ventana de contexto muy reducida (1024 tokens): descarta casos de uso con historiales largos, documentos extensos o cadenas de razonamiento multi-paso.
- Requiere el prompt de sistema exacto del dataset `gama-det-tool-sft` (6 firmas y formato `<tool_call>`) para funcionar segun lo previsto; fuera de ese formato el comportamiento no esta garantizado.
- El benchmark de 100% se midio sobre tareas deterministas del propio autor y en transformers; no hay evaluacion independiente ni reevaluacion en llama.cpp, por lo que puede existir sobreajuste al conjunto de evaluacion.
- El resultado general retenido (60,6%) indica que las capacidades fuera del ambito de herramientas son limitadas.
- Riesgo de alucinacion en tareas abiertas y en la generacion de argumentos de herramientas no cubiertos por las 6 familias entrenadas.
- Los idiomas cubiertos son solo bs, hr y sr; no hay soporte documentado de espanol, ingles ni otros idiomas.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible; al entrenarse desde cero con datos no descritos, no puede asumirse neutralidad.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de pesos derivados de un modelo base del mismo autor conviene verificar los terminos del repositorio base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no existe validacion de la comunidad sobre el comportamiento en produccion.
- El autor indica que las cuantizaciones no se han reevaluado con el benchmark de herramientas; use el resultado como comprobacion de regresion, no como garantia de calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/BH-Language-AI/gama-9b-tools-det1-GGUF
- Modelo base: https://huggingface.co/BH-Language-AI/gama-9b-tools-det1
- Dataset de SFT de herramientas: https://huggingface.co/BH-Language-AI/gama-det-tool-sft
- Codigo, recetas y benchmarks: https://github.com/gamai-io/gama-models
- Publicacion Zenodo v1.1: https://doi.org/10.5281/zenodo.25873825
