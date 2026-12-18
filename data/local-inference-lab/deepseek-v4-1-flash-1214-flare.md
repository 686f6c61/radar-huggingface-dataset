# local-inference-lab/DeepSeek-V4.1-Flash-1214-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-FLARE es un paquete de despliegue firmado para el runtime de inferencia Flare, publicado por local-inference-lab, que empaqueta el modelo multimodal DeepSeek-V4.1-Flash-1214 (texto e imagen) en un formato propietario listo para ejecutarse en hardware NVIDIA de gama alta. El modelo base es un transformer de mezcla de expertos (MoE) con 40 capas, ancho oculto de 5.120, 64 cabezas de atención, 384 expertos enrutados más un experto compartido, enrutamiento top-6, vocabulario de 129.280 entradas y una ventana de contexto de 1.048.576 tokens. Los pesos de los expertos se almacenan en MXFP4 con bloques de 32x32 y escalas E8M0.

La relevancia de este repositorio no reside en el modelo en sí, sino en el formato: Flare es el runtime de inferencia nativo en Rust de NVIDIA para sistemas DGX y GPU locales, que sirve paquetes firmados con kernels precompilados y grafos de ejecución capturados, sin Python ni compilación en tiempo de ejecución. Esto permite servir el modelo con tensor-parallel en configuraciones concretas: una GB300 (TP=1), 3 o 4 RTX PRO 6000 Blackwell (TP=3/TP=4) o 4 DGX Spark sobre RoCEv2 (TP=4). El paquete incluye además tres capas MTP de borrador para decodificación especulativa y expone una API compatible con OpenAI bajo el nombre `DeepSeek-V4.1-Flash`.

El punto crítico es que este formato no es cargable por Transformers, vLLM, SGLang ni llama.cpp: requiere el ejecutable o la imagen de contenedor de Flare. El repositorio ocupa 1.845,8 GB y está publicado bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto e imagen) con 3 capas MTP de borrador |
| Parametros totales | No disponible (384 expertos enrutados + 1 compartido, top-6) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 con bloques 32x32 y escalas E8M0; MXFP4-CSF inline (escalas de 1 bit); MXFP8 para `lm_head` y `draft_head`; NVFP4 y FP8 en cabezas de borrador (variante gb10) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Paquete firmado Flare (no compatible con safetensors estandar, GGUF, vLLM, SGLang ni llama.cpp) |

Otras especificaciones del checkpoint base: 40 capas, hidden width 5.120, 64 cabezas de atencion, 384 expertos enrutados mas uno compartido, enrutamiento top-6, vocabulario de 129.280 entradas.

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas, ancho oculto de 5.120 y 64 cabezas de atencion. Utiliza 384 expertos enrutados mas un experto compartido con enrutamiento top-6, y dispone de tres capas MTP (multi-token prediction) de borrador que habilitan decodificacion especulativa adaptativa. Los pesos de los expertos se almacenan en MXFP4 con bloques de 32x32 y escalas E8M0, lo que reduce el espacio de almacenamiento y permite mantener residente una fraccion muy alta de los expertos en HBM.

El paquete FLARE no modifica la arquitectura, sino que prepara el checkpoint para cada plataforma: compila kernels, captura grafos de ejecucion y organiza los shards de pesos. En la variante gb300 (una GB300, TP=1) se mantienen los 15.360 paquetes de escalas de expertos residentes en HBM mediante MXFP4-CSF inline con un decodificador de escalas dedicado (Warp-3), 8 capas completas fijadas y 32 dinamicas (13.200 slots en HBM, 99,60%-99,82% de residencia en vivo), con un mover de expertos persistente de 8 SM sobre Grace NVLink-C2C. En gb202 se comparten shards canonicos LCM=12 entre TP=3 y TP=4 dentro de un unico paquete firmado. En gb10 (4x DGX Spark) se usan tablas Engram con sharding por rango (47,22 GiB por rango), prefill y atencion con sharding por filas de 8.192 tokens, y decodificacion especulativa DSpark (7 borradores, capacidad 256, presupuesto 80, cabeza de borrador NVFP4, cabeza Markov FP8 y muestreo paralelo de vocabulario).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto e imagen (pipeline `image-text-to-text`): el modelo acepta entradas de texto e imagen.
- Contexto muy largo: hasta 1.048.576 tokens por peticion.
- Razonamiento y matematicas: la model card del modelo base menciona mejoras en benchmarks de science, GUI y research math.
- Codigo y agentes de programacion: mejoras declaradas en coding-agent y soporte de parallel tool calling.
- Tool calling y function calling en paralelo.
- Capacidades de agente y razonamiento multi-paso (soportado por las mejoras en coding-agent y tool calling paralelo).
- Decodificacion especulativa mediante tres capas MTP de borrador (adaptativa, MTP-7 en gb300, DSpark en gb10).
- API compatible con OpenAI bajo el nombre de modelo `DeepSeek-V4.1-Flash`.
- Multilingue: no disponible (no se detallan idiomas soportados).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite arrastrar historiales extensos, documentacion de producto y politicas internas sin truncar. Adecuado para entornos con SLA largos y necesidad de coherencia entre turnos.
- Generacion de codigo en produccion: soporta tool calling y parallel tool calling, por lo que puede integrarse en pipelines de CI/CD como generador de parches, revisor de PRs o agente que ejecuta herramientas de build y test. Las mejoras declaradas en coding-agent lo orientan a este escenario.
- Agentes de interfaz grafica (GUI) y automatizacion de escritorio: el modelo es multimodal (texto e imagen) y la model card menciona mejoras en GUI, lo que permite interpretar capturas de pantalla y emitir acciones sobre la interfaz.
- Investigacion matematica y cientifica asistida: el modelo declara mejoras en research math y science; con contexto de 1M tokens puede cargar papers completos, derivaciones y datasets de referencia en una sola peticion.
- Analisis de documentos extensos con imagenes: al combinar contexto de 1M tokens y entrada de imagen, es adecuado para procesar informes con graficos, tablas escaneadas y anexos largos en una unica pasada.
- Servicio local de alto rendimiento en DGX: con la variante gb300 se obtienen 90,4K-94,2K tok/s de prefill en frio (32K-140K), 456-486 tok/s en C=1 y 2.982-3.620 tok/s en C=32, lo que permite servir cargas concurrentes en una sola GPU GB300 sin salir del nodo.
- Despliegue en cluster de 4x DGX Spark: la variante gb10 con TP=4 sobre RoCEv2 ofrece 12,77M tokens de KV por rango y 74,0-76,6 tok/s sostenidos en C=1, util para entornos de laboratorio con hardware modesto pero interconectado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento disponibles son de inferencia del runtime Flare, no de calidad del modelo:

