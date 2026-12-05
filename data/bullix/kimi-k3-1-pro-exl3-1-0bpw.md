# bullix/kimi-k3.1-pro-exl3-1.0bpw

## Resumen

Este repositorio no es un modelo nuevo, sino una cuantización EXL3 a 1,0 bits por peso del modelo Kimi-K3.1-Pro de Moonshot AI, publicada por el usuario bullix en Hugging Face. El objetivo es reducir drásticamente la huella de memoria de un modelo MoE gigante: el checkpoint original en bf16 ocupa 1.454 GiB, mientras que este pack pesa 359,71 GiB (una reducción de 4,04×), lo que lo hace abordable en estaciones de trabajo multi-GPU en lugar de requerir un clúster completo.

El modelo base es un MoE de 2,78 billones de parámetros (2,78 T), del cual el 98 % (los expertos enrutados) se recodifica exactamente a 1 bpw, mientras que atención, expertos compartidos y proyecciones latentes se mantienen a 5 bpw, la cabeza de salida a 6 bpw y los embeddings en bf16. El pack incluye además la torre de visión y el proyector multimodal almacenados sin cuantizar, aunque el motor exllamav3 actual no dispone aún de soporte para el módulo de visión, por lo que en inferencia el modelo se comporta como solo texto.

Es relevante porque demuestra que arquitecturas MoE de escala extrema pueden comprimirse a tasas de bits extremas manteniendo la funcionalidad, aunque con una degradación medible: la divergencia KL respecto al modelo original es de 3,0598 nats, un valor alto que el propio autor declara abiertamente. La cuantización se realizó con exllamav3 1.6.6 más un conjunto de parches específicos para Kimi-K3.1, no con la versión estándar de la librería.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con KDA + MLA/DSA (attention), multimodal (torre de visión incluida pero sin soporte de motor) |
| Parametros totales | 2,78 T (2.779.360.993.408 lógicos); 193.106.947.680 elementos en safetensors (los trellis subestiman ~16× en la barra lateral de HF) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 mixta: 1 bpw (expertos enrutados, K=1), 5 bpw (atención, expertos compartidos, proyecciones latentes, K=5), 6 bpw (lm_head), 3 bpw (MLP densa capa 0), bf16 (embeddings, normas, torre de visión, proyector MM); bitrate medio medido 1,07 |
| Idiomas soportados | en, zh, es, fr, ru, ja, ko, de |
| Licencia | other (license_name: kimi-k3.1-pro, licencia del modelo base) |
| Formato de pesos | safetensors (EXL3, 47 shards, 994.029 tensores, codebook trellis mul1) |

## Arquitectura y entrenamiento

El modelo base, Kimi-K3.1-Pro de Moonshot AI, es un transformer de mezcla de expertos (MoE) con mecanismos de atención avanzados: KDA (posiblemente una variante de atención con decaimiento del kernel), MLA (Multi-head Latent Attention) y DSA, según las etiquetas del repositorio. Es multimodal, con una torre de visión (MoonViT según la model card) y un proyector multimodal que en este pack se almacenan byte a byte idénticos al original (165 + 3 tensores, 853,27 MiB verificados tensor a tensor), aunque sin soporte de inferencia todavía.

El proceso de cuantización es la aportación principal de este repositorio. Se empleó exllamav3 1.6.6 con un parche específico para la familia Kimi-K3.1, usando el codebook trellis `mul1` y una Hessian por-expert ponderada por afinidad (ε = 0,01). La calibración usó 380 filas de 2.048 tokens (778.240 tokens en total) sobre dos GPUs con pesos replicados. Los 247.296 tensores de expertos enrutados se codifican exactamente a 1,0000 bpw; el excedente hasta el bitrate medio de 1,07 proviene de la atención, los expertos compartidos y las proyecciones latentes a 5 bpw, más los embeddings en bf16. No hay información sobre los datos de entrenamiento del modelo base, ni sobre RLHF/DPO, en la documentación disponible.

## Capacidades

- Generación de texto (pipeline text-generation), heredada sin modificaciones del modelo base Kimi-K3.1-Pro.
- Arquitectura MoE con expertos enrutados a 1 bpw, adecuada para inferencia con gran contexto si el motor lo soporta.
- Mecanismos de atención KDA, MLA y DSA según las etiquetas del repositorio, orientados a contexto largo (etiqueta long-context).
- Potencial multimodal: la torre de visión y el proyector están incluidos en el pack (sin cuantizar, bf16), pero el motor actual no los ejecuta; el modelo se comporta como solo texto en inferencia.
- Soporte multilingüe declarado en ocho idiomas: inglés, chino, español, francés, ruso, japonés, coreano y alemán.
- Carga mediante exllamav3 con el conjunto de parches específico para Kimi-K3.1 (no compatible con exllamav3 estándar sin parchear).

## Casos de uso

