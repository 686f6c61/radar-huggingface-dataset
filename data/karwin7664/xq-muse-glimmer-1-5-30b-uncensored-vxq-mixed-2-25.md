# karwin7664/XQ-Muse-Glimmer-1.5-30B-Uncensored-VXQ-Mixed-2.25

## Resumen

XQ-Muse-Glimmer-1.5-30B-Uncensored-VXQ-Mixed-2.25 es un checkpoint GGUF v3 cuantizado con el esquema propietario XQ v4.0 (variante VXQ v2.1) a partir del modelo denso `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored`, publicado por el usuario karwin7664 (ecosistema CUDAXceed / XQ). La cuantizacion se ha disenado especificamente para ejecutarse en el runtime CUDAXceed y sus forks por arquitectura de GPU (Volta, Turing, Ampere, Ada, Hopper y Blackwell), de modo que el modelo original de 27,85 mil millones de parametros quepa en 7,54 GiB de VRAM.

El objetivo principal es facilitar el despliegue local de un LLM denso de ~30B con pesos comprimidos mediante un esquema de cuantizacion calibrado por grupos (208 grupos, calibracion Fisher) que combina GPTAQ, BCD y LA-4, diferenciandose de las cuantizaciones GGUF estandar (Q4_K_M, Q5_K_M, etc.) en que requiere un runtime compatible con XQ v4.0. El modelo base es una variante "uncensored" orientada a generacion de texto conversacional en ingles, coreano, chino y japones, con licencia Apache-2.0.

Es relevante ahora por su enfoque de cuantizacion de baja precision orientada a VRAM consumer (objetivo de ~7,5 GiB de pesos en GPU), aunque su adopcion practica depende de un ecosistema de herramientas muy reciente y poco contrastado fuera del proyecto CUDAXceed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (segun metadato `dense` del autor); detalles internos del base no disponibles |
| Parametros totales | 27.854.794.240 (~27,85B) segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | XQ v4.0 / VXQ v2.1 (208 grupos, calibracion Fisher, GPTAQ + BCD + LA-4); embeddings en Q8_0 con offload a RAM host |
| Idiomas soportados | Ingles (en), coreano (ko), chino (zh), japones (ja) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF v3 (tags: gguf, quantized, xq, vxq); tamano del repo 9,2 GB |

## Arquitectura y entrenamiento

El checkpoint deriva de `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored`, un modelo denso de ~27,85B parametros (segun metadatos del Hub). La model card del cuantizador no documenta la arquitectura interna del base (numero de capas, dimensiones, mecanismo de atencion ni tipo de positional encoding), por lo que estos datos deben consultarse en la ficha del modelo original.

Lo relevante en terminos de entrenamiento y compresion es el procedimiento de cuantizacion: XQ v4.0 con la variante VXQ v2.1, que emplea 208 grupos de calibracion con metricas de Fisher y algoritmos denominados GPTAQ, BCD y LA-4 por el autor. Ademas, el tensor `token_embd.weight` se mantiene en cuantizacion Q8_0 (~1,33 GiB) en RAM del host en lugar de VRAM, de modo que solo los pesos de las capas del Transformer ocupan memoria de GPU (7,54 GiB). La informacion sobre datos de entrenamiento, RLHF/DPO u otras fases del modelo base no esta disponible en la model card proporcionada.

## Capacidades

- Generacion de texto conversacional (pipeline tag `text-generation`, tag `conversational`).
- Modelo "uncensored": el autor elimina o relaja filtros de rechazo del modelo base, orientado a contenido sin censura.
- Multilingue limitado a cuatro idiomas documentados: ingles, coreano, chino y japones.
- Ejecucion con runtime CUDAXceed (y forks por arquitectura de GPU) sobre NVIDIA, cubriendo desde `sm_61` hasta `sm_121a` segun la tabla del autor.
- Compatibilidad con endpoints tipo OpenAI segun tag `endpoints_compatible` del Hub.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o "modo thinking": no disponible en la informacion proporcionada.
- Razonamiento multi-paso y agentes: no documentado en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPU consumer de gama alta: al ocupar 7,54 GiB de VRAM (mas embeddings en RAM), el modelo cabe en tarjetas de 12-16 GB o incluso 8 GB con overhead bajo, permitiendo inferencia de un LLM denso de ~28B en estaciones de trabajo locales.
- Asistente conversacional multilingue en ingles/coreano/chino/japones: util para equipos que atienden usuarios en esos cuatro idiomas desde una sola instancia y sin dependencia de API en la nube.
- Investigacion sobre cuantizacion de baja precision: permite comparar empíricamente la calidad de VXQ v2.1 frente a cuantizaciones GGUF estandar (Q4/Q5) sobre el mismo modelo base, evaluando el trade-off memoria/calidad.
- Prototipado de herramientas de generacion de texto sin censura para casos como analisis de contenido sensible, investigacion academica de sesgos y estudio de seguridad de modelos: el modelo base "uncensored" ofrece menor tasa de rechazos en consultas legitima pero sensible.
- Entornos con recursos limitados donde no se necesita servir a alta concurrencia: una unica GPU con 8-12 GB puede alojar el modelo para un usuario o unos pocos usuarios concurrentes.
- Evaluacion de compatibilidad del stack CUDAXceed: el modelo sirve como test de referencia para verificar el funcionamiento de los forks (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed) en distintas arquitecturas de NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 7,54 GiB para los pesos del Transformer en la cuantizacion VXQ Mixed 2.25; los embeddings (`token_embd.weight`, Q8_0, ~1,33 GiB) residen en RAM host segun la model card. Hay que anadir el overhead del KV cache y el runtime, que depende del contexto y del lote (valores no disponibles).
- GPU compatibles: cualquier NVIDIA de las arquitecturas listadas por el autor en el ecosistema CUDAXceed (`sm_61` a `sm_121a`), con forks especificos: Volta (V100/Titan V), Turing (2080 Ti, T4), Ampere (A100, RTX 30), Ada (RTX 40, L40S), Hopper (H100, H200) y Blackwell (B200, RTX 50, RTX PRO 6000).
- Cabida en GPU consumer: si, con 12 GB o mas de VRAM se dispone de margen para KV cache y activaciones; con 8 GB es ajustado y requiere contextos cortos y control del overhead.
- Opciones de despliegue: el runtime objetivo es CUDAXceed y sus forks; no se indica compatibilidad con llama.cpp, vLLM, TGI u Ollama. Aunque el formato es GGUF v3, la cuantizacion XQ v4.0/VXQ v2.1 es propietaria del toolchain del autor y probablemente no es consumible por runtimes GGUF estandar (esta caveat se infiere del diseño; no se confirma explicitamente en la informacion disponible).
- Latencia y throughput: no disponibles.
- Opciones cloud proporcionadas por el autor: plantillas 1-click en Vast.ai y RunPod referenciadas en la model card.

