# KKartikos/JUPITER-UNCENSORED-7B-TO-110B-PLUS

## Resumen

JUPITER-UNCENSORED-7B-TO-110B-PLUS es un repositorio agregado publicado por el usuario KKartikos (Kartik Kamboj) en Hugging Face que, pese a su nombre, no contiene un unico modelo sino una coleccion de nueve checkpoints independientes que van desde 3.080 millones hasta 116.829 millones de parametros. El autor los presenta como "JUPITER AI" y los organiza en carpetas numeradas del 01 al 09, cada una con su propio `config.json`, tokenizer y, en algunos casos, `MANIFEST.json`. La etiqueta "uncensored" del titulo no se corresponde con ningun proceso de fine-tuning documentado en la model card: los pesos son, segun la propia descripcion, copias de checkpoints upstream (SmolLM3-3B, Dolphin 2.2.1 Mistral 7B, Qwen3-14B, gpt-oss-20b, Gemma 3 27B, Qwen3-32B, Ripple-65B, Qwen3-Next-80B-A3B y gpt-oss-120b) redistribuidos sin modificaciones declaradas.

El problema que aborda el repositorio es practico: ofrecer en un unico punto de descarga varias tallas de modelo con formatos GGUF y safetensors para que el usuario elija la que encaja en su hardware. Sin embargo, esa agregacion genera una confusion estructural: Hugging Face modela un repositorio como un solo modelo y muestra un unico recuento de parametros, que en este caso ha oscilado entre 7.241 millones y 27.009 millones segun que fichero GGUF indexara el escaneo. El dato real de safetensors para la carpeta `02-JUPITER-7B` es de 7.241.748.480 parametros, y el repositorio completo ocupa 403 GB.

La relevancia actual del artefacto es mas bien critica que tecnica: sirve como caso de estudio de como la metadata de la Hub no representa colecciones multi-modelo y de como un nombre comercial puede inducir a error sobre el contenido real. No hay innovacion arquitectonica propia, ni dataset de entrenamiento, ni resultados de evaluacion publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion heterogenea: SmolLM3ForCausalLM, llama (GGUF), Qwen3ForCausalLM, GptOssForCausalLM (MoE), gemma3 (GGUF), ricursive (GGUF), Qwen3NextForCausalLM (MoE) |
| Parametros totales | 7.241.748.480 en la carpeta 02-JUPITER-7B (dato safetensors); el repositorio completo contiene nueve tiers de 3,08 B a 116,79 B |
| Parametros activos | 4,19 B en el tier 20B (32 expertos, top-4); 3,62 B en el tier 80B (512 expertos, top-10 + experto compartido); 5,71 B en el tier 120B (128 expertos, top-4) |
| Longitud de contexto | no disponible (depende de cada tier upstream; no se documenta en la model card) |
| Tipos de cuantizacion | GGUF en los tiers 02, 05 y 07; MXFP4 safetensors en los tiers 04 y 09; safetensors sin cuantizar declarada en 01, 03, 06 y 08 |
| Idiomas soportados | no disponible |
| Licencia | per-file-upstream-terms (other); cada tier hereda los terminos de su modelo upstream |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

No existe una arquitectura unica. El repositorio empaqueta nueve checkpoints con arquitecturas distintas: transformers densos (SmolLM3, Qwen3, Gemma 3), modelos de mezcla de expertos (gpt-oss en sus variantes 20B y 120B, Qwen3-Next-80B-A3B) y un modelo GGUF de autor tercero (`ricursive`). Las cifras de parametros activos de los tiers MoE estan derivadas del `config.json` de cada tier mediante formula explicita y contrastadas con el recuento publicado por el proyecto upstream, con coincidencia declarada dentro del 1 %.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, RLHF, DPO ni ninguna innovacion tecnica propia. El autor no declara haber entrenado ni afinado ningun modelo: la model card describe el repositorio como una coleccion de pesos verificados y copiados, y en el caso del tier 120B indica explicitamente que los pesos se copiaron del lado servidor, sin re-subida ni re-cuantizacion. Cualquier detalle de entrenamiento debe consultarse en las model cards de los checkpoints upstream correspondientes.

## Capacidades

