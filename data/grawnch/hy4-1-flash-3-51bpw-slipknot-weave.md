# Grawnch/Hy4.1-Flash-3.51bpw-SlipKnot-Weave

## Resumen

Hy4.1-Flash-3.51bpw-SlipKnot-Weave es un checkpoint multimodal cuantizado del modelo base tencent/Hy4.1-flash (220B parametros, 42 capas) publicado por el autor Grawnch. Emplea el formato propietario Weave WV-v8.2 con una arquitectura de "Dual-Slab Slip-Knot" que separa los expertos enrutados en dos planos: un Slab A base de 1,5124 bpw y un Slab B residual de 2,0000 bpw sin escalas de grupo propias, alcanzando 3,5124 bpw combinados.

El modelo integra arquitectura Latent-MoE con atencion Gated-MLA/DSA, un codificador de vision SigLIP2-SO400M de 27 capas, tablas Engram Q4_G32 de 4 capas y un borrador especulativo nativo DFly2.1 de 5 capas con W=7. Su proposito es permitir la ejecucion de un modelo de 220B parametros en GPUs consumer mediante escalado elastico de VRAM (desde 4 GB hasta 96 GB) y enrutado Cinch por experto.

Es relevante porque demuestra una tecnica de cuantizacion por planos que segun las mediciones del autor supera en fidelidad (KLD 0,23809 frente a 0,32125) a una cuantizacion monolitica de 2,25 bpw en el mismo presupuesto de VRAM, combinada con decodificacion especulativa nativa y offload de tablas Engram con 0 GB de VRAM en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Latent-MoE con atencion Gated-MLA/DSA, 42 capas, mixers iHC de 4 flujos en BF16; vision SigLIP2-SO400M ViT de 27 capas; borrador especulativo DFly2.1 de 5 capas (W=7) |
| Parametros totales | 220B (segun model card del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Dual-Slab Slip-Knot 3,5124 bpw (Slab A 1,5124 bpw + Slab B 2,0000 bpw); Spine SWZ8_G32 a 8,5 bpw; Engram Q4_G32; opcion FP8_ROW en el repo Grawnch/Hy4.1-Flash-Engram-FP8-Lossless |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (libreria weave-runtime); repo de 110,4 GB, huella en disco del checkpoint 102,82 GiB |

## Arquitectura y entrenamiento

El checkpoint parte de tencent/Hy4.1-flash y reemplaza los expertos enrutados de las capas L01 a L41 por un esquema QTIP-V3 (V3_FROB_G256, cb_mode=2) en dos planos. El Slab A (1,5124 bpw) es una retícula base evaluada siempre que porta todas las escalas de grupo G256; el Slab B (+2,0000 bpw) es una carga residual sin escalas propias que reutiliza las del Slab A, refinado conjuntamente mediante destilacion STE con escalado de cuenca en ronda R1. Las proyecciones de atencion Gated-MLA/DSA de las 42 capas, el MLP denso de L00, las proyecciones compartidas y expertos compartidos del Latent-MoE, el lm_head, el ViT SigLIP2 completo y el borrador DFly2.1 se mantienen en SWZ8_G32 a 8,5 bpw; los mixers iHC, normas y routers MoE permanecen en BF16 sin perdida.

El enrutado Cinch por experto (parametros --slipknot-tau, --slipknot-delta-b y --slipknot-elastic) comprime dinamicamente los expertos Top-16 de menor peso al Slab A mientras los dominantes permanecen en 3,51 bpw, incluyendo una puerta Cinch empaquetada (slipknot_cinch_gate.safetensors, 246,3 KiB, 41 bloques MoE). Las tablas Engram Q4_G32 (engram_L01, L11, L21, L31; 33,19 GiB) se sirven mediante wv_core_table_offload con 0,00 GiB de VRAM en GPU, respetando el limite WDDM del 47 % en Windows; existe una actualizacion opcional lossless FP8_ROW de 60,24 GiB. El borrador DFly2.1 se activa sin flags mediante wv_core_spec con paridad greedy sin deriva. No se detalla en la informacion disponible la composicion del dataset de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline image-text-to-text).
- Procesamiento de imagen y texto combinados: el ViT SigLIP2-SO400M de 27 capas y el proyector estan cuantizados a 8,5 bpw con paridad VQA image-text mediante 3D MRoPE.
- Razonamiento multimodal: las tablas Engram cuatricapa N-gram y el Latent-MoE de 42 capas sustentan la inferencia generalista.
- Decodificacion especulativa nativa con DFly2.1 (W=7) para acelerar la generacion sin perdida de fidelidad en modo greedy.
- Escalado elastico de VRAM en un solo checkpoint para GPUs de 96, 48, 32, 24, 8 y 4 GB.
- Enrutado Cinch dinamico por experto ajustable en vivo mediante --slipknot-delta-b.
- Soporte de streaming por capa y experto con Doble Tuberia (Dual-Pipe) de DMA asincrona para el modo de VRAM reducida.
- Carga de tablas Engram desde host o NVMe sin consumo de VRAM en GPU.
- No se documentan en la informacion disponible capacidades de tool calling, function calling ni idiomas soportados.

