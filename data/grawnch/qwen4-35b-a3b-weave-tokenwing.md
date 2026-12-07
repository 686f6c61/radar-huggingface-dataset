# Grawnch/Qwen4-35B-A3B-Weave-TokenWing

## Resumen

Qwen4-35B-A3B-Weave-TokenWing es una distribucion cuantizada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Grawnch bajo el ecosistema Weave (formato de pesos propietario WV-v6.5) y el runtime RunMyAi TokenWing. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con vision integrada, empaquetado en un unico fichero `.tokenwing.gguf` que incluye tanto los pesos del transformer como la torre de vision (`Qwen4-35B-mmproj-bf16.gguf`). El objetivo es permitir la ejecucion del modelo base en hardware modesto, incluyendo CPU pura, GPUs consumer con poca VRAM y aceleracion Vulkan o CUDA.

La publicacion ofrece tres niveles de cuantizacion (12GB, 16GB y Ultra) con tamanos de fichero entre 22,98 GiB y 39,92 GiB, junto con perfiles sidecar para streaming de expertos MoE desde VRAM, RAM o NVMe. Segun los datos del repositorio, el modelo cuenta con 55.518.065.792 parametros totales (aproximadamente 55,5 mil millones), aunque el nombre comercial "35B-A3B" sugiere 35 mil millones totales con 3 mil millones activos por token, una discrepancia que no se aclara en la informacion disponible.

