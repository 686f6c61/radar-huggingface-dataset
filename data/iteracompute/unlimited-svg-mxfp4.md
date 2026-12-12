# IteraCompute/Unlimited-SVG-MXFP4

## Resumen

Unlimited-SVG-MXFP4 es una cuantizacion en formato OCP MXFP4, empaquetada con `compressed-tensors`, del modelo multimodal `baidu/Unlimited-SVG`. Lo desarrolla IteraCompute y toma como base el checkpoint original de Baidu publicado bajo licencia MIT. El modelo resuelve una tarea muy concreta: convertir imagenes en graficos vectoriales SVG de alta fidelidad, con soporte declarado para lienzos de hasta 2048x2048 y generaciones de mas de 10.000 tokens de codigo SVG. La relevancia de esta version radica en que reduce el peso del checkpoint de 6,21 GiB (BF16) a 2,87 GiB, lo que permite ejecutarlo en GPUs de consumo con 4-12 GB de VRAM.

La arquitectura subyacente es un transformer multimodal de tipo MoE con encoder de vision (DeepEncoder, compuesto por CLIP-L-14, SAM-ViT-B y un proyector MLP) y un decodificador con 11 capas MoE de 64 expertos enrutados mas una capa densa. El modelo total ronda los 3.336 millones de parametros, con aproximadamente 0,5B activos por token segun la model card. Esta cuantizacion preserva en BF16 nativo el encoder de vision, la atencion, los expertos compartidos, los routers y las proyecciones de entrada/salida, y solo cuantiza las matrices FFN y de expertos enrutados.

El interes practico es doble: por un lado, acerca un modelo de image-to-SVG de calidad a hardware modesto; por otro, demuestra una receta de cuantizacion reproducible y verificable (busqueda de escala E8M0 por bloque de 32 elementos, SQNR medio de 18,981 dB en los expertos MoE) con soporte para Blackwell, Marlin W4A16 en RTX 30/40 y Hopper, y ROCm en AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (deepseek_vl_v2 / deepseek_ocr) con DeepEncoder (CLIP-L-14 + SAM-ViT-B + MlpProjector) |
| Parametros totales | 3.336.106.240 (~3,34B) |
| Parametros activos | ~0,5B por token (segun model card) |
| Longitud de contexto | No disponible de forma explicita; la model card menciona headroom para cache KV de 32K |
| Tipos de cuantizacion | MXFP4 (OCP) W4A16 con `compressed-tensors`; pesos FFN/expertos en FP4 con escalas E8M0 por bloque de 32 elementos; resto en BF16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (1 shard), compatible con vLLM y kernels Marlin |

## Arquitectura y entrenamiento

El modelo base `baidu/Unlimited-SVG` es un transformer multimodal con decodificador tipo MoE. El pipeline de vision, denominado DeepEncoder, combina un CLIP-L-14, un SAM-ViT-B y un proyector MLP que alinean la imagen de entrada con el espacio del decodificador. El decodificador consta de 12 bloques de self-attention, una capa MLP densa (layer 0) y 11 capas MoE, cada una con 64 expertos enrutados y 3 proyecciones por experto, ademas de un experto compartido por capa y un router (`mlp.gate`). La generacion es autorregresiva sobre tokens de codigo SVG, con secuencias largas (la model card cita mas de 10.000 tokens).

Esta version MXFP4 no reentrena el modelo: es una cuantizacion post-entrenamiento construida desde el commit `b639846504cd82058351bd2db65da17c4a848b6c` del repositorio original. Se cuantizan 2.115 matrices (MLP densa de la capa 0 mas 11 capas MoE x 64 expertos x 3 proyecciones) en bloques de 32 elementos con escalas E8M0 seleccionadas mediante busqueda MSE entre tres candidatos de exponente potencia de 2 (`floor(log2(amax/6)) + {-1, 0, +1}`). Los tensores protegidos (encoder de vision, atencion, expertos compartidos, routers, `embed_tokens`, `lm_head` y RMSNorms) se mantienen en BF16 byte a byte. No se documentan detalles sobre el dataset de entrenamiento original ni sobre fases de RLHF o DPO en la informacion disponible.

## Capacidades

- Conversion de imagen a SVG: genera codigo vectorial a partir de una imagen de entrada, con soporte declarado para resoluciones de hasta 2048x2048.
- Generacion de secuencias largas: produce SVG de mas de 10.000 tokens, adecuado para ilustraciones complejas.
- Procesamiento multimodal image-text-to-text: acepta imagen y texto, y devuelve texto (codigo SVG).
- Razonamiento visual y estructuracion de formas, colores y trazados en formato vectorial.
- Capacidades multilingues limitadas a ingles y chino.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico en la informacion disponible.
- No se documenta modo thinking ni otras capacidades especiales.

## Casos de uso

