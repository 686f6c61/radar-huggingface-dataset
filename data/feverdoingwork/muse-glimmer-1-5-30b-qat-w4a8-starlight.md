# feverdoingwork/Muse-Glimmer-1.5-30B-QAT-W4A8-Starlight

## Resumen

Muse-Glimmer-1.5-30B-QAT-W4A8-Starlight es un pack de pesos cuantizados en 4 bits del modelo multimodal Muse-Glimmer 1.5 30B de meta-models, publicado por el usuario feverdoingwork. No es un checkpoint de Transformers ni de safetensors: es un directorio con formato propietario `glimmer-dirform-1` (un `manifest.json` y 52 ficheros de capas binarios) disenado exclusivamente para el motor de inferencia Starlight, de modo que no funciona en llama.cpp, Ollama, LM Studio ni en el resto de runtimes habituales.

El pack reduce el modelo a 14,38 GiB (15.439.372.278 bytes, 66 ficheros) mediante cuantizacion QAT pura de 4 bits con el esquema `w4_qasym_g256` del propio modelo base, sin capas objetivo en W3. Incluye un drafter especulativo DFlash2 de 5 capas embebido (`all_w3_h128`, vocabulario podado a 65.536 tokens) y una cache KV en tres niveles que usa SSD NVMe, lo que permite sostener la ventana nativa completa de 262.144 tokens en una unica GPU AMD RX 9070 XT de 16 GB.