## Casos de uso

- Inferencia multimodal VQA en produccion con presupuesto de VRAM ajustado: el checkpoint permite ejecutar un modelo de 220B en GPUs de 24 o 32 GB usando la ventana Peer-SLRU de Slab A/B con el Spine completo residente, manteniendo la calidad del analisis de imagenes con texto gracias al ViT SigLIP2 completo.
- Servicio conversacional con imagen en GPU de 48 GB: con --vram-budget-gb 48 el Slab A y el Spine caben residen en 45,7 GiB y los expertos calientes de Slab B se mantienen en cache Peer-SLRU, adecuado para despliegues en L40S o A6000.
- Despliegue de alta fidelidad en H100 o RTX PRO 6000: la configuracion por defecto con ~67,5 GiB en VRAM activa el 3,51 bpw completo y es apropiada para evaluacion de investigacion y generacion de referencia sin cinching de expertos.
- Aceleracion de generacion en servidores con --slipknot-tau: ajustar el umbral permite reducir el ancho de banda de HBM y PCIe manteniendo el KLD controlado (por ejemplo, 0,27602 con tau=0,3827), util en pipelines batch con restriccion de latencia.
- Pruebas de decodificacion especulativa sin codigo adicional: el borrador DFly2.1 se activa por defecto y sirve para medir el speedup de la decodificacion con paridad greedy en entornos de validacion.
- Ejecucion en portatiles o equipos de escritorio con 8 o 4 GB de VRAM: el streaming Doble Tuberia por capa y experto permite hacer prototipado local del modelo multimodal aunque con throughput reducido.
- Investigacion sobre cuantizacion por planos: la comparacion medida entre el Dual-Slab (3,51 bpw, KLD 0,23809) y un Weave monolitico de 2,25 bpw (KLD 0,32125) con igual presupuesto de VRAM es un punto de partida empirico para estudiar destilacion STE con escalas compartidas.

## Benchmarks y rendimiento

Resultados medidos en evaluacion ciega de 10 dominios frente a 2,25bpw-Weave (model card del autor):

