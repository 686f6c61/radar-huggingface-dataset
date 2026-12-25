# abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-SNAP-GGUF

## Resumen

Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-SNAP-GGUF es una cuantización extrema a 1,90 bits por peso (bpw) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario abliter8-ai. Se trata de un paquete GGUF pre-organizado (pre-swizzled) para nodos ARMv8.6 Oryon de Qualcomm Snapdragon con instrucciones `I8MM` (`USMMLA` y `USDOT`), orientado a ejecución en RAM residente en 30,7 GiB mediante acceso `O_DIRECT`. El formato de cuantización propietario FITQ 2.0 combina un split-trellis convolucional tail-biting con 16 códigos (`fq0p5`–`fq6` + `plain8`), escalas rotadas fp32 por fila (`fitq_srow`) refinadas con un refit Hessiano en FP64 y rotaciones Walsh-Hadamard de Sylvester de 128×128 en proyecciones alineadas a 128.

El modelo base es un MoE de 95.192.439.439 parámetros totales con 7B activos (según la nomenclatura A7B del nombre del modelo base), derivado de la familia Mistral5. Esta variante GGUF incluye únicamente el trunk de lenguaje y los expertos MoE enrutados, omitiendo el tower de visión Pixtral y la cabeza MTP `s125`. El paquete pesa 26,7 GB en total (24,83 GiB el archivo GGUF principal) e incluye binarios ARM64 Linux (`llama-server`, `llama-perplexity`, `test-fitq2-arm`), el parche del kernel `ggml_fitq2_arm_i8mm` y los ficheros de verificación `qualification.json` y `SHA256SUMS`.