## Comparativa con modelos similares

No hay datos de benchmarks ni de rendimiento del modelo frente a alternativas publicadas en la informacion proporcionada. La comparativa se limita a atributos estaticos frente al modelo base y a cuantizaciones GGUF estandar del mismo modelo (no se dispone de valores de Q4/Q5 del base):

| Modelo | Parametros | Formato / cuantizacion | Tamano en disco / VRAM | Licencia | Runtime |
|---|---|---|---|---|---|
| Este modelo (VXQ Mixed 2.25) | 27,85B denso | GGUF v3 + XQ v4.0 / VXQ v2.1 | ~9,2 GB repo; 7,54 GiB VRAM + 1,33 GiB RAM | Apache-2.0 | CUDAXceed e forks |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | 27,85B denso | Pesos sin cuantizar del autor (no disponible el detalle) | No disponible | Apache-2.0 | Variable segun formato |
| Cuantizaciones GGUF estandar (Q4_K_M, etc.) de modelos de ~28-30B | ~28-30B denso | GGUF estandar | Tipico ~15-20 GB para Q4, valores no confirmados para este base | Segun base | llama.cpp, Ollama, vLLM (suGG UF) |

## Limitaciones y advertencias

- Dependencia de runtime: la cuantizacion XQ v4.0/VXQ v2.1 es propietaria y solo esta soportada por CUDAXceed y sus forks; no se documenta compatibilidad con llama.cpp, vLLM u otros motores estandar, lo que limita la portabilidad.
- Modelo "uncensored": al relajar filtros del modelo base, la probabilidad de generar contenido sensible, ofensivo o potencialmente ilegal aumenta; en produccion requiere moderacion externa.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero es aplicable a modelos de su clase; no se han publicado evaluaciones de veracidad.
- Idiomas: solo en, ko, zh y ja estan declarados; no hay soporte declarado para espanol ni otras lenguas. La calidad en coreano, chino y japones no esta evaluada en la informacion disponible.
- Limitacion de contexto: no disponible en la model card; es un parametro critico a consultar en el modelo base antes de usar en tareas de contexto largo.
- Licencia Apache-2.0 permite uso comercial y modificacion, pero la obligacion de preservar avisos y licencia aplica; el autor indica que `LICENSE` se conserva literalmente.
- Mantenimiento y adopcion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se creo el 1 de enero de 2027; no existe validacion independiente de calidad ni de reproducibilidad de la cuantizacion.
- Advertencia sobre gaming de margen: la cifra de 7,54 GiB de VRAM excluye embeddings (1,33 GiB en RAM host) y el KV cache; el requisito total en produccion sera mayor que el dato de pesos solo.
- La informacion tecnica detallada del modelo base (datos de entrenamiento, arquitectura exacta, benchmarks) no esta incluida en la model card proporcionada y debe contrastarse con su ficha original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/XQ-Muse-Glimmer-1.5-30B-Uncensored-VXQ-Mixed-2.25
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Runtime CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Herramienta de cuantizacion XQ / VTQ: https://github.com/wjsghk7664/XQ
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks de CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Sponsors: https://github.com/sponsors/wjsghk7664
- Forks por arquitectura: https://github.com/wjsghk7664/VoltaXceed-Dense, https://github.com/wjsghk7664/TuringXceed-Dense, https://github.com/wjsghk7664/AmpereXceed-Dense, https://github.com/wjsghk7664/AdaXceed-Dense, https://github.com/wjsghk7664/HopperXceed-Dense, https://github.com/wjsghk7664/BlackwellXceed-Dense
- Plantilla cloud (Vast.ai): https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FXQ-Muse-Glimmer-1.5-30B-Uncensored-VXQ-Mixed-2.25
- Cloud RunPod: https://runpod.io?ref=f5b5tjov
- Plantillas cloud CUDAXceed: https://github.com/wjsghk7664/cudaxceed-cloud
