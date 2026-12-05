# 1of2/bidirlm-omni-2.5b-metal-q4-compact

## Resumen

BidirLM-Omni-2.5B-Embedding es un modelo de embeddings omnímodo desarrollado por BidirLM que proyecta texto, imágenes, vídeo multifotograma, audio y prompts multimodales entrelazados en un espacio vectorial compartido de 2.048 dimensiones, L2-normalizado, mediante atención bidireccional y masked mean pooling. Con 2.500 millones de parámetros, está pensado para tareas de recuperación y búsqueda cross-modal.

Este repositorio concreto, publicado por el usuario 1of2, no es el modelo original sino una reempaquetación cuantizada del mismo (revisión `447a6e31be61b84443144afda21374339ce408e6`) en un único archivo `mmap` de 2,14 GiB para inferencia nativa en Swift + Metal 4 / MetalPerformancePrimitives sobre Apple Silicon (M1–M6+). El backbone activo ocupa 1,15 GiB merced a una mezcla de cuantizaciones UINT4, INT8, FP16 y FP32.

Su relevancia radica en permitir ejecutar un modelo de embeddings omnímodo en Macs con 8 GB de memoria unificada, con paridad de coseno superior a 0,988 frente al oráculo PyTorch BF16/FP32 en las pruebas publicadas, y con paginación bajo demanda de las torres de visión y audio (0 MiB en cargas solo de texto). No es una versión oficial de BidirLM, Qwen ni Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional omnímodo con torres de visión y audio; masked mean pooling |
| Parametros totales | 2.500 millones (2.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la variante Core ML del mismo autor declara 8K) |
| Tipos de cuantizacion | Mezcla: UINT4 asimétrico por grupo-32 (`uint4_g32`), INT8 simétrico por grupo-32 (`int8_g32`), INT8 por fila (`int8_row`) en embeddings, FP16 en stems convolucionales, FP32 en normas, sesgos y tablas de posición |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor binario propietario `BIDIRM01` (`.bidirmetal`), single-file `mmap` de 2,14 GiB; no safetensors ni GGUF |
| Dimension del embedding | 2.048 dimensiones, L2-normalizado |
| Tamano del repositorio | 2,3 GB |
| Requisito de plataforma | macOS 26.2 o superior, Apple Silicon M1–M6+ |
| Runtime requerido | Host que implemente `BIDIRM01` (p. ej. 1of2-ai/BidirLM-Omni-2.5B-Embedding); el repo solo contiene el artefacto |

## Arquitectura y entrenamiento

El modelo base es un transformer omnímodo con atención bidireccional en todas las capas (sin máscara causal) que combina un backbone textual con una torre de visión (patch embedding y deepstack merger) y una torre de audio (CNN con stems convolucionales). La salida se agrega mediante masked mean pooling sobre todos los tokens y se normaliza L2 a 2.048 dimensiones, según el contrato definido en `1_Pooling/config.json`. El repositorio cuantizado distribuye los pesos así: las proyecciones MLP `gate_proj` y `up_proj` de las capas 2–25 (48 tensores) en UINT4 asimétrico por grupo-32; las capas de frontera (0, 1, 26, 27), todas las proyecciones de atención, todos los `down_proj` y todas las lineales de las torres de visión y audio (293 tensores) en INT8 simétrico por grupo-32; los embeddings de tokens en INT8 por fila con paginación bajo demanda; los stems convolucionales de visión y audio (4 tensores) en FP16; y normas, sesgos y tablas de posición (518 tensores) en FP32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La innovación técnica destacable de este artefacto es el formato `BIDIRM01`: cabecera con magic ASCII, tres campos `uint64` little-endian, manifiesto JSON con 864 descriptores de tensores alineados a 256 bytes y payload apto para `MTLDevice.makeBuffer(bytesNoCopy:)`, lo que permite zero-copy y paginación selectiva de las torres multimodales.

## Capacidades

