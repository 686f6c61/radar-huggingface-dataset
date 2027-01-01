# Grawnch/Hy4.1-Flash-3.51bpw-Weave

## Resumen

Hy4.1-Flash-3.51bpw-Weave es un checkpoint multimodal cuantizado de `tencent/Hy4.1-flash` publicado por Grawnch bajo el runtime propietario `weave-runtime` (`WV-v8.2`, Dual-Slab Slip-Knot). El modelo base es un transformer de 220 000 millones de parametros, 42 capas, con atencion `Gated-MLA`/`DSA`, mezcla de expertos latente (`Latent-MoE`), torre de vision `SigLIP2-SO400M` de 27 capas y un borrador especulativo nativo `DFly2.1` de 5 capas con ventana `W=7`. La publicacion cuantiza el checkpoint a 3,51 bits por peso (bpw) efectivos, lo que reduce la huella de disco a 102,82 GiB y permite residencia completa en GPU de 96 GB.

La relevancia practica esta en la escalabilidad elastica de VRAM: el mismo checkpoint puede servirse con presupuestos de 96, 64, 48, 32, 24, 8 y 4 GB mediante el flag `--vram-budget-gb` de `wv-serve`, combinando residencia total de la "Slab A" mas la espina `SWZ8_G32`, cache `Peer-SLRU` de expertos calientes y streaming asincrono de doble tuberia. Es un caso atipico dentro del ecosistema abierto: no emplea GGUF ni los formatos habituales de llama.cpp, sino un formato de pesos propio y binarios especificos del autor.

No se dispone de informacion sobre idiomas soportados ni sobre parametros activos del modelo base en la documentacion proporcionada. La licencia figura como `other` y no se detallan sus terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso/MoE hibrido: 42 capas `iHC` con `Gated-MLA`/`DSA`, `Latent-MoE` en `L01..L41`, torre de vision `SigLIP2-SO400M` (27 capas) y borrador especulativo `DFly2.1` (5 capas, `W=7`) |
| Parametros totales | 220 000 millones (modelo base `tencent/Hy4.1-flash`); el recuento de parametros del checkpoint cuantizado no esta verificado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `WV-v8.2` Dual-Slab Slip-Knot a 3,5124 bpw (Slab A `1b50` a 1,5124 bpw + Slab B `2b00` a 2,0000 bpw), espina `SWZ8_G32` a 8,5 bpw, `BF16` sin perdida en mixers `iHC`, normas y routers, `Q4_G32` en las tablas Engram; paridad declarada con 2,25 bpw en presupuesto de 48 GB |
| Idiomas soportados | no disponible |
| Licencia | `other` (terminos no detallados en la informacion disponible) |
| Formato de pesos | `safetensors` (runtime `weave-runtime`, no compatible con GGUF) |

Otros datos del repositorio: tamano del repo de 110,4 GB, huella de disco del checkpoint de 102,82 GiB, residencia GPU completa de aproximadamente 67,5 GiB en regimen A+B. Incluye `vision_tower.safetensors`, `dfly2_drafter.safetensors`, `slipknot_cinch_gate.safetensors`, `engram_L{01,11,21,31}.safetensors` y `processor_config.json`.

## Arquitectura y entrenamiento

El backbone combina atencion `Gated-MLA`/`DSA` con un `Latent-MoE` de 42 bloques (`L01..L41`), mixers `iHC` de cuatro flujos en `BF16` sin cuantizar y una capa densa MLP en `L00`. La cuantizacion se basa en una representacion trellis Dual-Slab: la Slab A (`1b50`, 1,5124 bpw) transporta el codigo base y todas las escalas de grupo `G256`, mientras que la Slab B (`2b00`) anade un residuo sin escalas propias (reutiliza las de Slab A, `slab_b_zero_byte_scale: true`) que se refina de forma conjunta mediante destilacion STE con escalado de cuenca en ronda `R1`. El encoder de expertos usa `QTIP-V3` con `V3_FROB_G256` y `cb_mode=2`.