- Experimentación con cuantización extrema: investigadores pueden estudiar el comportamiento de un MoE de 2,78 T con expertos a 1 bpw, midiendo la degradación (KL de 3,0598 nats) frente al original.
- Inferencia de un modelo gigante en hardware multi-GPU de gama alta: con 359,71 GiB, el pack cabe en configuraciones de varias A100/H100 de 80 GB, algo inviable con el checkpoint bf16 de 1,45 TB.
- Chatbots y asistentes en español y otros siete idiomas: el modelo hereda las capacidades conversacionales del base, con soporte declarado de castellano.
- Procesamiento de texto con contexto muy largo: las etiquetas long-context, MLA y DSA sugieren optimizaciones para secuencias extensas, útil para resumir documentos o analizar repositorios de código (longitud exacta no disponible).
- Preparación para multimodalidad futura: al incluir la torre de visión ya almacenada, quien descargue el pack no tendrá que volver a bajarla cuando exllamav3 añada soporte de MoonViT.
- Servidores locales de LLM para entusiastas con racks de GPU: la reducción de 4,04× respecto a bf16 permite desplegar el modelo donde antes era imposible, a costa de calidad reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (el model-index de la model card está vacío). El único dato de rendimiento de la cuantización es la divergencia KL medida respecto al modelo original: 3,0598 nats, valor alto que el propio autor reporta sin maquillarlo.

## Requisitos de hardware

- VRAM para pesos: 359,71 GiB (386,8 GB de repo). No cabe en ninguna GPU de consumo individual; se necesitan al menos 5 GPUs de 80 GB (A100/H100) o configuraciones equivalentes, sin contar KV cache ni activations.
- GPUs usadas en la conversión: dos tarjetas con pesos replicados y filas de calibración repartidas (`-d 0,1`); modelos concretos no especificados.
- Consumer GPU: no viable por tamaño; incluso una RTX 4090 de 24 GB cubriría menos del 7 % del pack.
- Despliegue: exclusivamente mediante exllamav3 1.6.6 con el parche específico de Kimi-K3.1 (repositorio bulli-tech/exllamav3-kimi-k3.1-patch, rama kimi-k3.1-patch). No compatible con llama.cpp, Ollama, vLLM ni TGI (formato EXL3 con codebook mul1).
- Descarga: `huggingface-cli download bullix/kimi-k3.1-pro-exl3-1.0bpw --local-dir ./kimi`; todos los shards, configs y tokenizador están en la raíz del repo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano pack | Licencia | Motor |
|---|---|---|---|---|---|
| bullix/kimi-k3.1-pro-exl3-1.0bpw | 2,78 T (base) | EXL3 1,07 bpw medio | 359,71 GiB | kimi-k3.1-pro (other) | exllamav3 + parche |
| moonshotai/Kimi-K3.1-Pro (original) | 2,78 T | bf16 | 1.454 GiB | kimi-k3.1-pro | motor nativo de Moonshot |
| moonshotai/Kimi-K2 | ~1 T (MoE) | bf16 / GGUF comunitarios | ~1 TB bf16 | modified MIT | multiple |

Comparativa orientativa: respecto al original, este pack sacrifica calidad (KL 3,06 nats) a cambio de una reducción de 4,04× en memoria, habilitando hardware mucho más accesible. Frente a otros MoE grandes cuantizados (por ejemplo packs EXL3 de DeepSeek-V3 o Kimi-K2), comparte el enfoque de bitrates extremos sobre expertos enrutados, aunque los datos de calidad comparativos no están disponibles.

## Limitaciones y advertencias

- Degradación medible y alta: la KL de 3,0598 nats frente al modelo base indica una pérdida de fidelidad sustancial; el autor la reporta explícitamente en lugar de ocultarla. No es un pack "low-KL".
- Sin visión en la práctica: la torre de visión y el proyector están almacenados pero exllamav3 no tiene aún la clase MoonViT, así que el modelo es solo texto en inferencia.
- Motor no estándar: requiere exllamav3 parcheado con el patch set específico; la librería stock no cargará el modelo.
- Confusión en la barra lateral de HF: el contador de parámetros subestima el modelo ~16× (193 B visibles frente a 2,78 T lógicos) por el formato trellis; el campo `bits: 2` en config.json tampoco refleja el bitrate real de 1,07.
- Sesgos y riesgo de alucinación: heredados del modelo base Kimi-K3.1-Pro; no disponible información específica en la model card.
- Contexto e idiomas: la longitud de contexto no está documentada en este repo; deben consultarse la model card y la licencia del base.
- Licencia: "other" con license_name kimi-k3.1-pro; las condiciones de uso comercial dependen íntegramente de la licencia del modelo base de Moonshot AI, que debe revisarse antes de cualquier despliegue en producción.
- Requisito de hardware muy elevado y descarga de 386,8 GB: coste de almacenamiento y ancho de banda considerable.

## Enlaces

- Repositorio del pack: https://huggingface.co/bullix/kimi-k3.1-pro-exl3-1.0bpw
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Patch set de exllamav3 para Kimi-K3.1: https://github.com/bulli-tech/exllamav3-kimi-k3.1-patch
