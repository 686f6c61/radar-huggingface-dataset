# KeyAI-LLM/NemoChonk-Nano-95B-A7B-Abliterated-oQ3.5e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Abliterated-oQ3.5e-mtp es una cuantizacion de 3,5 bits por peso (formato oQ3.5e) del modelo MoE NemoChonk-Nano-95B-A7B-Abliterated, publicado por KeyAI-LLM. El modelo original procede de la familia Mistral/NVIDIA NemoChonk-Nano-95B-A7B-Preview y fue sometido a un proceso de "abliteration" (ortogonalizacion de rango 6 sobre las proyecciones del residual stream) para eliminar las direcciones de rechazo de seguridad. Esta release conserva la cabeza MTP (Multi-Token Prediction) nativa de 3 tokens y esta pensada para ejecucion en Apple Silicon mediante MLX/oMLX.

El modelo tiene 95,2B parametros totales con 6,7B activos por token, una ventana de contexto de hasta 1.000.000 tokens y soporte multimodal texto+imagen a texto. La cuantizacion reduce el peso de ~63-64 GB (FP8/MXFP4) a 53,01 GB, permitiendo ejecutarlo en Macs con 64 GB de memoria unificada. Es relevante porque combina un modelo frontera de razonamiento con un footprint reducido y decodificacion especulativa nativa, aunque su naturaleza "abliterated" implica que no rechaza instrucciones daninas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (72 subcapas, 512 expertos enrutados top-10 + 1 experto compartido, shortcut MoE, hibrido de atencion lineal GDP) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B por token |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | oQ3.5e (~3,5 bits por peso equivalente, calibracion outlier-aware) |
| Idiomas soportados | ~50 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or) |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es un transformer Mixture-of-Experts con 72 subcapas, 512 expertos enrutados con top-10 activos mas un experto compartido, mecanismo shortcut MoE y un hibrido de atencion lineal GDP. El tokenizador es n4-v6 con un vocabulario de ~262k tokens. Soporta tres niveles de esfuerzo de razonamiento (low, high, max; por defecto high) y entrada multimodal texto+imagen.

El modelo base fue preentrenado conjuntamente por Mistral AI y NVIDIA a traves de la Nemotron Coalition. Sobre ese base se aplico un proceso de abliteration con ortogonalizacion de rango 6 sobre las proyecciones del residual stream, eliminando direcciones de rechazo tanto en tokens de prompt como de razonamiento; segun la model card, la tasa de rechazo bajo de 100% a 1,6% en conjuntos de evaluacion retenidos sin perdida medible en razonamiento. Esta release aplica cuantizacion oQ3.5e con calibracion outlier-aware y preserva la cabeza MTP nativa de 3 tokens, que predice multiples tokens por pasada forward y ofrece, segun el autor, aceleraciones de 1,8x a 2,3x en generacion real. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (low, high, max).
- Capacidad multimodal: entrada de texto e imagen, salida de texto (pipeline image-text-to-text).
- Razonamiento matematico y de codigo (GSM8K reportado en 97,9% tras cuantizacion).
- Decodificacion especulativa nativa mediante cabeza MTP de 3 tokens.
- Soporte multilingue de ~50 idiomas, incluido espanol.
- Ventana de contexto de hasta 1.000.000 tokens para tareas de contexto largo.
- Modelo abliterated: no aplica rechazos de seguridad ante instrucciones daninas.
- No se menciona soporte explicito de tool calling, function calling ni agentes en la informacion disponible.

## Casos de uso

- Razonamiento matematico de contexto largo: el modelo puede resolver problemas encadenados con pasos intermedios extensos gracias a la ventana de 1M tokens y a los niveles de esfuerzo de razonamiento configurables, util en herramientas de analisis financiero o cientifico.
- Analisis de documentos con imagenes: al aceptar texto e imagen, puede extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados en flujos de revision documental.
- Generacion de codigo asistida en local: con 6,7B parametros activos por token y cuantizacion de 3,5 bits, es viable en un Mac de 64 GB para autocompletado y generacion de codigo sin depender de la nube.
- Asistentes conversacionales multilingues: los ~50 idiomas soportados permiten atender usuarios en espanol, ingles, frances, aleman, arabe, hindi, etc., con un unico modelo desplegado en local.
- Investigacion en seguridad y red-teaming: al ser un modelo abliterated con tasa de rechazo de 1,6%, sirve para estudiar comportamientos sin filtros en entornos controlados de evaluacion de riesgos.
- Procesamiento de contexto masivo: tareas como resumen de repositorios completos, analisis de contratos extensos o revision de historiales largos se benefician de la ventana de 1M tokens.
- Despliegue en Apple Silicon sin GPU dedicada: para equipos sin NVIDIA, la combinacion MLX/oMLX y el formato oQ3.5e permite ejecutar un modelo de 95B en memoria unificada de 64 GB o mas.

