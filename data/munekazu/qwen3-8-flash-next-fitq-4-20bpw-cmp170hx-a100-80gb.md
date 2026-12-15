# munekazu/Qwen3.8-Flash-Next-FITQ-4.20bpw-CMP170HX-A100-80GB

## Resumen

Qwen3.8-Flash-Next-FITQ-4.20bpw-CMP170HX-A100-80GB es una cuantizacion de precision mixta de tipo FITQ (v1.0.1) del modelo multimodal Qwen/Qwen3.8-Flash-Next, publicada por el usuario munekazu. El objetivo del trabajo no es otro que reducir el peso del modelo hasta 4,20 bits por peso (bpw) para que quepa, junto con la cache KV en fp8 y el drafter de decodificacion especulativa DFlash2, en una unica GPU Ampere de 80 GB (NVIDIA CMP 170HX desbloqueada o A100 80GB PCIe).

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con capacidad de vision (pipeline image-text-to-text) y una ventana de contexto de 262.144 tokens por stream. La cuantizacion emplea la herramienta FITQ con formato TensorFold, omitiendo el bloque MTP integrado para no desperdiciar espacio en disco cuando se usa el drafter DFlash2 independiente. El resultado permite servir dos streams concurrentes de 262K tokens completos en una sola tarjeta de 80 GB, algo que las cuantizaciones de 4,50 bpw o superiores no permiten (solo un stream).

