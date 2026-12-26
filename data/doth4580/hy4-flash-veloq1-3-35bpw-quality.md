# doth4580/Hy4-flash-VeloQ1-3.35bpw-Quality

## Resumen

Hy4-flash-VeloQ1-3.35bpw-Quality es un pack de cuantizacion de la variante Quality del pipeline VeloQ1, publicado por el usuario doth4580 sobre el modelo base tencent/Hy4-flash (Tencent Hunyuan). El modelo original es un transformer MoE multimodal (image-text-to-text) de 220,3 mil millones de parametros totales —155,5B de backbone, 63,5B de tablas Engram, 0,43B de Vision ViT y 0,85B de decodificador especulativo DFly2— con 11,3B de parametros activos en texto y una ventana de contexto de 1M de tokens.

Este pack comprime el backbone de 313,81 GB en BF16 a 73,72 GiB (79,16 GB) en disco, una reduccion de 3,96x, mediante trellis Asym-TFQ5 (RTAQ + CMPQ + JointQ + GHA) de tasa variable a 3,34 bits por peso en las capas LatentMoE, manteniendo en BF16/FP32 sin cuantizar las proyecciones densas, la atencion MLA con compuerta, los 4 flujos iHC, las proyecciones Engram, el ViT de 27 capas y el decodificador DFly2 de 5 capas.

Es relevante porque permite ejecutar un modelo MoE de 220B con contexto de hasta 320K tokens en hardware de gama estacionaria: una unica NVIDIA DGX Spark (GB10, 128 GiB de memoria unificada) con unos 48 GiB libres para cache KV, o escalar con tensor parallelism TP=2, 4 u 8 en cluster. El pack se publico el 18 de diciembre de 2026 y se actualizo el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (LatentMoE con SwiGLU, atencion MLA con compuerta Gated MLA, 4 flujos iHC, 4 capas Engram, ViT de 27 capas y decodificador especulativo DFly2 de 5 capas) |
| Parametros totales | 220,3B (155,5B backbone + 63,5B Engram + 0,43B ViT + 0,85B DFly2); 8.311.561.126 parametros de pesos completos segun metadatos del Hub |
| Parametros activos | 11,3B (texto) |
| Longitud de contexto | 1M en el modelo base; 327.680 tokens (320K) en la configuracion medida de VeloEngine v0.9.0 |
| Tipos de cuantizacion | VeloQ1: trellis Asym-TFQ5 de tasa variable (L = 16 bitshift) a 3,34 bpw en capas LatentMoE; densas, MLA, iHC, Engram, ViT y DFly2 en BF16/FP32 sin cuantizar; existe una variante Speed de 2,00 bpw con CHALICE-NVFP4 |
| Idiomas soportados | Ingles, chino y codigo (segun la model card); no se indica soporte de espanol |
| Licencia | tencent-hy-license (licencia propia de Tencent Hunyuan, no estandar) |
| Formato de pesos | safetensors (contenedores TFP5 v5 para las 41 capas MoE y tablas PWV5), config custom de VeloEngine |

Otras especificaciones del pack: 42 capas en total (12 capas de MLA dispersa con indexador comprimido y 30 capas de MLA con ventana deslizante SWA-512); 512 expertos LatentMoE con top-16 mas 1 experto compartido; tokenizador nativo de 120.832 tokens; tamano del repositorio de 79,1 GB; 65 descargas y 1 like en el Hub en la fecha de consulta.

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de tipo LatentMoE con SwiGLU en los expertos. La atencion combina dos variantes: 12 capas de MLA dispersa con indexador comprimido (compressed-indexer sparse MLA) y 30 capas de MLA con ventana deslizante de 512 tokens (SWA-512). Ademas incorpora 4 flujos de atencion iHC (inter-head communication), 4 capas de proyecciones Engram que constituyen 63,5B parametros externos, y un decodificador especulativo DFly2 de 5 capas que permite decodificacion especulativa sin reentrenamiento (DWarp) y verificacion sin perdida con Gumbel-Max acoplado para T > 0 segun el algoritmo 2 de Sun et al.