La capa de routing introduce "Slip-Knot Cinch Routing": los expertos de cola del Top-16 pueden reducirse dinamicamente a la Slab A (1,51 bpw) mientras los dominantes permanecen en 3,51 bpw, controlado con `--slipknot-tau`, `--slipknot-delta-b` y `--slipknot-elastic`. La tabla de compuertas `slipknot_cinch_gate.safetensors` (aproximadamente 246,3 KiB para los 41 bloques MoE) va incluida. Ademas, el checkpoint incorpora tablas de busqueda N-grama "Engram" de 4 capas (`Q4_G32`, 33,19 GiB) que se sirven por offload a host/NVMe con `wv_core_table_offload` sin ocupar VRAM, y un upgrade opcional a `FP8_ROW` sin perdida (60,24 GiB) disponible en otro repositorio. No hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `image-text-to-text`, etiquetas `conversational`).
- Comprension de imagen y texto con paridad VQA mediante la torre `SigLIP2-SO400M` de 27 capas y `3D MRoPE`; no se elimina la vision en la cuantizacion.
- Decodificacion especulativa nativa con el borrador `DFly2.1` (`W=7`), activada sin flags via `wv_core_spec` y con paridad codiciosa declarada de cero deriva.
- Enrutado dinamico de expertos (cinch) para degradar selectivamente el coste computacional.
- Modo de bajo presupuesto de VRAM con streaming de capas/expertos y cache `Peer-SLRU`.
- Capacidades multilingues: no disponible.
- Soporte explicito de tool calling, function calling o agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento o thinking: no disponible.

## Casos de uso

- Despliegue de VQA sobre imagenes en servidores de 96 GB: el modelo cabe entero en una `RTX PRO 6000 Blackwell` o `H100` con aproximadamente 67,5 GiB de VRAM, manteniendo 3,51 bpw y decodificacion especulativa para latencia reducida en preguntas y respuestas sobre documentos o capturas.
- Servicio en GPUs de 48 GB (L40S, RTX 6000 Ada): con `--vram-budget-gb 48` se opera en 45,7 GiB de VRAM con Slab A y espina residentes y una cache de expertos calientes, util para entornos de produccion con limite de memoria por instancia.
- Inferencia en estaciones de trabajo con 2x V100 32 GB (`sm_70`): el soporte Volta con `m8n8k4` y el tensor paralelo `--tp 2` permiten reutilizar hardware antiguo con 30,5 GiB por GPU, un caso frecuente en clusters academicos.
- Prototipado multimodal en una unica RTX 5090 de 32 GB o RTX 4090 de 24 GB: el modo streaming con `Dual-Pipe` y cache `Peer-SLRU` permite probar el modelo sin adquirir hardware de datacenter, a costa de latencia.
- Evaluacion de tecnicas de cuantizacion en investigacion: las tablas Pareto de KLD frente a `--slipknot-tau` hacen de este checkpoint una referencia reproducible para estudiar el compromiso entre bits por peso y deriva distribucional en MoE.
- Pruebas de despliegue en entornos Windows: las tablas Engram se sirven con offload a host respetando el limite del 47 % de pinning de memoria de `WDDM`, lo que facilita ejecuciones en escritorios sin agotar RAM.
- Experimentacion con decodificacion especulativa: el borrador `DFly2.1` integrado permite medir aceleraciones de generacion sin entrenar un modelo drafter propio.

## Benchmarks y rendimiento

Evaluacion ciega en 10 dominios con umbral estatico de cinch (`--slipknot-tau`):

| `--slipknot-tau` | Slab B activa | KLD ALL-10 | KLD CORE-4 | KLD OOD-6 | p95 ALL-10 | Top-1 match | Diferencia frente a 2,25bpw-Weave (0,32125) |
|---|---|---|---|---|---|---|---|
| 0,0000 | 100,0 % | 0,23881 | 0,25099 | 0,23069 | 1,0086 | 85,52 % | -0,08244 |
| 0,3827 | 56,4 % | 0,27587 | 0,29251 | 0,26477 | 1,2063 | 84,55 % | -0,04538 |
| 0,7383 | 17,6 % | 0,41724 | 0,44091 | 0,40146 | 1,9352 | 80,73 % | +0,09599 |
| 1,0100 | 0,0 % | 0,70577 | 0,73234 | 0,68806 | 3,3653 | 74,0 % (cifra truncada en la model card) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las metricas anteriores son de divergencia de distribucion (KLD) y coincidencia Top-1 frente a la salida de referencia, no de exactitud en tareas.

## Requisitos de hardware

