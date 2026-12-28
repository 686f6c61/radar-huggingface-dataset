# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-3.5bpw

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-FITQ-3.5bpw es un checkpoint cuantizado en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization) del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicado por el usuario karwin7664. El objetivo es ofrecer una version de 3,50 bits por peso (15,66 GB) del modelo base de 30B para ejecutarse en GPUs con 20 GiB de VRAM, como la NVIDIA RTX A4500 (sm_86), manteniendo un contexto objetivo de 32k y KV cache en q8.

El modelo es multimodal de tipo image-text-to-text y conversacional, segun los metadatos del Hub. La cuantizacion emplea trellis quantization con un formato portable entre arquitecturas CUDA (sm_70+, sm_80+) y Metal, verificado con `fitq verify`. La ficha se publico el 22 de diciembre de 2026 y acumula 310 descargas en el momento de redactarla.

Su relevancia radica en hacer viable un modelo de 30B multimodal en hardware de gama profesional con 20 GB de VRAM, algo imposible con pesos en fp16 o bf16. No obstante, la ficha del autor esta muy centrada en el ecosistema CUDAXceed y carece de datos detallados sobre arquitectura interna, entrenamiento, idiomas y benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text) |
| Parametros totales | no disponible (el Hub indica 2.772.159.744 parametros en metadatos; el nombre del modelo declara 30B, discrepancia sin aclarar) |
| Parametros activos | no disponible |
| Longitud de contexto | 32k (contexto objetivo de la conversion) |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization), 3,50 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | FITQ (.fitq), no GGUF ni safetensors; el tag del repo incluye gguf pero el formato real es FITQ 1.0 |

## Arquitectura y entrenamiento

No se dispone de datos sobre la arquitectura interna del modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored: ni tipo de transformer, ni si es MoE, ni detalles del dataset de entrenamiento, politicas de alineamiento o si emplea RLHF/DPO. Segun los tags del repositorio, el pipeline es image-text-to-text, por lo que el modelo base parece ser un modelo de vision-lenguaje con capacidad conversacional.

La innovacion tecnica destacable de esta ficha es el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), que produce un archivo de 15,66 GB a un bitrate efectivo de 3,50 bits por peso. El autor declara que el formato es portable entre arquitecturas CUDA (sm_70+, sm_80+) y Metal, verificado con SHA-256 y con el comando `fitq verify`, y que se convierte y valida en el "EPYC2 FITQ Model Factory". Tambien se menciona el uso de KV cache en q8 y el modo `--quality fast` durante la conversion. No se aportan datos sobre el proceso de cuantizacion mas alla de lo anterior.

## Capacidades

- Generacion de texto conversacional y multimodal (entrada de imagen y texto) segun el `pipeline_tag` image-text-to-text.
- Capacidad de razonamiento, codigo, matematicas y uso de herramientas: no disponible en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): vision inferida por el pipeline; modo thinking y audio no disponibles.
- El modelo base tiene el sufijo "Uncensored", lo que sugiere ausencia de filtros de contenido, aunque no se detallan las implicaciones tecnicas.

## Casos de uso

- Ejecucion local de un modelo multimodal de 30B en una RTX A4500 de 20 GB: el checkpoint ocupa 15,66 GB y deja margen para KV cache en q8 y contexto de hasta 32k, lo que permite desplegar un modelo vision-lenguaje en una GPU de estacion de trabajo.
- Prototipado de asistentes conversacionales con imagenes: al soportar image-text-to-text y 32k de contexto, se pueden construir prototipos de descripcion de imagenes, VQA o asistencia visual en entornos de desarrollo sin infraestructura de datacenter.
- Migracion portable entre generaciones de GPU: al ser FITQ un formato hardware-neutro, el mismo archivo puede ejecutarse en Ampere, Ada, Hopper, Blackwell, Volta o Apple Metal segun el autor, lo que simplifica la distribucion de un modelo en flotas heterogeneas.
- Evaluacion de modelos sin censura/Uncensored en investigacion: el sufijo del modelo base indica ausencia de filtros, adecuado para estudios de sesgos, seguridad o comportamiento de modelos sin salvaguardas.
- Despliegue en estacion de trabajo con VRAM limitada: para profesionales que solo disponen de GPUs de 20 GB, esta cuantizacion de 3,50 bpw es una alternativa frente a modelos de menor tamano con mayor fidelidad de pesos.
- Integracion en pipelines de vision por computador: como preprocesador visual o asistente de analisis de imagenes en herramientas locales, siempre que el entorno admita el motor CUDAXceed.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 20 GiB segun el autor (checkpoint de 15,66 GB mas KV cache en q8 y contexto de hasta 32k).
- GPU recomendadas: NVIDIA RTX A4500 de 20 GB (sm_86, hardware de referencia). Compatible oficialmente con Volta (sm_70), Turing (sm_75), Ampere (sm_80/86), Ada (sm_89), Hopper (sm_90a), Blackwell (sm_100a/103a/120a/121a) y Apple Metal, segun los forks del ecosistema CUDAXceed.
- Cabe en GPU consumer: si, en GPUs con al menos 20 GB de VRAM (por ejemplo RTX 3090/4090 de 24 GB). En GPUs de 16 GB no cabe con el presupuesto indicado.
- Opciones de despliegue: el autor distribuye motores propios (CUDAXceed y forks como AmpereXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, etc.) y la herramienta de cuantizacion fitq-Volta. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-FITQ-3.5bpw | no disponible (nombre indica 30B; metadatos Hub 2,77B) | 32k | FITQ 1.0 (3,50 bpw) | apache-2.0 | Hugging Face (310 descargas) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (modelo base) | no disponible | no disponible | original del autor | apache-2.0 | Hugging Face |
| Modelos comparables cuantizados (GGUF Q4, AWQ, GPTQ) de 30B aprox. | no disponible | no disponible | GGUF/AWQ/GPTQ | variable | no disponible |

No hay datos suficientes para una comparativa cuantitativa con alternativas concretas. El unico comparable claro es el modelo base sin cuantizar, cuyos detalles tampoco se pormenorizan en la informacion proporcionada.

## Limitaciones y advertencias

- Incongruencia de parametros: el nombre del modelo declara 30B, pero los metadatos del Hub indican 2.772.159.744 parametros (aproximadamente 2,77B). Esta discrepancia no se aclara en la ficha y debe verificarse antes de produccion.
- La model card dedica la mayor parte del contenido a enlaces del ecosistema CUDAXceed (multiples repositorios y forks) y carece de informacion sobre arquitectura, entrenamiento, idiomas y benchmarks.
- El modelo base tiene el sufijo "Uncensored", por lo que puede generar contenido sensible o inapropiado sin las salvaguardas habituales; hay que evaluar riesgo de uso y cumplimiento legal antes de desplegarlo.
- Formato propietario FITQ: requiere los motores CUDAXceed o fitq-Volta, no es compatible directamente con runners estandar como llama.cpp, vLLM u Ollama, lo que supone dependencia de un toolchain concreto.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Licencia apache-2.0 permite uso comercial, aunque el autor recomienda conservar la atribucion heredada del modelo base.
- La cuantizacion a 3,50 bpw puede degradar la calidad respecto al modelo original; el autor no publica comparativas de calidad ni de perplejidad.
- La verificacion de integridad se limita a un SHA-256 truncado en la ficha (`42deab79e09c36f6e1c226ba...`) y al archivo SHA256SUMS.txt del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-3.5bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta X del autor del toolchain: https://x.com/CudaXceed
- Sponsors: https://github.com/sponsors/wjsghk7664
- AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Herramienta de cuantizacion fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
