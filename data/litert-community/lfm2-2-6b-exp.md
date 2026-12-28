# litert-community/LFM2-2.6B-Exp

## Resumen

`litert-community/LFM2-2.6B-Exp` es la conversion al formato `.litertlm` del checkpoint experimental LiquidAI/LFM2-2.6B-Exp, realizada por la comunidad litert-community con la herramienta litert-torch para el runtime LiteRT-LM de Google. El modelo base lo desarrolla Liquid AI: es un checkpoint experimental de 2.569.272.320 parametros construido sobre LFM2-2.6B y afinado con refuerzo puro, orientado a seguir instrucciones, conocimiento y matematicas. El repositorio no contiene pesos en safetensors ni GGUF, sino ficheros cuantizados listos para ejecutarse en dispositivo (movil, Mac o CPU) sin GPU de datacenter.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~2,6B en un telefono o en el portatil con cuantizacion int4 de 1,53 GB y, segun los datos del autor, 219,6 tok/s de decodificacion en la GPU de un Mac M4 Max con LiteRT-LM 0.20.0. La arquitectura es hibrida: 30 capas, de las cuales 22 son convolucionales y 8 de atencion, con embeddings atados y vocabulario de 65.536 tokens. El contexto es de 32.768 tokens en el modelo base, aunque en esta conversion se indica un contexto de 4.096 tokens. Soporta ingles, arabe, chino, frances, aleman, japones, coreano y espanol.

El detalle practico mas importante es que el modelo base esta licenciado bajo `lfm1.0` (no Apache ni MIT) y que cada fichero `.litertlm` depende estrictamente de la version del runtime LiteRT-LM: usar un fichero con la version equivocada produce texto corrupto sin error. Liquid AI recomienda LFM2 para tareas agenticas, extraccion de datos, RAG, escritura creativa y conversacion multi-turno, y lo desaconseja explicitamente para tareas intensivas en conocimiento o programacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 30 capas (22 convolucionales + 8 de atencion), embeddings atados |
| Parametros totales | 2.569.272.320 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; 4.096 tokens indicado en esta conversion |
| Tipos de cuantizacion | int4 blockwise-32 + OCTAV en lineales con lm_head y embeddings en int8; int4 con composites GPU; int8 dinamico en lineales + embeddings int8; int8 en lineales y embeddings con filtros ShortConv en float |
| Idiomas soportados | Ingles, arabe, chino, frances, aleman, japones, coreano y espanol |
| Licencia | `lfm1.0` (etiqueta `other`, `license_name: lfm1.0`) |
| Formato de pesos | LiteRT-LM (`.litertlm`), generados con litert-torch |
| Vocabulario | 65.536 tokens |
| Tamano de ficheros | 1,53 GB (int4), 2,72-2,73 GB (int8) |
| Tamano del repositorio | 22,8 GB |
| Libreria | litert-lm |
| Tarea | text-generation |

Ficheros publicados y su proposito:

| Fichero | Backend recomendado | Tamano |
|---|---|---|
| `LFM2-2.6B-Exp_int4_v0200.litertlm` | GPU en LiteRT-LM 0.20.0 o superior (sobre todo GPU de Mac) | 1,53 GB |
| `LFM2-2.6B-Exp_int8_v0200.litertlm` | GPU en LiteRT-LM 0.20.0 o superior | 2,73 GB |
| `LFM2-2.6B-Exp_int4.litertlm` | GPU de telefono | 1,53 GB |
| `LFM2-2.6B-Exp_int8.litertlm` | CPU (0.20.0 y 0.19.x) | 2,72 GB |
| `LFM2-2.6B-Exp_int4_gpu_composite_v0190.litertlm` | GPU en LiteRT-LM 0.19.0 a 0.19.2 | no disponible en la informacion proporcionada |

## Arquitectura y entrenamiento

El modelo es un transformer hibrido de 2.569.272.320 parametros en 30 capas: 22 capas de convolucion y 8 capas de atencion, con embeddings atados y un vocabulario de 65.536 tokens. El config, el tokenizer y la plantilla de chat son identicos a los de LFM2-2.6B. La model card menciona modulos ShortConv, cuyos filtros y estado se tratan de forma distinta segun la receta de cuantizacion (estado en formato channels-last en las recetas v0200, filtros en float en la receta int8).

En entrenamiento, Liquid AI describe LFM2-2.6B-Exp como un checkpoint experimental construido sobre LFM2-2.6B usando refuerzo puro ("pure reinforcement learning"), adiestrado en seguimiento de instrucciones, conocimiento y matematicas. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales. La model card de Liquid AI no menciona una traza de razonamiento, pero en las ejecuciones documentadas el modelo genera en ocasiones texto entre las etiquetas think.

