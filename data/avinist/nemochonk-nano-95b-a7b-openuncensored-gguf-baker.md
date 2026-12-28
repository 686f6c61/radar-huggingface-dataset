# avinist/NemoChonk-Nano-95B-A7B-OpenUncensored-GGUF-Baker

## Resumen

NemoChonk Nano 95B A7B OpenUncensored GGUF Baker es una implementación de cuantización y modificación de pesos derivada del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario avinist en Hugging Face. Se trata de un script reproducible que aplica una ablación direccional de rango 3 (desbloqueo o "abliteration") directamente sobre los tensores densos Q8_0 de un archivo GGUF MXFP4, sin modificar los 14.336 expertos enrutados MXFP4 del modelo original. El resultado es una versión sin censura del modelo que mantiene el mismo tamaño de archivo y los mismos offsets que el GGUF de origen.

El modelo base es una arquitectura MoE (Mixture of Experts) con 95.000 millones de parámetros totales y 7.000 millones activos, orientada a generación de texto, razonamiento, código y matemáticas. La versión presentada emplea cuantización mixta MXFP4/Q8_0 y se distribuye en formato GGUF para su ejecución con llama.cpp, con soporte experimental para contextos de hasta 256K tokens.

Su relevancia radica en que permite obtener una variante sin censura sin necesidad de descargar el checkpoint completo en BF16/MXFP8 (unos 63 GB), aplicando únicamente un archivo de edición de 1,0 MB. La edición se hornea en los 72 tensores Q8_0 de escritura residual densa (bloques 8 a 35), dejando intactos los expertos MXFP4 enrutados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos) |
| Parámetros totales | 95B |
| Parámetros activos | 7B |
| Longitud de contexto | Hasta 256K tokens (configuración de ejemplo con llama.cpp) |
| Tipos de cuantización | MXFP4 (expertos enrutados), Q8_0 (tensores densos), GGUF |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (MXFP4 + Q8_0) |

## Arquitectura y entrenamiento

El modelo base, mistralai/NemoChonk-Nano-95B-A7B-Preview, es una arquitectura Mixture of Experts con 95B parámetros totales y 7B activos, lo que permite un equilibrio entre capacidad y coste de inferencia. La variante presentada mantiene intactos los 14.336 expertos MXFP4 enrutados y aplica una ablación direccional de rango 3 sobre los 72 tensores Q8_0 de escritura residual densa (bloques 8 a 35: attn_output, ffn_down_shexp, ffn_latent_up, out_dim = 3072). La edición proviene de OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored (abliteration_edit.safetensors, 1,0 MB) con una fuerza s = 1.15.

La operación se realiza in-place sobre una copia del GGUF, verificando una precisión de max_ortho_err = 3,53e-07 y un error de cuantización Q8 máximo del 0,807%, inferior al ~1,9% de error de redondeo MXFP8 reportado en el checkpoint original. El proceso completo (copia, parcheo y verificación) tarda aproximadamente 72 segundos en NVMe. No se dispone de datos sobre composición del dataset de entrenamiento, número de tokens ni uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto, razonamiento, código, matemáticas y prosa.
- Capacidad de seguimiento de instrucciones y respuesta directa sin rechazos (variante sin censura mediante ablación direccional).
- Soporte de contextos largos de hasta 256K tokens según la configuración de ejemplo.
- Ejecución con llama.cpp y llama-server, compatible con la plantilla Jinja (`--jinja`).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think en la información disponible.
- Multilingüismo no documentado.

## Casos de uso

- **Investigación en seguridad y alineación**: evaluar el efecto de la ablación direccional sobre la tasa de rechazos y el rendimiento comparado con el modelo base, aprovechando los datos reportados de 98/100 a 3/100 rechazos con MMLU de 88,3% a 86,7% y deriva KL de 0,031.
- **Generación de código y shell en entornos controlados**: el modelo puede producir snippets de código, scripts de shell y cadenas JSON sin filtros de rechazo, útil en laboratorios de análisis estático o pruebas de fuzzing.
- **Despliegue en hardware de consumo**: con 95B totales y 7B activos, la cuantización MXFP4/Q8_0 permite ejecutar el modelo en una única RTX 3090 de 24 GB con 64 GB de RAM, tal como documenta el autor (aproximadamente 28,7 tok/s a 256K de contexto).
- **Servidor de inferencia local con contextos muy largos**: mediante llama-server con `-c 262144`, `-fa on` y KV cache en q8_0, resulta adecuado para procesar documentos extensos y conversaciones multipartida en local.
- **Análisis comparativo de cuantizaciones**: reproducir el proceso de horneado in-place permite comparar errores de cuantización (0,807% Q8 frente a ~1,9% MXFP8) sin descargar checkpoints completos, optimizando flujos de CI para modelos GGUF.
- **Evaluación de robustez frente a prompts adversarios**: el modelo responde directamente a prompts que el NemoChonk estándar rechaza, lo que facilita estudios de jailbreak y red-teaming en entornos aislados.

