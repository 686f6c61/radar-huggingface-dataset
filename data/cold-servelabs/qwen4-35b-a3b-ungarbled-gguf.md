# Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-GGUF

## Resumen

Qwen4-35B-A3B-Ungarbled-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B, publicado por Cold-Serve Labs, un laboratorio independiente de pesos abiertos. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen, con licencia Apache 2.0 y disenado para generacion de texto multilingue. Cold-Serve Labs aplica sobre el una correccion de pesos ("ungarbled") orientada a eliminar filtraciones de escrituras cruzadas (chino, hangul) y de idioma extranjero en aleman, frances y japones, con mejoras zero-shot en polaco y neerlandes.

La relevancia de esta ficha radica en que el autor documenta un hallazgo practico significativo: el preset oficial de muestreo de Qwen4 recomienda `presence_penalty=1.5`, pero con los mismos pesos ese valor eleva la tasa de filtracion en aleman del 25% al 70% y multiplica por 13,8 la densidad de filtracion en japones. El autor recomienda usar `presence_penalty=0.0` para obtener salidas limpias en idiomas europeos y japones. El repositorio ofrece cuantizaciones standalone de Q4 a Q8 con fusion de pesos en F16 y F32, y un proyector de vision opcional.

El modelo se distribuye como GGUF listo para llama.cpp (build b12973 o superior), LM Studio y Ollama, sin necesidad del flag `--lora`, lo que simplifica el despliegue en produccion. El repositorio ocupa 134,9 GB e incluye dos shards: el cuerpo del modelo y una tabla PLE de n-gramas de 20,5B parametros mapeada por CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con cabeza MTP y tabla PLE de n-gramas |
| Parametros totales | 56.376.690.560 |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo del autor; no se especifica el maximo nativo) |
| Tipos de cuantizacion | UD-Q4_K_XL (36,48 GiB), UD-Q6_K (50,07 GiB), Q8_0 (58,50 GiB); variantes de bajo VRAM en repo separado: Q2_K_XL (16,74 GiB), IQ3_XXS (17,70 GiB), IQ3_S (18,64 GiB) |
| Idiomas soportados | aleman, frances, japones, polaco, neerlandes, ingles, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE) que activa aproximadamente 3B parametros por token sobre un total de 56,4B. Incluye una cabeza MTP (multi-token prediction) que permite decodificacion especulativa integrada, y una tabla PLE (probabilistic lookup embedding) de n-gramas de 20,5B parametros que se carga por mmap desde CPU. El repositorio GGUF preserva intactos los 690 tensores del Shard 1 no adaptados (expertos enrutados, gates del router, embeddings de tokens y cabeza MTP del bloque 40), verificados con SHA-256 identico al upstream.

Cold-Serve Labs aplica una correccion de pesos sobre 221 tensores adaptados (251 modulos PEFT): 250 proyecciones no expertas del cuerpo fusionadas en F16 y `output.weight` (lm_head) fusionado en F32 para preservar el delta relativo `7.2e-4` con correlacion `rho=1.000000`. El ajuste se entrena como correccion weight-only, sin enmascaramiento de tokens en tiempo de ejecucion, y se valida contra un conjunto de estres de 20 muestras por idioma en modo Think-OFF. No se especifican en la informacion disponible el numero de tokens de entrenamiento del modelo base ni la composicion del dataset original.

## Capacidades