La conversion a `.litertlm` aplica cuantizacion post-entrenamiento con distintas recetas (int4 blockwise-32 con OCTAV en lineales, int8 dinamico, embeddings en int8, composites especificos para GPU). Los ficheros se actualizaron el 2026-12-13 (UTC); si una descarga de los ficheros `int4` o `int8` anteriores comenzo en esa fecha o antes y no termino, hay que borrarla y reiniciarla para evitar mezclar versiones.

## Capacidades

- Generacion de texto en ocho idiomas: ingles, arabe, chino, frances, aleman, japones, coreano y espanol.
- Seguimiento de instrucciones, conocimiento general y matematicas, segun la descripcion de Liquid AI del checkpoint.
- Generacion ocasional de una traza de razonamiento entre las etiquetas think, aunque la model card del modelo base no la documenta como caracteristica formal.
- Adecuado, segun Liquid AI, para tareas agenticas, extraccion de datos, RAG, escritura creativa y conversaciones multi-turno.
- Capacidad de conversacion multi-turno limitada por el contexto indicado de 4.096 tokens en esta conversion (32.768 en el modelo base).
- No recomendado por el fabricante para tareas intensivas en conocimiento ni para programacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte multimodal (vision, audio): no disponible; el pipeline declarado es text-generation.

## Casos de uso

- Extraccion de entidades en dispositivo: el ejemplo documentado en la model card es extraer fechas de un texto ("The meeting moved from May 3 to May 17"); el modelo devolvio las dos fechas correctamente en la ejecucion de referencia con LiteRT-LM 0.20.0 en la GPU de un Mac M4 Max con el fichero int4.
- Asistentes de escritorio en macOS o portatiles: con `LFM2-2.6B-Exp_int4_v0200.litertlm` (1,53 GB) se obtiene una decodificacion de 219,6 tok/s en la GPU de un M4 Max, lo que permite un asistente local sin conexion con latencia de nivel interactivo.
- Aplicaciones moviles Android de generacion de texto: el fichero `LFM2-2.6B-Exp_int4.litertlm` esta pensado para la GPU de telefonos y se probo con el binario de Android precompilado citado en la card, con un coste de almacenamiento de 1,53 GB.
- Procesado de texto por lotes en CPU: con `LFM2-2.6B-Exp_int8.litertlm` (2,72 GB) y backend CPU de LiteRT-LM se puede ejecutar en servidores sin GPU o en equipos de desarrollo para tareas de resumen, clasificacion o extraccion de campos.
- RAG ligero en local: la ventana de 4.096 tokens de esta conversion permite incluir unos pocos fragmentos recuperados junto con la pregunta; para documentos mas largos hay que trocear y recuperar de forma iterativa.
- Escritura creativa y borradores en idiomas distintos del ingles: al cubrir espanol, frances, aleman, japones, coreano, chino y arabe, sirve para generar borradores o variantes multilingues en una app sin backend.
- Chat multi-turno de soporte en entorno controlado: los 4.096 tokens de contexto admiten conversaciones cortas con historial, apropiadas para flujos guiados de atencion al cliente en dispositivos.

## Benchmarks y rendimiento

La informacion proporcionada no incluye resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) del modelo. Si se documentan mediciones de rendimiento del runtime:

