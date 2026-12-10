# IteraCompute/SOV-Omni-1-Mini-MXFP4

## Resumen

SOV-Omni-1-Mini-MXFP4 es una cuantizacion en formato OCP MXFP4 del modelo SOV-Omni-1-Mini, un agente de voz nativo de audio de 31.400 millones de parametros desarrollado originalmente por Salesforce Sovereign Intelligence y empaquetado por IteraCompute. El modelo base combina una torre de audio basada en Whisper large-v3-turbo con un modelo de lenguaje Gemma 4 de 31B, siguiendo la arquitectura Ultravox, lo que le permite procesar audio y texto de forma conjunta y emitir respuestas habladas o textuales dentro de flujos de agente con tool calling.

El problema que resuelve esta version concreta es el de la huella de memoria: el checkpoint original en BF16 ocupa 58,46 GiB, lo que exige una GPU de 80 GB (H100 o H200) para inferencia. La cuantizacion MXFP4 reduce el peso a 18,40 GiB, una rebaja del 68,5%, manteniendo intactos en BF16 la torre de audio, el proyector multimodal, los embeddings y todas las normalizaciones. Esto permite desplegar el modelo en tarjetas consumer de 24 y 32 GB como la RTX 3090, RTX 4090, RTX 5090 o L40S, ademas de servidores Ampere, Hopper y aceleradores AMD via ROCm.

La relevancia actual del artefacto es doble: por un lado, es la primera build publica en MXFP4 de este agente de voz; por otro, emplea un esquema de cuantizacion con busqueda de escala E8M0 por bloque que alcanza un SQNR medio de 18,938 dB, lo que permite evaluar el coste real de precision de una cuantizacion de 4 bits en un modelo multimodal de audio sin necesidad de hardware de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultravox sobre Gemma 4 31B (transformer denso) con torre de audio Whisper large-v3-turbo y proyector multimodal SwiGLU |
| Parametros totales | 31.387.279.676 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 (OCP) W4A16 con escalas E8M0 por bloque de 32 elementos; tensores protegidos en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors, 5 shards, 1.733 tensores |

## Arquitectura y entrenamiento

El modelo base sigue el patron Ultravox: una torre de audio Whisper large-v3-turbo de 32 capas (1,20 GiB en BF16) extrae representaciones del audio, un proyector multimodal SwiGLU con apilamiento 8x (101 MiB) las alinea con el espacio del modelo de lenguaje, y Gemma 4 31B actua como decodificador. Los embeddings estan atados (tied) y suman 262K entradas (2,625 GiB). El checkpoint incluye ademas un router de razonamiento auxiliar (`router/`, `head.safetensors`) y archivos de cookbook para agentes de voz.

Esta version concreta no reentrena el modelo: cuantiza las 410 matrices lineales de Gemma 4 31B a MXFP4 mientras preserva byte a byte en BF16 la torre de audio, el proyector, los embeddings, las normas `q_norm`/`k_norm`, los `layer_scalar` y todas las RMSNorm (3,91 GiB en total). La innovacion tecnica esta en el esquema de escalas: cada bloque de 32 elementos evalua tres candidatos de exponente E8M0 (`floor(log2(amax/6)) + {-1, 0, +1}`) y elige el que minimiza el error cuadratico de reconstruccion, lo que produce un SQNR medio de 18,938 dB y un minimo de 18,53 dB. El proceso se construyo desde el commit fijado `7afe5258479f60e3a1f00d44070fd8ced82f3bb4` del modelo base, con validacion estructural previa y sumas SHA256 publicadas. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el uso de RLHF o DPO.

## Capacidades

- Comprension de audio nativa: transcripcion, comprension de habla y respuesta a entradas de voz gracias a la torre Whisper large-v3-turbo.
- Generacion de texto y razonamiento sobre contenido hablado, con un router de razonamiento dedicado incluido en el repositorio.
- Tool calling y function calling, orientado a flujos de agente de voz.
- Razonamiento multi-paso dentro de conversaciones de agente.
- Procesamiento audio-text-to-text en una sola pasada, sin pipeline ASR separado.
- Capacidades multilingues limitadas al ingles segun la model card.
- Inferencia servida mediante vLLM con kernels Marlin W4A16 en Ampere y Hopper, y soporte Blackwell y ROCm.

## Casos de uso

