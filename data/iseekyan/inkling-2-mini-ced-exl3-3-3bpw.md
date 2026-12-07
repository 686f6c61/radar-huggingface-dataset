# ISEEKYAN/Inkling-2-Mini-CED-EXL3-3.3bpw

## Resumen

Inkling-2-Mini-CED-EXL3-3.3bpw es una cuantizacion en formato EXL3 (ExLlamaV3) a 3,3 bits por peso del modelo Inkling-2-Mini-CED, una variante Causal Encoder-Decoder del modelo base thinkingmachines/Inkling-2-Mini. Lo publica ISEEKYAN (Yan Bai) bajo licencia Apache 2.0 y esta disenado especificamente para ejecutarse en GPUs de consumo con 16 GB de VRAM, como la RTX 5080, dejando espacio suficiente para una cache KV de contexto largo.

El modelo conserva la arquitectura del original: NoPE-MLA (Multi-Head Latent Attention sin embeddings posicionales), un backbone Looped-CED (Causal Encoder-Decoder) con 19 capas MoE y un sistema de cache KV por niveles (cold/hot) con cabezas cold compactas. Con 5.886.298.240 parametros totales y un repo de 12,2 GB, esta pensado para escenarios de contexto extremadamente largo (hasta 1M tokens) en hardware asequible.

Su relevancia actual reside en que demuestra que es posible desplegar un modelo MoE con ventana de 1M tokens en una unica GPU de 16 GB mediante cuantizacion agresiva de pesos (EXL3 3,3 bpw) combinada con compresion de cache KV en NVFP4 y cabezas cold reducidas (4x1024), algo que con pesos en BF16 requeriria varias GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con NoPE-MLA, backbone Looped-CED (Causal Encoder-Decoder) y cache KV por niveles |
| Parametros totales | 5.886.298.240 (5,89 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M tokens (segun la model card, con cache KV NVFP4) |
| Tipos de cuantizacion | EXL3 3,3 bpw (pesos); cache KV en NVFP4; componentes CED en BF16/FP32 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3) + ced_extras.safetensors (BF16/FP32) |

## Arquitectura y entrenamiento

La arquitectura combina tres piezas: NoPE-MLA (Multi-Head Latent Attention sin embeddings de posicion, con r = 1536), un backbone Looped-CED que alterna fases de encoder y decoder causal, y un sistema de cache KV por niveles que separa tokens "cold" y "hot". Las cabezas cold se ofrecen en dos configuraciones: por defecto 4x1536 y una variante Compact Cold 4x1024 incluida en el paquete. Los componentes CED (NoPE-MLA, LoRAs de atencion de las pasadas 2 y 3 y ambas cabezas cold) se mantienen sin cuantizar en BF16/FP32 dentro de ced_extras.safetensors (329 MiB).

La cuantizacion se realizo con exllamav3 tras fusionar (merge) de forma lossless la LoRA de atencion de la pasada 1, las 19 capas LoRA MoE y las MessageGates en el backbone antes de cuantizar. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en la informacion proporcionada. La innovacion destacable es la compresion de la cache KV: la configuracion Compact Cold 4x1024 reduce el consumo a 2,25 GiB por 1M de tokens (4x menor que la cache NVFP4 base de 9,00 GiB), permitiendo contexto de 1M en 16 GB de VRAM.

## Capacidades