El pack de cuantizacion aplica calibracion hessiana (Hessian-calibrated) sobre las 41 capas MoE (L01 a L41, 1.536 tensores por capa) con los metodos RTAQ, CMPQ, JointQ y GHA, y una tabla de cuantiles gaussianos PWV5 v5 de 2.048 entradas (16 KiB, verificada con XXH64). Segun la model card se obtienen 18,21 dB de W_SNR medio, 23,19 dB de H_SNR medio y un 100,00% de aceptacion JointQ, con cero proyecciones densas cuantizadas. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multimodal (image-text-to-text) con plantilla de chat y modo de razonamiento (plantilla de chat con etiquetas think del modelo base).
- Razonamiento y generacion de codigo, con benchmarks y tasas medidas en tareas de codigo.
- Procesamiento de imagenes mediante Vision ViT de 27 capas (1.024x1.024 procesado en 1,77 s con TP=2 segun la model card).
- Capacidades multilingues en ingles, chino y codigo; no se documenta espanol.
- Decodificacion especulativa con DFly2 de 5 capas (DWarp, arbol de especulacion y empaquetado por lotes) para mayor throughput.
- Enforced JSON schema en el servidor de inferencia de VeloEngine.
- Cache de prefijos, cache de KV perezosa y cache CLOCK de Engram de tamano automatico.
- Concurrencia de 32 carriles y ventana de hasta 320K tokens en el runtime.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede atender peticiones de autocompletado y generacion de codigo con hasta 320K tokens de contexto en VeloEngine, con enforced JSON schema para salidas estructuradas y decodificacion especulativa DFly2 que eleva el throughput medido a 63,5 tok/s (T=0,7, codigo) con TP=2.
- Atencion al cliente multimodal: el modelo acepta imagenes y texto, lo que permite gestionar conversaciones con capturas de pantalla, documentos escaneados o fotos de producto, manteniendo contexto largo de hasta 320K tokens para sesiones extensas.
- Analisis de documentos largos: con ventana de 1M en el modelo base y 320K operativos, es adecuado para resumir o consultar documentacion tecnica, contratos o registros extensos en ingles y chino.
- Agentes y razonamiento multi-paso: la plantilla de chat con etiquetas think y la capacidad de codigo permiten usarlo como backend de agentes que razonan antes de actuar; el runtime soporta 32 peticiones concurrentes.
- Procesamiento de imagen a texto en flujos documentales: extraccion de informacion de imagenes de faxes, formularios o graficos via el ViT de 27 capas; su coste de vision medido (1,77 s por imagen 1.024x1.024 con TP=2) es aceptable para lotes offline.
- Inferencia soberana en hardware unico: despliegue en un solo DGX Spark GB10 con 48+ GiB libres para cache KV, evitando GPU de datacenter y manteniendo los datos en una maquina local.
- Servicio multiusuario en cluster: con TP=2 a TP=8 el modelo escala a 76 tok/s (TP=2, c=8, T=0,7) y reparte la memoria a ~37, ~18,5 y ~9,2 GiB por rank respectivamente.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Los unicos datos de rendimiento medidos son de inferencia en DGX Spark GB10 con VeloEngine v0.9.0, contexto 327.680 y maximo de salida 65.536:

| Metrica | TP=1 (1x GB10) | TP=2 (2x GB10) |
|---|---|---|
| Throughput T=0,0 | 24,4 tok/s | 45,9 tok/s |
| Throughput T=0,7 (codigo) | 36,1–39,1 tok/s | 63,5 tok/s |
| Concurrencia c=2 | 35,9 tok/s | 60,1 tok/s |
| Concurrencia c=4 | 42,3 tok/s | 70,5 tok/s |
| Concurrencia c=8 | 45,9 tok/s | 76,0 tok/s |
| Vision ViT 1024x1024 | no disponible | 1,77 s |

Fidelidad de cuantizacion declarada por el autor: 18,21 dB W_SNR medio, 23,19 dB H_SNR medio, 100,00% de aceptacion JointQ y 0 proyecciones densas cuantizadas.

## Requisitos de hardware

