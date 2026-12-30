# KKartikos/JUPITER-UNCENSORED-7B-TO-110B-PLUS

## Resumen

JUPITER-UNCENSORED-7B-TO-110B-PLUS es un repositorio de Hugging Face publicado por KKartikos (Kartik Kamboj) que no contiene un modelo único, sino una colección de nueve modelos independientes de entre 3B y 120B parámetros, empaquetados en carpetas numeradas dentro de un mismo repo. La colección agrupa checkpoints derivados de modelos base conocidos (SmolLM3-3B, dolphin-2.2.1-mistral-7b, Qwen3-14B, gpt-oss-20b, gemma-3-27b-it, Qwen3-32B, Ripple-65B-Preview, Qwen3-Next-80B-A3B-Instruct y gpt-oss-120b) y los distribuye en formatos safetensors (algunos en MXFP4) y GGUF para llama.cpp.

El problema que resuelve es de conveniencia logística: ofrecer en un solo punto de descarga una escalera completa de tamaños para elegir según el hardware disponible, con variantes cuantizadas y metadatos por tier en cada carpeta. Es relevante ahora porque el repositorio se actualizó el 29 de diciembre de 2026 y acumula 7.148 descargas, pero su diseño rompe las suposiciones de la plataforma: Hugging Face modela el repo como un único modelo y muestra un único recuento de parámetros (27B o 7B según qué GGUF haya indexado el escaneo), por lo que el tamaño total del repo (403 GB según los metadatos) no debe interpretarse como el de un modelo concreto.

La información disponible no aclara qué ajuste (fine-tuning, merge, cuantización propia) se aplicó a cada tier respecto de su modelo base, ni describe el proceso de entrenamiento. El nombre comercial "UNCENSORED" sugiere que se han retirado o relajado mecanismos de rechazo, pero no se documenta el método.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: SmolLM3ForCausalLM, Qwen3ForCausalLM, GptOssForCausalLM (MoE), Qwen3NextForCausalLM (MoE), gemma3 (GGUF), llama (GGUF), ricursive (GGUF) |
| Parametros totales | Por tier: 3.08 B (01), 7.24 B (02, cabecera GGUF), 14.77 B (03), 20.91 B (04), 27.01 B (05, cabecera GGUF), 32.76 B (06), no disponible (07), 79.42 B (08), 116.79 B (09) |
| Parametros activos | MoE: 4.19 B (20B, 32 expertos top-4), 3.62 B (80B, 512 expertos top-10 + experto compartido), 5.71 B (120B, 128 expertos top-4); el resto son densos |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF (tiers 02, 05, 07), MXFP4 safetensors (04 y 09), safetensors sin cuantizar (01, 03, 06, 08) |
| Idiomas soportados | No disponible (el campo de idiomas del Hub aparece vacío) |
| Licencia | other / per-file-upstream-terms (términos heredados por archivo de cada modelo base) |
| Formato de pesos | safetensors, MXFP4 safetensors, GGUF |

## Arquitectura y entrenamiento

El repositorio no describe un proceso de entrenamiento propio: no hay datos sobre tokens de entrenamiento, composición del dataset, RLHF/DPO ni intervenciones de fine-tuning. Cada tier es un checkpoint de una arquitectura distinta, tal como reportan su `config.json` o su cabecera GGUF. Seis tiers son transformers densos o GGUF: JUPITER-3B sobre SmolLM3 (`SmolLM3ForCausalLM`, 3,08 B), JUPITER-7B sobre dolphin-2.2.1-mistral-7b (7,24 B según cabecera GGUF, arquitectura `llama`), JUPITER-14B y JUPITER-32B sobre Qwen3 (`Qwen3ForCausalLM`, 14,77 B y 32,76 B), JUPITER-27B sobre gemma-3-27b-it (`gemma3` GGUF, 27,01 B) y JUPITER-65B sobre Ripple-65B-Preview (`ricursive` GGUF, recuento no disponible).

Tres tiers son de mezcla de expertos con parámetros totales y activos bien diferenciados: JUPITER-20B (arquitectura `GptOssForCausalLM`, 20,91 B totales y 4,19 B activos, 32 expertos con top-4, MXFP4 en tres shards), JUPITER-80B (`Qwen3NextForCausalLM`, 79,42 B totales y 3,62 B activos, 512 expertos con top-10 más un experto compartido, 41 shards safetensors) y JUPITER-120B (`GptOssForCausalLM`, 116,79 B totales y 5,71 B activos, 128 expertos con top-4, 15 shards MXFP4 de unos 65,2 GB). La model card indica que las cifras se derivaron del `config.json` de cada tier con una fórmula explícita y se contrastaron con el recuento publicado del proyecto original con una coincidencia del 1 %. No se documenta ninguna innovación técnica de decodificación especulativa, attention lineal ni nada similar aplicada por el autor.

## Capacidades

- Generación de texto con modelos de 3B a 120B y mecanismos transformers estándar (`transformers`, `llama-cpp`).
- Razonamiento y conversación: los tiers 03, 06 y 08 derivan de la familia Qwen3, inclinada a razonamiento multi-paso; no obstante, no se documentan capacidades concretas por tier.
- Uso como asistente con etiquetas think en las familias Qwen3, según los modelos base; no confirmado por el autor.
- Integración con llama.cpp y descarga selectiva por carpeta para GPUs de distinta capacidad.
- Carga como endpoints compatibles según el tag `endpoints_compatible` del Hub.
- Capacidades multilingües: no disponible.
- Visión, audio, tool calling y uso como agente: no documentados en la información proporcionada.

## Casos de uso