## Benchmarks y rendimiento

| Metrica | Base NemoChonk Nano | Abliterated | oQ3.5e-mtp (esta release) | Delta vs. Abliterated |
|---|---|---|---|---|
| Tasa de rechazo (eval danina) | 100% | 1,6% | 1,6% | Intacta |
| GSM8K (razonamiento, low effort) | 97,3% | 98,7% | 97,9% | -0,8% |
| Perplejidad (WikiText-2, contexto 4k) | 5,12 | 5,14 | 5,31 | +0,17 PPL |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: pesos de 53,01 GB; memoria minima estimada de ~56-60 GB para contexto corto. El modelo base en FP8/MXFP4 ocupa ~63-64 GB y requiere ~75-80 GB.
- GPU recomendadas: segun la model card, Apple Silicon de 64 GB a 512 GB (M1-M4 Max/Ultra) y 1x H100 (80 GB) para el formato base. Para esta cuantizacion, Apple Silicon con 64 GB o mas.
- Cabe en GPU consumer: no se indica compatibilidad con RTX 4090 u otras consumer GPU; el formato esta orientado a Apple Silicon.
- Opciones de despliegue: oMLX (servidor con `omlx serve --model-dir`), libreria MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Ajuste en Macs de 64 GB: subir el limite de GPU wired con `sudo sysctl iogpu.wired_limit_mb=59392` y arrancar oMLX con `--memory-guard-gb 56`.
- Parametros de muestreo recomendados: temperature 1.0, top_p 1.0, min_p 0.005, reasoning_effort high.
- Latencia y throughput: no disponibles de forma absoluta; el autor reporta aceleraciones de 1,8x a 2,3x gracias a MTP frente a generacion sin decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Abliterated-oQ3.5e-mtp | 95,2B totales / 6,7B activos | 1M tokens | Texto + imagen | mistral-5-ecosystem-open-weight-license | Hugging Face, formato MLX |
| NemoChonk-Nano-95B-A7B-Abliterated (base sin cuantizar) | 95,2B totales / 6,7B activos | 1M tokens | Texto + imagen | mistral-5-ecosystem-open-weight-license | Hugging Face, FP8/MXFP4 (~63-64 GB) |
| NemoChonk-Nano-95B-A7B-Preview (base con filtros) | 95,2B totales / 6,7B activos | 1M tokens | Texto + imagen | mistral-5-ecosystem-open-weight-license | Hugging Face |

La comparativa se limita a la propia familia NemoChonk; no se proporcionan datos de modelos externos comparables en la informacion disponible.

## Limitaciones y advertencias

- Modelo abliterated: las direcciones de rechazo fueron eliminadas y cumplira instrucciones que normalmente rechazaria. No es apto para despliegue en produccion orientado al publico sin capas de moderacion externas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la perplejidad sube de 5,14 a 5,31 tras la cuantizacion, lo que indica una degradacion leve pero real.
- La cuantizacion de 3,5 bits puede degradar tareas sensibles a precision numerica o de codigo no evaluadas en la model card.
- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other": deben revisarse sus terminos antes de uso comercial.
- La ejecucion esta orientada a Apple Silicon con MLX; no hay soporte documentado para CUDA, vLLM ni llama.cpp.
- En Macs de 64 GB el margen de memoria es estrecho y requiere ajustes del sistema (limite wired GPU) y cerrar aplicaciones pesadas.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse en pipelines que lo requieran.
- El modelo fue creado y actualizado en diciembre de 2026 y cuenta con pocas descargas (255) y likes (3), por lo que la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/KeyAI-LLM/NemoChonk-Nano-95B-A7B-Abliterated-oQ3.5e-mtp
- Modelo base abliterated: https://huggingface.co/kitaniai/NemoChonk-Nano-95B-A7B-Abliterated
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio oMLX: https://github.com (enlace generico incluido en la model card; no se proporciona URL especifica)