| --slipknot-tau | Active Slab B | ALL-10 KLD | CORE-4 KLD | OOD-6 KLD | ALL-10 p95 | Top-1 Match | vs 2,25bpw-Weave (0,32125) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0,0000 | — | 0,23809 | 0,25098 | 0,22950 | 1,0099 | 85,58 % | -0,08316 |
| 0,3827 | — | 0,27602 | 0,29177 | 0,26552 | 1,2111 | 84,45 % | -0,04523 |
| 0,7383 | — | 0,41765 | 0,44133 | 0,40186 | 1,9349 | 80,71 % | +0,09640 |
| 1,0100 | — | 0,70577 | 0,73234 | 0,68806 | 3,3653 | 74,35 % | +0,38452 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada por configuracion de wv-serve, segun la model card:
  - 96 GB (RTX PRO 6000, H100, A100-80): ~67,5 GiB, residencia completa Slab A + Slab B (3,51 bpw, tau=0,0) + Spine SWZ8_G32 + DFly2.1.
  - 48 GB (RTX 6000 Ada, L40S, A6000): 45,7 GiB Iso-VRAM con --vram-budget-gb 48, Slab A y Spine residentes completos y cache Peer-SLRU para expertos calientes de Slab B.
  - 32 GB (RTX 5090): ~29,8 GiB con --vram-budget-gb 32.
  - 24 GB (RTX 4090, RTX 3090): ~21,8 GiB con --vram-budget-gb 24.
  - 8 GB (escritorio o portatil): ~6,8 GiB con --vram-budget-gb 8 y streaming Doble Tuberia.
  - 4 GB (GPU de entrada o borde): ~3,4 GiB con --vram-budget-gb 4 y tablas Engram en NVMe u host.
- Cabe en GPU consumer de 24, 32 y 8 GB con las opciones indicadas; la etiqueta sm120 sugiere compatibilidad con GPU Blackwell, y las tablas Engram admiten offload a host respetando el limite WDDM del 47 % en Windows.
- Opciones de despliegue: servidor wv-serve de Grawnch/wv-runtime-binaries, con libreria weave-runtime para los pesos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-Flash-3.51bpw-SlipKnot-Weave | 220B (total) | no disponible | ALL-10 KLD 0,23809 (10 dominios, autor) | other | Hugging Face, 0 descargas |
| 2.25bpw-Weave (variante del mismo base) | 220B (total) | no disponible | ALL-10 KLD 0,32125 (10 dominios, autor) | other | no disponible como enlace |
| tencent/Hy4.1-flash (base) | 220B | no disponible | no disponible en esta informacion | no disponible | Hugging Face (modelo base declarado) |
| Grawnch/Hy4.1-Flash-Engram-FP8-Lossless | sobre el mismo base | no disponible | 0,0-ULP BF16-lossless en tablas Engram | no disponible | Hugging Face |

## Limitaciones y advertencias

- Licencia "other": las condiciones de uso comercial no se explicitan en la informacion disponible y deben revisarse antes de produccion.
- Los idiomas soportados no estan declarados, por lo que no se puede garantizar cobertura multilingue.
- El modelo depende del runtime propietario weave-runtime y del servidor wv-serve (Grawnch/wv-runtime-binaries); no se indica compatibilidad con herramientas estandar como vLLM, llama.cpp, Ollama o TGI.
- El repo ocupa 110,4 GB y el checkpoint 102,82 GiB en disco, con 33,19 GiB adicionales en tablas Engram; la actualizacion opcional FP8_ROW requiere 60,24 GiB extra en SSD.
- El recuento de parametros esta sin verificar segun indicaciones del autor de la ficha; no debe inferirse tamano de pesos ni VRAM a partir de el.
- El enrutado Cinch introduce deriva medible de calidad al degradar expertos: con tau=0,7383 el KLD pasa a 0,41765 y con tau=1,0100 a 0,70577, peor que el 2,25bpw-Weave en el mismo presupuesto.
- El borrador especulativo DFly2.1 solo garantiza paridad greedy; en muestreo no se documenta comportamiento.
- Con 0 descargas y 0 likes y creado el 2026-12-30, no existe evidencia comunitaria de validacion; el checkpoint debe tratarse como reciente y sin contrastar de forma independiente.
- No hay datos de sesgos ni de tasas de alucinacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Hy4.1-Flash-3.51bpw-SlipKnot-Weave
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Tablas Engram FP8 lossless opcionales: https://huggingface.co/Grawnch/Hy4.1-Flash-Engram-FP8-Lossless
- Binarios del runtime: Grawnch/wv-runtime-binaries (referencia en la model card, sin URL completa en la informacion disponible)