- Prototipado con hardware modesto: descargar solo `01-JUPITER-3B/` o `02-JUPITER-7B/` para pruebas de generación en portátiles o GPUs de gama media sin necesidad de descargar el repositorio completo.
- Inferencia local con llama.cpp: los tiers 02 (7B), 05 (27B) y 07 (65B) ya están en GGUF, de modo que pueden ejecutarse con `llama.cpp` sin conversión adicional.
- Servicios en producción con vLLM o TGI: los tiers safetensors (01, 03, 04, 06, 08, 09) pueden servirse con motores estándar, y los MoE 20B, 80B y 120B solo activan una fracción por token (4,19 B, 3,62 B y 5,71 B), lo que reduce el cálculo por token.
- Evaluación comparativa de escalado: desplegar dos tiers (por ejemplo 14B y 32B) con sus propios tokenizers para medir la relación calidad-coste en el hardware disponible.
- Investigación sobre desalineación de seguridad: el etiquetado "UNCENSORED" permite estudiar el comportamiento de checkpoints con mecanismos de rechazo relajados frente a sus modelos base, comparando respuestas con los originales de Qwen, Gemma y SmolLM.
- Ajuste adicional sobre un tier concreto: usar un tier como punto de partida (por ejemplo el 14B o el 32B) y aplicar un fine-tuning específico con LoRA en el dominio propio, manteniendo el formato safetensors de reproducción estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 403,0 GB según metadatos del Hub (la model card menciona ~486 GB para los nueve tiers). No es necesario descargar todo el repo: cada tier es independiente.
- VRAM orientativa de inferencia: para pesos en bf16 el peso ronda 2 bytes por parámetro (3B ≈ 6 GB, 7B ≈ 14 GB, 14B ≈ 30 GB, 32B ≈ 66 GB, 80B ≈ 160 GB); en MXFP4/4 bits ronda 0,5 bytes por parámetro (20B ≈ 10 GB, 120B ≈ 65 GB en peso puro, según expone la propia model card). En MoE suma el espacio de caché KV, no disponible en la información.
- GGUF: el 7B y el 27B caben con cuantizaciones 4-8 bits en GPUs de consumo (RTX 4090 de 24 GB para el 27B en Q4/Q5, RTX 3060/4080 para el 7B); el 65B y el 80B requieren GPUs de servidor o reparto de capas entre GPU y RAM.
- GPUs recomendadas: RTX 4090, A100 80 GB y H100 80 GB para los tiers densos grandes (32B en bf16 con dos A100 o cuantizado en una); para 80B MoE y 120B MoE, nodos multi-GPU o H100/A100 80 GB en configuración 2-4 GPUs con cuantización MXFP4.
- Opciones de despliegue: llama.cpp/Ollama para GGUF (tiers 02, 05, 07); vLLM, TGI y transformers para safetensors y MXFP4 (tiers 01, 03, 04, 06, 08, 09).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| JUPITER-UNCENSORED-7B-TO-110B-PLUS | 3,08 B a 116,79 B por tier | no disponible | per-file-upstream-terms | Mezcla de 9 checkpoints de modelos base distintos; sin métricas de rendimiento |
| Qwen3-32B (tier comparable al JUPITER-32B) | 32,76 B denso | no disponible | según el original (Apache 2.0 en el upstream) | Modelo base del tier 06, con papers y benchmarks públicos |
| gpt-oss-120b (tier comparable al JUPITER-120B) | 116,79 B totales / 5,71 B activos MoE | no disponible | según el original | Checkpoint upstream del tier 09 en MXFP4 |
| Gemma 3 27B IT | 27,01 B denso | no disponible | términos propios de Google | Modelo base del tier 05 (GGUF) |

No se dispone de números de benchmarking ni de licencias concretas de los modelos base más allá de lo indicado; la comparativa es estructural.

## Limitaciones y advertencias

- El repositorio no contiene un solo modelo: cargar un tier requiere su propio `config.json` y tokenizer; mezclar archivos de carpetas distintas produce errores o resultados inválidos.
- Hugging Face muestra un único recuento de parámetros inestable (ha reportado 27B y 7B según el GGUF indexado), por lo que los números de la ficha del Hub no describen la colección.
- Riesgo de alucinación y sesgos: no evaluados; el nombre "UNCENSORED" indica que es probable que se hayan reducido barreras de seguridad y rechazo, con riesgo de salidas no filtradas en producción.
- Licencia "per-file-upstream-terms": cada tier hereda los términos de su modelo base; hay que verificar el archivo LICENSE del repo y los términos de cada upstream antes de uso comercial.
- El tier 120B y el 80B son MoE y suponen descargas de decenas de GB; el repo completo ocupa cientos de GB.
- No hay documentación de contexto máximo, idiomas, datos de entrenamiento ni benchmarks.
- Sin verificación de procedencia ni auditoría del autor: el repo procede de un autor individual y, pese a la etiqueta "weights verified", no se aportan pruebas externas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KKartikos/JUPITER-UNCENSORED-7B-TO-110B-PLUS
- Licencia: https://huggingface.co/KKartikos/JUPITER-UNCENSORED-7B-TO-110B-PLUS/blob/main/LICENSE
- Modelos base referenciados: HuggingFaceTB/SmolLM3-3B, dphn/dolphin-2.2.1-mistral-7b, Qwen/Qwen3-14B, openai/gpt-oss-20b, google/gemma-3-27b-it, Qwen/Qwen3-32B, ricursiveAI/Ripple-65B-Preview, Qwen/Qwen3-Next-80B-A3B-Instruct, openai/gpt-oss-120b (todos en https://huggingface.co/ ).
