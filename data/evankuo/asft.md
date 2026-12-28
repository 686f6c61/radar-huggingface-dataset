# evankuo/ASFT

## Resumen

ASFT (Android-Optimized Streaming Format for Tensors) es un formato de contenedor de tensores y un conjunto de artefactos publicados por el usuario evankuo en Hugging Face, orientado a ejecutar modelos generativos de gran tamano (15B-33B) en smartphones Android con presupuestos de RAM estrictos. El repositorio, de 74,9 GB, incluye modelos MiniMax-H3 en INT4 listos para ejecutar, un codificador de texto ligero basado en Qwen3-VL-4B con proyeccion ClipProj v3.1 y scripts de conversion desde SafeTensors INT4 W4A8 a `.asft` v2.

El problema que aborda es doble: por un lado, un modelo INT4 de 14,5 GB no cabe en la RAM de un movil sin que el LMKD (Low Memory Killer) lo termine; por otro, las GPU (Adreno, Mali) y NPU (Hexagon HTP) moviles penalizan entre 3 y 10 veces los pesos en layout row-major o con bloques AoS como los de GGUF Q4_K. ASFT propone un contenedor con alineacion a paginas de 4 KB, streaming capa por capa con eviccion inmediata, layout SoA pre-transpuesto y soporte heterogeneo CPU/GPU/NPU desde un unico fichero.