| Plataforma | Hardware | Prefill | Decode C=1 | Decode C=32/C=64 | KV tokens |
|---|---|---|---|---|---|
| gb300 | 1x GB300 256 GB (SM103), TP=1 | 90,4K-94,2K tok/s (32K-140K, frio) | 456-486 tok/s (Tetris 585,7 tok/s) | 2.982-3.620 tok/s (C=32) | 5,34M (4,5 GiB) |
| gb202-tp4 | 4x RTX PRO 6000 Blackwell 96 GB, TP=4 | 90,8K | 482 tok/s | 4.380 tok/s (C=64) | 22,38M-22,76M (75,0 GiB) |
| gb202-tp3 | 3x RTX PRO 6000 Blackwell 96 GB, TP=3 | 70,1K | 1.857 tok/s (C=16) | — | 2,02M-2,78M |
| gb10 | 4x DGX Spark, TP=4 sobre RoCEv2 | 10,2K-12,6K tok/s (8K-128K, frio) | 74,0-76,6 tok/s | 578,9 tok/s (C=32 STEM) | 12,77M por rango |

## Requisitos de hardware

- VRAM: el paquete gb300 ocupa 462,33 GiB; gb202 ocupa 481,38 GiB; gb10 ocupa 482,76 GiB. El repositorio completo pesa 1.845,8 GB.
- GPU recomendadas: NVIDIA GB300 256 GB (SM103) en configuracion de una sola GPU; 3 o 4 RTX PRO 6000 Blackwell 96 GB (SM120) en un mismo host; 4x DGX Spark sobre RoCEv2.
- No cabe en GPU de consumo: los requisitos minimos son una GB300 o 3x RTX PRO 6000 Blackwell de 96 GB. No hay soporte para RTX 4090 ni GPUs de 24-48 GB.
- Sistemas operativos: Linux ARM64 para gb300; Linux x86-64 para gb202; gb10 sobre DGX Spark.
- Opciones de despliegue: exclusivamente Flare (ejecutable instalado via repositorio APT firmado o imagen de contenedor `ghcr.io/local-inference-lab/flare:release`, version v0.7.4 o posterior). gb300 requiere Execution ABI 6 y soporte de `persistent_workers`; gb10 requiere RoCE Proxy ABI 15. Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato.
- Latencia y throughput: ver tabla de benchmarks. En gb300, prefill de 90,4K-94,2K tok/s en frio para 32K-140K; en gb10, 10,2K-12,6K tok/s en frio para 8K-128K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-FLARE | No disponible (384 expertos, top-6) | 1.048.576 | MIT | Solo runtime Flare; 1.845,8 GB |
| DeepSeek-V4.1-Flash-1214 (base) | No disponible (mismo checkpoint) | 1.048.576 | MIT | Hugging Face, formato estandar |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

La comparativa con otros modelos de la misma categoria no esta disponible en la informacion proporcionada. El unico punto de comparacion documentado es el propio modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, del que este repositorio es una cuantizacion y empaquetado para Flare.

## Limitaciones y advertencias

- Formato propietario: el paquete no es cargable por Transformers, vLLM, SGLang ni llama.cpp. Solo funciona con el runtime Flare, lo que limita la portabilidad y crea dependencia de NVIDIA y de su version de ABI.
- Integridad del paquete: cada revision es un paquete firmado y autocontenido; hay que mantener `model.safetensors` (metadatos primarios), todos los archivos companion y `publisher.json` con sus nombres originales. No se deben mezclar archivos entre revisiones.
- Requisitos de hardware muy restrictivos: minimo una GB300 de 256 GB o 3x RTX PRO 6000 Blackwell de 96 GB. No hay ruta de despliegue en GPU de consumo.
- Dependencia de versiones especificas del runtime: gb300 exige Execution ABI 6 y `persistent_workers`; gb10 exige RoCE Proxy ABI 15 y Flare v0.7.4 o posterior. La model card menciona dos regresiones de decodificacion especulativa (`device error 1`) corregidas en la revision gb202.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue sin verificar el modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad ni de tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponible.
- Licencia MIT: permite uso comercial, pero el modelo base y el runtime Flare pueden tener condiciones adicionales no detalladas en la informacion proporcionada.
- Tamano del repositorio: 1.845,8 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para su descarga y despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime Flare (NVIDIA, codigo abierto): https://github.com/NVIDIA/flare-local-inference
- Configuracion gb300: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-FLARE/blob/gb300/README.md
- Imagen de contenedor: ghcr.io/local-inference-lab/flare:release