- Generacion de texto en los nueve tiers, con capacidades heredadas de cada modelo base (razonamiento, codigo, matematicas) sin que el autor documente cuales aplican a cada carpeta.
- Soporte de tool calling y function calling en los tiers derivados de Qwen3 y gpt-oss, segun las capacidades de esos checkpoints upstream; no verificado ni documentado en este repositorio.
- Razonamiento multi-paso y modo thinking en los tiers Qwen3 y gpt-oss, con etiquetas think heredadas del modelo base.
- Capacidades multimodales en el tier 27B (Gemma 3 admite vision en su checkpoint original), no confirmadas en esta redistribucion.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Inferencia via llama.cpp para los tiers GGUF y via transformers para los safetensors.
- No se documenta ninguna capacidad de audio, video ni agentes especifica de esta coleccion.

## Casos de uso

- Despliegue en hardware limitado: descargar solo la carpeta `01-JUPITER-3B` o `02-JUPITER-7B` permite ejecutar generacion de texto en una GPU de consumo, sin arrastrar los 403 GB del repositorio completo.
- Experimentacion con mezcla de expertos en una sola GPU: el tier `04-JUPITER-20B` almacena 20,91 B de parametros pero solo activa 4,19 B por token (top-4 de 32 expertos), lo que lo hace viable en configuraciones donde un denso de 20B no cabria con holgura.
- Servicio de inferencia con llama.cpp: los tiers 02, 05 y 07 se distribuyen en GGUF y pueden servirse con llama.cpp u Ollama en entornos sin CUDA de gama alta.
- Evaluacion comparativa de arquitecturas: al reunir densos y MoE de varios linajes (Qwen3, Gemma 3, gpt-oss, SmolLM3), el repositorio sirve para montar un banco de pruebas interno que compare calidad por parametro activo, siempre que se validen las licencias de cada tier.
- Prototipado de pipelines con tool calling: los tiers Qwen3 y gpt-oss permiten probar flujos de function calling antes de comprometerse con el modelo upstream definitivo.
- Estudio de metadata en la Hub: el repositorio es un ejemplo real de como el recuento de parametros mostrado por la plataforma cambia segun el fichero GGUF indexado, util para quien disene sistemas de catalogacion de modelos.
- Distribucion interna de checkpoints: un equipo puede espejar varias tallas en un unico repositorio para simplificar la descarga, aceptando la perdida de trazabilidad por tier que ello implica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye MMLU, HumanEval, GSM8K ni ninguna otra evaluacion para ningun tier. Cualquier cifra de rendimiento debe tomarse de las model cards de los checkpoints upstream (SmolLM3-3B, Qwen3-14B, Qwen3-32B, gpt-oss-20b, gpt-oss-120b, Gemma 3 27B, Qwen3-Next-80B-A3B), no de este repositorio.

## Requisitos de hardware

- VRAM estimada: depende enteramente del tier. Un denso de 7,24 B en FP16 requiere aproximadamente 14,5 GB; en cuantizacion de 4 bits, unos 4-5 GB. El tier 20B MoE con 4,19 B activos necesita memoria para los 20,91 B almacenados, no solo para los activos.
- GPU recomendadas: RTX 4090 (24 GB) para los tiers 3B, 7B y, con cuantizacion agresiva, 14B; A100 40/80 GB o H100 para los tiers 27B, 32B y 65B; los tiers 80B y 120B exigen multi-GPU o nodos con 80 GB por tarjeta.
- Cabe en GPU de consumo: si, los tiers 01 y 02 con seguridad; el 03 y el 04 con cuantizacion. Los tiers 05 en adelante no caben en una sola GPU de consumo.
- Opciones de despliegue: llama.cpp y Ollama para los GGUF (tiers 02, 05, 07); transformers, vLLM o TGI para los safetensors (tiers 01, 03, 04, 06, 08, 09).
- Latencia y throughput: no disponibles; el autor no publica mediciones.
- Almacenamiento: el repositorio completo ocupa 403 GB, por lo que conviene descargar solo la carpeta del tier elegido.

## Comparativa con modelos similares

La comparacion solo tiene sentido por tier. Se ofrece la referencia del checkpoint upstream de cada talla principal:

