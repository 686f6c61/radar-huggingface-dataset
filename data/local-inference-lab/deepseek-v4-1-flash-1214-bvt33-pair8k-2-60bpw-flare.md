# local-inference-lab/DeepSeek-V4.1-Flash-1214-BVT33-PAIR8K-2.60bpw-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-BVT33-PAIR8K-2.60bpw-FLARE es una cuantizacion de 2,60 bits por peso (bpw) del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por local-inference-lab el 25 de diciembre de 2026. El paquete conserva los 384 expertos del modelo original y una ventana de contexto completa de 1M tokens, y anade vision y decodificacion especulativa con gramatica estricta de tool calling.

Su relevancia practica esta en el empaquetado: frente a los cientos de gigabytes de pesos en precision original, este core `gb202` ocupa unos 372 GiB descargables y esta disenado para ejecutarse en una o dos RTX PRO 6000 Blackwell de 96 GB. El coste de calidad declarado por el autor es un KL de 0,0258 sobre OOD15 en la configuracion recomendada de dos GPU.

El punto critico para evaluar el modelo es la portabilidad: el formato requiere el runtime FLARE (Rust nativo, version 0.7.7 o superior, verificado en 0.7.8+), por lo que no es cargable en Transformers, vLLM, SGLang ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) del modelo base DeepSeek-V4.1-Flash-1214; core `gb202` cuantizado en formato FLARE con estrategia BVT33 PAIR8K |
| Parametros totales | no disponible (el repo ocupa 587,1 GB; el perfil descargable ronda los 372 GiB) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (ventana completa del modelo base; KV cache en GPU de 4.281.600 tokens con 2x96 GB y DCP=2) |
| Tipos de cuantizacion | 2,60 bpw (FLARE/BVT33), con componentes e4m3 y QAD on-policy; no compatible con GGUF, AWQ ni GPTQ |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | FLARE (`gb202`, core firmado `gb202-tp1+tp2-202612261704`); no disponible en safetensors estandar |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del DeepSeek-V4.1-Flash-1214 original, no un entrenamiento nuevo. La cuantizacion emplea la tecnica BVT33 (de ahi `bvt33` en el nombre) con agrupacion PAIR8K y un objetivo de 2,60 bits por peso, preservando los 384 expertos del modelo MoE base. Los tags incluyen `e4m3` y `qad on-policy`, lo que indica formatos de baja precision combinados con calibracion o ajuste hacia la distribucion propia del modelo; la model card no detalla la composicion del dataset ni el numero de tokens usados en el proceso.

La innovacion destacada es el empaquetado para inferencia local: un unico core firmado que sirve tres perfiles (`gb202-tp2-dcp2`, `gb202-tp2` y `gb202-tp1-pool`) con cero divergencias registradas entre ellos. Incluye decodificacion especulativa con entrega de gramatica estricta para tool calling a velocidad completa, soporte de vision y un sistema de cache KV agrupado en snapshots (506 snapshots en DCP=2). No se ha publicado informacion sobre RLHF, DPO ni sobre la composicion del pretraining del modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal: pipeline `image-text-to-text`, con entrada de imagenes y texto.
- Vision integrada junto con 1M tokens de contexto para tareas que combinan imagenes y documentos largos.
- Tool calling y function calling con gramatica estricta, servida mediante decodificacion especulativa.
- Razonamiento multi-paso y uso en agentes, segun los tags `unified-core` y las cifras de throughput a concurrencia C=16.
- Capacidades de codigo: el autor reporta 408 tok/s en tareas de coding con C=1 sobre dos RTX PRO 6000.
- Contexto largo de 1M tokens con cache KV en GPU de hasta 4,28M tokens en la configuracion recomendada.
- Capacidades multilingues: no disponible (el campo de idiomas del repo esta vacio).

## Casos de uso

- Atencion al cliente automatizada: con 1M tokens de contexto y cache KV de 4,28M tokens en dos GPU, el modelo puede mantener conversaciones multi-turno muy largas con historial completo sin truncar.
- Analisis de documentos e imagenes combinados: el pipeline image-text-to-text permite procesar informes, capturas o recibos junto con texto largo en una sola llamada, util para extraccion estructurada y revision documental.
- Generacion de codigo en produccion: los 408 tok/s con C=1 y el tool calling con gramatica estricta permiten integrarlo en pipelines de CI/CD y en asistentes de codigo que invocan herramientas con esquemas fijos.
- Agentes con razonamiento multi-paso: a C=16 el throughput sube a 1.444 tok/s en dos GPU, lo que hace viable ejecutar varios agentes o sesiones en paralelo con un solo servicio.
- Servicio de inferencia on-premise con dos RTX PRO 6000 Blackwell: el perfil `gb202-tp2-dcp2` ofrece 82/82 en el test de soak del autor, adecuado para despliegues privados donde no se suben datos a la nube.
- Asistencia offline con una sola GPU de 96 GB: el perfil `gb202-tp1-pool` usa un pool dinamico de expertos de 75,8 GiB en VRAM y 164,7 GiB en RAM fijada, util para demos o nodos con una sola tarjeta.
- Modelado sobre imagenes medicas o tecnicas con trazabilidad de licencia MIT, siempre que el hardware admita el core completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta metricas de calidad de cuantizacion y de rendimiento de inferencia:

