# AmaLS367/Muse-Glimmer-1.5-30B-AmaFloat

## Resumen

Muse Glimmer 1.5 30B · AmaFloat es una redistribucion del checkpoint base `meta-models/Muse-Glimmer-1.5-30B` en un formato propietario denominado AmaFloat (`.amaf`), publicado por el usuario AmaLS367. No se trata de un finetune ni de una cuantizacion: segun la model card, los pesos son bit a bit identicos a los originales en BF16 y la decodificacion es sin perdidas, pero el almacenamiento se reduce de 59,553 GB a 40,126 GB (un 67,4 % del tamano BF16) gracias a una codificacion Huffman del byte alto de cada valor BF16.

El objetivo declarado es permitir que el modelo sin cuantizar quepa en una GPU de 48 GB (L40S, RTX 6000 Ada, A6000), donde BF16 no entra: en VRAM las matrices del decodificador de texto ocupan 36.343 MiB frente a 53.126 MiB en BF16. El modelo base tiene 30B parametros, una arquitectura de transformer con 52 capas (39 con RoPE de ventana deslizante y 13 NoPE globales), atencion con GQA 32/2 y normas tipo sandwich. La licencia es Apache 2.0.

La relevancia practica es acotada pero clara: es un experimento de compresion de pesos sin perdida orientado a memoria, no una mejora de calidad. La contrapartida es que requiere un runtime propio (AmaFloat, escrito en Rust) y no es cargable directamente con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas (39 con RoPE de ventana deslizante, 13 NoPE globales), atencion gated con GQA 32/2, sandwich norms, embeddings normalizados, softcapped logits |
| Parametros totales | 30B (segun nombre del modelo y model card) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la model card; el servidor OpenAI-compatible se documenta con `--ctx 32768` y los benchmarks usan una KV cache de 4096 tokens |
| Tipos de cuantizacion | Ninguna: pesos BF16 sin perdidas en formato `.amaf`; opciones de runtime `--hz` (pesos codificados Huffman) y `--kvz` (KV cache sin perdidas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario `.amaf` (12 shards, 40,126 GB); recuperable byte a byte a safetensors originales |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parametros con 52 capas. Segun la model card, el decodificador de texto combina 39 capas con RoPE de ventana deslizante (atencion local) y 13 capas NoPE globales (sin codificacion posicional), atencion gated con Grouped-Query Attention de 32 cabezas de consulta y 2 de clave/valor, sandwich norms, embeddings normalizados y logits con softcap de 20. El megakernel del runtime ejecuta todo el decodificador en un unico kernel CUDA persistente, replicando el computo de `modeling_muse_glimmer` de `transformers`.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni sobre si hubo RLHF, DPO u otras etapas de alineamiento. La innovacion tecnica destacable de esta redistribucion no esta en el modelo sino en el formato: el byte alto de cada BF16 (signo, exponente y bit superior de mantisa) tiene una entropia de aproximadamente 2,6 bits en redes entrenadas, por lo que se codifica con un codigo canonico Huffman de longitud limitada mientras el byte bajo se almacena en bruto. La decodificacion se hace en registros dentro del GEMV, con el mismo orden de evaluacion FMA que el kernel BF16 estandar, lo que garantiza logits identicos. No requiere datos de calibracion ni introduce error de cuantizacion.

## Capacidades

- Generacion de texto conversacional y modo chat con plantilla propia del modelo y "reasoning effort xhigh" (etiquetas think privadas antes de la respuesta).
- Razonamiento multi-paso implicito en el modo chat; la model card muestra como ejemplo una explicacion de la dispersion de Rayleigh en dos frases tras el razonamiento interno.
- Generacion de codigo: no documentada explicitamente en la model card, pero heredada del modelo base (no verificable con los datos disponibles).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se declaran idiomas.
- Capacidades especiales del runtime: decodificacion sin perdidas bit a bit, KV cache comprimida sin perdidas (`--kvz`, 175,5 MiB frente a 208,0 MiB a 4096 tokens), servidor compatible con la API de OpenAI (`amafloat-serve`).

## Casos de uso

- Inferencia BF16 sin cuantizar en GPU de 48 GB: el caso principal. Con `--hz` el modelo ocupa 38.551 MiB en una L40S y decodifica a 17,59 tok/s, frente a la imposibilidad de cargar BF16 en esa tarjeta. Util para equipos con L40S, RTX 6000 Ada o A6000 que necesitan precision completa.
- Servicio conversacional autoalojado: `amafloat-serve` expone una API compatible con OpenAI con `--ctx 32768`, integrable en Unsloth Studio, Open WebUI o SillyTavern sin reescribir clientes.
- Evaluacion de precision numerica: al ser bit-exacto, sirve como referencia para comparar implementaciones de kernels o runtimes alternativos contra el checkpoint original.
- Recuperacion del checkpoint original: `amafloat verify` decodifica los 12 shards a los bytes originales (59,6 GB en 9,9 s), permitiendo usar el modelo en cualquier runtime (vLLM, TGI, transformers) sin perder fidelidad.
- Investigacion en compresion de pesos: el formato documenta una tecnica reproducible (Huffman sobre el byte alto de BF16, decodificacion en registros dentro del GEMV) aplicable a otros modelos densos.
- Despliegue en entornos con VRAM limitada pero requisito de logits identicos: casos donde la cuantizacion (GPTQ, AWQ, GGUF Q4) no es aceptable por degradacion de perplejidad y se necesita el modelo exacto.

## Benchmarks y rendimiento

Datos de la model card (Modal, A100-SXM4 80 GB y L40S 48 GB, driver 620.70, CUDA 12.8, decode batch 1, greedy, prompt por defecto, 400 tokens, 3 rondas intercaladas):

| GPU | Pesos -> kernel | VRAM | Decode (tok/s) | PPL (WikiText-2) | Logits vs BF16 |
|---|---|---|---|---|---|
| A100 80 GB | safetensors -> BF16 | 54.747 MiB | 25,82 | 4,8861 | — |
| A100 80 GB | `.amaf` -> BF16 | 54.747 MiB | 25,82 | no disponible | identicos |
| A100 80 GB | safetensors -> `--hz` | 38.683 MiB | 24,69 | no disponible | identicos |
| A100 80 GB | `.amaf` -> `--hz` | 38.683 MiB | 24,70 | 4,8861 | identicos |
| A100 80 GB | `.amaf` -> `--hz --kvz` | 38.683 MiB | 22,53 (1 ronda) | no disponible | identicos |
| L40S 48 GB | `.amaf` -> `--hz` | 38.551 MiB | 17,59 | 4,8882 | no disponible |
| L40S 48 GB | safetensors -> BF16 | no cabe | — | — | — |

Notas de la model card: la PPL es WikiText-2 test (`wiki.test.raw`, 1023 tokens); la diferencia 4,8861 frente a 4,8882 entre GPU se atribuye al orden de suma distinto. En A100, `--hz` decodifica un 4 % mas lento que BF16 porque su HBM de 2 TB/s lee 53 GB lo bastante rapido como para que decodificar Huffman cueste mas que los bytes ahorrados; la ganancia es de memoria (16,1 GB menos de VRAM). Validacion contra `transformers` 5.28.0.dev0 en A100: perplejidad 4,8935 frente a 4,8861 (0,1 % de NLL), mismos 4 tokens siguientes en el prompt por defecto y logits de ultima posicion con diferencia media de 0,02 (maximo 0,19, atribuido al redondeo BF16 en el softcap de 20).

## Requisitos de hardware

- VRAM estimada: 38.683 MiB en A100 80 GB con `--hz` (contexto y KV cache de 4096 tokens incluidos); 38.551 MiB en L40S 48 GB con `--hz`. En BF16 sin compresion, 54.747 MiB.
- GPU recomendadas: A100 80 GB (25,82 tok/s en BF16, 24,70 tok/s con `--hz`), L40S 48 GB (17,59 tok/s con `--hz`), RTX 6000 Ada y A6000 (48 GB, mismo perfil de memoria que L40S).
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090, 3090) con este formato; no se documentan variantes cuantizadas.
- Requisito de CUDA: sm_75 o superior segun los badges de la model card.
- Opciones de despliegue: runtime AmaFloat (Rust, `cargo build --release`) con `amafloat-run` (CLI) y `amafloat-serve` (servidor compatible con OpenAI). No es compatible con vLLM, llama.cpp, Ollama ni TGI en formato `.amaf`; para esos runtimes hay que restaurar primero el checkpoint original con `amafloat verify`.
- Latencia y throughput: 17,59 tok/s en L40S 48 GB y 24,70 tok/s en A100 80 GB con `--hz`; 22,53 tok/s en A100 con `--hz --kvz` (una ronda).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / compresion | VRAM (BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B · AmaFloat | 30B | no disponible (servidor a 32.768) | `.amaf` sin perdidas, 40,126 GB en disco | 38.683 MiB con `--hz` | Apache 2.0 | Hugging Face, runtime AmaFloat |
| Muse Glimmer 1.5 30B (original) | 30B | no disponible | safetensors BF16, 59,553 GB | 54.747 MiB | Apache 2.0 (segun esta ficha) | Hugging Face, `transformers`/vLLM |
| Cuantizaciones GGUF Q4 de 30B | 30B | dependiente del runtime | GGUF con perdida | ~18-20 GB estimado, no verificado | dependiente del modelo base | llama.cpp, Ollama |

La comparativa con cuantizaciones de 4 bits es la relevante en la practica: AmaFloat no reduce tanto la memoria como Q4, pero conserva los logits exactos. No se dispone de datos de benchmarks de terceros para comparar calidad con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- El formato `.amaf` no lo carga `transformers` ni ningun runtime estandar; requiere compilar el runtime AmaFloat desde GitHub (Rust, CUDA sm_75+). Es una dependencia de terceros con 0 descargas y 0 likes en el momento de la consulta.
- No es una cuantizacion: no reduce la VRAM por debajo de ~38,5 GB, por lo que sigue sin caber en GPUs de consumo de 24 GB.
- En A100, `--hz` es un 4 % mas lento que BF16; la ganancia es exclusivamente de memoria.
- El rendimiento (17,59 tok/s en L40S) se midio con batch 1 y decodificacion greedy; no hay datos de throughput con batch mayor ni de latencia en otros contextos.
- No hay informacion sobre sesgos, idiomas soportados, datos de entrenamiento ni alineamiento del modelo base; no se puede evaluar riesgo de alucinacion ni sesgos con los datos disponibles.
- La licencia Apache 2.0 se declara en el repositorio, pero no se aporta documentacion adicional sobre restricciones de uso comercial del modelo base.
- La model card no documenta tool calling, agentes ni capacidades multilingues; asumir su presencia no esta respaldado por la informacion disponible.
- El checkpoint se publico el 19 de diciembre de 2026 y no tiene historial de uso; conviene validar `amafloat verify` antes de confiar en la fidelidad byte a byte en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/AmaLS367/Muse-Glimmer-1.5-30B-AmaFloat
- Repositorio GitHub del runtime: https://github.com/AmaLS367/AmaFloat
- Benchmarks de modelos del proyecto: https://github.com/AmaLS367/AmaFloat/blob/master/docs/model-benchmarks.md
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B` (referenciado en la model card; no se proporciona URL directa)