- VRAM completa para fidelidad 3,51 bpw (`tau = 0.0`): aproximadamente 67,5 GiB, es decir, GPUs de 80-96 GB (H100, A100-80, RTX PRO 6000 Blackwell).
- Presupuesto de 48 GB (`--vram-budget-gb 48`): 45,7 GiB de VRAM, comparable a 2,25 bpw, en RTX 6000 Ada, L40S o A6000.
- 2x V100 32 GB con `--tp 2` o `--pp 2`: aproximadamente 30,5 GiB por GPU, con cache agregada de expertos calientes de unos 26 GiB.
- 32 GB (RTX 5090 o una V100 32 GB): aproximadamente 29,8 GiB con ventana `Peer-SLRU` y DMA asincrono.
- 24 GB (RTX 4090, RTX 3090): aproximadamente 21,8 GiB en las mismas condiciones.
- 8 GB: aproximadamente 6,8 GiB con streaming de capas/expertos y cinching elastico.
- 4 GB: aproximadamente 3,4 GiB en modo minimo con las tablas Engram en host/NVMe.
- Los modelos base de 220 000 millones de parametros no caben en GPU de consumo sin los modos de streaming descritos; la calidad de salida en 8 GB o 4 GB no esta cuantificada en la informacion disponible.
- Despliegue: exclusivamente mediante `wv-serve` de `Grawnch/wv-runtime-binaries`; no se menciona soporte para vLLM, llama.cpp, Ollama, TGI ni otros motores.
- Latencia y throughput: no disponible; solo se indica que el borrador especulativo reduce el coste de decodificacion, sin cifras publicadas.
- Capas Engram: offload a host/NVMe con 0,00 GiB de VRAM; upgrade opcional a `FP8_ROW` sin perdida con aproximadamente 27,05 GiB adicionales de SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Motor | Licencia |
|---|---|---|---|---|---|
| Hy4.1-Flash-3.51bpw-Weave (este) | 220 000 M (base); activos no disponibles | no disponible | 3,51 bpw Dual-Slab + espina 8,5 bpw | `wv-serve` (propietario) | `other` |
| Hy4.1-Flash-2.25bpw-Weave | 220 000 M (base); activos no disponibles | no disponible | 2,25 bpw | `wv-serve` (propietario) | `other` |
| `tencent/Hy4.1-flash` (base) | 220 000 M | no disponible | BF16 (presumible, no confirmado) | no disponible | no disponible |

Frente a `2.25bpw-Weave`, este checkpoint obtiene una KLD ALL-10 menor (0,23881 frente a 0,32125) con `tau = 0.0`, y empata en 45,7 GiB de VRAM en el regimen de 48 GB, segun las cifras de la model card. No se han facilitado comparaciones cuantitativas con otros modelos multimodales de la misma categoria.

## Limitaciones y advertencias

- Licencia `other` sin terminos visibles: no se puede confirmar el uso comercial; es imprescindible consultar el texto de licencia del repositorio y del modelo base antes de cualquier despliegue productivo.
- Dependencia total de un runtime propietario (`weave-runtime` / `wv-serve`) con binarios externos; no hay portabilidad a los ecosistemas estandar (llama.cpp, vLLM, TGI).
- El formato de pesos es `safetensors` pero el checkpoint no es cargable por librerias convencionales; la interoperabilidad es minima.
- Las tablas Engram dependen de offload a host/NVMe: con almacenamiento lento o RAM limitada en Windows (limite WDDM del 47 %) la latencia puede degradarse de forma notable.
- Compatibilidad de hardware supeditada a `sm70` y `sm120` segun las etiquetas y a CUDA 12.8 en `wv-serve v2.0.6+`.
- El umbral de cinch alto degrada rapidamente la fidelidad: con `tau = 0.7383` la KLD ALL-10 pasa de 0,23881 a 0,41724 y el p95 de 1,0086 a 1,9352.
- No hay datos publicados sobre sesgos, alucinacion, idiomas soportados ni longitud de contexto; la evaluacion se limita a metricas de divergencia y coincidencia Top-1, sin benchmarks de tarea.
- El repositorio tiene 21 descargas y 1 like en el momento de la consulta: no existe evidencia de uso o validacion independiente.
- El recuento de parametros del checkpoint cuantizado no esta verificado; no se deben derivar estimaciones de VRAM a partir de el.
- La vision depende de que se mantenga el archivo `vision_tower.safetensors` y la configuracion del procesador; sin ellos el modelo degrada a solo texto.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Hy4.1-Flash-3.51bpw-Weave
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Binarios del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries
- Upgrade Engram FP8 sin perdida: https://huggingface.co/Grawnch/Hy4.1-Flash-Engram-FP8-Lossless
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
