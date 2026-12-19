# jcartu/WARMIND-NemoChonk-Nano-95B-5090-DUO-FLARE-gb202

## Resumen

WARMIND NemoChonk Nano-95B 5090 DUO (`gb202`) es un checkpoint cuantizado y empaquetado por el usuario jcartu para ejecutar el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` (95B parametros totales, 7B activos, arquitectura MoE) sobre dos GPU consumer RTX 5090 de 32 GB cada una (64 GB de VRAM total). El paquete se distribuye como "core" del runtime propietario Flare (version 0.7.7 o superior) en formato safetensors de 8 bits, con un tamano de repositorio de 58,1 GB.

La propuesta tecnica del autor es doble: por un lado, mover la tabla de embeddings (262K palabras, 1,5 GiB) a RAM del host mediante `--host-embeddings`, lo que reduce la carga por GPU a 27,53 GiB y deja margen bajo el limite util de 31,36 GiB de una RTX 5090; por otro, un conmutador de steering en caliente (`steering_scale`) que permite alternar por peticion entre el modelo original y una variante "WARMIND" sin recargar pesos. Se omite el codificador de vision Pixtral (`--language-model-only`), por lo que el paquete es solo texto.

Es relevante porque demuestra inferencia de un modelo MoE de 95B con contexto muy largo (hasta ~636K tokens estimados) y decodificacion especulativa MTP sobre hardware consumer Blackwell SM120, algo que historicamente ha requerido GPU de datacenter. Conviene senalar que el autor reporta las cifras de rendimiento y que no hay verificacion independiente publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mistral 5, segun el autor), solo texto, con decodificacion especulativa MTP |
| Parametros totales | 95B (segun el nombre del modelo y la model card; recuento sin verificar) |
| Parametros activos | 7B |
| Longitud de contexto | Arquitectura de 1M tokens; ~636.055 tokens estimados residentes en 2x 32 GB, 262.144 verificados en vivo |
| Tipos de cuantizacion | MXFP8 (pesos y draft head), 8-bit; etiquetas MXFP4/MXFP8 en el modelo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (paquete "core" para runtime Flare) |

## Arquitectura y entrenamiento

El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un MoE de 95B parametros totales y 7B activos con arquitectura de contexto de 1M tokens, etiquetado por el autor como Mistral 5. Sobre ese base, este checkpoint aplica cuantizacion MXFP8 compacta (referencia `REC#542` en la model card), absorcion KV-only de MTP (`REC#543`) y kernels especificos para Blackwell SM120 (MoE, FP8 Tensor Core en prefill y steering en linea).

