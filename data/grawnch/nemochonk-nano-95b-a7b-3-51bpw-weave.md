# Grawnch/NemoChonk-Nano-95B-A7B-3.51bpw-Weave

## Resumen
NemoChonk-Nano-95B-A7B-3.51bpw-Weave es una cuantizacion multimodal y elastically offloadable del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano), publicada por el usuario Grawnch. Se trata de una arquitectura hibrida MoE de 95 B de parametros totales y 7 B activos, con 512 expertos, atencion Sparse MQA, mecanismo Gated DeltaProduct y residual ancho. El pack cuantizado pesa 96 GB en repositorio y aplica una compresion "Weave WV-v8.2 Dual-Slab Slip-Knot" con 3,51 bits por peso (bpw) medios en los expertos enrutados, manteniendo una espina dorsal universal SWZ8 a 8,5 bpw y un modulo de vision tambien en SWZ8.

La propuesta tecnica diferencial es la elasticidad de precision por token mediante una compuerta aprendida ("Cinch Gate" de 168 KB) que permite operar entre 1,51 bpw efectivos (solo Slab-A en memoria) y 3,51 bpw completos (Slab-A + Slab-B), adaptandose a GPUs desde 8 GB hasta 96 GB. Incluye tres borradores de decodificacion especulativa empaquetados: MTP de una capa, IsoWreath-Parallel v2 con LiteTree-6 y DFlash2 SWZ4.

Es relevante ahora porque demuestra que un MoE de 95 B con capacidad multimodal y contexto de trabajo puede servirse con calidad cercana a BF16 (KLD de 0,034 frente a BF16 en 10 dominios) en hardware de consumo, abriendo la evaluacion de modelos de escala frontier a desarrolladores con RTX 4090 o GPUs Blackwell sm_120.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaProduct + Sparse MQA + Shortcut MoE de 512 expertos + Wide Residual, con torre de vision multimodal |
| Parametros totales | 95 B |
| Parametros activos | 7 B (MoE) |
| Longitud de contexto | No disponible (no consta en la informacion proporcionada) |
| Tipos de cuantizacion | Weave WV-v8.2 Dual-Slab Slip-Knot: QTIP-V3 1b50 (Slab A) + 2b00 (Slab B) = 3,5124 bpw medios en MoE; espina dorsal SWZ8_G32 Cholesky-GPTQ a 8,5 bpw; torre de vision SWZ8_G32; borrador DFlash2 en SWZ4; operacion elastica configurable por tau |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | safetensors (slipknot_cinch_gate.safetensors, vision_tower.safetensors, mtp_layer_00.safetensors, isowreath_par/, dflash2/); repositorio de 96 GB |

## Arquitectura y entrenamiento
El modelo base es un MoE hibrido que combina Gated DeltaProduct (recuencia lineal), atencion Sparse MQA y 512 expertos con enrutamiento Shortcut, mas una rama residual ancha. De los 95 B totales se activan 7 B por token. La version publicada es una cuantizacion post-entrenamiento: los expertos enrutados se comprimen con QTIP-V3 en dos "slabs" (A a 1,50 bits por peso y B a 2,00 bits por peso, sin overhead en las escalas de Slab B) y la columna vertebral se mantiene en SWZ8_G32 (Cholesky-GPTQ, 8,5 bpw) para conservar fidelidad numerica en atenciones, embeddings y capas sensibles. La torre de vision se conserva integra en SWZ8_G32 para no degradar el pipeline image-text-to-text.

La innovacion principal es la compuerta aprendida "Cinch Gate" de 168 KB, entrenada para decidir por token cuanto de Slab-B se carga, permitiendo cuatro regimenes operativos: R1 completo (tau=0,0, 100 % de Slab-B, KLD 0,03417 en ALL-10), Balanced (tau=0,3827, 52,5 % de Slab-B, KLD 0,04921), Turbo Offload (tau=0,7383, 20,7 % de Slab-B, KLD 0,08386) y Pure Slab-A Floor (tau=1,01, 0 % de Slab-B, KLD 0,27094). Ademas, se empaquetan tres mecanismos de decodificacion especulativa (MTP de 1 capa, IsoWreath-Parallel v2 con LiteTree-6, DFlash2 SWZ4) para acelerar la generacion sin reentrenar el modelo base. No consta en la informacion disponible el detalle del dataset de entrenamiento original ni si hubo RLHF o DPO sobre el modelo base.

