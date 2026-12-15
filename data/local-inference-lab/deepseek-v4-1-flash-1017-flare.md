# local-inference-lab/DeepSeek-V4.1-Flash-1017-FLARE

## Resumen

DeepSeek-V4.1-Flash-1017-FLARE es un paquete de inferencia firmado para el runtime nativo Flare de NVIDIA, preparado por local-inference-lab a partir del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1017`. No es un modelo nuevo: es una distribucion empaquetada del checkpoint original con pesos precompilados, kernels compilados y grafos de ejecucion capturados, orientada a despliegue tensor-parallel sobre 3 o 4 GPU en hardware Blackwell (RTX PRO 6000 SM120 o DGX Spark GB10).

El modelo base es un transformer de mezcla de expertos (MoE) multimodal texto-imagen con 40 capas, anchura oculta de 5.120, 64 cabezas de atencion, 384 expertos enrutados mas uno compartido, enrutamiento top-6 y un vocabulario de 129.280 entradas. Su ventana de contexto alcanza 1.048.576 tokens por peticion, y el checkpoint almacena los pesos de expertos en MXFP4 con bloques 32x32 y escalas E8M0.

La relevancia de este repositorio es operativa: el formato Flare es incompatible con Transformers, vLLM, SGLang y llama.cpp, por lo que solo puede servirse con el runtime Flare (Rust, sin Python ni compilacion en tiempo de ejecucion). El paquete `gb202` agrupa en una unica revision firmada los despliegues `TP=4` y `TP=3` compartiendo shards canonicos `LCM=12`, con unos 481,3 GiB de tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto e imagen) con 40 capas, 384 expertos enrutados + 1 compartido, top-6 routing, 3 capas MTP draft |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top-6 de 384 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens por peticion |
| Tipos de cuantizacion | MXFP4 en pesos de expertos con bloques 32x32 y escalas E8M0; escalas CSF inline comprimidas sin perdida; variantes alternativas Hybrid TrellisMX a 3,00 bpw y 2,35 bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Flare firmado: `model.safetensors` como primario de metadatos, ficheros companion direccionados por contenido y `publisher.json`; incompatible con GGUF, safetensors estandar de Transformers, vLLM, SGLang y llama.cpp |
| Dimensiones del modelo | hidden width 5.120, 64 cabezas de atencion, vocabulario 129.280 |
| Tamano del repo | 2.297,1 GB (revision `gb202` ~481 GiB; revision `gb10` ~490 GB) |
| Pipeline | image-text-to-text |
| API | Compatible con OpenAI bajo el nombre de modelo `DeepSeek-V4.1-Flash` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas, anchura oculta de 5.120 y 64 cabezas de atencion. Emplea 384 expertos enrutados mas un experto compartido con enrutamiento top-6, y el checkpoint almacena los pesos de expertos en MXFP4 con bloques de 32x32 y escalas E8M0. Incluye tres capas MTP (multi-token prediction) de borrador, lo que habilita decodificacion especulativa sobre el propio modelo. El checkpoint tambien incorpora escalas de expertos CSF inline comprimidas sin perdida.

Flare prepara el checkpoint por plataforma: para `gb202` mantiene esas escalas CSF inline y comparte shards canonicos `LCM=12` entre los despliegues `gb202-tp4` y `gb202-tp3` dentro de un unico paquete firmado; para `gb10` conserva las escalas CSF inline junto a cabezas `.cs` con streaming de pesos en SM121 y colectivos RoCEv2 solapados por row-shard. Cada revision es un paquete autocontenido con firma de publicador verificada antes de cargar, y el runtime ejecuta kernels precompilados y grafos capturados sin Python ni compilacion en tiempo de ejecucion. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto y procesamiento de imagenes (pipeline image-text-to-text).
- Razonamiento y generacion de codigo: no hay datos especificos en la informacion disponible, pero el modelo base es un LLM generalista de gran escala.
- Ventana de contexto de 1.048.576 tokens por peticion, adecuada para documentos extensos y conversaciones de muy largo alcance.
- Decodificacion especulativa mediante tres capas MTP draft integradas en el checkpoint.
- Servicio de API compatible con OpenAI bajo el nombre `DeepSeek-V4.1-Flash`.
- Despliegue tensor-parallel en 3 o 4 GPU (`TP=3`, `TP=4`) y multi-host mediante Orbit.
- Capacidades multilingues: no disponible.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede ingerir libros tecnicos, expedientes completos o bases de codigo enteras en una sola peticion sin troceado ni recuperacion externa, lo que simplifica arquitecturas RAG complejas.
- Procesamiento de imagenes y texto combinados: al ser un pipeline image-text-to-text, sirve para extraccion de informacion de capturas, diagramas o documentos escaneados acompanados de instrucciones textuales largas.
- Servicio local en DGX o estaciones con GPU Blackwell: el paquete `gb202` permite levantar un endpoint compatible con OpenAI sobre 4x RTX PRO 6000 de 96 GB, con 21,96M tokens de KV en cache a `C=64`, util para equipos que necesitan inferencia privada sin salida a la nube.
- Despliegue en cluster de DGX Spark: la revision `gb10` distribuye el modelo en 4 nodos GB10 mediante tensor-parallel sobre RoCEv2, pensada para laboratorios con varios nodos pequenos en lugar de un servidor unico.
- Evaluacion de modelos con contexto masivo: los 2,31M tokens de KV a `C=16` en `gb202-tp3` permiten mantener 128K de contexto nativo con 16 secuencias concurrentes, util en benchmarks de recuperacion en contexto largo.
- Prototipado de agentes sobre API OpenAI: al exponer un endpoint compatible, se puede conectar directamente a frameworks de orquestacion existentes sin adaptadores propios, siempre que el cliente no requiera caracteristicas no documentadas.
- Inferencia de baja latencia en produccion interna: el runtime Rust con kernels precompilados y grafos capturados evita la sobrecarga de Python y la compilacion en caliente, lo que reduce la latencia de arranque y la variabilidad por peticion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son metricas de servido del runtime Flare:

| Despliegue | Hardware | KV en cache | Prefill | Throughput |
|---|---|---|---|---|
| `gb202-tp4` | 4x 96 GB (SM120), `C=64` | 21,96M tokens | 89,1K | 4.420 tok/s en rafaga a `C=64` |
| `gb202-tp3` | 3x 96 GB (SM120), `C=16` | 2,31M tokens (128K x `C=16` nativo) | 16.896 tokens por chunk; 67,6K servidor | 1.894 tok/s |
| Hybrid TrellisMX 3,00 bpw `TP=3` | 3x GPU residente | 20,45M tokens | 51,4K | 2.104-2.166 tok/s a `C=32` |
| Hybrid TrellisMX 2,35 bpw `TP=2` | 2x GPU residente | 7,03M tokens | 31,8K | 1.123-1.144 tok/s a `C=16` |

## Requisitos de hardware

- VRAM: el paquete `gb202` ocupa unos 481,3 GiB y requiere 3 o 4 GPU de 96 GB; la revision `gb10` ocupa unos 490 GB repartidos en 4 nodos DGX Spark.
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB (SM120) en un mismo host para `gb202`; DGX Spark GB10 (SM121) en cuatro hosts para `gb10`.
- GPU de consumo: no cabe en ninguna GPU consumer; el propio repositorio remite a variantes Hybrid TrellisMX de 3,00 bpw y 2,35 bpw para configuraciones de 1 o 2 GPU de 96 GB con offload a RAM de CPU.
- Opciones de despliegue: exclusivamente el runtime Flare (`flare` instalado por paquete APT firmado o imagen `ghcr.io/local-inference-lab/flare:release`, version `v0.7.4`), con `--tp4` o `--tp3` y descarga mediante `flare download --tensor-parallel N`. No es compatible con vLLM, SGLang, llama.cpp, Ollama ni TGI.
- Offload: las variantes TrellisMX permiten offload jerarquico de MoE a RAM de CPU, con presupuestos de KV de hasta 28,69M tokens y configuraciones sin trafico NVMe en equipos de 128-192 GiB de RAM.
- Latencia y throughput: los datos disponibles son los de la tabla de benchmarks; no se publican cifras de latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-FLARE (`gb202`) | MoE 384+1 expertos, top-6; total no disponible | 1.048.576 | Paquete Flare firmado; solo runtime Flare | MIT | Hugging Face, revisiones `gb202` y `gb10` |
| DeepSeek-V4.1-Flash-1017-TrellisMX 3,00 bpw | Mismo modelo base, cuantizado a 3,00 bpw | 1.048.576 | Paquete Flare Hybrid TrellisMX con offload | MIT | Hugging Face, repo hermano |
| DeepSeek-V4.1-Flash-1017-TrellisMX 2,35 bpw | Mismo modelo base, cuantizado a 2,35 bpw | 1.048.576 | Paquete Flare Hybrid TrellisMX con offload | MIT | Hugging Face, repo hermano |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | Mismo modelo base sin empaquetar | 1.048.576 | Checkpoint original | MIT | Hugging Face |

No hay datos de benchmarks de calidad que permitan comparar el rendimiento frente a modelos de otros desarrolladores; la comparativa disponible se limita a variantes de empaquetado y cuantizacion del mismo modelo base.

## Limitaciones y advertencias

- El formato es propietario del runtime Flare: no se puede cargar en Transformers, vLLM, SGLang ni llama.cpp, lo que limita la portabilidad y obliga a usar el ecosistema Flare.
- Los ficheros estan firmados y direccionados por contenido: mezclar ficheros entre revisiones o renombrar el primario, los companion o `publisher.json` invalida el paquete.
- Requisitos de hardware muy elevados: 3 o 4 GPU de 96 GB o cuatro nodos DGX Spark, fuera del alcance de estaciones de trabajo convencionales salvo con las variantes TrellisMX con offload.
- El paquete `gb202` esta construido y probado contra `ghcr.io/local-inference-lab/flare:release` `v0.7.4`; versiones distintas del runtime pueden no ser compatibles.
- No se documentan sesgos conocidos, riesgos de alucinacion ni cobertura de idiomas en la informacion disponible; deben asumirse los del modelo base.
- La licencia MIT permite uso comercial, pero la dependencia del runtime Flare y de sus requisitos de firma debe verificarse antes de integrarlo en produccion.
- Las capacidades de tool calling, agentes y modo de razonamiento no estan confirmadas en la documentacion proporcionada.
- El pipeline declarado es image-text-to-text, pero no se detallan limitaciones de resolucion, numero de imagenes por peticion ni formato de entrada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Runtime Flare (NVIDIA): https://github.com/NVIDIA/flare-local-inference
- Configuracion `gb202`: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-FLARE/blob/gb202/README.md
- Configuracion `gb10`: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-FLARE/blob/gb10/README.md
- Variante Hybrid TrellisMX 3,00 bpw: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-3.00bpw-FLARE
- Variante Hybrid TrellisMX 2,35 bpw: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-FLARE