- Generacion de texto y razonamiento de largo alcance gracias a la ventana de hasta 1M tokens.
- Procesamiento de contexto masivo con cache KV comprimida en NVFP4 (RULER de 8K a 1M segun la model card).
- Evaluacion en tareas de long-context tipo LongBench-v2 (suite Full-503) y suite corta de 668 problemas, segun referencias del autor.
- Soporte de decodificacion con ExLlamaV3 y, segun la model card, plugin de vLLM en el repositorio del autor.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: el modelo puede ingerir hasta 1M tokens en una sola pasada, lo que permite resumir o consultar contratos, expedientes o libros completos sin trocear el contexto, usando la cabeza Compact Cold 4x1024 para ajustarse a 16 GB de VRAM.
- Busqueda semantica sobre corpus largos: con la cache KV por niveles, se pueden mantener conversaciones multi-turno sobre un corpus fijo sin reencodear, reduciendo coste computacional en asistentes documentales.
- Despliegue en estaciones de trabajo con GPU de consumo: al ocupar unos 11,4 GiB de pesos, cabe en una RTX 5080 de 16 GB, lo que permite prototipar y validar aplicaciones de contexto largo en local sin alquilar GPUs de datacenter.
- Investigacion en eficiencia de atencion: sirve como banco de pruebas para comparar estrategias de compresion de cache KV (4x1536 frente a 4x1024) y su impacto en calidad sobre RULER y LongBench-v2.
- Agentes de codigo sobre repositorios grandes: la ventana de 1M tokens permite cargar arboles de proyecto completos y mantener el estado entre pasos, siempre que se valide el soporte de tool calling en el modelo base.
- Fine-tuning ligero sobre la base: al estar liberado bajo Apache 2.0 y conservar los componentes CED sin cuantizar, se puede adaptar con LoRAs adicionales y re-cuantizar con exllamav3 para dominios especificos.
- Evaluacion comparativa de cuantizaciones: util para medir la degradacion de 3,3 bpw frente a pesos BF16 en tareas de recuperacion en contexto largo, informando decisiones de despliegue en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card remite a la model card principal y al repositorio del autor para las cifras de RULER (8K a 1M), LongBench-v2 (Full-503) y la suite corta de 668 problemas, pero no incluye los valores en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,4 GiB de pesos (unos 12,3 GB) mas 3,5-4,0 GiB para cache KV y activaciones.
- GPU recomendada por el autor: RTX 5080 de 16 GB, con la que se ejecuta comodamente segun la model card.
- Cache KV a 1M tokens: 3,38 GiB con cabeza por defecto 4x1536 y 2,25 GiB con Compact Cold 4x1024 (NVFP4).
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores; en GPUs de 12 GB no cabria con contexto largo.
- Opciones de despliegue: ExLlamaV3 (exllamav3), plugin de vLLM mencionado en el repositorio del autor y el runtime flint-5080 para RTX 5080.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-CED-EXL3-3.3bpw | 5,89 mil millones | hasta 1M | EXL3 3,3 bpw + KV NVFP4 | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | BF16 (presumiblemente) | no disponible | Hugging Face |
| ISEEKYAN/Inkling-2-Mini-CED-LoRA | no disponible | no disponible | LoRA sobre base | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion a 3,3 bpw: puede degradar la precision en tareas de razonamiento y recuperacion en contexto largo frente a pesos BF16; conviene validar sobre el dominio objetivo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo generativo de base, es esperable en tareas factuales sin verificacion.
- Idiomas soportados: no declarados; el rendimiento fuera del ingles no esta garantizado.
- Soporte de tool calling y agentes: no confirmado en la model card, por lo que no debe asumirse en produccion sin pruebas.
- Dependencia de ExLlamaV3: el formato EXL3 requiere tooling especifico (exllamav3); no es directamente compatible con llama.cpp u Ollama.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base (thinkingmachines/Inkling-2-Mini) debe verificarse por si impone condiciones adicionales.
- Modelo recien publicado (diciembre de 2026) con 0 descargas y 0 likes: ecosistema y validacion comunitaria practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/ISEEKYAN/Inkling-2-Mini-CED-EXL3-3.3bpw
- Model card principal y pesos LoRA: https://huggingface.co/ISEEKYAN/Inkling-2-Mini-CED-LoRA
- Codigo, informe tecnico y plugin de vLLM: https://github.com/ISEEKYAN/Inkling-2-Mini-CED
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Runtime flint-5080: https://github.com/xzzqqq/flint-5080