Su relevancia es practica: demuestra que un modelo de 30B con contexto de 256K y vision opcional puede ejecutarse en hardware consumer AMD (RDNA4, `gfx1201`) a velocidades de decodificacion de entre 47 y 125 tok/s segun el modo de muestreo. La vision es opcional y se ejecuta en CPU con un encoder separado, de forma que el coste en VRAM es cero en conversaciones solo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas (39 capas SWA + 13 capas Global NoPE), multimodal con encoder de vision opcional |
| Parametros totales | 30B (segun el nombre del modelo base; no se detalla desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | W4A8: pesos 4 bits con cuantizacion asimetrica por grupo (`w4_qasym_g256`) generada con QAT; 0 capas objetivo en W3; drafter DFlash2 en W3 (`all_w3_h128`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Starlight `glimmer-dirform-1` (`manifest.json` + `layers/L00.bin` a `L51.bin` + `embed.bin` + `lm_head.bin` + `norms.bin` + carpeta `dflash2_allw3_64k_nosel/`) |
| Tamano del pack | 14,38 GiB (15.439.372.278 bytes, 66 ficheros) |
| Cache KV | 39 anillos SWA en FP16 (78 MiB VRAM, ventana de 2.048 tokens) + 13 anillos Global NoPE en `Q4_G32` con cache de tres niveles en SSD NVMe (1,00 GiB VRAM = 238.400 tokens calientes, 2 GiB RAM, O_DIRECT + CRC32C) |
| Encoder de vision | Externo y opcional: `gatilin/muse-glimmer-1.5-30b-vision-encoder` (3,84 GB BF16), ejecutado en CPU con 0 MiB de VRAM |
| Pipeline | image-text-to-text |
| Libreria | starlight |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |

## Arquitectura y entrenamiento

El modelo base es un transformer de 52 capas con atencion hibrida: 39 capas de atencion con ventana deslizante (SWA, ventana de 2.048 tokens) y 13 capas globales sin positional encoding (Global NoPE). La cache KV separa ambos tipos: las capas SWA mantienen anillos FP16 de 78 MiB en VRAM, mientras que las capas globales usan un anillo cuantizado `Q4_G32` distribuido en tres niveles (VRAM, RAM y NVMe con O_DIRECT y CRC32C), lo que permite alcanzar los 262.144 tokens de contexto con solo 1,00 GiB de VRAM dedicada a la cache global.

El proceso de cuantizacion parte de los pesos QAT del modelo base (`w4_qasym_g256`, 4 bits exactos, sin capas en W3) y anade un drafter especulativo DFlash2 de 5 capas con vocabulario podado a 65.536 tokens y selector eliminado (`dflash2_allw3_64k_nosel`, 995,0 MiB). La tabla de embeddings (661,3 MiB) reside en RAM del host, no en VRAM, y la proyeccion de salida `lm_head.bin` (661,3 MiB) usa el mismo esquema `w4_qasym_g256`. El pack incluye cache de prefijo exacta entre peticiones con snapshots de SWA, DFlash2 y logits en RAM, sin consumo adicional de VRAM. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana nativa de 262.144 tokens.
- Razonamiento multi-paso con modo de pensamiento activable (etiquetas think en el chat template).
- Generacion de codigo y edicion de ficheros, con soporte de cadenas `stop` personalizadas tanto en JSON no streaming como en SSE.
- Matematicas y tareas de resumen, con categorias de benchmark especificas (`math`, `summarization`, `reasoning`, `prose`, `json`, `code`, `file_edit`, `chat`).
- Capacidad multimodal image-text-to-text: procesamiento de imagenes mediante un encoder de vision externo que se ejecuta en CPU (BF16, 0 MiB de VRAM) y se carga de forma perezosa en la primera peticion con imagen.
- Decodificacion especulativa integrada mediante el drafter DFlash2 de 5 capas.
- Cache de prefijo exacta entre peticiones (aciertos medidos de 2.800 ms a 5,3 ms en repeticiones exactas y de 321,1 ms a 4,65 ms, 69x, sobre HTTP).
- Soporte de prefills largos con escalado medido hasta 131.062 tokens de prompt.

## Casos de uso

- Asistente de codigo en local sobre GPU AMD consumer: el pack cabe en una RX 9070 XT de 16 GB y alcanza 116,26 tok/s medianos en la categoria `code` y 168,44 tok/s en `file_edit`, suficiente para edicion interactiva de ficheros en un IDE sin enviar codigo a la nube.
- Analisis de repositorios completos: con 262.144 tokens de contexto nativo y cache de prefijo exacta (repeticiones de 2.311 tokens pasan de 2.800 ms a 5,3 ms), se pueden cargar ficheros enteros o varios modulos y reutilizar el prefijo entre consultas sucesivas.
- Procesamiento de documentos largos con imagenes: documentos escaneados o capturas combinados con texto extenso, usando el encoder de vision en CPU para no restar VRAM al modelo.
- Atencion al cliente multi-turno: la cache de prefijo con anexado multi-turno (888 ms a 47,5 ms) reduce la latencia en conversaciones largas donde el historial crece de forma incremental.
- Generacion de JSON estructurado en pipelines: la categoria `json` rinde 139,05 tok/s medianos y las cadenas `stop` personalizadas permiten cortar la generacion en delimitadores exactos dentro de un flujo de extraccion de datos.
- Razonamiento matematico asistido: 110,91 tok/s medianos en `math` con modo de pensamiento activo, adecuado para resolucion de problemas paso a paso en entornos sin conectividad.
- Prototipado de agentes con contexto muy largo: el anillo KV en SSD NVMe (238.400 tokens calientes en 1,00 GiB de VRAM) permite mantener sesiones de agente con historial extenso sin agotar la memoria de la GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica mediciones de rendimiento del motor Starlight sobre una AMD RX 9070 XT (`gfx1201`, 16 GiB) con `dflash2_allw3_64k_nosel` y `--draft-tokens 15`:

| Metrica | Resultado | Muestreo |
|---|---|---|
| BetterBench weighted decode (3 pasadas, 24/24 ok) | 125,14 tok/s | T=1.0, top_p=0.95, top_k=20, thinking ON |
| Decode Guard greedy (9.153 tokens de prompt, 192 de salida, mediana de 3) | 68,22 tok/s | T=0.0, 3/3 SHA-256 identicos (prefill 2.774 tok/s) |
| Decode Guard owner sampling (9.153 tokens de prompt, 192 de salida, mediana de 3) | 47,47 tok/s | T=1.0, top_p=0.95, top_k=20, thinking ON (prefill 2.773 tok/s) |

Desglose por categoria (mediana / media en tok/s): `file_edit` 168,44 / 164,67; `json` 139,05 / 187,35; `code` 116,26 / 118,38; `math` 110,91 / 126,49; `summarization` 109,65 / 129,79; `chat` 104,93 / 95,82; `prose` 98,82 / 99,67; `reasoning` 73,91 / 85,62.

Escalado de prefill (FP8 E4M3, `hipBLASLt` auto-tuneado):

| Profundidad objetivo | Tokens de prompt | Prefill tok/s |
|---|---:|---:|
| 2.048 | 2.038 | 2.889,6 |
| 8.192 | 8.182 | 2.887,8 |
| 32.768 | 32.757 | 2.596,1 |
| 131.072 | 131.062 | 1.874,0 |

Paridad FP8 frente a FP16 en prefill (2 prompts de 2.048 tokens, greedy): 24/24 tokens identicos, KL 0,000056 en codigo y 0,001206 en prosa, coseno superior a 0,9996.

## Requisitos de hardware

- VRAM estimada: 14,38 GiB de pack, de los cuales las 52 capas ocupan 12,73 GiB en VRAM; los embeddings (661,3 MiB) quedan en RAM del host; la cache KV consume 78 MiB (anillos SWA) mas 1,00 GiB configurable para el anillo global en VRAM.
- GPU recomendada: una AMD RX 9070 XT de 16 GB (`gfx1201`, RDNA4, HIP 7.2) es el unico objetivo validado por el autor; el pack esta optimizado para esa arquitectura y ese driver.
- Cabe en GPU consumer: si, en una RX 9070 XT de 16 GB con configuracion `--max-ctx 262144 --kv-vram-mib 1024 --kv-ram-mib 2048`. No se documenta compatibilidad con GPUs NVIDIA ni con otros modelos consumer.
- RAM del host: al menos 2 GiB para la cache KV en RAM, mas la tabla de embeddings (661,3 MiB) y el encoder de vision en CPU si se usa (3,84 GB BF16).
- Almacenamiento: SSD NVMe con soporte de O_DIRECT y CRC32C para el tercer nivel de la cache KV.
- Opciones de despliegue: exclusivamente el motor Starlight (`glimmer_serve.py`, lanzador `glimmer_cli_gfx1201_616ac6d5cd59dcc5.bin`). No es compatible con vLLM, llama.cpp, Ollama, LM Studio ni TGI.
- Latencia y throughput: 125,14 tok/s en decodificacion ponderada BetterBench, 68,22 tok/s en modo greedy y 47,47 tok/s con muestreo del autor; prefill entre 1.874 tok/s (131K tokens) y 2.889,6 tok/s (2K tokens).
- Vision: encoder en CPU con `CUDA_VISIBLE_DEVICES=-1 HIP_VISIBLE_DEVICES=-1`, 0 MiB de VRAM, carga perezosa en la primera peticion con imagen.

## Comparativa con modelos similares

No se dispone de datos de otros packs cuantizados del mismo modelo base ni de mediciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

| Aspecto | Muse-Glimmer-1.5-30B-QAT-W4A8-Starlight | Muse-Glimmer 1.5 30B (base) | Alternativas de 30B en 4 bits |
|---|---|---|---|
| Parametros | 30B | 30B | No disponible |
| Contexto | 262.144 tokens | 262.144 tokens | No disponible |
| Cuantizacion | W4A8 QAT `w4_qasym_g256` | BF16/FP original | No disponible |
| Tamano en disco | 14,38 GiB | No disponible | No disponible |
| Runtime | Starlight (unico soportado) | No disponible | No disponible |
| Licencia | Apache-2.0 | Apache-2.0 | No disponible |
| Rendimiento medido | 47-125 tok/s en RX 9070 XT | No disponible | No disponible |

## Limitaciones y advertencias

- Compatibilidad restringida: el pack solo funciona en Starlight. No es un checkpoint de Transformers ni safetensors y no esta soportado ni probado en llama.cpp, Ollama, LM Studio o cualquier otro runtime.
- Hardware restringido: las mediciones y el formato estan orientados a una AMD RX 9070 XT (`gfx1201`, RDNA4, HIP 7.2); no se documenta funcionamiento en GPUs NVIDIA, Apple Silicon ni otras AMD.
- La vision requiere descargar y colocar aparte el encoder `gatilin/muse-glimmer-1.5-30b-vision-encoder` en una carpeta `vision_encoder/` junto al pack; sin el, las peticiones con imagen no funcionan.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de fidelidad, MMLU, HumanEval ni GSM8K, por lo que no hay base para estimar la tasa de errores factuales.
- Sesgos: no hay informacion sobre composicion del dataset ni evaluaciones de sesgo del modelo base.
- Idiomas: el campo de idiomas no esta disponible; no se puede confirmar el soporte multilingue mas alla del ingles implicito en los benchmarks.
- La cuantizacion QAT de 4 bits introduce degradacion, aunque el autor reporta paridad FP8/FP16 en prefill (24/24 tokens identicos, coseno superior a 0,9996); no hay comparativa frente a los pesos originales en BF16.
- El contexto de 262.144 tokens depende de la cache KV en SSD NVMe: sin NVMe con O_DIRECT y CRC32C el contexto maximo efectivo sera menor.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; el pack es reciente (creado el 24 de diciembre de 2026) y no cuenta con validacion de terceros.
- Licencia Apache-2.0: permite uso comercial, pero la licencia del modelo base debe verificarse por separado en su repositorio.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/feverdoingwork/Muse-Glimmer-1.5-30B-QAT-W4A8-Starlight
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Encoder de vision: https://huggingface.co/gatilin/muse-glimmer-1.5-30b-vision-encoder
