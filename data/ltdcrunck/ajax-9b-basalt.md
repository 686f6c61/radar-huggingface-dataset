# LTDCrunck/Ajax-9B-Basalt

## Resumen

Ajax-9B-Basalt es un paquete experimental de inferencia en formato NVFP4 del modelo Ajax-9B, un fine-tune de Qwen3.5-9B orientado a tareas de busqueda web y agentes, publicado por el usuario LTDCrunck. El pack no contiene el modelo en su formato original de entrenamiento, sino una version convertida para el motor de inferencia Basalt, acompanada de los scripts de conversion, un parche obligatorio del motor y datos de procedencia. El modelo base procede de pewdsiepie/Ajax-9B (revision 9a1334a6), con un LoRA de rango 32 y alpha 64 fusionado sobre el checkpoint BF16.

La relevancia de este pack es fundamentalmente practica: demuestra la conversion de las 96 proyecciones MLP a NVFP4 mediante la busqueda de escalas por minimos cuadrados de Basalt (`fp4q_rows`), reduciendo el peso del repo a 8,8 GB y permitiendo inferencia en una GPU Blackwell de 16 GB como la RTX 5070 Ti. El modelo declara arquitectura `qwen35`, anchura oculta de 4096 y 32 cabezas de valor GDN, una combinacion que exige un parche especifico porque el soporte upstream de Basalt 0.12.0 no incluia el kernel de decodificacion de 4096 de ancho.

Conviene tener presente que se trata de un paquete tecnico experimental, no de un lanzamiento de modelo con documentacion de evaluacion completa: la model card prioriza instrucciones de compilacion, verificacion y reproduccion de la conversion sobre metricas de calidad, y no incluye pesos del router Ajax, por lo que no reproduce por si solo el esquema completo de enrutamiento de herramientas de Odysseus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (`qwen35`) con capas GDN (gated delta network), anchura oculta 4096 y 32 cabezas de valor GDN; incluye tensores MTP |
| Parametros totales | No disponible explicitamente; el nombre del modelo indica 9B y el repo ocupa 8,8 GB en NVFP4 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens configurados en el ejemplo de servicio (`--max-context 131072`); el benchmark se ejecuto con 66.661 tokens |
| Tipos de cuantizacion | NVFP4 en las 96 proyecciones MLP; KV cache en INT8 (`--kv int8`); checkpoint base en BF16 antes de la conversion |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Pack propietario `.basalt` (`Ajax-9B.basalt`, 8.774.122.989 bytes); el modelo fuente esta en BF16 safetensors segun el propio procedimiento de descarga |

## Arquitectura y entrenamiento

El checkpoint declara la arquitectura `qwen35` con anchura oculta de 4096 y 32 cabezas de valor GDN (`linear_num_value_heads`), ademas de tensores MTP (multi-token prediction). El modelo fuente es un fine-tune de Qwen3.5-9B al que se le añadio un LoRA con `r=32` y `lora_alpha=64`, posteriormente fusionado en el checkpoint BF16 con acumulacion en FP32. La conversion a NVFP4 aplica la busqueda de escalas por minimos cuadrados `fp4q_rows` de Basalt a las 96 proyecciones MLP, y el convertidor conserva tambien los tensores MTP y los ficheros de vision del modelo original.

No se documentan en la informacion disponible el numero de tokens de preentrenamiento ni de fine-tune, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detalla la receta de entrenamiento del LoRA de Ajax. La innovacion tecnica destacable del pack es de caracter de sistemas: la conversion a NVFP4 con escalas optimizadas y el soporte de kernel de decodificacion GDN de 4096 de ancho mediante `patches/gdn-width-4096.patch` aplicado sobre el commit `0896bbf4` de Basalt, con despacho `NJ=16` para esa anchura.

## Capacidades