## Capacidades
- Generacion de texto autoregresiva en 12 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi).
- Razonamiento multi-paso y generacion de codigo con arquitectura MoE de 7 B activos, adecuado para tareas de analisis y sintesis.
- Capacidad multimodal image-text-to-text gracias a la torre de vision SWZ8_G32 integrada en el repositorio.
- Cuantizacion elastica por token mediante la compuerta Cinch Gate, que permite ajustar la precision efectiva segun VRAM disponible sin recompilar.
- Decodificacion especulativa integrada mediante tres borradores (MTP 1L, IsoWreath-Parallel v2 + LiteTree-6, DFlash2 SWZ4), que aceleran la generacion sin cambiar la distribucion de salida del modelo principal.
- Compatibilidad CUDA amplia (sm_60 a sm_120a) mas CPU y Vulkan, lo que permite servir el mismo checkpoint en GPUs Pascal, Volta, Turing, Ampere, Ada, Hopper y Blackwell.
- Servido directo con el binario wv-serve v2.0.5+, que autodetecta topologia, cache GPU y borrador especulativo.
- Soporte implicito de tool calling / function calling como capacidad heredada de Mistral 5 Nano, aunque no se documenta explicitamente en la model card.
- Capacidad agentica y de razonamiento multi-paso heredada del modelo base (no documentada con detalle).

## Casos de uso
- Servido de un modelo frontier en RTX 4090 (24 GB): con tau en modo Balanced o Turbo Offload, Slab-B se descarga por PCIe y solo se mantienen en VRAM las capas activas, permitiendo servir un 95 B MoE con calidad casi-BF16 en una GPU de consumo.
- Asistente multimodal de atencion al cliente: el pipeline image-text-to-text permite procesar capturas, facturas o fotos junto con texto, y la cuantizacion elastica mantiene la latencia bajo control en picos de concurrencia.
- Programacion asistida en pipelines CI/CD: los 7 B activos y los 12 idiomas lo hacen util para revisar PRs, generar tests y traducir comentarios de codigo en repositorios multilingues, ejecutando localmente en Ampere o Hopper.
- Despliegue en clúster heterogeneo: la espina dorsal SWZ8_G32 compatible con sm_60..sm_120a permite servir el mismo checkpoint en flotas con mezcla de A100, H100, L40S y RTX 6000 Ada sin reconvertir.
- Evaluacion de investigacion sobre cuantizacion: los cuatro regimens operativos documentados (tau=0,0 a tau=1,01) con KLD medido frente a BF16 sirven como referencia reproducible para estudiar el trade-off precision/VRAM en MoEs.
- Procesamiento de documentos multilingues en planta: con soporte para arabe, hindi, chino, japones y coreano ademas de lenguas europeas, es apto para extraccion y resumen de formularios y contratos en organizaciones internacionales.
- Razonamiento multimodal en教育与 investigacion: la torre de vision intacta en SWZ8_G32 permite analisis de figuras cientificas, tablas e imagenes junto a explicaciones en texto, con contexto de codigo en Python.
- Generacion acelerada con borradores especulativos: los tres drafters empaquetados permiten reducir la latencia de generacion en produccion sin reentrenar, activables mediante wv-serve.

## Benchmarks y rendimiento
Los datos disponibles son de fidelidad frente al modelo BF16 en KLD y Top-1/Top-5 sobre 40.920 posiciones y 10 dominios, mas un conjunto OOD-6 multilingue y de codigo poliglota.