| Metrica | gb202-tp2-dcp2 (2 GPU, recomendado) | gb202-tp2 (2 GPU) | gb202-tp1-pool (1 GPU) |
|---|---|---|---|
| Divergencia KL (OOD15 / 2k_dec1) | 0,0258 | 0,0284 | 0,0858 |
| Test de soak | 82/82 | 81/82 | no disponible |
| Acierto T1 | 93,1 % | no disponible | 92,5 % |
| Velocidad coding C=1 | 408 tok/s | 426 tok/s | 62,9 tok/s |
| Velocidad C=16 / C=4 | 1.444 tok/s | 1.472 tok/s | 102,5 tok/s (C=4) |
| Prefill 128K | 31,8K tok/s | 31,8K tok/s | 4,62K tok/s (11,6K contexto) |
| Cache KV en GPU | 4.281.600 tokens (506 snapshots) | 2.104.320 tokens (499 snapshots) | 1.048.576 tokens (248 snapshots) |

## Requisitos de hardware

- VRAM estimada: 100 % de los pesos residentes en VRAM con dos RTX PRO 6000 de 96 GB (unos 372 GiB descargables por perfil). Con una sola GPU de 96 GB, el perfil `gb202-tp1-pool` usa 75,8 GiB de pool dinamico de expertos en VRAM mas 164,7 GiB en RAM fijada.
- RAM del sistema: al menos 320 GiB con 2 GPU y Engram en RAM, o 96-192 GiB con `--embedding-table-storage disk`; con 1 GPU, 256 GiB con Engram en disco o 512 GiB con Engram en RAM.
- GPU recomendadas: 2x RTX PRO 6000 Blackwell (96 GB) en la configuracion recomendada; 1x RTX PRO 6000 Blackwell para el perfil pool. No hay datos para A100, H100 ni RTX 4090 en la documentacion, y el core esta etiquetado como `gb202` (Blackwell).
- Cabe en GPU consumer de 24 GB: no, con la informacion disponible no existe perfil para ello.
- Opciones de despliegue: exclusivamente FLARE v0.7.7 o superior (verificado en v0.7.8+), runtime Rust nativo; la model card indique explicitamente que Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato. Existe soporte de Docker Compose y de indices de GPU personalizados.
- Latencia y throughput: 408 tok/s (C=1) y 1.444 tok/s (C=16) en dos GPU con 31,8K tok/s de prefill; 62,9 tok/s (C=1) y 102,5 tok/s (C=4) con una GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (DeepSeek-V4.1-Flash-1214 BVT33 PAIR8K 2.60bpw) | no disponible (384 expertos) | 1M tokens | FLARE (`gb202`) | MIT | 0,0258 KL OOD15; 408/1.444 tok/s | Hugging Face, 150 descargas |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | 1M tokens | Safetensors estandar (presumible) | no disponible | Referencia de calidad | Hugging Face |
| Otras cuantizaciones de DeepSeek-V4.1-Flash | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay informacion publicada sobre cuantizaciones comparables de este modelo ni sobre alternativas de igual tamano que permitan una comparativa con numeros.

## Limitaciones y advertencias

- Bloqueo de runtime: el formato FLARE no es compatible con Transformers, vLLM, SGLang ni llama.cpp, lo que impide reutilizar tooling estandar y ata el despliegue a la version del runtime (se verifica en v0.7.8+).
- Perdida de calidad por cuantizacion: el KL de 0,0258 (OOD15) es bajo pero no nulo; con el perfil de una sola GPU sube a 0,0858 y el acierto T1 baja al 92,5 %.
- Licencia MIT del paquete de cuantizacion, pero las condiciones del modelo base DeepSeek-V4.1-Flash-1214 no se detallan en la informacion disponible; verificar antes de uso comercial.
- Riesgo de alucinacion inherente al modelo base: no se han publicado tasas de error ni evaluaciones de fidelidad en la model card.
- Idiomas soportados sin declarar: el campo de idiomas del repo esta vacio, por lo que no se garantiza cobertura multilingue.
- Sesgos conocidos: no disponibles.
- Hardware muy especifico: los perfiles validados son para RTX PRO 6000 Blackwell; con otras GPU (incluidas A100, H100 o consumer) no hay datos de funcionamiento.
- Los resultados son un test de soak del propio autor (82/82) y metricas de su propio banco; no hay evaluacion independiente.
- Repo de 587,1 GB: la descarga por perfil se reduce a unos 372 GiB, pero el almacenamiento en disco y la planificacion de ancho de banda deben contemplarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-BVT33-PAIR8K-2.60bpw-FLARE
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (referenciado en la model card; sin URL proporcionada)
- Launchpad FLARE: https://flare.local-inference-lab.ai/?model=deepseek-v4.1-flash-1214-bvt33-pair8k-2.60bpw
- Releases del runtime FLARE: https://flare.local-inference-lab.ai/releases
- Discord de Local Inference Lab: https://discord.com/invite/localinferencelab