- Vectorizacion automatizada de logotipos y marcas: el modelo recibe un PNG o JPG de un logo y devuelve un SVG editable, lo que evita el trazado manual en herramientas de diseno y permite producir activos escalables para impresion y web.
- Conversion de ilustraciones e iconografia a formato vectorial: util en equipos de diseno que necesitan lotes de iconos en SVG a partir de bocetos rasterizados, aprovechando la ventana de generacion larga para figuras con muchos trazados.
- Generacion de graficos para documentacion tecnica: a partir de capturas o diagramas de bloques, el modelo produce SVG que se pueden incrustar en manuales, README o sitios estaticos, manteniendo la escalabilidad sin perdida.
- Preparacion de assets para aplicaciones web y moviles: al ejecutarse en GPUs de 4-8 GB, se puede desplegar en un servicio interno que convierte imagenes subidas por usuarios en SVG optimizados, reduciendo el peso de los recursos frente a alternativas raster.
- Prototipado en estaciones de trabajo con RTX 3060/4070/4090: la reduccion a 2,87 GiB permite iterar localmente sobre un conjunto de imagenes sin depender de APIs externas, lo que resulta util para equipos con requisitos de privacidad.
- Investigacion en cuantizacion de modelos multimodales: el repositorio incluye `quantization-run.json`, `SHA256SUMS` y scripts abiertos, lo que lo convierte en una referencia reproducible para estudiar el impacto de MXFP4 frente a NVFP4 en un MoE con encoder de vision.
- Pipeline de conversion por lotes en servidores con A100/H100/L40S: mediante vLLM con kernels Marlin W4A16 se puede servir el modelo para procesar catalogos de imagenes a SVG de forma concurrente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card unicamente reporta metricas de fidelidad de cuantizacion:

| Metrica | BF16 (base) | NVFP4 (IteraCompute) | MXFP4 (este repo) |
|---|---|---|---|
| Tamano del checkpoint | 6,21 GiB | 2,94 GiB | 2,87 GiB |
| Reduccion de VRAM vs BF16 | linea base | -52,7% | -53,9% |
| SQNR medio en expertos MoE | referencia | 20,441 dB | 18,981 dB |
| Ecosistemas GPU soportados | amplio | Blackwell | Blackwell, Marlin W4A16 (RTX 30/40, Hopper), ROCm |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,87 GiB de pesos mas cache KV; la model card indica headroom para 32K de contexto en GPUs de 4 GB en adelante.
- GPUs de consumo compatibles segun la model card: RTX 3060 (4 GB no cabe; se citan 4/6/8/12 GB+ en general), RTX 3090, RTX 4070, RTX 4090, RTX 5070, RTX 5080 y RTX 5090.
- GPUs de servidor: A100, L40S y H100 mediante vLLM con kernels Marlin W4A16; Blackwell de forma nativa.
- AMD: soporte declarado en Instinct con ROCm.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM para contexto moderado; con 4 GB el margen es ajustado.
- Opciones de despliegue: vLLM (libreria declarada), con kernels Marlin y soporte `compressed-tensors`; no se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Enfoque |
|---|---|---|---|---|---|
| IteraCompute/Unlimited-SVG-MXFP4 | ~3,34B (~0,5B activos) | 32K KV segun model card | MXFP4, 2,87 GiB | MIT | Image-to-SVG cuantizado, multiplataforma |
| IteraCompute/Unlimited-SVG-NVFP4 | ~3,34B (~0,5B activos) | 32K KV segun model card | NVFP4, 2,94 GiB | MIT | Image-to-SVG cuantizado, solo Blackwell, mayor SQNR |
| baidu/Unlimited-SVG | ~3,34B (~0,5B activos) | No disponible | BF16, 6,21 GiB | MIT | Modelo base sin cuantizar |

No se dispone de informacion sobre otros modelos comparables de image-to-SVG en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion MXFP4 introduce perdida de fidelidad: el SQNR medio en expertos es de 18,981 dB frente a 20,441 dB de la variante NVFP4, por lo que puede degradar ligeramente la precision del SVG generado en casos complejos.
- Solo se soportan ingles y chino; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- El modelo esta especializado en image-to-SVG; no es un asistente general ni se documenta soporte de tool calling o agentes.
- Riesgo de alucinacion visual: al ser un modelo generativo, puede inventar formas, colores o elementos no presentes en la imagen de entrada.
- La licencia MIT del modelo base permite uso comercial, pero conviene verificar las condiciones de los componentes de vision subyacentes (CLIP, SAM) antes de desplegar en produccion.
- El soporte depende de vLLM y kernels especificos (Marlin, Blackwell, ROCm); no se documenta compatibilidad con llama.cpp u otros runners, lo que limita opciones de despliegue.
- La model card no detalla sesgos conocidos ni composicion del dataset de entrenamiento original, lo que dificulta evaluar riesgos de sesgo.
- El numero de descargas (46) y likes (0) es bajo, por lo que la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Unlimited-SVG-MXFP4
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Variante NVFP4: https://huggingface.co/IteraCompute/Unlimited-SVG-NVFP4
- Toolkit de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Coleccion de modelos FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