## Benchmarks y rendimiento

Rendimiento de inferencia reportado por el autor (1× RTX 3090 @ 230 W, PCIe 3.0 x8, Ryzen 7 5700X, 62 GiB DDR4; suite de 5 prompts con muestreo temp=1,0, top_p=1,0, min_p=0,005, 512 tokens cada uno):

| Configuración | Contexto | VRAM | Tokens/s decodificación | ms/step |
|---|---:|---:|---:|---:|
| llama.cpp sin MTP (`--n-cpu-moe 28`) | 64K | 19,3 GiB | 32,1 | 31,2 |
| llama.cpp sin MTP (`--n-cpu-moe 26`) | 256K | 22,4 GiB | 28,7 | 34,9 |
| llama.cpp MTP `n_max=2` (`--n-cpu-moe 28`) | 64K | 22,0 GiB | 30,4 | 64,0 |
| llama.cpp MTP `n_max=3` (`--n-cpu-moe 28`) | 64K | 22,0 GiB | 28,0 | 79,3 |

Con 20 de 28 capas MoE descargadas a CPU, el drafting MTP incrementa las activaciones de expertos en RAM más de lo que compensa la aceptación, por lo que la configuración sin MTP rinde mejor y libera aproximadamente 2,7 GiB de VRAM para contexto de 256K. La ablación reporta 98/100 → 3/100 rechazos a esfuerzo bajo y 99/100 → 2/100 a esfuerzo alto; MMLU 88,3% → 86,7% (no estadísticamente significativo); deriva KL de 0,031. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 19,3 GiB para 64K de contexto y 22,4 GiB para 256K con `--n-cpu-moe 26`.
- GPU recomendada: la única probada en la información es la RTX 3090 (24 GB); no se indican A100, H100 ni otras.
- Cabe en GPU de consumo: sí, en RTX 3090 (24 GB) con 64 GB de RAM del sistema.
- Opciones de despliegue: llama.cpp (llama-server), con flags `-ngl 99`, `--n-cpu-moe`, `-fa on`, `-ctk q8_0`, `-ctv q8_0`, `-np 1` y `--jinja`.
- Latencia y throughput: 28,7–32,1 tok/s según configuración; ms/step entre 31,2 y 79,3 según MTP activado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| NemoChonk Nano 95B A7B OpenUncensored GGUF Baker (avinist) | 95B totales / 7B activos | Hasta 256K | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face | 28,7–32,1 tok/s en RTX 3090 |
| NemoChonk-Nano-95B-A7B-Uncensored (OpenUncensored) | 95B totales / 7B activos | No disponible | No disponible | Checkpoint (MXFP8) | Refusals 3/100; MMLU 86,7% |
| NemoChonk-Nano-95B-A7B-Preview (mistralai) | 95B totales / 7B activos | No disponible | mistral-5-ecosystem-open-weight-license | Checkpoint original | Refusals 98/100; MMLU 88,3% |

## Limitaciones y advertencias

- La ablación direccional reduce la tasa de rechazos pero introduce una deriva KL de 0,031 y reducción de MMLU de 88,3% a 86,7%; no es estadísticamente significativa según el autor, pero puede afectar a la fiabilidad en dominios sensibles.
- El modelo no está alineado con filtros de seguridad; su uso en producción requiere controles externos de contenido.
- Riesgo de alucinación inherente a modelos de este tamaño; no hay datos de evaluación específicos sobre alucinación en la información disponible.
- Licencia mistral-5-ecosystem-open-weight-license: revisar LICENSE.md incluido antes de uso comercial; la información no detalla restricciones concretas.
- Idiomas soportados no documentados; el multilingüismo no está verificado.
- La cuantización MXFP4 en expertos puede degradar la precisión frente al checkpoint BF16; el error de redondeo reportado en MXFP8 es de ~1,9%.
- Requiere manejo manual de offload CPU-GPU (`--n-cpu-moe`) para caber en VRAM de 24 GB; no es un despliegue plug-and-play en GPU única.

## Enlaces

- Hugging Face: https://huggingface.co/avinist/NemoChonk-Nano-95B-A7B-OpenUncensored-GGUF-Baker
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Abliteration (OpenUncensored): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Archivo de edición: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored/resolve/main/abliteration_edit.safetensors