Su relevancia actual radica en que permite desplegar un MoE de casi 100B parámetros en hardware Snapdragon consumer con 30,7 GiB de RAM, manteniendo el trunk de atención y las capas compartidas a >= 4,0 bpw y `lm_head` a 6,0 bpw, mediante una asignación mixta ponderada por sensibilidad MoE en 4 niveles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Mistral5; trunk de atención + expertos enrutados; cuantización FITQ 2.0 con split-trellis y rotaciones Walsh-Hadamard |
| Parametros totales | 95.192.439.439 (95B, según metadatos del Hub) |
| Parametros activos | 7B (según nomenclatura A7B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 a 1,90 bpw (asignación mixta: trunk atención/compartidas >= 4,0 bpw, `lm_head` 6,0 bpw, expertos MoE en 4 niveles ponderados por sensibilidad); 16 códigos `fq0p5`–`fq6` + `plain8`; escalas fp32 por fila (`fitq_srow`) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF pre-swizzled `[N/16, K/16, W]` `O_DIRECT` para ARMv8.6 (`USMMLA` + `USDOT`) |

## Arquitectura y entrenamiento

El modelo base NemoChonk-Nano-95B-A7B-Preview es un Mixture of Experts de 95B parámetros totales y 7B activos. Esta variante concreta no es un modelo entrenado desde cero, sino una cuantización posterior (post-training quantization) realizada con el formato FITQ 2.0 de abliter8-ai. El formato aplica un split-trellis convolucional tail-biting con 16 códigos de cuantización, escalas rotadas fp32 por fila refinadas mediante un refit Hessiano en FP64 de forma cerrada, y rotaciones Walsh-Hadamard de Sylvester de 128×128 en proyecciones alineadas a 128. La asignación de precisión es mixta y ponderada por sensibilidad MoE en 4 niveles, manteniendo el trunk de atención y las capas compartidas a >= 4,0 bpw y `lm_head` a 6,0 bpw, con el objetivo de preservar la fidelidad numérica mientras se comprime el resto del modelo.

El paquete incluye además un LoRA de abliteración de rango 3 sobre 72 proyecciones (144 tensores BF16, 2,22 MiB) con fidelidad verificada (`worst_mean_abs_err = 2.10e-06`). La verificación numérica se ha realizado únicamente mediante emulación en `qemu-aarch64-static -cpu max` frente a una referencia FP64 (`cosine = 1.0000000`, `rel_l2 = 0.0000001`, MACs enteros exactos `USMMLA`/`USDOT`); la ejecución end-to-end en un nodo físico Snapdragon Oryon está pendiente.

## Capacidades

- Generación de texto y razonamiento en modo conversacional (tag `conversational`, `endpoints_compatible`).
- Generación de código Python: 8/10 en la batería `coding_10` (igual que la línea base EXL3 de 3,16 bpw).
- Function calling / tool calling estricto: 16/16 nombres y 14/16 argumentos estrictos en `tool_16`.
- Cumplimiento de formatos y restricciones JSON: 5/6 en `ifeval_json_6`.
- Finalización limpia de completions: 10/10 paradas limpias en `hermes_eng_10`, 0/94 bucles de 8-gramas ni truncamientos en la batería de 94 prompts.
- Decodificación especulativa con MTP `s125` de profundidad 2: 54,40% de aceptación (`2.088` tok/round), restaurando 18/18 tensores BF16 con `max_abs_diff = 0.0`. Nota: el paquete SNAP-GGUF omite la cabeza MTP `s125` para el caso de texto.
- Razonamiento con presupuesto de tokens de "etiquetas think" (batería evaluada con 64 tokens de presupuesto en Basalt).
- Capacidades multilingües: no disponibles según la información proporcionada.
- Capacidades de visión: omitidas en este build (tower Pixtral excluido).

## Casos de uso

- Inferencia de un MoE de 95B en portátiles o nodos Snapdragon con 30,7 GiB de RAM: el formato FITQ 2.0 a 1,90 bpw reduce el peso a 24,83 GiB permitiendo carga residente en memoria con acceso `O_DIRECT` y ejecución en ARMv8.6 (`USMMLA` + `USDOT`), sin necesidad de GPU discreta.
- Asistentes de código en dispositivos ARM: la batería `coding_10` (8/10 en Python) y la admisión de function calling `tool_16` (16/16 nombres, 14/16 argumentos) permiten integrar el modelo en plugins de editor o pipelines de CI/CD locales sin conexión a servidores.
- Automatización de tareas con salida JSON estructurada: `ifeval_json_6` (5/6) y la estabilidad de finalización (0/94 bucles en 94 prompts) lo hacen adecuado para generación de respuestas JSON en integraciones de agentes locales.
- Agentes multi-paso en hardware de borde: el soporte de tool calling y la decodificación especulativa (con la cabeza MTP cuando el build la conserve, aunque esta variante la omite) permiten cadenas de llamadas encadenadas en entornos con presupuesto de memoria muy ajustado.
- Evaluación e investigación en cuantizaciones sub-2-bpw: el paquete incluye `llama-perplexity`, `qualification.json` y el parche `ggml_fitq2_arm_i8mm`, lo que permite reproducir los datos de KLD (mediana 0,025721 nats/tok, media 0,133071 nats/tok) y comparar contra la línea base EXL3 de 1,94 bpw.
- Despliegue de servidor HTTP local en ARM64: los binarios `llama-server` incluidos permiten exponer una API de chat compatible con endpoints (tag `endpoints_compatible`) en nodos Linux ARM64 sin usar PyTorch.
- Pruebas de regresión numérica de kernels ARM: el binario `test-fitq2-arm` y el manifiesto `snap_fitq2_manifest.json` sirven para validar kernels `USMMLA`/`USDOT` frente a referencias en FP64 (cosine 1,0000000, rel_l2 0,0000001).

## Benchmarks y rendimiento

Métricas teacher-forced evaluadas sobre la traza de respuesta de retención frente a la referencia upstream MXFP4/BF16 (PPL = 1,54897, piso de redondeo BF16 con mediana KLD = 0,00017):

| Metrica | 1.90 bpw FITQ 2.0 | Control 1.94 EXL3 |
|---|---:|---:|
| Perplexity teacher-forced | 1,76736 | 1,83986 |
| Mediana de divergencia KL (nats/tok) | 0,025721 | 0,037761 |
| Media de divergencia KL (nats/tok) | 0,133071 | 0,165492 |
| Aceptación MTP `s125` profundidad 2 | 54,40% (2,088 tok/round) | no disponible |
| Fidelidad LoRA de abliteración (rango 3) | worst_mean_abs_err = 2,10e-06 | gate < 8,0e-04 |
| Paridad numérica del motor (SNAP-GGUF) | cosine 1,0000000, rel_l2 0,0000001 | gate >= 0,9998 / < 0,003 |

Resultados de la batería de 94 prompts (presupuesto think de 64 tokens en Basalt):

| Prueba | Resultado |
|---|---|
| `coding_10` (Python) | 8/10 (igual que EXL3 3,16 bpw) |
| `tool_16` (strict function/tool calling) | 16/16 nombres · 14/16 args estrictos |
| `ifeval_json_6` (formato/JSON) | 5/6 |
| `hermes_eng_10` + degeneración | 10/10 paradas limpias, 0/94 bucles de 8-gramas |
| Evaluación 48 preguntas × 3 semillas (3,15 bpw Strata vs Spark 3,16 bpw EXL3) | 137/144 (95,1%) ambos checkpoints |

Los números de calibración y paridad están en `qualification.json`. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 24,83 GiB para el archivo GGUF principal; paquete completo de 26,7 GB. Diseñado para nodos Snapdragon con 30,7 GiB de RAM residente y acceso `O_DIRECT`.
- Hardware objetivo: ARMv8.6 Oryon (Qualcomm Snapdragon) con extensión `I8MM` (`USMMLA` + `USDOT`).
- GPU recomendadas: este paquete SNAP-GGUF está específicamente compilado para ARM64 Linux (`-march=armv8.6-a+i8mm+dotprod`). Para CUDA/Hopper/Blackwell existe la variante HyperFlare (`b12x`); para AMD Radeon/Linux y CUDA, la variante Strata; para AMD Strix Halo `gfx1151`, Crucible; para GPU única con offload MoE a CPU, Basalt. Para PyTorch/CUDA de referencia, la versión canónica.
- Cabe en consumer GPU: no en GPU consumer convencionales para esta variante concreta; la distribución de 95B parámetros a 1,90 bpw (24,83 GiB) requiere 30,7 GiB de RAM, lo que excluye GPUs de 16/24 GB en una sola pieza. Las variantes Basalt y Strata están orientadas a offload parcial.
- Opciones de despliegue: `llama-server` y `llama-perplexity` incluidos en el repo (ARM64 Linux), más el parche `ggml_fitq2_arm_i8mm` para `ggml-cpu`; librería `fitq2`.
- Latencia y throughput: no disponible de forma agregada; la aceptación MTP reportada es 54,40% (2,088 tok/round) con profundidad 2, aunque esta cabeza MTP está omitida en el build SNAP-GGUF.

## Comparativa con modelos similares

| Modelo | Parametros tot./act. | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-SNAP-GGUF (este) | 95B / 7B | no disponible | Mediana KLD 0,025721; PPL 1,76736; coding 8/10 | no disponible | Hugging Face: abliter8-ai |
| Mistral5-Nemochonk-Nano-FITQ2-3.15bpw (canónica) | 95B / 7B | no disponible | Mejor calidad (3,15 bpw), orientada a CUDA/PyTorch | no disponible | Hugging Face: abliter8-ai |
| Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-BASALT | 95B / 7B | no disponible | Mismo 1,90 bpw con offload CPU de MoE para GPU única | no disponible | Hugging Face: abliter8-ai |
| Control 1.94 bpw EXL3 (referencia de la model card) | 95B / 7B | no disponible | Mediana KLD 0,037761; PPL 1,83986 | no disponible | no disponible |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 7B | no disponible | PPL 1,54897 (MXFP4/BF16) | no disponible | Hugging Face: mistralai |

## Limitaciones y advertencias

- La licencia no está especificada en los metadatos ni en la model card, por lo que no se puede confirmar el uso comercial; debe verificarse contra la licencia del modelo base.
- Este build SNAP-GGUF es solo texto: omite el tower de visión Pixtral y la cabeza MTP `s125`; no soporta entradas multimodales ni decodificación especulativa en este paquete.
- La verificación se ha limitado a paridad numérica emulada con `qemu-aarch64-static -cpu max`; la ejecución end-to-end en un nodo físico Snapdragon Oryon está pendiente, por lo que el rendimiento real en hardware no está confirmado.
- La cuantización a 1,90 bpw introduce degradación medible respecto a la referencia MXFP4/BF16: PPL 1,76736 frente a 1,54897, mediana KLD 0,025721 nats/tok y media KLD 0,133071 nats/tok. Aunque mejora un 31,9% la mediana de KLD y un 19,6% la media frente al control 1,94 bpw EXL3, el error respecto al modelo base no es despreciable.
- La model card reconoce un LoRA de abliteración de rango 3, lo que implica modificación deliberada del comportamiento de rechazo del modelo base; el contenido generado no refleja las salvaguardas del modelo original y requiere moderación adicional en producción.
- El paquete está compilado para ARM64 Linux con `i8mm` y `dotprod`; no es portable a x86_64 ni a GPUs CUDA sin usar las variantes Basalt, Strata, HyperFlare, Crucible o la canónica.
- No hay datos de idiomas soportados ni de contexto máximo más allá del modelo base; el contexto real disponible no está documentado.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad ni tasas de alucinación en la información disponible.
- Los benchmarks publicados están medidos sobre una batería interna de 94 prompts y están orientados a paridad numérica; no constituyen una evaluación de capacidades generales comparable a MMLU o HumanEval.
- Tamaño de descargas y likes del repo a la fecha de la ficha: 0 y 0, lo que sugiere una publicación reciente (creada el 2026-12-24) sin validación comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-SNAP-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante canónica 3,15 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw
- Variante canónica 1,90 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw
- Variante Basalt 3,15 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-BASALT
- Variante Basalt 1,90 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-BASALT
- Variante Strata 3,15 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-STRATA
- Variante Strata 1,90 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-STRATA
- Variante HyperFlare 3,15 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-FLARE
- Variante HyperFlare 1,90 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-FLARE
- Variante Crucible 3,15 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-CRUCIBLE
- Variante Crucible 1,90 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-CRUCIBLE
- Resultados de búsqueda web: el único resultado devuelto es una entrada de Wikipedia en ruso no relacionada con el modelo (https://ru.wikipedia.org/wiki/Заглавная_страница); no se han encontrado papers, blogs, repos ni demos adicionales sobre este modelo en la búsqueda.
