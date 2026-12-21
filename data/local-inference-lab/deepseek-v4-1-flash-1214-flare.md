# local-inference-lab/DeepSeek-V4.1-Flash-1214-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-FLARE es un paquete de inferencia firmado publicado por local-inference-lab que empaqueta el modelo DeepSeek-V4.1-Flash-1214 de DeepSeek para su ejecución con Flare, el runtime de inferencia en Rust de NVIDIA. No se trata de pesos genéricos en safetensors o GGUF, sino de un formato propietario con pesos preparados, kernels compilados, grafos de ejecución capturados y metadatos firmados. El modelo base es un transformer MoE multimodal (texto e imagen) con 40 capas, anchura oculta de 5.120, 64 cabezas de atención, 384 expertos enrutados más uno compartido, enrutamiento top-6 y un vocabulario de 129.280 entradas.

La relevancia de este repositorio radica en su enfoque de despliegue: ofrece variantes optimizadas para hardware concreto como GB300 (TP=1), RTX PRO 6000 Blackwell (TP=3/TP=4) y clústeres DGX Spark, con cuantización MXFP4 en bloques 32×32 con escalas E8M0 y tres capas MTP de borrador para decodificación especulativa. Su ventana de contexto alcanza 1.048.576 tokens y expone una API compatible con OpenAI bajo el nombre `DeepSeek-V4.1-Flash`. El tamaño del repositorio (1.870,4 GB) refleja la inclusión de múltiples variantes de plataforma en un mismo paquete firmado.

Es relevante ahora porque demuestra una vía alternativa de despliegue local de modelos MoE de gran escala sobre hardware Blackwell, con rendimiento medido en miles de tokens por segundo y gestión explícita de residencia en HBM de los expertos, algo poco común en el ecosistema open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto e imagen) con 40 capas, 64 cabezas de atencion, 384 expertos enrutados + 1 compartido, top-6, 3 capas MTP de borrador |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top-6 sobre 384 expertos enrutados, tamano exacto no indicado) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 (bloques 32×32, escalas E8M0), MXFP4-CSF con escalas inline de 1 bit, MXFP8 para `lm_head` y `draft_head`, NVFP4 para cabeza de borrador (DSpark), FP8 para cabeza Markov |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete firmado Flare propietario (`model.safetensors` como primario de metadatos + archivos companion direccionados por contenido + `publisher.json`); no compatible con Transformers, vLLM, SGLang ni llama.cpp |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas, anchura oculta de 5.120, 64 cabezas de atención y 384 expertos enrutados más uno compartido, con enrutamiento top-6. El vocabulario contiene 129.280 entradas y la ventana de contexto es de 1.048.576 tokens. Incorpora tres capas MTP (multi-token prediction) de borrador que habilitan decodificación especulativa adaptativa. Los pesos de expertos se almacenan en MXFP4 con bloques de 32×32 y escalas E8M0.

El paquete FLARE añade optimizaciones específicas por plataforma: en GB300 mantiene todos los paquetes de escalas de expertos en HBM mediante CSF inline de 1 bit con un decodificador de escalas dedicado en Warp-3, con 8 capas fijas completas y 32 dinámicas (13.200 slots HBM, 99,60–99,82 % de residencia viva). En GB202 y GB10 comparte fragmentos canónicos LCM=12 entre configuraciones TP=3 y TP=4. En GB10 usa átomos MXFP4 expertos canónicos de 12 vías, tablas Engram fragmentadas en 12 vías y prefill asimétrico con RoCEv2. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto e imagen (pipeline `image-text-to-text`).
- Razonamiento, código, ciencia, tareas GUI y matemáticas de investigación, según las mejoras declaradas del modelo base.
- Llamada a herramientas en paralelo (parallel tool calling).
- Soporte de agentes de código (coding-agent).
- Ventana de contexto de hasta 1.048.576 tokens por petición.
- Decodificación especulativa adaptativa mediante capas MTP (MTP-7 en GB300, DSpark con 7 borradores en GB10).
- API compatible con OpenAI bajo el nombre `DeepSeek-V4.1-Flash`.
- Servido multi-GPU y multi-host con tensor-parallel mediante Orbit.
- Verificación de firmas del editor antes de cargar el paquete.

## Casos de uso