- VRAM o memoria unificada para inferencia: 73,72 GiB (79,16 GB) de backbone cuantizado en disco; en TP=1 necesita aproximadamente 128 GiB de memoria coherente (GB10), dejando ~48+ GiB para cache KV a 256K; en TP=2 ~37 GiB por rank, TP=4 ~18,5 GiB por rank, TP=8 ~9,2 GiB por rank.
- GPU recomendadas: NVIDIA DGX Spark (GB10, sm_121a); en cluster, nodos GB10 conectados por RoCEv2 Dual-Rail. El pack esta orientado a Blackwell (etiquetas blackwell, gb10, bf12).
- GPU de consumo: no cabe en GPU consumer (el backbone solo ocupa 73,72 GiB y el modelo requiere memoria unificada o reparto entre varias GPU).
- Opciones de despliegue: VeloEngine v0.9.0+ (binario velo_inference) mediante flags de servidor; no se indica soporte de llama.cpp, vLLM, Ollama ni TGI. Requiere descargar ademas los 4 shards externos de Engram (model-00001 a model-00004) de tencent/Hy4-flash.
- Latencia y throughput: segun la tabla anterior; 24,4–45,9 tok/s con TP=1 y 45,9–76,0 tok/s con TP=2 segun temperatura y concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-VeloQ1-3.35bpw-Quality (este pack) | 220,3B totales / 11,3B activos | 1M base, 320K operativo | 24,4–76,0 tok/s segun TP y concurrencia; 18,21 dB W_SNR | tencent-hy-license | Hugging Face, runtime VeloEngine |
| tencent/Hy4-flash (BF16 original) | 220,3B totales / 11,3B activos | 1M | no disponible en la informacion | tencent-hy-license | Hugging Face |
| Hy4-flash-VeloQ1-2.00bpw-Speed | 220,3B base | no disponible (mismo modelo base) | no disponible | tencent-hy-license | Hugging Face (50,21 GiB, 5,82x de reduccion) |

No se dispone en la informacion proporcionada de modelos comparables fuera de la familia Hy4-flash. La variante Speed (2,00 bpw, CHALICE-NVFP4 en MLP densas) ocupa 50,21 GiB frente a los 73,72 GiB de esta variante Quality, a costa de una fidelidad de cuantizacion presumiblemente inferior y con el mismo modelo base y los mismos shards Engram externos.

## Limitaciones y advertencias

- Licencia tencent-hy-license: licencia propia de Tencent Hunyuan con condiciones no estandar; hay que revisar el archivo LICENSE antes de cualquier uso comercial.
- Idiomas: solo se documentan ingles, chino y codigo; no hay soporte declarado de espanol, por lo que la calidad en castellano no esta garantizada.
- Alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion; el pack no incluye benchmarks de calidad del modelo base.
- Dependencia de runtime propietario: la cuantizacion VeloQ1 requiere VeloEngine v0.9.0+ y no funciona con pilas estandar (vLLM, llama.cpp, Ollama, TGI no aparecen como soportadas).
- Dependencia de shards externos: los 4 shards de Engram de tencent/Hy4-flash se descargan aparte; una version desactualizada o ausente de esos archivos impide la ejecucion.
- Fidelidad de cuantizacion: aunque el autor reporta 18,21 dB de W_SNR, es un valor medio que oculta variacion por capa; no se han publicado evaluaciones de degradacion en tareas downstream.
- Hardware restringido: pensado para Blackwell (GB10/sm_121a) y cluster con RoCEv2; no cabe en GPU consumer.
- Adopcion temprana: 65 descargas y 1 like, con actualizacion reciente (25 de diciembre de 2026), lo que indica poco rodaje en produccion.
- Metadatos inconsistentes: el Hub declara 8.311.561.126 parametros de pesos completos frente a los 220,3B del texto, y no hay campo de idiomas en los metadatos del Hub; conviene verificar antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/doth4580/Hy4-flash-VeloQ1-3.35bpw-Quality
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Variante Speed 2.00 bpw: https://huggingface.co/doth4580/Hy4-flash-VeloQ1-2.00bpw-Speed
- Metodologia VeloQ1: https://veloengine.ai/veloq.html
- Runtime VeloEngine: https://github.com/sf-stav/VeloEngine
- Script de instalacion: https://raw.githubusercontent.com/sf-stav/VeloEngine/main/install.sh
- Articulos referenciados en tags: arxiv:2612.02036, arxiv:2612.01389, arxiv:2611.22019