| Punto operativo | Tasa activa Slab-B | ALL-10 KLD | Core-4 KLD | OOD-6 KLD | Notas |
|---|---:|---:|---:|---:|---|
| R1 completo 3,51 bpw (tau=0,0) | 100,0 % | 0,03417 (0,0445 wire) | 0,02680 | 0,03909 | 93,95 % Top-1, 99,77 % Top-5, -0,06 % dPPL frente a BF16 |
| Balanced Elastic (tau=0,3827) | 52,5 % | 0,04921 | no disponible | no disponible | Punto por defecto con --slipknot-elastic |
| Turbo Offload (tau=0,7383) | 20,7 % | 0,08386 | no disponible | no disponible | Regimen de offload PCIe de alta velocidad |
| Pure Slab-A Floor (tau=1,01) | 0,0 % | 0,27094 | no disponible | no disponible | Sin trafico de Slab-B, suelo de 1,51 bpw |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 8 GB y 96 GB segun el modo elastico. Pure Slab-A Floor reduce la huella a la mitad aproximada de la cuantizacion completa, mientras que el modo R1 completo requiere espacio para Slab-B (residente en VRAM o en host via PCIe).
- En RTX 4090 (24 GB) es viable en modo Balanced o Turbo Offload, con Slab-B en memoria host y streaming PCIe; en Pure Slab-A Floor cabe sin offload.
- En A100 (40/80 GB), H100 (80 GB), L40S y RTX 6000 Ada funciona en R1 completo con la mayoria de la cuantizacion residente.
- En GPUs Blackwell sm_120 se beneficia del kernel NVFP4 companion (repositorio enlazado), pensado para maximizar rendimiento bruto y caber en 4 GB-16 GB.
- Despliegue: binario wv-serve v2.0.5+ (auto-descubre topologia, cache GPU, cinch gate y borradores MTP/IsoWreath), con soporte CUDA sm_60..sm_120a y rutas CPU/Vulkan. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles de forma numerica; la model card indica que la decodificacion especulativa con los tres borradores acelera la generacion y que el regimen Turbo Offload esta orientado a velocidad con offload PCIe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-3.51bpw-Weave (este) | 95 B totales / 7 B activos | no disponible | KLD 0,03417 ALL-10 frente a BF16 en R1 | mistral-5-ecosystem-open-weight-license | Hugging Face (repositorio 96 GB) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95 B totales / 7 B activos | no disponible | referencia BF16 | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Grawnch/NemoChonk-Nano-95B-A7B-3.51bpw-NVFP4-Weave (companion) | 95 B totales / 7 B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, orientado a Blackwell sm_120 |
| Otros MoEs abiertos de ~90-100 B (p. ej. Mixtral) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La cuantizacion introduce degradacion medible: frente a 0,03417 KLD en R1, el modo Balanced sube a 0,04921 y Pure Slab-A Floor a 0,27094, por lo que no es recomendable usar el suelo de 1,51 bpw en tareas sensibles a fidelidad.
- El repositorio se distribuye como weights cuantizados con licencia "other" referida a la licencia del ecosistema Mistral 5; es necesario revisar LICENSE.md antes de uso comercial y confirmar que el uso derivado cumple las condiciones del modelo base.
- No consta la longitud de contexto soportada en la informacion proporcionada, lo que impide garantizar ventanas largas sin verificacion previa en el modelo base.
- El pipeline es image-text-to-text, pero no se documenta el detalle del preprocesado de imagenes ni la resolucion nativa admitida; conviene validar con datos propios.
- No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) publicados para esta cuantizacion; el KLD frente a BF16 es una medida de fidelidad, no de calidad absoluta.
- El servido depende de wv-serve v2.0.5+ y de kernels CUDA especificos; otros runtimes (vLLM, llama.cpp, TGI) no estan soportados en la documentacion disponible.
- Riesgo de alucinacion y sesgos heredados del modelo base Mistral 5 Nano, no caracterizados en la model card.
- El rendimiento en idiomas no europeos (ar, hi, ja, ko, zh) no esta medido con benchmarks propios; el OOD-6 es multilingue pero no desglosa resultados por idioma.
- El tamaÃ±o del repo (96 GB) implica costes de almacenamiento y de descarga considerables, y la ejecucion con offload PCIe puede degradar la latencia si el enlace no es suficiente.

## Enlaces
- Hugging Face: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-3.51bpw-Weave
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Companion NVFP4: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-3.51bpw-NVFP4-Weave
- Licencia: LICENSE.md en el repositorio del modelo
- Repositorio wv-serve: no disponible como URL en la informacion proporcionada