- Generacion de texto conversacional multilingue en aleman, frances, japones, polaco, neerlandes, ingles y chino.
- Razonamiento con modo thinking (etiquetas think) y modo Think-OFF, con presets de muestreo diferenciados.
- Vision: soportada mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` (0,84 GiB).
- Decodificacion especulativa MTP integrada (`--spec-type draft-mtp --spec-draft-n-max 3`), con cabeza MTP congelada al 100%.
- Correccion de filtraciones de escritura cruzada (chino, hangul) y de idioma extranjero en aleman, frances y japones.
- Mejoras zero-shot en polaco y neerlandes no vistas durante el ajuste.
- Compatibilidad con endpoints OpenAI (`endpoints_compatible` en los tags).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.

## Casos de uso

- Atencion al cliente en aleman, frances o japones: el ajuste elimina filtraciones de escrituras no latinas y de idioma extranjero, lo que reduce la necesidad de postprocesado o de logit_bias en pipelines de produccion con `presence_penalty=0.0`.
- Traduccion y localizacion europea: las mejoras zero-shot en polaco y neerlandes permiten cubrir idiomas no incluidos en el ajuste sin reentrenamiento, util para catalogos multilingues.
- Generacion de contenido en japones: con `presence_penalty=0.0` la densidad de filtracion cae drasticamente frente al preset oficial, lo que lo hace adecuado para publicacion editorial automatizada.
- Despliegue en estaciones de trabajo con GPU consumer: la cuantizacion UD-Q4_K_XL (36,48 GiB) y las variantes IQ3 (17-19 GiB) permiten ejecutar el modelo en GPUs de 24 GB o en configuraciones hibridas CPU-GPU.
- Procesamiento de documentos con vision: el proyector mmproj opcional permite extraer informacion de imagenes y PDFs escaneados en flujos multilingues.
- Servicio de inferencia compatible con OpenAI: al exponer `llama-server` con API compatible, se puede integrar como backend en aplicaciones existentes que ya consumen la API de chat completions.
- Investigacion sobre filtraciones linguisticas: el repositorio documenta una ablacion causal de `presence_penalty` que sirve como referencia metodologica para estudiar sesgos de muestreo en modelos multilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona metricas internas de filtracion linguistica:

| Metrica | `presence_penalty=0.0` | `presence_penalty=1.5` | Factor |
|---|---|---|---|
| Tasa de filtracion en aleman (Stress20, Think-OFF, n=20/idioma) | 25% | 70% | 2,85x densidad |
| Densidad de filtracion en japones (palabras/1k) | 0,56 | 7,77 | 13,8x |

| Cuantizacion | Tamano Shard 1 | Tamano Shard 2 (PLE) | Total | `rho` minimo/medio cuerpo | `rho` lm_head |
|---|---|---|---|---|---|
| UD-Q4_K_XL | 25,75 GiB | 10,73 GiB | 36,48 GiB | 0,9849 / 0,9976 | 1,0000 |
| UD-Q6_K | 29,80 GiB | 20,27 GiB | 50,07 GiB | 0,9849 / 0,9976 | 1,0000 |
| Q8_0 | 38,23 GiB | 20,27 GiB | 58,50 GiB | 0,9849 / 0,9976 | 1,0000 |

## Requisitos de hardware

- VRAM estimada para inferencia: UD-Q4_K_XL requiere aproximadamente 36,5 GiB en total, pero el Shard 2 (PLE, 10,73 GiB) se mapea por CPU, por lo que la VRAM efectiva en GPU ronda los 26 GiB para el Shard 1.
- Variantes de bajo VRAM: Q2_K_XL (16,74 GiB), IQ3_XXS (17,70 GiB) e IQ3_S (18,64 GiB) disponibles en el repositorio GSQ-RCO, orientadas a GPUs de 16-24 GB.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB, valida para IQ3 y con offload parcial para Q4), RTX 3090 (24 GB, misma consideracion).
- Cabe en GPU consumer: si, en RTX 4090/3090 con cuantizaciones IQ3 o Q4 con offload parcial de capas a CPU; las variantes Q6 y Q8 requieren multiples GPUs o configuracion hibrida.
- Opciones de despliegue: llama.cpp (build b12973 o superior, con soporte Vulkan, CUDA, ROCm y Metal), LM Studio, Ollama, y servidor compatible con API OpenAI via `llama-server`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ungarbled (este) | 56,4B totales / 3B activos | 32.768 (ejemplo) | Apache 2.0 | GGUF Q4-Q8, LoRA, GSQ-RCO | Correccion de filtraciones DE/FR/JA, MTP, vision opcional |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales / 3B activos | no disponible | Apache 2.0 | safetensors, GGUF via unsloth | Sin correccion de filtraciones; preset oficial con `presence_penalty=1.5` |
| unsloth/Qwen4-35B-A3B-GGUF | 56,4B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Cuantizaciones upstream sin ajuste linguistico |

## Limitaciones y advertencias

- El preset oficial de Qwen4 (`presence_penalty=1.5`) degrada gravemente la calidad en aleman y japones; es obligatorio usar `presence_penalty=0.0` en produccion.
- El ajuste se valida con un conjunto de estres de 20 muestras por idioma en modo Think-OFF; no hay validacion publicada en modo thinking ni con conjuntos mas amplios.
- La tabla PLE de 20,5B parametros se mapea por CPU, lo que introduce dependencia de ancho de banda de memoria del sistema y puede afectar la latencia en servidores sin suficiente RAM.
- El modelo base puede presentar sesgos heredados de sus datos de entrenamiento; no se documentan evaluaciones de sesgo en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada.
- El soporte de tool calling, agentes y razonamiento multi-paso no esta confirmado en la model card.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del ajuste en dominios no evaluados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF upstream: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variantes de bajo VRAM: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-GSQ-RCO-GGUF
- LoRA PEFT y runtime: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-LoRA
- Web del autor: https://coldservelabs.com
- Investigacion: https://coldservelabs.com/research
- GitHub: https://github.com/Cold-Serve-Labs
- X: https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