Es relevante porque demuestra que es posible mantener calidad cercana a BF16 (delta de perplejidad entre +0,10 % y +0,47 % segun idioma) en un modelo MoE multimodal de gran tamano, con decodificacion especulativa y contexto extremo, sobre hardware de gama profesional de una sola GPU. El repo ocupa 120,3 GB en disco y acumula 47 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, con vision y decodificacion especulativa DFlash2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens por stream (2 streams concurrentes con cache KV fp8) |
| Tipos de cuantizacion | FITQ v1.0.1 a 4,20 bpw (precision mixta, formato TensorFold); cache KV en fp8 |
| Idiomas soportados | no disponible (evaluado en ingles, japones, chino, coreano, ruso, aleman y frances) |
| Licencia | qwen-community-1.0 (license: other) |
| Formato de pesos | FITQ / TensorFold (`model.fitq`, 120.264.918.464 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de tipo Mixture-of-Experts con soporte de vision (pipeline image-text-to-text) y una ventana de contexto de 262.144 tokens. La cuantizacion FITQ de 4,20 bpw aplica precision mixta sobre los pesos: los expertos se cuantizan a baja precision mientras que atencion, capas compartidas y cabeza de salida mantienen mayor precision, segun se deduce de la comparativa con la referencia EXL3 (~3,50 bpw, expertos a 3,43 bpw y atencion/shared/head a 6 bpw). El bloque MTP (multi-token prediction) integrado se omite con `--mtp omit` para ahorrar espacio en disco y presupuesto de conversion, ya que la decodificacion especulativa se delega en el drafter independiente DFlash2.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La innovacion tecnica destacable de esta publicacion es el empaquetado en formato TensorFold con una tabla n-gram de host de ~48 GiB que permanece en SSD y se lee mediante `mmap` (variable `TF_FLASHNEXT_PLE_HOLD=mapped` junto con el patch 0011), lo que permite mantener el footprint en GPU en 68,09 GiB e incluir el drafter DFlash2 y la vision. La calibracion y la evaluacion no comparten filas (zero overlap).

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Generacion de codigo: HumanEval 160/164 y HumanEval+ 154/164 en pruebas en vivo.
- Matematicas: GSM8K 294/300.
- Vision: soporte image-text-to-text (el pipeline declarado es image-text-to-text).
- Tool calling / function calling: supera el smoke test correspondiente (6/6 smoke tests: prosa, thinking, tool calling, vision, JSON schema).
- Modo thinking: mencionado en los smoke tests del autor.
- Razonamiento multi-paso y uso en agentes: soportado por el modelo base y verificado en el smoke test de thinking.
- Multilingue: evaluado en ingles, japones, chino, coreano, ruso, aleman y frances; prueba de mezcla de idiomas con 4/41 (cuanto menor, mejor).
- Decodificacion especulativa DFlash2 para acelerar la generacion.
- Contexto largo de 262.144 tokens por stream, con dos streams concurrentes.

## Casos de uso

- Atencion al cliente automatizada con contexto largo: el modelo puede gestionar conversaciones multi-turno con historiales extensos gracias a sus 262.144 tokens de ventana por stream, y servir dos sesiones concurrentes en una sola GPU de 80 GB.
- Generacion de codigo en produccion: con HumanEval 160/164 y soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletado, revision de parches y generacion de tests, con una tasa de decodificacion de 262,8 tok/s en codigo.
- Analisis de documentos extensos con vision: al ser image-text-to-text, permite procesar PDFs escaneados, capturas de pantalla o diagramas junto con texto largo en una misma ventana de 262K tokens.
- Asistentes de investigacion multilingues: los resultados de fidelidad de distribucion en japones, chino, coreano, ruso, aleman y frances (delta de perplejidad entre +0,10 % y +0,47 %) lo hacen adecuado para tareas de traduccion, resumen y recuperacion en varios idiomas.
- Razonamiento matematico asistido: con GSM8K 294/300, puede resolver problemas aritmeticos y explicar el paso a paso en modo thinking, util en tutoria o generacion de ejercicios.
- Agentes autonomos con tool calling: el modelo supera el smoke test de tool calling y JSON schema, por lo que puede orquestar llamadas a APIs y encadenar pasos en flujos agenticos.
- Servicio de inferencia de bajo coste en una sola GPU: al caber en una CMP 170HX o A100 80GB con dos streams de 262K, es una opcion para despliegues on-premise con presupuesto de una tarjeta.

## Benchmarks y rendimiento

Resultados en vivo sobre 1x CMP 170HX desbloqueada / A100 80GB:

| Metrica | EXL3 ~3.50 bpw (64 GB) | FITQ 3.90 bpw (Morrowmake) | FITQ 4.20 bpw (este repo) | FITQ 4.50 bpw |
|---|---:|---:|---:|---:|
| VRAM objetivo / streams KV 8-bit 262K | 64 GB / 1 | 80 GB / 2 | 80 GB / 2 | 80 GB / 1 |
| Prefill 16K (tok/s) | 2.813 | 5.459 | 5.004 | 4.673 |
| Decode — codigo (tok/s) | 120 | 274 | 262,8 | 258,7 |
| Decode — prosa (tok/s) | 96 | 194 | 176,6 | 178,4 |
| HumanEval / HumanEval+ (/164) | 155 / 150 | 158 / 155 | 160 / 154 | 160 / 156 |
| GSM8K (/300) | 293 | 293 | 294 | 294 |
| Mezcla multilingue (/41, menor mejor) | 6 / 41 | 5 / 41 | 4 / 41 | 4 / 41 |

Fidelidad de distribucion frente a BF16 exacto (`fitq eval`, 2.048 tok/fila, todos los tokens puntuados, activaciones `a8`):

| Dataset (filas) | 3.90 bpw KL | 4.20 bpw KL | 4.50 bpw KL | 3.90 Top-1 | 4.20 Top-1 | 4.50 Top-1 | BF16 -> 4.20 PPL (delta %) |
|---|---:|---:|---:|---:|---:|---:|---|
| English WikiText (100) | 0,03873 | 0,03557 | 0,02992 | 92,78 % | 93,11 % | 93,57 % | 4,534 -> 4,549 (+0,32 %) |
| Japanese Wiki (145) | 0,03936 | 0,03400 | 0,02879 | 91,43 % | 92,16 % | 92,75 % | 7,804 -> 7,814 (+0,12 %) |
| Python Code (99) | 0,01415 | 0,01398 | 0,01187 | 98,47 % | 98,53 % | 98,61 % | 1,251 -> 1,252 (+0,13 %) |
| Chinese Wiki (100) | 0,05046 | 0,04574 | 0,03940 | 89,82 % | 90,54 % | 91,10 % | 9,867 -> 9,913 (+0,47 %) |
| Korean Wiki (100) | 0,03692 | 0,03479 | 0,02931 | 92,26 % | 92,50 % | 93,11 % | 5,684 -> 5,689 (+0,10 %) |
| Russian Wiki (100) | 0,02426 | 0,02347 | 0,01908 | 93,94 % | 94,08 % | 94,68 % | 4,443 -> 4,452 (+0,20 %) |
| German Wiki (100) | 0,03400 | 0,03473 | 0,02869 | 94,01 % | 93,99 % | 94,46 % | 3,155 -> 3,160 (+0,17 %) |
| French Wiki (100) | 0,02743 | 0,02751 | 0,02221 | 93,08 % | 93,33 % | 93,96 % | 5,002 -> 5,016 (+0,29 %) |

La referencia EXL3 ~3,50 bpw (64 GB) reporta KL de 0,05060 (English WikiText), 0,04070 (Japanese Wiki) y 0,02150 (Python Code), con Top-1 de 91,98 %, 91,40 % y 98,15 % respectivamente.

## Requisitos de hardware

- GPU: una unica NVIDIA Ampere de 80 GB (`sm_80`); probado en CMP 170HX desbloqueada (80 GB, 122 SMs, 180 W). El A100 80GB PCIe/SXM no se ha probado, aunque comparte arquitectura GA100 (`sm_80`).
- Footprint en GPU: 68,09 GiB (incluye drafter DFlash2 y vision); quedan 9,1 GiB para KV tras una reserva de 1,0 GiB.
- Cache KV: 8,81 GiB para 2 streams de 262.144 tokens en fp8 (4,40 GiB por stream).
- Almacenamiento: ~113 GiB en SSD NVMe recomendados, mas ~0,6 GiB para el drafter DFlash2. La tabla n-gram de ~48 GiB permanece en disco y se lee por `mmap`.
- RAM de host: 16-32 GB suficientes con el patch 0011 (`TF_FLASHNEXT_PLE_HOLD=mapped`); el proceso asigna ~1 GiB mas `--prompt-cache-gib 4`. Probado con 64 GB.
- Entorno: Docker + NVIDIA Container Toolkit + runtime FITQ/TensorFold.
- No cabe en GPU de consumo (RTX 4090 24 GB, etc.); requiere 80 GB.
- Rendimiento medido: prefill 5.004 tok/s a 16K, decode 262,8 tok/s en codigo y 176,6 tok/s en prosa con drafter DFlash2.

## Comparativa con modelos similares

| Modelo | Tamano / bpw | Contexto | Prefill 16K (tok/s) | Decode codigo (tok/s) | HumanEval | GSM8K | Licencia |
|---|---|---:|---:|---:|---:|---:|---|
| FITQ 4.20 bpw (este repo) | 120,3 GB / 4,20 bpw | 2 x 262K | 5.004 | 262,8 | 160/164 | 294/300 | qwen-community-1.0 |
| FITQ 4.50 bpw (munekazu) | 80 GB / 4,50 bpw | 1 x 262K | 4.673 | 258,7 | 160/164 | 294/300 | qwen-community-1.0 |
| FITQ 3.90 bpw (Morrowmake) | 80 GB / 3,90 bpw | 2 x 262K | 5.459 | 274 | 158/164 | 293/300 | qwen-community-1.0 |
| EXL3 ~3.50 bpw (munekazu) | 64 GB / ~3,50 bpw | 1 x 262K | 2.813 | 120 | 155/164 | 293/300 | qwen-community-1.0 |

## Limitaciones y advertencias

- La licencia qwen-community-1.0 tiene condiciones especificas de uso comunitario; conviene revisar el archivo LICENSE antes de cualquier despliegue comercial.
- El A100 80GB PCIe/SXM no se ha probado oficialmente; solo la CMP 170HX desbloqueada. Puede haber diferencias de rendimiento o compatibilidad.
- Requiere el runtime FITQ/TensorFold y el patch 0011; no es compatible con vLLM, llama.cpp u Ollama sin adaptacion.
- Necesita ~113 GiB en SSD NVMe y una tabla n-gram de ~48 GiB en disco; el almacenamiento y el ancho de banda de disco condicionan el rendimiento.
- La cuantizacion introduce una perdida de calidad medible: delta de perplejidad de hasta +0,47 % (chino) y KL de hasta 0,04574 frente a BF16.
- En aleman y frances el KL a 4,20 bpw es ligeramente superior al de 3,90 bpw (0,03473 vs 0,03400 y 0,02751 vs 0,02743), aunque la perplejidad frente a BF16 sigue siendo muy cercana.
- El modelo base puede alucinar y presentar sesgos; no se han publicado evaluaciones de sesgo en la informacion disponible.
- Solo se han publicado resultados en 7 idiomas; el soporte real de otros idiomas no esta verificado.
- La tabla n-gram de host requiere `mmap`; sin el patch 0011 el consumo de RAM se dispara.
- El repo tiene 47 descargas y 0 likes; es una publicacion reciente (diciembre de 2026) sin validacion comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/munekazu/Qwen3.8-Flash-Next-FITQ-4.20bpw-CMP170HX-A100-80GB
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- FITQ (herramienta): https://github.com/Morrowmake/fitq
- Drafter DFlash2: https://huggingface.co/Morrowmake/Qwen3.8-Flash-Next-DFlash2-FITQ-6.00bpw-Morrowmake
- Repo hermano 4.50 bpw: https://huggingface.co/munekazu/Qwen3.8-Flash-Next-FITQ-4.50bpw-CMP170HX-A100-80GB
- Referencia FITQ 3.90 bpw: https://huggingface.co/Morrowmake/Qwen3.8-Flash-Next-FITQ-3.90bpw-Morrowmake
- Referencia EXL3 ~3.50 bpw: https://huggingface.co/munekazu/Qwen3.8-Flash-Next-exl3-CMP170HX-64GB
