# IsValorum/Agnes-3.1-Flash-VAL-APEX-NanoPlus-V3-Abliterated-GGUF

## Resumen
Agnes-3.1-Flash-VAL-APEX-NanoPlus-V3-Abliterated-GGUF es la cuantizacion GGUF del modelo Agnes-3.1-Flash realizada por IsValorum dentro de su serie APEX. El modelo base pertenece a Agnes-AI y se distribuye bajo licencia Apache 2.0. Esta variante concreta corresponde al tier NanoPlus (con un tamaño de referencia de 13,74 GiB en el paquete publicado) y ha sido modificada mediante "abliteration" con una fuerza declarada de 2,75, que el autor presenta como un escenario con un 0 % de rechazos. El pipeline asociado es multimodal de tipo imagen-texto, lo que implica soporte de entrada de imagenes junto con texto.

El paquete esta pensado para ejecutarse con llama.cpp y motores compatibles con GGUF, y la model card cita arquitecturas y mecanismos como MoE, PLE, N-gram, MTP y Strata, ademas de ficheros mmproj para la parte multimodal. La relevancia inmediata es practica: ofrece una alternativa cuantizada y sin rechazos artificiales para despliegue local del modelo base, con distintos niveles de compresion (PicoPlus, MicroPlus, NanoPlus y MiniPlus). No obstante, el repositorio tiene 0 descargas y 0 likes en el momento registrado, y no se publicado informacion de parametros totales, longitud de contexto ni evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; la model card menciona MoE, PLE, N-gram, MTP y Strata, sin ficha de arquitectura completa |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado; mapa de tensores auditado con `Q6_K` en `output.weight`, `Q5_K` en `token_embd.weight` y `Q8_0` en atencion (mapa parcial) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; existen ficheros `mmproj` para la parte multimodal y un mapa de tensores en TSV |

Notas adicionales de empaquetado: tamaño de referencia NanoPlus de 13,74 GiB; paquete de la familia con tiers MiniPlus (17,08 GiB), MicroPlus (11,78 GiB), PicoPlus (10,77 GiB) y BF16 (78,0 GiB). Tamaño del repositorio en Hugging Face: 107,1 GB. Etiquetas del autor: `gguf`, `llama.cpp`, `quantized`, `apex`, `val-apex`, `nanoplus`, `abliterated`, `imatrix`, `qwen4exp`, `agnes-3.1-flash`, `moe`, `ple`, `ngram`, `v3`, `multimodal`, `mtp`, `strata`, `mmproj`.

## Arquitectura y entrenamiento
El modelo base se identifica como Agnes-3.1-Flash y la model card lo asocia a mecanismos propios de arquitecturas hibridas y eficientes en memoria: etiquetas como MoE (mixture of experts), PLE (probablemente positional learned embeddings o un mecanismo equivalente segun la nomenclatura del autor), N-gram, MTP (multi-token prediction) y Strata. La informacion disponible no incluye parametros totales, numero de expertos activos, dimension de las capas, numero de tokens de entrenamiento ni composicion del dataset, por lo que no puede reconstruirse la ficha de entrenamiento del modelo base a partir de esta fuente.

La variante publicada es una cuantizacion GGUF generada por IsValorum, con temario de "surgical tensor quantization": el mapa de tensores auditado indica que las capas globales usan precision mixta (por ejemplo, `output.weight` en `Q6_K`, `token_embd.weight` en `Q5_K` y tensiones de atencion y compuertas en `Q8_0` en los bloques espaciados indicados). Ademas se aplica una tecnica de abliteration con fuerza 2,75, orientada a reducir los rechazos de generacion del modelo base. No consta si el procedimiento se ha transferido desde un modelo alineado con RLHF o DPO; la model card no documenta esa fase.

## Capacidades
- Generacion de texto y respuesta multi-turno en modelos conversacionales, segun el pipeline `image-text-to-text`.
- Comprension de imagenes y texto (pipeline multimodal; incluye fichero `mmproj`).
- Razonamiento en varios pasos y uso de agentes tal como declara el ecosistema del autor (V-Agent, siete servidores MCP).
- Posible soporte de prediccion multi-token (MTP) segun las etiquetas del repositorio.
- Uso como modelo local integrado en llama.cpp, Strata/PolyStrata, Strata Rust/RustingStrata y Project Maya.
- Carga seleccionable por tier de cuantizacion (PicoPlus, MicroPlus, NanoPlus, MiniPlus, BF16).
- No se documentan capacidades de audio, video ni vision funcional concreta mas alla de la etiqueta del pipeline.