Es relevante ahora porque demuestra inferencia end-to-end de un DiT de video de 33B (MiniMax-H3 / pi-H3 1.5, 50 capas, 2-step DWD) en un Qualcomm QCS8550 (Snapdragon 8 Gen 2) a 1376x768 y 22 fotogramas en 41 minutos y 19 segundos, frente a 1 hora 36 minutos y 58 segundos de la linea base en SafeTensors INT4, lo que supone una aceleracion de 2,35x con solo un 10% de margen de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Contenedor de tensores alineado a 4 KB con cabecera C fija, blobs contiguos por capa y TOC binario; los modelos servidos son DiT de video MiniMax-H3 (33B, 50 capas) en INT4 W4A8 |
| Parametros totales | 33B en el modelo MiniMax-H3 / pi-H3 1.5 incluido; el codificador de texto Qwen3-VL-4B + ClipProj v3.1 es de 4B (proyecta a 32B, 5120 dimensiones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 W4A8 con escalas de grupo FP16 (`half[K/256, N]`), SmoothQuant y SVDQuant con rango LoRA 32 (`lora_down` y `lora_up`); pesos empaquetados como `uint4[K/32, N]` con desplazamiento +8 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.asft` v2 (formato propietario del repositorio); el conversor acepta entrada en SafeTensors INT4 W4A8 |

## Arquitectura y entrenamiento

ASFT v2 es un contenedor de tres secciones alineadas a paginas de 4 KB. La cabecera, de 4 KB en el offset 0, es una estructura C fija con magic `ASFT0002`, dimensiones, `layers_offset`, `layer_stride` constante, descriptores lineales y `toc_offset`, sin parseo JSON. Cada bloque DiT (`qkv_proj`, `out_proj`, `mlp.fc1`, `mlp.fc2`, con pesos, escalas de grupo, escalas SmoothQuant y el LoRA de SVDQuant) se empaqueta en un blob contiguo alineado a 4 KB que se streamea con `MADV_SEQUENTIAL` a unos 892 MB/s de UFS y se libera tras ejecutarse con `MADV_DONTNEED` o `posix_fadvise`. La seccion auxiliar y de decodificador incluye embeddings globales, AdaLN, normas, adaptadores LoRA y el decodificador RGB `SolH3DWDHead`, de modo que un solo `.asft` ejecuta la generacion completa sin ficheros `.safetensors` externos.

El layout de pesos es SoA pre-transpuesto y comun a cuatro backends: `q_packed` como `uint4[K/32, N]` con 16 bytes por entrada y nibles desplazados +8 al rango [0..15] para desempaquetado en una instruccion; `w_scale` como `half[K/256, N]`; `lora_up` como `half[32, N]` para SAXPY FP16 contiguo en NEON. El mismo fichero alimenta ARM64 CPU con `vdotq_s32` (SDOT) o `i8mm`, Adreno OpenCL con tiling de registros 4x4 FP16 (439 GFLOPS), Adreno Vulkan 1.3 con INT8 `OpSDotAccSat` / `dp4a` (443 GFLOPS) y Qualcomm Hexagon V73 NPU via QNN HTP con cuatro grafos HMX reutilizables con `TileM=512` y 3,2 MB de cache (4,41 TOPS, coseno de 0,999802 frente a FP32). El repositorio no aporta datos sobre el dataset de entrenamiento de los modelos incluidos, el numero de tokens, ni si hubo RLHF o DPO: esos pesos proceden de los modelos MiniMax-H3 y Qwen3-VL-4B originales.

## Capacidades

- Generacion de video con DiT de 33B (MiniMax-H3 / pi-H3 1.5) en resoluciones como 1376x768 o 512x320 con 22 fotogramas, mediante muestreo 2-step DWD y 4-step DWD, y variante Ref2VA 4-step AnyFlow2.
- Decodificacion RGB integrada en el propio contenedor mediante `SolH3DWDHead`.
- Codificacion de texto de un solo paso con Qwen3-VL-4B + ClipProj v3.1: convierte un prompt en embeddings `[L, 5120]` en aproximadamente 14 segundos y sustituye al codificador de texto de 67 GB y 32B.
- Inferencia heterogenea tri-motor sobre un mismo fichero: CPU ARM64, GPU Adreno (OpenCL y Vulkan 1.3) y NPU Hexagon V73 via QNN HTP.
- Streaming de capas con RSS pico constante (unas 2 capas mas activaciones) apto para modelos de 14,5 GB en moviles.
- Conversion de modelos propios con `converter/convert_to_asft.py` desde SafeTensors INT4 W4A8.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, audio ni vision adicionales.

## Casos de uso

- Generacion de video local en movil de gama alta: con el `.asft` tri-motor sobre un Snapdragon 8 Gen 2 se obtiene un video 1376x768 de 22 fotogramas en 41 minutos y 19 segundos, o 6 minutos y 25 segundos a 512x320, sin depender de la nube y con RSS acotado.
- Prototipado de DiT de 33B en dispositivos con 12 GB o menos de RAM: el streaming capa por capa con eviccion via `MADV_DONTNEED` mantiene un pico de dos capas mas activaciones, lo que evita el LMKD durante sesiones largas.
- Pipeline de conversion de modelos propios: `convert_to_asft.py` permite empaquetar un SafeTensors INT4 W4A8 con su adaptador LoRA en un `.asft`, de modo que un equipo puede llevar un modelo interno nuevo al runtime Android sin tocar el codigo del motor.
- Generacion de prompts a bajo coste: `text-encoder-4b-clipproj-v31` reduce el codificador de texto de 67 GB a 2,7 GB y produce los embeddings `.bin` `[L, 5120]` en unos 14 segundos, lo que viabiliza la generacion condicionada en dispositivos con almacenamiento limitado.
- Integracion en aplicaciones Android con motor propio: el repositorio enlaza `scsonic/android-tela` como runtime y aplicacion, lo que sirve de base para incrustar inferencia nativa en una app usando Vulkan 1.3 y QNN.
- Explotacion de NPU Qualcomm en produccion de perifericos: los grafos HMX N-tiled con `TileM=512` y cache de 3,2 MB permiten ejecutar capas de 33B en el HTP con 4,41 TOPS y coseno de 0,999802 frente a FP32, utiles en escenarios con margen termico y de bateria restringido.
- Investigacion de formatos de cuantizacion: el layout SoA `uint4[K/32, N]` con nibles +8 y `lora_up` transpuesto sirve como referencia reproducible para comparar desempaquetado SDOT, `dp4a` y LUT en Hexagon.

## Benchmarks y rendimiento

Rendimiento medido en un Qualcomm QCS8550 (Snapdragon 8 Gen 2) con MiniMax-H3 / pi-H3 1.5 (33B, 50 capas, 2-step DWD), 1376x768, 22 fotogramas:

| Formato y runtime | Tiempo por capa DiT (bloques 1-46) | Total 1376x768 22f | Aceleracion |
|---|---|---|---|
| INT4 `.safetensors` (linea base CPU/OpenCL) | 58,2 s / capa | 1 h 36 min 58 s | 1,00x |
| `.asft` OpenCL W4A16 (680 MHz) | 39,0 s / capa | 1 h 05 min 05 s | 1,49x |
| `.asft` Vulkan 1.3 W4A8 + ARM64 SDOT (hibrido) | 28,3 s / capa | 1 h 00 min 56 s | 1,59x |
| `.asft` Tri-Engine (Hexagon V73 NPU + Vulkan W4A8 + ARM64 SDOT, 10% de CPU libre) | 15,5 s / capa | 41 min 19 s | 2,35x |

Otros datos publicados: a 512x320 y 22 fotogramas, el modo Tri-Engine `.asft` tarda entre 1,85 y 2,38 s por capa y completa el video de 50 capas en 2 pasos mas la decodificacion RGB en 6 min 25 s. Rendimiento de kernels en Adreno: 439 GFLOPS con OpenCL FP16 `mad()` y 443 GFLOPS con Vulkan 1.3 `dp4a`; en Hexagon V73: 4,41 TOPS con error coseno de 0,999802 frente a FP32. Ancho de banda de streaming UFS indicado: aproximadamente 892 MB/s. No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el modelo MiniMax-H3 INT4 mide unos 14,5 GB en disco, pero el streaming capa por capa mantiene un pico de aproximadamente 2 capas mas activaciones, lo que lo hace viable en moviles de 12-16 GB de RAM.
- Dispositivo de referencia: Qualcomm QCS8550 (Snapdragon 8 Gen 2) con Hexagon V73, Adreno y CPU ARM64, validado con los tiempos de la tabla anterior.
- Aceleradores soportados: ARM64 con SDOT e `i8mm`, Adreno via OpenCL y Vulkan 1.3 (INT8 `OpSDotAccSat`), Hexagon V73 via QNN HTP con grafos HMX `TileM=512`.
- Almacenamiento: necesario UFS con 74,9 GB libres para el repositorio completo; los disenos dependen de streaming secuencial a unos 892 MB/s.
- Opciones de despliegue: runtime y app Android en `scsonic/android-tela`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 15,5 s por capa (bloques 1-46) en Tri-Engine a 1376x768; 1,85-2,38 s por capa a 512x320; 14 s por codificacion de prompt con el codificador de 4B.
- No hay datos de requisitos en GPU de escritorio, ni estimaciones para A100, H100 o RTX 4090.

## Comparativa con modelos similares

| Caracteristica | `.safetensors` INT4 | `.gguf` Q4_K | ASFT v2 (`.asft`) |
|---|---|---|---|
| Tamano frente a SafeTensors INT4 | 1,0x | ~1,0x | ~1,0x (sin sobrecoste de peso) |
| Blobs por capa alineados a 4 KB | No (tensores dispersos) | No (monolitico) | Si (streaming de zancada constante) |
| RAM pico en modelos de 33B | Modelo completo (OOM) | Mmap total o parcial | ~2 capas + activaciones |
| Layout SoA pre-transpuesto `[K/32, N]` | No (row-major `[N, K]`) | No (bloques AoS `Q4_K`) | Si (cargas GPU coalescentes de 128 bits) |
| Nibles en binario desplazado +8 | No (desempaquetado con signo) | Sub-escalas complejas | Si (desempaquetado en 1 instruccion) |
| Coste de parseo de cabecera | Parseo JSON | Metadatos KV variables | Cero (struct C fijo de 4 KB + TOC binario) |
| Un solo fichero para CPU + OpenCL + Vulkan + NPU | No | Solo CPU/GPU | Si (ARM64 SDOT + OpenCL + Vulkan 1.3 + QNN HTP) |

Comparativa de modelos servidos frente a alternativas de la misma categoria: no disponible (el repositorio no publica comparaciones con otros DiT de video).

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes y se publico el 25 de diciembre de 2026, con lo que los resultados no cuentan con validacion externa independiente.
- Todos los datos de rendimiento provienen de un unico dispositivo (QCS8550) y de los kernels escritos por el autor; no se han verificado en otros SoC, GPU ni NPU.
- El formato `.asft` v2 es propietario y solo lo consume el runtime `android-tela`; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Los modelos que contiene son Derivados de MiniMax-H3 y Qwen3-VL-4B; aunque la licencia declarada es Apache 2.0, conviene verificar las condiciones de los modelos base antes de un uso comercial.
- La ficha de Hugging Face no declara idiomas soportados, pipeline, contexto ni tipos de cuantizacion mas alla de la documentacion del formato.
- El proceso exige streaming continuo desde UFS; el rendimiento cae si el almacenamiento es mas lento que el medido o si el sistema compite por I/O.
- El modo Tri-Engine se midio con solo un 10% de margen de CPU, por lo que la carga concurrente en el dispositivo puede degradar la latencia.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; son modelos generativos de video y de codificacion de texto sin analisis publicado al respecto.
- El codificador de 4B con ClipProj sustituye a un codificador de 32B; la fidelidad se describe como "cinema-grade" por el autor, sin metrica objetiva publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/evankuo/ASFT
- Runtime y aplicacion Android: https://github.com/scsonic/android-tela
- Paper, blog y demo oficiales: no disponibles.