- Generacion de texto conversacional y de prosa, con decodificacion especulativa implicita via tensores MTP.
- Razonamiento y tareas de agente segun la descripcion del modelo fuente ("web search and agent tasks"), aunque el router Ajax no esta incluido en este pack.
- Vision: el convertidor incluye los ficheros de vision del modelo fuente y el servidor arranca con `--vision dynamic`; el pack incluye una prueba de humo de imagen y video.
- Salida estructurada: el benchmark mide una categoria especifica de "structured decode" con 481,4 tok/s, indicativa de soporte para generacion con formato fijo.
- Multilingue: sin datos disponibles sobre idiomas cubiertos.
- Modo thinking o etiquetas think: no se menciona en la model card.
- Tool calling y function calling: no documentado explicitamente en este pack; la model card advierte que no reproduce el esquema completo de enrutamiento de herramientas sin los pesos del router Ajax.

## Casos de uso

- Busqueda web asistida por LLM: el modelo base esta orientado a tareas de busqueda y agentes, y la ventana de 131.072 tokens permite concatenar resultados de busqueda extensos, historial de consultas y contexto de la conversacion en un unico prompt.
- Agentes multi-paso con observaciones largas: la combinacion de contexto largo y decodificacion rapida (360,8 tok/s en el fixture ponderado) resulta adecuada para bucles de razonamiento con muchas iteraciones cortas de generacion.
- Salida estructurada y extraccion de datos: el buen rendimiento en el fixture de structured decode lo hace candidato para generacion de JSON y esquemas en pipelines de extraccion, siempre que se valide el formato en produccion.
- Descripcion de imagenes y video en local: el soporte de vision con `--vision dynamic` y la prueba de humo incluida permiten tareas basicas de captioning sobre una GPU de consumo.
- Despliegue en estacion de trabajo con GPU de 16 GB: el pack esta pensado para servir en una RTX 5070 Ti o similar via endpoint compatible con OpenAI, util para prototipos y entornos de desarrollo sin acceso a clusters.
- Evaluacion de cuantizacion NVFP4: el pack incluye scripts de verificacion de checksums, validacion del parser de Basalt y reproduccion de la conversion, lo que lo convierte en material de referencia para estudiar el impacto de NVFP4 en la calidad del modelo.
- Documentacion tecnica y resumen de documentos largos: los 66.661 tokens usados en el benchmark demuestran manejo practico de entradas de decenas de miles de tokens, suficiente para informes o expedientes extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo aporta mediciones de velocidad con `basalt-bench` quick fixtures, una repeticion en frio, commit de motor `0896bbf462-dirty`, KV en INT8 y RTX 5070 Ti 16 GB:

| Medida | Resultado |
|---|---:|
| Prefill 16K | 13.383,6 tok/s |
| Prefill 64K | 9.905,9 tok/s |
| Decode ponderado | 360,8 tok/s |
| Decode de conversacion | 218,7 tok/s |
| Decode estructurado | 481,4 tok/s |
| Decode de prosa | 188,7 tok/s |

El autor advierte explicitamente de que estas cifras miden velocidad y no constituyen una clasificacion de calidad.

## Requisitos de hardware