| Medicion | Valor |
|---|---|
| Decodificacion, `LFM2-2.6B-Exp_int4_v0200.litertlm`, GPU de Mac M4 Max, litert-lm 0.20.0 (2026-11-25) | 219,6 tok/s |
| Decodificacion, `LFM2-2.6B-Exp_int8_v0200.litertlm`, GPU de Mac M4 Max, litert-lm 0.20.0 (2026-11-25) | 149,1 tok/s |
| Consumo de disco, int4 | 1,53 GB |
| Consumo de disco, int8 | 2,72-2,73 GB |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra de VRAM; el autor reporta tamano en disco de 1,53 GB (int4) y 2,72-2,73 GB (int8), que da una idea del pico de memoria de pesos.
- GPU de referencia probada: GPU de Mac M4 Max con LiteRT-LM 0.20.0 de PyPI, con 219,6 tok/s en int4 y 149,1 tok/s en int8.
- Movil: GPU de telefono con `LFM2-2.6B-Exp_int4.litertlm`; probado con un binario precompilado de Android citado en la card, sin datos de throughput.
- CPU: backend CPU de LiteRT-LM con `LFM2-2.6B-Exp_int8.litertlm`; sin datos de throughput.
- No se documentan ejecuciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumidor en sentido amplio (Mac M4 Max y telefonos); la lista concreta de GPUs de consumidor compatibles no esta disponible.
- Opciones de despliegue: LiteRT-LM (`litert-lm` de PyPI, version 0.20.0 o 0.19.0-0.19.2 segun el fichero) y la libreria `litert-lm`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.litertlm` no es safetensors ni GGUF.
- Requisito de entorno: litert-lm 0.20.0 desde PyPI exige Python 3.10 o superior.
- Comando de ejemplo documentado: `uvx --from litert-lm==0.20.0 litert-lm run --from-huggingface-repo=litert-community/LFM2-2.6B-Exp LFM2-2.6B-Exp_int4_v0200.litertlm --backend gpu --cache no --prompt "..."`.

## Comparativa con modelos similares

La informacion proporcionada no incluye datos comparativos con otros modelos. Comparativa cualitativa con las alternativas que se deducen del propio ecosistema (mencionadas en la card):

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/LFM2-2.6B-Exp | 2.569.272.320 | 4.096 en esta conversion; 32.768 en el base | `.litertlm` | `lfm1.0` | Hugging Face, runtime LiteRT-LM |
| LiquidAI/LFM2-2.6B-Exp (base) | 2.569.272.320 | 32.768 | pesos originales de Liquid AI | `lfm1.0` | Hugging Face y Liquid AI |
| LFM2-2.6B | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | Liquid AI |
| Otras alternativas (Qwen, Gemma, Llama en ~2-3B) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de benchmarks que permitan situar el modelo frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia `lfm1.0` (`other`), no permisiva relacionada con Apache o MIT; antes de uso comercial hay que revisar el enlace de licencia del modelo base. No se detallan aqui los terminos comerciales exactos.
- Riesgo de alucinacion moderado: el propio fabricante desaconseja su uso para tareas intensivas en conocimiento y para programacion, lo que implica que la fiabilidad factual no es garantizada.
- Contexto reducido a 4.096 tokens en esta conversion, muy por debajo de los 32.768 del modelo base, lo que limita RAG con documentos largos y conversaciones prolongadas.
- Compatibilidad estricta con la version del runtime: `LFM2-2.6B-Exp_int4_v0200.litertlm` y `LFM2-2.6B-Exp_int8_v0200.litertlm` produjeron texto corrupto en la GPU de litert-lm 0.19.2 (Mac M4 Max), sin error y con codigo de salida 0; en 0.20.0 el fichero `LFM2-2.6B-Exp_int4_gpu_composite_v0190.litertlm` es rechazado en GPU. Es obligatorio emparejar fichero y version de runtime.
- Riesgo de repeticion y degradacion: versiones anteriores de los ficheros int4 repetian respuestas o lineas en CPU, y una version previa de `LFM2-2.6B-Exp_int8.litertlm` en litert-lm 0.17.1 respondio a una pregunta sobre la capital de Francia como si no hubiera habido pregunta.
- Los ficheros `int4` e `int8` se reemplazaron el 2026-12-13 (UTC); mezclar descargas parciales de ambas versiones puede corromper el fichero. Verificar los SHA-256 publicados.
- `LFM2-2.6B-Exp_int4_v0200.litertlm` no se ha ejecutado en iOS ni en telefono, segun la model card.
- Comportamiento de razonamiento no formalizado: el modelo puede emitir texto entre las etiquetas think aunque el fabricante no lo declare, lo que complica el parseo de respuestas en un pipeline de produccion.
- Sesgos idiomaticos y culturales: no hay informacion sobre evaluaciones de sesgo ni de calidad por idioma en la informacion disponible.
- El modelo es un checkpoint experimental, no una version estable para produccion sin validacion propia.

## Enlaces

- [litert-community/LFM2-2.6B-Exp en Hugging Face](https://huggingface.co/litert-community/LFM2-2.6B-Exp)
- [Modelo base LiquidAI/LFM2-2.6B-Exp](https://huggingface.co/LiquidAI/LFM2-2.6B-Exp)
- [Licencia lfm1.0](https://huggingface.co/LiquidAI/LFM2-2.6B-Exp/blob/main/LICENSE)
- [Repositorio LiteRT-LM de Google](https://github.com/google-ai-edge/LiteRT-LM)
- Ficheros del repositorio: `LFM2-2.6B-Exp_int4_v0200.litertlm`, `LFM2-2.6B-Exp_int8_v0200.litertlm`, `LFM2-2.6B-Exp_int4.litertlm`, `LFM2-2.6B-Exp_int8.litertlm` (en la misma URL de Hugging Face)
