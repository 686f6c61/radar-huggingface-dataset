# munekazu/Qwen3.8-Flash-Next-FITQ-4.50bpw-CMP170HX-A100-80GB

## Resumen

Qwen3.8-Flash-Next FITQ 4.50 bpw es una cuantizacion de alta fidelidad del modelo multimodal Qwen/Qwen3.8-Flash-Next, publicada por el usuario munekazu. El objetivo declarado es preservar al maximo la distribucion de salida del modelo original en BF16 (perdida de perplejidad inferior al 0,5% en todos los conjuntos evaluados) mientras se mantiene un flujo completo de contexto de 262.144 tokens, cache KV en fp8, decodificacion especulativa DFlash2 y vision en una unica GPU Ampere de 80 GB. Emplea el formato propietario FITQ v1.0.1 (TensorFold) con precision mixta a 4,50 bits por peso.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades de vision e imagen-texto, segun los tags del repositorio. La cuantizacion esta orientada a entornos con hardware de gama alta (A100 80GB o CMP 170HX desbloqueada) y no a GPU de consumo. El repositorio ocupa 124,9 GB en disco y el modelo cargado en GPU ocupa 72,34 GiB, dejando 4,9 GiB para cache KV.

Es relevante porque demuestra que una cuantizacion de 4,50 bpw puede aproximarse a BF16 en fidelidad de distribucion (KL entre 0,01187 y 0,03940 segun el conjunto) sin renunciar a contexto largo ni a vision en un solo acelerador. No obstante, se trata de un artefacto muy especializado, con dependencias de parches y toolchains concretos, cero descargas y cero likes en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (base Qwen3.8-Flash-Next); cuantizacion FITQ v1.0.1 / TensorFold |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE, pero no se detalla el numero de expertos activos) |
| Longitud de contexto | 262.144 tokens (1 flujo con cache KV fp8 en 80 GB) |
| Tipos de cuantizacion | FITQ 4,50 bpw (precision mixta); repositorio hermano a 4,20 bpw; referencia 3,90 bpw de Morrowmake |
| Idiomas soportados | no disponible en la informacion proporcionada (evaluado en ingles, japones, chino, coreano, ruso, aleman y frances) |
| Licencia | qwen-community-1.0 (etiquetada como "other" en los metadatos) |
| Formato de pesos | `model.fitq` (formato propietario FITQ, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de mezcla de expertos (MoE) con modulo de vision, segun los tags del repositorio (`moe`, `vision`, `image-text-to-text`). No se dispone de informacion sobre el numero de parametros totales o activos, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO. La model card de esta cuantizacion no reproduce esos detalles, solo el proceso de cuantizacion.

La innovacion tecnica de esta ficha es el pipeline de cuantizacion: FITQ v1.0.1 con precision mixta a 4,50 bits por peso, calibrado para minimizar la divergencia KL respecto a BF16 en ocho conjuntos de evaluacion (sin solapamiento entre calibracion y evaluacion, segun el autor). Se omite el bloque MTP integrado (`--mtp omit`) para ahorrar espacio, ya que se usa el drafter independiente DFlash2 para decodificacion especulativa. El despliegue requiere TensorFold, un parche especifico (0011) para mantener la tabla n-gram de aproximadamente 48 GiB mapeada en disco, y una GPU Ampere sm_80.

## Capacidades

- Generacion de texto en prosa y modo de razonamiento (thinking), segun los smoke tests reportados (6/6 superados).
- Generacion de codigo: HumanEval 160/164 y HumanEval+ 156/164 en las pruebas del autor.
- Razonamiento matematico: GSM8K 294/300.
- Vision e imagen-texto: pipeline `image-text-to-text`, con capacidad de vision incluida en el footprint de GPU.
- Tool calling / function calling: verificado en los smoke tests.
- Salida estructurada en JSON schema: verificada en los smoke tests.
- Decodificacion especulativa con drafter DFlash2 para acelerar la generacion.
- Capacidades multilingues: evaluado en ingles, japones, chino, coreano, ruso, aleman y frances, con una prueba de mezcla de idiomas (4/41, cuanto menor mejor).

## Casos de uso

- Analisis de documentos largos con imagenes: el contexto de 262.144 tokens y la capacidad de vision permiten procesar informes extensos con graficos o capturas en una sola pasada, sin trocear el contenido.
- Generacion de codigo en produccion: con HumanEval 160/164 y soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletar, revisar o transformar codigo con llamadas a herramientas externas.
- Razonamiento matematico asistido: GSM8K 294/300 lo hace util para tutoria o verificacion de calculos en entornos educativos o financieros.
- Asistentes conversacionales multi-turno de contexto largo: la ventana de 262K y el modo thinking permiten mantener historiales extensos y razonamientos multi-paso.
- Procesamiento multilingue: al cubrir ingles, japones, chino, coreano, ruso, aleman y frances con baja mezcla de idiomas, sirve para traduccion o atencion al cliente en esas lenguas.
- Extraccion de datos estructurados: la salida validada contra JSON schema lo hace adecuado para convertir texto libre o imagenes en registros estructurados.
- Investigacion sobre cuantizacion: como artefacto de referencia para estudiar la fidelidad de distribucion de FITQ a 4,50 bpw frente a BF16.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (1x CMP 170HX 80 GB / A100 80GB, TensorFold + DFlash2):

| Metrica | FITQ 3.90 bpw | FITQ 4.20 bpw | FITQ 4.50 bpw (este repo) |
|---|---:|---:|---:|
| Flujos KV fp8 de 262K en 80 GB | 2 | 2 | 1 |
| Prefill 16K (tok/s) | 5.459 | 5.004 | 4.673 |
| Decode codigo (tok/s) | 274 | 262,8 | 258,7 |
| Decode prosa (tok/s) | 194 | 176,6 | 178,4 |
| HumanEval / HumanEval+ (/164) | 158 / 155 | 160 / 154 | 160 / 156 |
| GSM8K (/300) | 293 | 294 | 294 |
| Mezcla multilingue (/41, menor mejor) | 5 | 4 | 4 |

Fidelidad de distribucion frente a BF16 exacto (`fitq eval`, 2048 tok/fila, activaciones `a8`):

| Conjunto | KL 4.50 bpw | Top-1 4.50 bpw | PPL BF16 → 4.50 (Δ%) |
|---|---:|---:|---|
| WikiText ingles | 0,02992 | 93,57% | 4,534 → 4,546 (+0,25%) |
| Wiki japones | 0,02879 | 92,75% | 7,804 → 7,811 (+0,09%) |
| Codigo Python | 0,01187 | 98,61% | 1,251 → 1,252 (+0,08%) |
| Wiki chino | 0,03940 | 91,10% | 9,867 → 9,910 (+0,44%) |
| Wiki coreano | 0,02931 | 93,11% | 5,684 → 5,686 (+0,04%) |
| Wiki ruso | 0,01908 | 94,68% | 4,443 → 4,446 (+0,07%) |
| Wiki aleman | 0,02869 | 94,46% | 3,155 → 3,158 (+0,10%) |
| Wiki frances | 0,02221 | 93,96% | 5,002 → 5,011 (+0,18%) |

## Requisitos de hardware

- VRAM estimada: 72,34 GiB de footprint en GPU (incluye drafter DFlash2 y vision); 4,9 GiB libres para cache KV tras reservar 1,0 GiB.
- Cache KV: 4,40 GiB con fp8 para 262.144 tokens en 1 flujo (o 2 flujos de aproximadamente 135K).
- GPU recomendadas: NVIDIA Ampere sm_80 de 80 GB; probado en CMP 170HX 80 GB desbloqueada (122 SMs, 180 W) y compatible con A100 80GB PCIe/SXM.
- GPU de consumo: no cabe. El modelo no esta pensado para RTX 4090 ni tarjetas de 24 GB.
- Almacenamiento: aproximadamente 117 GiB en NVMe SSD recomendado; la tabla n-gram de unos 48 GiB se mapea desde disco (`TF_FLASHNEXT_PLE_HOLD=mapped` + parche 0011).
- RAM de host: 64 GB (la RAM libre cachea paginas n-gram calientes).
- Despliegue: Docker + NVIDIA Container Toolkit + TensorFold; no hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 4.673 tok/s de prefill a 16K, 258,7 tok/s de decode en codigo y 178,4 tok/s en prosa, con drafter DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval (/164) | GSM8K (/300) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FITQ 4.50 bpw (este repo) | no disponible (MoE) | 262.144 | 160 (HE+ 156) | 294 | qwen-community-1.0 | 1 flujo 262K en 80 GB |
| FITQ 4.20 bpw (munekazu) | no disponible (MoE) | 262.144 | 160 (HE+ 154) | 294 | qwen-community-1.0 | 2 flujos 262K en 80 GB |
| FITQ 3.90 bpw (Morrowmake) | no disponible (MoE) | 262.144 | 158 (HE+ 155) | 293 | qwen-community-1.0 | 2 flujos 262K en 80 GB |

No se dispone de datos de otros modelos comparables (por ejemplo, el Qwen3.8-Flash-Next original en BF16 o cuantizaciones de otras familias) en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes: sin validacion independiente por parte de la comunidad.
- Formato propietario FITQ y dependencia de TensorFold, parches y una toolchain concreta; no es portable a vLLM, llama.cpp ni Ollama.
- Requiere GPU Ampere de 80 GB; inutilizable en hardware de consumo.
- La CMP 170HX debe estar desbloqueada; el propio autor menciona "unlocked CMP 170HX".
- Solo 1 flujo de 262K simultaneo en 80 GB; para 2 flujos hay que usar la variante de 4,20 bpw.
- El bloque MTP integrado se omite, por lo que la decodificacion especulativa depende del drafter DFlash2 externo.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la model card.
- Licencia qwen-community-1.0: conviene revisar el texto de la licencia antes de uso comercial; los metadatos la etiquetan como "other".
- Idiomas soportados no declarados formalmente; la evaluacion cubre siete lenguas pero no se garantiza cobertura completa.
- Las metricas de rendimiento y fidelidad son autoinformadas por el autor, sin replicacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/munekazu/Qwen3.8-Flash-Next-FITQ-4.50bpw-CMP170HX-A100-80GB
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio hermano 4.20 bpw: https://huggingface.co/munekazu/Qwen3.8-Flash-Next-FITQ-4.20bpw-CMP170HX-A100-80GB
- Referencia 3.90 bpw: https://huggingface.co/Morrowmake/Qwen3.8-Flash-Next-FITQ-3.90bpw-Morrowmake
- Drafter DFlash2: https://huggingface.co/Morrowmake/Qwen3.8-Flash-Next-DFlash2-FITQ-6.00bpw-Morrowmake
- FITQ: https://github.com/Morrowmake/fitq
- TensorFold: https://github.com/ashhart/TensorFold
- Receta TensorFold para este modelo: https://github.com/Morrowmake/Qwen3.8-Flash-Next-2x170HX-TensorFold