- GPU NVIDIA Blackwell (`sm_120`), como la RTX 50 series; el soporte NVFP4 y el kernel GDN parcheado no funcionan en arquitecturas anteriores.
- CUDA 13 y una compilacion de Basalt con soporte Qwen3.5 (`-DBASALT_MODELS=qwen35`).
- VRAM: 16 GB como punto de partida practico; las tarjetas mas pequenas pueden requerir reducir el contexto o las reservas de memoria. El ejemplo usa `--max-context 131072` con KV INT8, pero el benchmark se ejecuto con 66.661 tokens.
- GPU recomendada: RTX 5070 Ti de 16 GB, que fue la tarjeta de la medicion. No se documenta soporte para A100, H100 ni RTX 4090.
- Opciones de despliegue: solo Basalt, compilado desde el commit `0896bbf4` con el parche incluido, sirviendo `Ajax-9B.basalt` y exponiendo una API compatible con OpenAI. Rutas probadas: servicio directo por ruta de modelo y `basalt-bench`. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (prefill de 64K a 9.905,9 tok/s y decode de prosa a 188,7 tok/s en RTX 5070 Ti).
- La reproduccion de la conversion necesita unos 20 GB para el checkout BF16 de origen, espacio adicional de trabajo y Python con NumPy; la prueba de humo de imagen y video requiere Node.js.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ajax-9B-Basalt | 9B (declarados por nombre) | 131.072 configurados | Pack `.basalt`, NVFP4 en 96 MLP, KV INT8 | No disponible | Solo Basalt parcheado en GPU Blackwell |
| `pewdsiepie/Ajax-9B` (revision 9a1334a6) | 9B | No disponible | Checkpoint BF16 original | No disponible | Hugging Face; necesita ~20 GB para el checkout |
| Qwen3.5-9B | 9B | No disponible | Estandar de Qwen (safetensors, GGUF, etc.) | No disponible | Amplia disponibilidad en ecosistema |

No se dispone de datos de rendimiento comparado entre Ajax-9B-Basalt y sus alternativas; la unica tabla publicada mide velocidad en Basalt, no calidad.

## Limitaciones y advertencias

- Dependencia estricta de un parche de motor no fusionado upstream (issue #843 y PR #4596 cerrado sin mergear); un numero de version no garantiza compatibilidad. Hay que verificar que `dec_gdn_rec_supported` acepte `n_embd == 4096`, que `by_nj` despache 4096 a `NJ=16` y que la conversion use `linear_num_value_heads` o 32 cabezas de valor.
- No incluye los pesos del router Ajax, por lo que no reproduce de forma aislada el esquema completo de enrutamiento de herramientas de Odysseus.
- Requiere GPU NVIDIA Blackwell, CUDA 13 y compilacion desde codigo fuente; no hay ruta de despliegue en A100, H100 o RTX 4090 documentada.
- Solo hay una medicion de velocidad en frio y con una unica repeticion; no hay datos de calidad, evaluaciones de alucinacion ni comparaciones frente al modelo BF16 original.
- No se ha publicado informacion sobre licencia, idiomas soportados ni sesgos, de modo que el uso comercial y los requisitos de atribucion no pueden evaluarse.
- La cuantizacion NVFP4 en los MLP puede introducir degradacion de calidad frente al checkpoint BF16; no se aporta verificacion de ello.
- El espacio de contexto real esta limitado por la memoria disponible: el ejemplo pide 131.072 tokens, pero la medicion se hizo con 66.661 y el autor recomienda reducir `--max-context` si la configuracion de memoria no admite el pool KV.
- El script `check_release.py` solo verifica ficheros y checksums SHA-256; no valida calidad ni compatibilidad de Basalt.
- La arquitectura personalizada puede carecer de nombre de visualizacion registrado para `--community`, por lo que solo estan probados el servicio por ruta directa y `basalt-bench`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LTDCrunck/Ajax-9B-Basalt
- Modelo fuente: https://huggingface.co/pewdsiepie/Ajax-9B (revision `9a1334a670f868d8015d774ce9f326c943dd561a`)
- Motor Basalt: https://github.com/jesdga95/basalt (commit `0896bbf4626b9d2cf7e12f4afa5ec131287c7c86`)
- Issue de Basalt #843: https://github.com/jesdga95/basalt/issues/843
- PR de Basalt #4596 (cerrado, sin mergear): https://github.com/jesdga95/basalt/pull/4596
- Ficheros incluidos en el pack: `patches/gdn-width-4096.patch`, `provenance/model.json`, `benchmarks/ajax-quick.json`, `examples/basalt-config.json`, `scripts/check_release.py`, `scripts/validate_pack.py`, `scripts/verify_ajax.mjs`, `scripts/merge_ajax.py`, `scripts/convert.py`