- Agentes de voz para atencion al cliente: el modelo recibe audio del usuario y responde dentro de un flujo de tool calling, lo que permite consultar sistemas internos y devolver respuestas habladas sin un pipeline ASR-LLM-TTS separado.
- Despliegue en estaciones de trabajo con RTX 4090 o RTX 5090: al ocupar 18,40 GiB, cabe en GPUs consumer de 24 y 32 GB, lo que habilita prototipos de agentes de voz en local sin acceso a clústeres de 80 GB.
- Evaluacion de calidad de cuantizacion en produccion: equipos que quieran medir el impacto real de MXFP4 frente a BF16 en tareas de habla pueden comparar ambos checkpoints con el mismo codigo de vLLM.
- Asistentes telefonicos y kioscos interactivos: la combinacion de audio nativo y tool calling permite gestionar reservas, consultas de estado o soporte tecnico por voz con latencia controlada en hardware de gama media.
- Investigacion en modelos de voz: la preservacion en BF16 de la torre de audio y el proyector facilita experimentos que aíslen el efecto de la cuantizacion del LLM frente al front-end de audio.
- Despliegue en servidores AMD Instinct: el soporte ROCm permite ejecutar el agente en infraestructura no NVIDIA, util en entornos con requisitos de proveedor.
- Servicio de transcripcion y resumen de reuniones: el modelo puede procesar audio largo y generar resumenes o acciones, aunque la longitud de contexto no esta documentada.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son metricas del modelo base y del proceso de cuantizacion, no resultados medidos sobre esta build cuantizada.

| Metrica | Valor | Contexto |
|---|---|---|
| VoiceBench (modelo base) | 90,60 (#1) | Segun la model card del autor de la cuantizacion |
| τ-Voice (modelo base) | 72,9% (#1 open-weight) | Segun la model card |
| Big Bench Audio (modelo base) | 97,0% | Segun la model card |
| SQNR medio de las lineales cuantizadas | 18,938 dB | Esta build MXFP4 |
| SQNR minimo de las lineales cuantizadas | 18,53 dB | Esta build MXFP4 |
| SQNR medio de la build NVFP4 hermana | 20,472 dB | Build NVFP4 de IteraCompute |

No se han publicado resultados de benchmarks de la build MXFP4 sobre VoiceBench, τ-Voice o Big Bench Audio en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 18,40 GiB de pesos en MXFP4; con cache KV y overhead de vLLM, el consumo real sera superior y dependera de la longitud de contexto, que no esta documentada.
- GPU consumer compatibles: RTX 3090 (24 GB), RTX 4090 (24 GB), RTX 5090 (32 GB) y L40S (48 GB).
- Servidores: A100 y H100 mediante kernels Marlin W4A16 de vLLM; Blackwell de forma nativa.
- AMD: aceleradores Instinct con ROCm.
- El checkpoint BF16 original requeria una unica GPU de 80 GB (H100 o H200); esta build elimina esa restriccion.
- Despliegue recomendado: vLLM, que es la libreria declarada del repositorio y la que soporta los kernels Marlin y MXFP4.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Calidad de cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|---|
| SOV-Omni-1-Mini (BF16) | 31,4B | No disponible | BF16, 58,46 GiB | Referencia | Apache 2.0 | 1x H100/H200 80 GB |
| SOV-Omni-1-Mini-NVFP4 | 31,4B | No disponible | NVFP4, 19,26 GiB | SQNR 20,472 dB | Apache 2.0 | Blackwell |
| SOV-Omni-1-Mini-MXFP4 (esta ficha) | 31,4B | No disponible | MXFP4, 18,40 GiB | SQNR 18,938 dB | Apache 2.0 | Blackwell, Ampere/Hopper Marlin, ROCm |

No se dispone de informacion sobre otros agentes de voz open weight comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta documentado.
- La cuantizacion MXFP4 introduce un SQNR de 18,938 dB, inferior al de la build NVFP4 (20,472 dB); en tareas sensibles a la precision conviene validar la degradacion con evaluaciones propias.
- La longitud de contexto no esta disponible, lo que dificulta dimensionar la cache KV y planificar conversaciones largas.
- Riesgo de alucinacion inherente a un modelo de lenguaje de 31B, especialmente en transcripcion de audio con ruido o acentos no ingleses.
- Los benchmarks citados (VoiceBench, τ-Voice, Big Bench Audio) corresponden al modelo base en BF16 y no a esta build cuantizada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base y de los componentes (Whisper, Gemma 4) antes de un uso comercial.
- El modelo depende de kernels especificos (Marlin W4A16, MXFP4) y de vLLM; otros runtimes como llama.cpp u Ollama no estan soportados segun la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/SOV-Omni-1-Mini-MXFP4
- Modelo base: https://huggingface.co/salesforce-sovereign-intelligence/SOV-Omni-1-Mini
- Build NVFP4 hermana: https://huggingface.co/IteraCompute/SOV-Omni-1-Mini-NVFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Toolkit de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Sitio del autor: https://iteracompute.com/