La relevancia de esta ficha radica en su caracter practico: demuestra que es posible ejecutar un modelo MoE multimodal de gran tamano en equipos sin GPUs de datacenter, mediante cuantizacion agresiva (hasta 2,292 bpw) y tecnicas de streaming de expertos. No obstante, depende de un plugin binario externo y de un formato no estandar, lo que limita su portabilidad frente a GGUF convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal con atencion QSA (segun metadatos del autor), torre de vision ViT de 27 bloques con merger 2x2 |
| Parametros totales | 55.518.065.792 (dato real de safetensors); el nombre indica 35B-A3B, discrepancia no aclarada |
| Parametros activos | 3B (segun nomenclatura A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | 32.768 tokens en el ejemplo de quickstart con `-c 32768`; no se especifica maximo oficial |
| Tipos de cuantizacion | Tres tiers propietarios WV-v6.5: 12GB (2,292 bpw), 16GB (2,883 bpw), Ultra (3,959 bpw); tabla PLE en Q4_0 o Q8_0; vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tokenwing.gguf` (contenedor GGUF con wire format WV-v6.5, ABI v3); vision en `.gguf` BF16 |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer MoE multimodal con capacidad image-text-to-text. La model card del autor menciona atencion QSA (Qwen Sparse Attention) y ordenacion GDN V-head, ademas de tablas de Per-Layer Embedding (PLE) embebidas. La torre de vision es un ViT de 27 bloques con merger 2x2, empaquetado en BF16 con una similitud coseno de 0,99965 respecto al original. El release no reentrena ni modifica los pesos: segun el autor, cada tensor se empaqueta de forma bit-identica respecto a los checkpoints nativos Blackwell SM120, con formatos de wire WV-v6.5 y metadatos `aux_blob` v2.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que la model card se centra en el proceso de cuantizacion y empaquetado, no en el entrenamiento del modelo base. La innovacion tecnica destacable es el soporte de streaming de expertos MoE (`--moe-stream`) con perfiles de fijacion de expertos en VRAM, ordenacion de capas y pesos de reparto por capa, lo que permite ejecutar el modelo con 8-12 GiB de VRAM. Tambien se menciona soporte para `AVX2`/`AVX-512 VNNI` en CPU y CUDA `sm_75`..`sm_120a`.

## Capacidades

- Generacion de texto conversacional y razonamiento aritmetico basico (verificado con `17*23=391` en la model card).
- Respuesta a preguntas visuales (VQA) mediante la torre de vision integrada, con soporte de imagen y video segun los preprocessors incluidos.
- Recuperacion de informacion en contexto largo: la model card reporta prueba NIAH a 4K tokens con resultado `AMBER-7492`.
- Capacidad multimodal image-text-to-text (pipeline declarado en Hugging Face).
- Soporte de plantilla de chat via `--jinja`.
- Ejecucion en CPU pura, Vulkan 1.3+ y CUDA, lo que amplia el hardware compatible.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible.

## Casos de uso

- Despliegue en equipos sin GPU: gracias al plugin `wv_quant_plugin_vk_cpu` y al tier 12GB, el modelo puede ejecutarse en CPU con `AVX2` o `AVX-512 VNNI`, util para prototipado en portatiles o servidores sin acelerador.
- Inferencia en GPUs consumer de 8-12 GiB: el modo `--moe-stream` con perfiles `.vram-experts.json` permite mantener parte de los expertos en VRAM y el resto en RAM o NVMe, habilitando el modelo en tarjetas como la Quadro T1000 citada en la validacion.
- Analisis de imagenes y VQA en local: usando `llama-mtmd-cli` con el fichero `Qwen4-35B-mmproj-bf16.gguf`, se pueden describir objetos, colores o escenas sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Procesamiento de documentos largos: con contexto de hasta 32.768 tokens en los ejemplos, es viable resumir o extraer informacion de contratos, informes o articulos extensos.
- Asistente conversacional multiuso: el pipeline image-text-to-text y la plantilla Jinja permiten integrarlo en interfaces de chat que combinen texto e imagen.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden comparar los tres tiers (12GB, 16GB, Ultra) con las metricas de KLD, Top-1 Agree y PPL reportadas para estudiar el impacto de la compresion en modelos MoE multimodales.
- Experimentacion con runtimes alternativos: util para desarrolladores que quieran probar el ecosistema Weave/TokenWing frente a llama.cpp estandar, con soporte Vulkan y CUDA.

## Benchmarks y rendimiento

Los datos de la model card son mediciones del autor sobre el modelo cuantizado, no benchmarks academicos estandar. Se presentan a continuacion:

| Metrica | 12GB (2,292 bpw) | 16GB (2,883 bpw) | Ultra (3,959 bpw) |
|---|---|---|---|
| Tamano del fichero | 22,98 GiB | 26,57 GiB | 39,92 GiB |
| MoE Avg BPW | 2,292 | 2,883 | 3,959 |
| Tabla PLE | Q4_0 (4,5 bpw) | Q4_0 (4,5 bpw) | Q8_0 (8,5 bpw) |
| KLD vs BF16 (blind-val) | 0,18384 | 0,10781 | 0,05187 |
| Top-1 Agree | 82,41% | 86,61% | 90,57% |
| PPL WikiText-2 (8x512) | 6,6289 | 6,6942 | 6,6436 |
| L4 pp128 (prefill) | 743,0 | 716,5 | 495,0 |
| L4 tg64 (tok/s) | 38,61 | 36,59 | 31,57 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Las pruebas de paridad reportadas incluyen matematica exacta, recall factual, NIAH a 4K y PPL en WikiText-2.

## Requisitos de hardware

- VRAM estimada: 8-12 GiB para el tier 12GB con streaming de expertos; 16 GiB o mas para el tier 16GB; el tier Ultra requiere mas VRAM o uso intensivo de streaming.
- GPUs recomendadas: NVIDIA con CUDA `sm_75`..`sm_120a` (desde Turing hasta Blackwell), AMD e Intel con Vulkan 1.3+. La validacion se realizo en Modal L4 (`sm_89`) y Quadro T1000.
- Cabe en GPU consumer: si, en tarjetas de 8-12 GiB usando `--moe-stream`; en 16 GiB o mas se puede cargar el tier 16GB con mayor comodidad.
- Opciones de despliegue: runtime `runmyai/tokenwing` (`llama-cli`, `llama-mtmd-cli`) con plugin `wv_quant_plugin` (Vulkan+CPU o CUDA 13+Vulkan+CPU). No se menciona soporte para vLLM, TGI, Ollama ni llama.cpp estandar.
- Latencia y throughput: en L4, prefill `pp128` entre 495 y 743 unidades y generacion `tg64` entre 31,57 y 38,61 tok/s segun tier.
- Almacenamiento: el repo completo ocupa 97,0 GB; cada tier individual pesa entre 22,98 y 39,92 GiB, mas 0,84 GiB del mmproj.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Weave-TokenWing | 55,5B totales (3B activos segun nombre) | 32.768 en ejemplos | Apache 2.0 | `.tokenwing.gguf` + plugin | Cuantizacion propietaria, vision integrada, streaming MoE |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | Apache 2.0 | safetensors | Modelo original, requiere hardware mayor |
| Grawnch/Qwen4-35B-A3B-2.29bpw-Weave | 35B-A3B | no disponible | Apache 2.0 | Weave nativo SM120 | Checkpoint nativo Blackwell sin el contenedor TokenWing |
| Grawnch/Qwen4-35B-A3B-3.96bpw-Weave | 35B-A3B | no disponible | Apache 2.0 | Weave nativo SM120 | Equivalente al tier Ultra en formato nativo |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de un plugin binario externo (`Grawnch/wv-runtime-binaries`) con ABI v3; sin el, los pesos no son utilizables.
- Formato propietario `.tokenwing.gguf` no compatible con llama.cpp estandar, Ollama, vLLM ni TGI, lo que reduce la portabilidad.
- Discrepancia entre el nombre comercial "35B-A3B" y los 55,5 mil millones de parametros totales reportados en safetensors; conviene verificar el dato antes de dimensionar hardware.
- La cuantizacion a 2,292 bpw degrada la fidelidad: KLD de 0,18384 y Top-1 Agree de 82,41% frente a BF16, con posible impacto en tareas sensibles a la precision.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la model card.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue equilibrado.
- Licencia Apache 2.0 permite uso comercial, pero el runtime y los plugins pueden tener sus propias condiciones no detalladas.
- La validacion reportada es limitada (L4, Quadro T1000, pruebas concretas); no hay evidencia de robustez en produccion a gran escala.
- El autor no documenta sesgos conocidos ni evaluaciones de seguridad.
- El repositorio tiene 0 likes y 1.399 descargas, lo que sugiere una adopcion limitada y poca validacion independiente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Grawnch/Qwen4-35B-A3B-Weave-TokenWing
- Binarios del plugin de runtime: https://huggingface.co/Grawnch/wv-runtime-binaries
- Checkpoint nativo 2.29 bpw: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.29bpw-Weave
- Checkpoint nativo 2.88 bpw: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.88bpw-Weave
- Checkpoint nativo 3.96 bpw: https://huggingface.co/Grawnch/Qwen4-35B-A3B-3.96bpw-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