- Agentes de código en producción: el modelo declara mejoras específicas en benchmarks de coding-agent y soporta llamada a herramientas en paralelo, lo que permite integrarlo en pipelines de CI/CD que consultan repositorios, ejecutan tests y aplican parches en varios pasos.
- Análisis de repositorios completos: con 1.048.576 tokens de contexto puede cargar árboles de código extensos y documentación asociada en una sola petición, útil para auditorías de seguridad o revisiones de arquitectura.
- Asistentes sobre documentación técnica con imágenes: al aceptar texto e imagen, puede responder preguntas sobre diagramas de arquitectura, capturas de interfaces o documentación escaneada.
- Automatización de tareas GUI: las mejoras declaradas en benchmarks GUI lo hacen adecuado para agentes que interpretan capturas de pantalla y generan acciones sobre interfaces.
- Investigación matemática y científica asistida: orientado a math de investigación y science, con contexto largo para mantener derivaciones y referencias.
- Despliegue local en DGX Spark: la variante gb10-tp3/tp4 permite servir el modelo en clústeres de 3 o 4 DGX Spark con RoCEv2, útil para equipos que necesitan inferencia privada sin depender de la nube.
- Servicio de inferencia compatible con OpenAI: al exponer una API compatible, puede sustituir a endpoints comerciales en aplicaciones existentes sin cambiar el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente declara mejoras cualitativas en coding-agent, science, GUI y research math, sin cifras. Sí se publican métricas de rendimiento de inferencia por plataforma:

| Plataforma | Configuración | Throughput declarado |
|---|---|---|
| GB300 (TP=1) | C=1 | 456–486 tok/s |
| GB300 (TP=1) | C=32 | 2.982–3.620 tok/s |
| GB202 (TP=4) | C=1 / C=2 / C=64 | 482 / 801 / 4.380 tok/s |
| GB202 (TP=3) | C=16 @ 128K | 1.857 tok/s |
| GB10 (TP=4) | C=1 coding / C=32 coding | 115,9 / 638,2 tok/s |
| GB10 (TP=3) | C=1 coding / C=16 coding | 87,5 / 307,9 tok/s |

Prefill declarado: 90,4K–94,2K tok/s en GB300 (32K–140K), 15,6K–16,1K tok/s en GB10 TP=4 y 12,67K tok/s en GB10 TP=3.

## Requisitos de hardware

- GB300: una única GPU GB300 (SM103), 462,33 GiB, TP=1, requiere `flare` con Execution ABI 6 y soporte `persistent_workers`.
- GB202: 3 o 4 GPU RTX PRO 6000 Blackwell de 96 GB, TP=3 o TP=4, 481,38 GiB; compatible con `ghcr.io/local-inference-lab/flare:release` v0.7.4.
- GB10: 3 o 4 DGX Spark en clúster con RoCEv2, 481,19 GiB; requiere `flare` v0.7.5 o superior (Execution ABI 6, RoCE Proxy ABI 15).
- No cabe en GPU de consumo convencional: el tamaño del repositorio es de 1.870,4 GB y las plataformas soportadas son exclusivamente Blackwell de centro de datos o DGX Spark.
- Opciones de despliegue: únicamente el runtime Flare (contenedor `ghcr.io/local-inference-lab/flare:release` o ejecutable `flare` instalado vía repositorio APT firmado). Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato.
- Latencia y throughput: ver tabla de benchmarks; el modelo declara 5,34M tokens KV (4,5 GiB) en GB300, 22,38M KV (75,0 GiB) en GB202 TP=4 y 1,36M KV híbridos o ~31M en disco en GB10 TP=4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato de despliegue |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-FLARE | no disponible | 1.048.576 | MIT | Paquete Flare propietario |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | 1.048.576 | MIT | Pesos estándar del modelo base |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría (mismo tamaño o misma tarea) en la información proporcionada.

## Limitaciones y advertencias

- Formato no portable: el paquete solo se carga con Flare; no es utilizable con Transformers, vLLM, SGLang ni llama.cpp.
- Hardware restringido: solo funciona en GB300, RTX PRO 6000 Blackwell o clústeres DGX Spark; no hay soporte para GPU de consumo.
- Dependencia de versión: GB300 requiere Execution ABI 6 con `persistent_workers`; GB10 requiere `flare` v0.7.5 o superior. Versiones anteriores pueden fallar.
- Integridad del paquete: hay que mantener `model.safetensors`, todos los archivos companion y `publisher.json` juntos con sus nombres originales; no se deben mezclar archivos entre revisiones.
- Idiomas soportados no disponibles: no se puede verificar cobertura multilingüe.
- Sesgos y alucinaciones: no se documentan en la información disponible; el modelo base declara mejoras en benchmarks pero no se publican tasas de alucinación ni análisis de sesgos.
- Tamaño del repositorio: 1.870,4 GB, lo que implica requisitos de almacenamiento y transferencia elevados.
- Licencia MIT: permite uso comercial, pero la licencia del runtime Flare y de los kernels compilados debe verificarse por separado.
- Número de parámetros totales y activos no disponible, lo que dificulta estimar coste de inferencia fuera de las plataformas medidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime Flare (NVIDIA): https://github.com/NVIDIA/flare-local-inference
- Imagen de contenedor: ghcr.io/local-inference-lab/flare:release (v0.7.4)