## Casos de uso
- Asistente local en monolito con bajos requisitos de memoria: el tier NanoPlus (13,74 GiB) permite desplegar el modelo en una estacion de trabajo con llama.cpp y una GPU de gama alta, con la ventaja de no depender de API externas y con ficheros GGUF auditados.
- Chat multimodal sobre capturas y documentos: la parte `mmproj` habilita consultas tipo imagen-texto, util para resumir pantallazos, revisar diagramas tecnicos o revisar tablas escaneadas.
- Agente de escritorio con herramientas: el ecosistema V-Agent cita siete servidores MCP (ficheros y documentos, comandos, busqueda web, lectura de paginas, navegador autonomo, herramientas de escritorio y descargas), por lo que el modelo puede encadenarse con herramientas locales.
- Revisar codigo en pipelines de CI: ejecutando llama.cpp en servidores bajo demanda para explicar diffs, resumir errores de compilacion o proponer parches; la etiqueta `qwen4exp` sugiere soporte de formatos de proyecto de codigo (probablemente Qwen-style experiment, a verificar en el repo).
- Generacion de codigo asistida en IDE: integracion mediante llama.cpp o V-Agent con seleccion de tier segun VRAM disponible, y uso de cuantizaciones Q6_K/Q5_K para reducir perdidas respecto a BF16.
- Investigacion sobre abliteration y seguridad de modelos: la variante con fuerza 2,75 (0 % de rechazos declarado por el autor) sirve para estudiar cambios de comportamiento tras el procedimiento, aunque requiere controles eticos y de contenido.
- Despliegue en infraestructura con poca RAM/VRAM: los tiers MicroPlus y PicoPlus (11,78 y 10,77 GiB) permiten ajustarse a GPU de 16-24 GB o a montajes con memoria unificada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas comparativas de MMLU, HumanEval, GSM8K ni evaluaciones equivalentes, ni cifras de throughput de llama.cpp en el repositorio.

## Requisitos de hardware
- VRAM estimada segun el tamaño de referencia del paquete NanoPlus: aproximadamente 13,74 GiB en pesos (mas overhead de contexto y KV cache, no cuantificado en la documentacion).
- Tiers alternativos: MiniPlus 17,08 GiB, MicroPlus 11,78 GiB, PicoPlus 10,77 GiB y BF16 78,0 GiB.
- GPU recomendadas: no disponible por nivel de tier en la documentacion; por tamaño, los tiers de 10-14 GiB encajan en GPUs de 16-24 GB (p. ej., RTX 4080/4090, A100/H100 sobradas); el BF16 de 78 GiB lo excluye de GPU consumer salvo configuraciones de memoria unificada o multi-GPU.
- Cabe en GPU consumer: si, previsiblemente en los tiers MicroPlus, PicoPlus y NanoPlus, aunque el autor no ofrece tabla oficial de compatibilidad minima.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), Strata/PolyStrata, Strata Rust/RustingStrata, Project Maya (con prerrequisitos propios) y V-Agent. No se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agnes-3.1-Flash-VAL-APEX-NanoPlus-V3-Abliterated-GGUF (este) | No disponible | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF, solo en HF (0 descargas registradas) |
| Agnes-3.1-Flash VAL-APEX NanoPlus V3 (no abliterado) | No disponible | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF; enlace en la model card |
| Agnes-3.1-Flash (BF16 upstream, Agnes-AI) | No disponible | No disponible | Sin benchmarks publicados | Apache 2.0 | Safari a traves de Agnes-AI/Agnes-3.1-Flash |
| Agnes-3.1-Flash Abliterated BF16 (IsValorum) | No disponible | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF BF16, 78,0 GiB |

Nota: la model card solo ofrece estos cuatro miembros de la familia como comparables directos. No se dispone de comparaciones cuantitativas frente a modelos de terceros; cualquier comparacion con otros MoO o modelo multimodal de codigo abierto no estaria respaldada por la informacion proporcionada.

## Limitaciones y advertencias
- Abliteration con fuerza 2.75: el autor declara 0 % de rechazos, lo que implica un comportamiento sin filtros; debe revisarse antes de uso productivo con usuarios finales o contextos regulados.
- Sin parametros, contexto ni benchmarks publicados: es imposible estimar calidad relativa o latencia a partir de esta ficha.
- Los tier y ficheros GGUF pueden variar; el mapa de tensores solo muestra una parte de las tensiones.
- Riesgo de alucinacion no cuantificado: la cuantizacion puede introducir degradaciones adicionales frente a BF16, especialmente en atencion y capas criticas.
- 0 descargas y 0 likes en el momento registrado: no hay evidencia de validacion por la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener su propia documentacion de responsabilidad; consulte la ficha de Agnes-AI/Agnes-3.1-Flash.
- La terminologia de mecanismos (PLE, N-gram, MTP, Strata, qwen4exp) procede de etiquetas del autor; no se ha verificado el significado tecnico exacto en documentacion independiente.
- Repositorio grande (107,1 GB) y datos de compilacion/financiacion personales del autor; no afecta al uso del modelo pero conviene considerarlo en la supply chain.

## Enlaces
- Hugging Face (este modelo): https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Variante BF16 abliterada: https://huggingface.co/IsValorum/Agnes-3.1-Flash-Abliterated-BF16-GGUF
- Familia APEX (MiniPlus base): https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-MiniPlus-V3-GGUF
- Familia APEX (MiniPlus abliterado): https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Familia APEX (NanoPlus base): https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-NanoPlus-V3-GGUF
- Familia APEX (MicroPlus base): https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-MicroPlus-V3-GGUF
- Familia APEX (MicroPlus abliterado): https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Familia APEX (PicoPlus base): https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-PicoPlus-V3-GGUF
- Familia APEX (PicoPlus abliterado): https://huggingface.co/IsValorum/Agnes-3.1-Flash-VAL-APEX-PicoPlus-V3-Abliterated-GGUF
- V-Agent (agente de escritorio del autor): https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Mapa de tensores (referido en la model card): ./tensor-map.tsv dentro del repositorio de Hugging Face
- Apoyo al autor (Ko-fi): https://ko-fi.com/isvalorum