| Tier | Parametros | Activos | Arquitectura | Licencia | Alternativa upstream directa |
|---|---|---|---|---|---|
| 01-JUPITER-3B | 3,08 B | denso | SmolLM3ForCausalLM | heredada de SmolLM3-3B | HuggingFaceTB/SmolLM3-3B |
| 02-JUPITER-7B | 7,24 B | denso | llama (GGUF) | heredada de Dolphin 2.2.1 Mistral 7B | dphn/dolphin-2.2.1-mistral-7b |
| 03-JUPITER-14B | 14,77 B | denso | Qwen3ForCausalLM | heredada de Qwen3-14B | Qwen/Qwen3-14B |
| 04-JUPITER-20B | 20,91 B | 4,19 B | GptOssForCausalLM (MoE) | heredada de gpt-oss-20b | openai/gpt-oss-20b |
| 05-JUPITER-27B | 27,01 B | denso | gemma3 (GGUF) | heredada de Gemma 3 27B | google/gemma-3-27b-it |
| 06-JUPITER-32B | 32,76 B | denso | Qwen3ForCausalLM | heredada de Qwen3-32B | Qwen/Qwen3-32B |
| 08-JUPITER-80B | 79,42 B | 3,62 B | Qwen3NextForCausalLM (MoE) | heredada de Qwen3-Next-80B-A3B | Qwen/Qwen3-Next-80B-A3B-Instruct |
| 09-JUPITER-120B | 116,79 B | 5,71 B | GptOssForCausalLM (MoE) | heredada de gpt-oss-120b | openai/gpt-oss-120b |

En todos los casos, la alternativa upstream directa es preferible en trazabilidad, soporte y claridad de licencia, ya que este repositorio no anade pesos nuevos.

## Limitaciones y advertencias

- El nombre del repositorio ("7B-TO-110B-PLUS") no coincide con el contenido: hay nueve tiers y el mayor alcanza 116,79 B, no 110 B.
- La etiqueta "uncensored" no esta respaldada por ningun proceso de fine-tuning documentado; los pesos son copias upstream segun la propia model card.
- El recuento de parametros que muestra la Hub para el repositorio no es fiable: ha pasado de 7.241 millones a 27.009 millones segun el fichero GGUF indexado, sin cambios en los pesos.
- Licencia `per-file-upstream-terms`: cada tier queda sujeto a los terminos de su modelo de origen, que pueden diferir entre si e incluir restricciones de uso comercial. Es obligatorio revisar el fichero LICENSE y la licencia de cada upstream antes de produccion.
- Riesgo de alucinacion: no evaluado en esta redistribucion; debe asumirse el del checkpoint upstream correspondiente.
- Idiomas soportados no declarados; no hay garantia multilingue documentada.
- Longitud de contexto no declarada; varia por tier y debe consultarse en el `config.json` de cada carpeta.
- El tier 07-JUPITER-65B depende de un modelo GGUF de autor tercero (`ricursiveAI/Ripple-65B-Preview`) cuya procedencia y licencia no se detallan.
- Cargar un tier requiere su propio `config.json` y tokenizer; mezclar ficheros entre carpetas produce errores.
- El repositorio ocupa 403 GB; una descarga completa sin seleccion de carpeta es inviable en la mayoria de entornos.
- No hay benchmarks, evaluaciones de sesgo ni auditoria de seguridad publicados por el autor.

## Enlaces

- Repositorio principal: https://huggingface.co/KKartikos/JUPITER-120B (pagina separada del tier 120B)
- Repositorio de la coleccion: https://huggingface.co/KKartikos/JUPITER-UNCENSORED-7B-TO-110B-PLUS
- Licencia: https://huggingface.co/KKartikos/JUPITER-UNCENSORED-7B-TO-110B-PLUS/blob/main/LICENSE
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Modelo base Dolphin 2.2.1 Mistral 7B: https://huggingface.co/dphn/dolphin-2.2.1-mistral-7b
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Modelo base gpt-oss-20b: https://huggingface.co/openai/gpt-oss-20b
- Modelo base Gemma 3 27B: https://huggingface.co/google/gemma-3-27b-it
- Modelo base Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Modelo base Ripple-65B-Preview: https://huggingface.co/ricursiveAI/Ripple-65B-Preview
- Modelo base Qwen3-Next-80B-A3B-Instruct: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct
- Modelo base gpt-oss-120b: https://huggingface.co/openai/gpt-oss-120b
- Paper referenciado en los tags (arXiv:2310.06825): https://arxiv.org/abs/2310.06825