El paquete usa decodificacion especulativa multi-token con `D=3 adaptive (W=64)` MTP y draft head cuantizado en MXFP8, que segun el autor mantiene la tasa de aceptacion completa. La innovacion principal es el conmutador DUO de steering: un parametro de core (`steering_scale`) que va de 0,0 (modelo original) a 1,0 (modo WARMIND) por peticion, sin recargar pesos y con aislamiento de sesion. El autor reporta que el modo WARMIND pasa de 88/100 a 0/100 rechazos con 20/20 en consultas benignas; no se detalla el conjunto de evaluacion ni el metodo de entrenamiento del vector de steering. No hay informacion disponible sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto en modo solo texto (sin vision: el codificador Pixtral se omite deliberadamente en este paquete).
- Razonamiento y generacion de codigo heredados del modelo base; no hay evaluaciones publicadas en la informacion disponible.
- Contexto largo: hasta ~636K tokens estimados en 2x RTX 5090, con 262.144 verificados en vivo.
- Decodificacion especulativa MTP activada por defecto (D=3 adaptive, W=64).
- Conmutacion de steering por peticion (stock vs WARMIND) con `steering_scale`.
- Concurrencia hasta `max_concurrency = 4` segun la configuracion compilada.
- Soporte de tool calling, agentes o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un modelo de 95B en estacion de trabajo: con dos RTX 5090 y 1,5 GiB de RAM del host para embeddings, el modelo cabe integro en GPU (27,53 GiB por tarjeta) y evita intercambio de pesos a RAM o disco, lo que lo hace viable para entornos sin acceso a GPU de datacenter.
- Analisis de documentos extensos: la capacidad de contexto residente (~636K tokens estimados, 262.144 verificados) permite cargar libros tecnicos, expedientes o bases de codigo completas en una sola sesion sin troceado agresivo.
- Servicio multi-cliente de baja concurrencia: con `max_concurrency = 4` y 1.293 tok/s agregados a C=4, es adecuado para equipos pequenos que comparten un servidor local de generacion de texto.
- Evaluacion comparativa de comportamiento con y sin steering: el conmutador DUO permite lanzar la misma peticion en modo stock y en modo WARMIND en el mismo servidor, util para estudios de alineacion y rechazo.
- Prototipado de pipelines de codigo asistido: el modelo base es de proposito general y el paquete mantiene decodificacion especulativa, por lo que sirve para autocompletado y generacion de codigo en local, siempre que se valide la calidad con benchmarks propios.
- Despliegue en entornos con requisitos de soberania de datos: al ejecutarse en hardware propio con licencia Apache 2.0, permite procesar informacion sensible sin salida a la nube.
- Investigacion sobre cuantizacion MXFP8 y MTP: el paquete expone configuracion concreta (`gdp_quantization = mxfp8`, `draft_head_quantization = mxfp8`) que puede reproducirse para estudiar el impacto de la cuantizacion en la aceptacion especulativa.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Metrica | Resultado (gb202-tp2, 2x RTX 5090 32 GB) |
|---|---|
| Prefill 32K (`lil-bench`) | 30.309 tok/s (TTFT 1,08 s) |
| Prefill 128K (`lil-bench`) | 28.395 tok/s (TTFT 4,62 s) |
| Decode C=1 a 0K | 427,0 tok/s |
| Decode C=1 a 64K | 418,6 tok/s |
| Decode C=1 a 128K | 433,3 tok/s |
| Decode C=2 a 0K | 759 tok/s |
| Decode C=4 a 0K | 1.293 tok/s |
| Decode C=4 a 32K | 1.256 tok/s |
| Arranque | 7,1 s |
| VRAM cargada por GPU | 27,53 GiB + 1,5 GiB RAM host |
| Tamano del paquete | 54,14 GiB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: 27,53 GiB por GPU en dos RTX 5090 de 32 GB (limite util 31,36 GiB por tarjeta, margen de 3,83 GiB por GPU) mas 1,5 GiB de RAM del host para embeddings.
- GPU recomendadas: 2x RTX 5090 32 GB (Blackwell SM120) es el objetivo declarado. El autor menciona variantes para 1x o 2x RTX PRO 6000 Blackwell de 96 GB (con vision Pixtral) y para 4x 96 GB (modelos de 422B).
- GPU consumer: si, dos RTX 5090; no cabe en una sola tarjeta de 32 GB segun los datos del autor.
- Despliegue: runtime Flare v0.7.7 o superior con `--deployment gb202-tp2`, `--host-embeddings`, `--language-model-only`, `--core-parameter steering_scale=1.0` y verificacion de claves Ed25519 (`--publisher-keys`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 1,08 s a 32K y 4,62 s a 128K; 427-433 tok/s en decodificacion de un solo flujo; hasta 1.293 tok/s agregados con concurrencia 4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| WARMIND NemoChonk Nano-95B 5090 DUO (este) | 95B totales / 7B activos | 1M arquitectura; ~636K estimados en 2x 32 GB | Apache 2.0 | Solo texto, runtime Flare, cuantizacion MXFP8, steering DUO |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos | 1M | no disponible en esta ficha | Modelo base sin cuantizar ni empaquetar |
| jcartu/WARMIND-NemoChonk-Nano-95B-DUO-FLARE-gb202 | 95B / 7B activos | no disponible | Apache 2.0 (segun etiquetas del autor) | Variante con vision Pixtral para 1x o 2x 96 GB |
| jcartu/WARMIND-NemoChonk-Flash-422B-DUO-FLARE-gb202 | 422B | no disponible | Apache 2.0 (segun etiquetas del autor) | Variante flagship para 4x 96 GB |

No hay datos de rendimiento comparativo entre estas variantes en la informacion disponible.

## Limitaciones y advertencias

- Solo texto: el codificador de vision Pixtral se omite en este paquete; para vision hay que usar la variante hermana.
- Dependencia de un runtime propietario: el paquete requiere Flare v0.7.7+ y verificacion de claves Ed25519; no es portable a vLLM, llama.cpp u otros motores sin conversion.
- Cifras no verificadas: rendimiento, VRAM y contexto maximo son datos del autor; no hay evaluacion independiente ni benchmark de calidad publicado.
- El recuento de parametros aparece marcado como no verificado en la metadata de Hugging Face; no debe inferirse VRAM a partir de el.
- El modo WARMIND (`steering_scale = 1.0`) reduce rechazos de 88/100 a 0/100 segun el autor; esto implica un cambio deliberado del comportamiento de seguridad del modelo base y debe evaluarse antes de uso en produccion.
- Licencia Apache 2.0 en el paquete, pero el modelo base y el runtime Flare tienen sus propias condiciones que deben revisarse por separado.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue sin validacion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El paquete ocupa 54,14 GiB y el repositorio 58,1 GB, lo que exige almacenamiento y ancho de banda considerables para su descarga.
- En equipos con monitor conectado a la GPU 0, el autor recomienda limitar la cache KV (`--kv-cache-limit 2.5G`), lo que reduce el contexto disponible.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-NemoChonk-Nano-95B-5090-DUO-FLARE-gb202
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante con vision (1x/2x 96 GB): https://huggingface.co/jcartu/WARMIND-NemoChonk-Nano-95B-DUO-FLARE-gb202
- Variante 422B: https://huggingface.co/jcartu/WARMIND-NemoChonk-Flash-422B-DUO-FLARE-gb202
- Variante 422B MXFP8: https://huggingface.co/jcartu/WARMIND-NemoChonk-Flash-422B-MXFP8-DUO-FLARE-gb202
- Coleccion WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Repositorio GitHub: https://github.com/jcartu/WARMIND
