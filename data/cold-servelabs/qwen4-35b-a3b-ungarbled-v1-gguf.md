# Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-GGUF

## Resumen

Qwen4-35B-A3B-Ungarbled-v1 es un ajuste fino de tipo weight-only sobre Qwen/Qwen4-35B-A3B, desarrollado por Cold-ServeLabs, un laboratorio independiente de pesos abiertos. Su objetivo es corregir las fugas multilingues del modelo base: situaciones en las que, al generar en aleman, frances o japones, el modelo intercala caracteres chinos, hangul o palabras en ingles. La correccion se aplica directamente en los pesos, sin enmascaramiento de tokens en tiempo de ejecucion ni necesidad de cargar un adaptador LoRA aparte.

El modelo conserva la arquitectura del base: un transformer de mezcla de expertos (MoE) con 56.376.690.560 parametros totales, del que solo una fraccion (etiquetado como 3B activos en el nombre) se activa por token. Incluye una cabeza MTP (multi-token prediction) y una tabla PLE de n-gramas de 20,5B parametros que se mapea desde CPU. La distribucion de este repositorio es exclusivamente en formato GGUF, con cuantizaciones de Q4 a Q8 listas para llama.cpp, LM Studio y Ollama.

La relevancia practica del modelo esta en que resuelve un problema concreto de produccion multilingue sin coste adicional de inferencia, y en que advierte de un detalle de configuracion critico: el preset oficial de muestreo de Qwen4 (`presence_penalty=1.5`) multiplica por 2,85 la tasa de fuga en aleman y por 13,8 la densidad de fuga en japones, por lo que debe usarse `presence_penalty=0.0`. El autor ya ha publicado una version v2 que reduce las fugas del 64,0% al 9,1% en el conjunto verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabeza MTP y tabla PLE de n-gramas |
| Parametros totales | 56.376.690.560 |
| Parametros activos | aproximadamente 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL, UD-Q6_K, Q8_0 (en este repo); Q2_K_XL, IQ3_XXS, IQ3_S en el repo GSQ-RCO |
| Idiomas soportados | de, fr, ja, pl, nl, en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Shard 1 + Shard 2 PLE); proyector de vision mmproj en BF16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos con enrutado por token, cabeza de prediccion multi-token (MTP) en el bloque `blk.40` y una tabla PLE (n-gramas) de 20,5B parametros que se carga por mmap desde CPU. El ajuste de Cold-ServeLabs es weight-only: fusiona 251 modulos PEFT (250 proyecciones del cuerpo no-expertas en F16 y `output.weight`/`lm_head` en F32) sobre los pesos base, dejando intactos los 690 tensores del Shard 1 correspondientes a expertos enrutados, puertas del router, `token_embd` y la cabeza MTP, que se verifican bit-identicos por SHA-256 respecto al upstream. La fusion se realizo sobre las GGUFs de unsloth/Qwen4-35B-A3B-GGUF.

El entrenamiento del ajuste se centra en corregir fugas entre alfabetos (chino/hangul) y dentro del mismo alfabeto (ingles en texto extranjero) en aleman, frances y japones, con ganancias zero-shot observadas en polaco y neerlandes no vistos durante el ajuste. El delta quirurgico sobre la cabeza de salida es de `rel_delta = 7.2e-4`, preservando una correlacion `rho = 1.000000` con los pesos originales. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multilingue en aleman, frances, japones, polaco, neerlandes, ingles y chino.
- Correccion de fugas cross-script (caracteres chinos o hangul en texto latino o japones) y same-script (palabras en ingles en frases extranjeras) en los pesos, sin enmascaramiento en runtime.
- Razonamiento en modo thinking (etiquetas think) con el preset oficial de Qwen4, aunque con la advertencia de fijar `presence_penalty=0.0`.
- Soporte de vision a traves del proyector opcional `mmproj-Qwen4-35B-A3B-BF16.gguf` (0,84 GiB).
- Compatible con endpoints estilo OpenAI (`endpoints_compatible` en los tags).
- Capacidad de prediccion multi-token (MTP) heredada del modelo base.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en aleman, frances o japones: el ajuste elimina las interpolaciones de caracteres chinos o hangul que rompen la salida en produccion, por lo que puede desplegarse en chats multi-turno sin filtros post-proceso por idioma.
- Generacion de contenido editorial en polaco y neerlandes: aunque no se entrenaron explicitamente, el autor reporta ganancias zero-shot, lo que permite cubrir estos mercados sin un ajuste adicional.
- Traduccion y localizacion asistida: al reducir la mezcla de ingles dentro de frases extranjeras, el modelo es mas fiable como motor de traduccion en pipelines de localizacion.
- Despliegue en estaciones de trabajo con GPU de 24 GB: la cuantizacion UD-Q4_K_XL ocupa 25,75 GiB en el Shard 1 y 10,73 GiB en el Shard 2 (PLE en CPU), por lo que cabe en configuraciones consumer con offload parcial.
- Servicio de inferencia self-hosted con llama.cpp o LM Studio: al no requerir flag `--lora`, se puede integrar como un GGUF mas en un servidor `llama-server` existente.
- Procesamiento de documentos con vision: con el proyector mmproj en BF16 se pueden hacer tareas de OCR o comprension de imagenes manteniendo la correccion multilingue.
- Investigacion sobre fidelidad multilingue en MoE: el repositorio preserva checksums SHA-256 de los tensores no modificados, lo que facilita la reproducibilidad de experimentos de ablacion.