- Generación de embeddings de texto en un espacio vectorial de 2.048 dimensiones.
- Embeddings de imagen, incluyendo resolución dinámica (validado de 100×100 a 1280×736).
- Embeddings de vídeo multifotograma.
- Embeddings de audio (validado con clips de 0,5 s a 9,5 s a 16 kHz y 44,1 kHz).
- Codificación conjunta de prompts multimodales entrelazados (texto + imagen + audio en una misma entrada).
- Recuperación cross-modal: búsqueda texto-a-imagen, texto-a-audio, imagen-a-texto, etc., al compartir espacio vectorial.
- Paginación bajo demanda: las torres de visión y audio no consumen memoria en cargas solo de texto.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-step.

## Casos de uso

- Búsqueda semántica multimodal en Macs de 8 GB: indexar texto, imágenes y audio en un único índice vectorial de 2.048 dimensiones y consultar cross-modalmente sin GPU dedicada, aprovechando la paginación selectiva de las torres.
- Deduplicación y clustering de catálogos multimedia: generar embeddings de imágenes y vídeo en local para agrupar contenido visualmente similar en flujos de trabajo de gestión de activos digitales.
- Recuperación aumentada (RAG) sobre documentos con figuras: indexar texto e imágenes de un corpus técnico en el mismo espacio para que una consulta textual recupere tanto párrafos como diagramas relevantes.
- Búsqueda por similitud de audio: construir un índice de clips de audio (podcasts, grabaciones) y recuperarlos mediante consultas de texto o de otro audio, útil en herramientas de transcripción y archivo.
- Moderación y clasificación de contenido multimodal: comparar embeddings de publicaciones (texto + imagen) contra vectores de referencia de contenido prohibido o duplicado.
- Prototipado de aplicaciones Swift nativas: integrar el modelo en apps macOS mediante el runtime `BIDIRM01` para funciones de búsqueda visual o por voz sin salir del ecosistema Apple ni depender de servicios en la nube.
- Evaluación de pipelines de embeddings: servir como oráculo cuantizado en local para validar implementaciones propias contra el modelo PyTorch de referencia con paridad de coseno superior a 0,988.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan la salida cuantizada contra el oráculo PyTorch BF16/FP32 sobre los mismos fixtures (`receipts/`), midiendo similitud de coseno:

| Benchmark | Resultado | Coseno vs oraculo PyTorch |
|---|---|---|
| Torre de visión (`M-G1`, 7 imágenes dinámicas 100×100–1280×736) | 7 / 7 pass | peor imagen 0,998457; DS0 0,999933; DS1 0,999102 |
| Torre de audio (`M-G2`, 6 clips 0,5 s–9,5 s, 16 kHz y 44,1 kHz) | 6 / 6 pass | peor 16 kHz 0,999453; 44,1 kHz 0,999911 |
| Split `dev` (`M-G3`, 18 ítems de texto, imagen, audio y mixtos) | 18 / 18 pass | media 0,993815; mínimo 0,988831 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB, etc.) en la información disponible. El modelo no es generativo, por lo que esos benchmarks no serían aplicables.

## Requisitos de hardware