## Benchmarks y rendimiento

Los datos publicados en la model card son tasas de fuga medidadas sobre el conjunto `Stress20` (Think-OFF, n=20 por idioma), no benchmarks estandar de capacidad:

| Metrica | Valor |
|---|---|
| Tasa de fuga en aleman con `presence_penalty=0.0` | 25% |
| Tasa de fuga en aleman con `presence_penalty=1.5` | 70% (2,85x) |
| Densidad de fuga en japones con `presence_penalty=0.0` | 0,56 palabras/1k |
| Densidad de fuga en japones con `presence_penalty=1.5` | 7,77 palabras/1k (13,8x) |
| Fugas multilingues v1 (4 idiomas, Thinking-HIGH) | 64,0% |
| Fugas multilingues v2 (con LoRA German-Fix) | 9,1% verificado / 15,2% sin filtrar |
| Fugas cross-script chino/coreano en v2 | 0,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: UD-Q4_K_XL requiere aproximadamente 25,75 GiB en GPU para el Shard 1, con 10,73 GiB del Shard 2 (tabla PLE) mapeados desde CPU; Q8_0 sube a 38,23 GiB en GPU y 20,27 GiB en CPU.
- Cuantizaciones de bajo VRAM: Q2_K_XL (16,74 GiB), IQ3_XXS (17,70 GiB, 99,6% de recuperacion del base) e IQ3_S (18,64 GiB) estan en el repo GSQ-RCO, pensadas para GPUs de 16 a 24 GB.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 completo; RTX 4090 (24 GB) para UD-Q4_K_XL con offload del shard PLE a CPU; RTX 3090 o 4080 para las cuantizaciones IQ3.
- Cabe en GPU consumer: si, con las cuantizaciones Q2_K_XL, IQ3_XXS o IQ3_S en tarjetas de 16 a 24 GB, y con UD-Q4_K_XL en 24 GB usando mmap del shard PLE.
- Opciones de despliegue: llama.cpp (build b12973 o superior, con Vulkan, CUDA, ROCm o Metal), LM Studio, Ollama, y clientes compatibles con la API de OpenAI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ungarbled-v1 | 56,4B totales / ~3B activos | no disponible | de, fr, ja, pl, nl, en, zh | apache-2.0 | GGUF | Fugas corregidas en pesos; requiere `presence_penalty=0.0` |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales / ~3B activos | no disponible | multilingue | apache-2.0 | safetensors, GGUF | Presenta fugas cross-script y same-script en de/fr/ja |
| Qwen4-35B-A3B-Ungarbled-v2 | 56,4B totales / ~3B activos | no disponible | de, fr, ja, pl, nl, en, zh | apache-2.0 | GGUF, LoRA | Reduce fugas del 64,0% al 9,1%; sucesor recomendado |

## Limitaciones y advertencias

- El autor marca explicitamente esta version v1 como superada por Ungarbled-v2; los usuarios nuevos deberian migrar a v2 para produccion.
- El preset oficial de Qwen4 (`presence_penalty=1.5`) degrada gravemente la correccion multilingue: debe fijarse `presence_penalty=0.0` en llama.cpp, LM Studio, Ollama y clientes OpenAI.
- El ajuste se entreno sobre aleman, frances y japones; el rendimiento en polaco y neerlandes es zero-shot y no esta garantizado en todos los dominios.
- La correccion es weight-only y depende de la fidelidad de la fusion: los tensores no adaptados se verifican por SHA-256, pero las cuantizaciones Q4 y Q6 introducen perdida de redondeo (rho medio del cuerpo 0,9976).
- La tabla PLE de 20,5B parametros se mapea desde CPU, lo que anade latencia y consumo de RAM del sistema en funcion del hardware.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas en la informacion disponible; se heredan los del modelo base Qwen4-35B-A3B.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de las GGUFs de unsloth sobre las que se fusiono.
- El repositorio ocupa 134,9 GB, por lo que la descarga selectiva de una sola carpeta de cuantizacion es imprescindible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUFs de unsloth usadas para la fusion: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Version v2 LoRA: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA
- Version v2 GSQ-RCO GGUF: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GSQ-RCO-GGUF
- Version v2 GGUF: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-GGUF
- Version v1 GSQ-RCO (cuantizaciones de bajo VRAM): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-GSQ-RCO-GGUF
- Version v1 LoRA: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v1-JP-DE-FR-PL-LoRA
- LoRA German-Fix usado en v2: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Notas de investigacion: https://coldservelabs.com/research
- Sitio del autor: https://coldservelabs.com
- GitHub: https://github.com/Cold-Serve-Labs
- X: https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