- VRAM/memoria unificada: 1,15 GiB de pesos activos del backbone; archivo en disco de 2,14 GiB; las torres de visión y audio se paginan bajo demanda (0 MiB en cargas solo de texto).
- Plataforma obligatoria: Apple Silicon M1–M6+ con macOS 26.2 o superior (Metal 4 + MPP `matmul2d` ABI). No hay soporte para NVIDIA, AMD ni CPU x86.
- Cabe en cualquier Mac con 8 GB de memoria unificada; recomendado para presupuestos ajustados, chips Base/Pro y M5/M6 con NAX.
- Validación física realizada en un Apple M4 Max con macOS 27.2.1; el codegen no-MPP para M1–M6 se verificó offline (`metal-tt` `applegpu_g13s`–`g18g`) y con pruebas de paridad simuladas, pero las mediciones físicas en chips distintos del M4 no están cualificadas.
- Opciones de despliegue: runtime nativo Swift + Metal que implemente el contrato `BIDIRM01` (p. ej. 1of2-ai/BidirLM-Omni-2.5B-Embedding). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Alternativas del mismo autor: variante Q8 (2,39 GiB, 1,40 GiB activos, paridad casi sin pérdida) y bundle Core ML W8A16 (2,8 GB, ANE + GPU, contexto 8K, macOS 15+).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Plataforma |
|---|---|---|---|---|---|
| 1of2/bidirlm-omni-2.5b-metal-q4-compact (este) | 2,5B | no disponible | Texto, imagen, vídeo, audio | Apache 2.0 | Apple Silicon, Metal 4, macOS 26.2+ |
| 1of2/bidirlm-omni-2.5b-metal-q8 | 2,5B | no disponible | Texto, imagen, vídeo, audio | Apache 2.0 | Apple Silicon, Metal 4, macOS 26.2+ |
| 1of2/bidirlm-omni-2.5b-coreml-w8-bundle | 2,5B | 8K | Texto, imagen, vídeo, audio | Apache 2.0 | macOS 15+, ANE + GPU |
| BidirLM/BidirLM-Omni-2.5B-Embedding (original) | 2,5B | no disponible | Texto, imagen, vídeo, audio | Apache 2.0 (según repo derivado) | PyTorch BF16/FP32 |

No se dispone de información sobre modelos comparables de otros autores (p. ej. CLIP, SigLIP, ImageBind o embeddings omnímodos de mayor tamaño) en la información proporcionada; los datos de rendimiento relativos a ellos no están disponibles.

## Limitaciones y advertencias

- No es una versión oficial de BidirLM, Qwen ni Apple; el autor del reempaquetado es un tercero (1of2) y el soporte depende de él.
- El repositorio contiene solo el artefacto del modelo, no un runtime: sin un host que implemente `BIDIRM01` el archivo es inutilizable.
- Requiere macOS 26.2 o superior y Apple Silicon; sin soporte para CUDA, ROCm, CPU x86 ni contenedores Linux.
- Las mediciones físicas solo se han validado en un M4 Max; el rendimiento en M1–M3, M5 y M6 no está cualificado más allá de pruebas simuladas.
- La cuantización Q4 introduce una pérdida de paridad medible: coseno mínimo de 0,988831 en el split `dev`, frente a la paridad casi sin pérdida de la variante Q8; para aplicaciones sensibles a la precisión conviene evaluar la Q8.
- El modelo es exclusivamente de embeddings: no genera texto, no soporta tool calling ni agentes; usarlo para generación produciría resultados inválidos.
- No hay información sobre sesgos, composición del dataset de entrenamiento ni idiomas soportados, lo que impide evaluar riesgos de sesgo lingüístico o cultural.
- La licencia Apache 2.0 permite uso comercial, pero al ser un derivado cuantizado conviene verificar las condiciones del modelo base original antes de desplegarlo en producción.
- El tensor `visual.deepstack_merger_list.2` se omite por ser inalcanzable en el grafo; cualquier modificación del runtime que lo requiera rompería la compatibilidad.
- Se recomienda fijar una revisión concreta en producción y verificar la integridad con `shasum -a 256 -c SHA256SUMS` antes de cargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1of2/bidirlm-omni-2.5b-metal-q4-compact
- Modelo base: https://huggingface.co/BidirLM/BidirLM-Omni-2.5B-Embedding
- Variante Q8: https://huggingface.co/1of2/bidirlm-omni-2.5b-metal-q8
- Variante Core ML: https://huggingface.co/1of2/bidirlm-omni-2.5b-coreml-w8-bundle
- Runtime de referencia: https://github.com/1of2-ai/BidirLM-Omni-2.5B-Embedding
