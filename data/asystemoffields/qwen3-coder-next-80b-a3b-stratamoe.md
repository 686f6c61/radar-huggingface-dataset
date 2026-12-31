# Asystemoffields/Qwen3-Coder-Next-80B-A3B-StrataMoE

## Resumen

Qwen3-Coder-Next 80B-A3B StrataMoE es una cuantizacion experimental del modelo Qwen3-Coder-Next de Alibaba, publicada por el usuario Asystemoffields. No es un modelo nuevo entrenado desde cero, sino un empaquetado alternativo del GGUF `Q4_K_M` de `unsloth/Qwen3-Coder-Next-GGUF` orientado a ejecutar un modelo MoE de 79,67B parametros totales (3B activos) en equipos con 8 GB de RAM y sin GPU dedicada.

El modelo base es un MoE hibrido de codigo para agentes con 48 capas, 512 expertos enrutados por capa (top-10 activos mas 1 experto compartido) y 262.144 tokens de contexto nativo. La innovacion del repositorio es StrataMoE v3: extrae los expertos enrutados a un contenedor de planos progresivos (`.v2.stmoe`), dejando una espina residente pequena (`.spine.gguf`) que cabria en memoria, con reconstruccion sin perdida bit a bit de `Q4_K`/`Q6_K` en modo exacto.

Es relevante ahora porque demuestra una via practica de inferencia de un modelo de 80B sobre hardware muy limitado mediante E/S directa (`io_uring` + `O_DIRECT`), cache de planos y avance progresivo de precision, aunque las cifras proceden de un unico banco de pruebas y el proyecto tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con Gated DeltaNet y Gated Attention (patron 3 x Gated DeltaNet -> MoE + 1 x Gated Attention -> MoE, repetido 12 veces) |
| Parametros totales | 79,67B (modelo base) |
| Parametros activos | ~3B (10 expertos enrutados de 512 por capa + 1 experto compartido) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Base `Q4_K_M` GGUF; planos progresivos `MSB-Q4_K` (2,5 / 3,5 / 4,5 bpw) y `MSB-Q6_K` (2,56 / 4,56 / 6,56 bpw); cache KV documentada como `q8_0` |
| Idiomas soportados | Ingles (etiqueta `language: en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Qwen3-Coder-Next-Q4_K_M.spine.gguf`) + contenedor propietario `.v2.stmoe`, 48,53 GB en total |

## Arquitectura y entrenamiento

El modelo base Qwen3-Coder-Next se describe como un MoE de 48 capas con 512 expertos enrutados por capa (top-10 activos) y un experto compartido, con arquitectura hibrida que alterna bloques recurrentes de estado lineal (Gated DeltaNet) y bloques de atencion con 2 cabezas KV. 36 de las 48 capas usan estado lineal de memoria O(1) y solo 12 mantienen cache KV de atencion, lo que reduce drasticamente el coste de memoria en contexto largo. La model card indica salida directa de codigo sin modo de razonamiento extendido.

La contribucion de este repositorio, StrataMoE v3, no afecta al entrenamiento: reempaqueta los tensores de expertos enrutados (120 tensores `Q4_K` y 24 `Q6_K`, 144 en total) en bitplanes progresivos de 4 KiB alineados, de modo que el usuario puede operar con 2 planos (Base), 3 planos (+P1) o 4 planos (+P0, reconstruccion bit a bit exacta). En ejecucion emplea `io_uring` con `READV` y `O_DIRECT` para evitar la cache de paginas del sistema operativo, una cache de planos dual con sesgo hacia sufijos y un prefill disperso con lectura coalescida. La model card declara 0,00% de duplicacion de pesos (+65 KB sobre 48,53 GB). No se proporcionan datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF, DPO) en la informacion disponible.

## Capacidades

- Generacion de codigo: implementaciones desde cero, refactorizacion con anotaciones de tipo, docstrings y sincronizacion (`RLock`).
- Generacion de texto orientada a tareas de programacion; la model card indica salida de codigo directa sin thinking mode.
- Arquitectura preparada para tareas agenticas segun la descripcion del modelo base ("agentic coding"), aunque la model card no detalla soporte explicito de tool calling ni function calling.
- Contexto largo de 262.144 tokens nativos, util para repositorios completos y conversaciones extensas.
- Multilingue: no disponible; solo se declara ingles.
- Capacidades de vision o audio: no disponibles.
- Modo de precision progresiva: Base (mayor velocidad), +P1 y Exact (sin perdida bit a bit).

## Casos de uso

- Asistente de codigo en portatiles sin GPU dedicada: un modelo de 80B con 3B activos puede ejecutarse a 3-4,4 tok/s con 8 GB de RAM gracias al contenedor StrataMoE y a la lectura `io_uring`, lo que permite uso interactivo local de baja concurrencia.
- Refactorizacion de clases y tipado estatico: la model card documenta una prueba real de refactorizacion `RingBuf` a generico con `RLock` y anotaciones completas, un caso directo para tareas de mantenimiento en repositorios pequenos y medianos.
- Generacion de utilidades de biblioteca (por ejemplo, una cache LRU tipada): utilidad puntual para prototipado offline sin conexion ni coste de API.
- Evaluacion de tecnicas de cuantizacion progresiva: el repositorio sirve como banco de pruebas para comparar planes Base frente a Exact en fluidez, color y coste de E/S.
- Investigacion sobre inferencia MoE asistida por disco: permite validar politicas de cache y coalescencia de expertos en entornos con memoria limitada.
- Despliegue educativo y de bajo presupuesto: ejecutar un modelo de frontera de codigo en hardware consumer para docencia o pruebas de concepto, aceptando latencias de segundos por token.

## Benchmarks y rendimiento

Cifras declaradas por el autor en un Dell Inspiron 14 7435 2-in-1 (AMD Ryzen 5 7530U, 8 GiB LPDDR4X, sin GPU dedicada, NVMe Gen3 x4, Linux, `-t 6 -ctk q8_0 -ctv q8_0 --reserve 900`):

| Modo | Prefill `pp128` | Decode `tg64` | Acierto de Base en cache | Lectura NVMe por token | Fragmentacion de governor |
|---|---:|---:|---:|---:|---:|
| `adaptive` (0 expertos omitidos, 2,93B medios) | 8,92 t/s | 4,40 t/s | 68,8% (5,3% cacheado) | 166,0 MiB (-53%) | 0 |
| `exact` (4,00 b sin perdida) | 8,96 t/s | 2,96 t/s | 63,0% (3,8% cacheado) | 353,5 MiB | 0 |

Desglose de latencia por token en modo `adaptive` (231,0 ms/tok): 97,2 ms de espina residente, 50,8 ms de computo AVX2 de bitplanes de expertos y 83,1 ms de espera de `io_uring`.

Pruebas interactivas documentadas con `llama-cli` (`--temp 0 --seed 42`): generacion de una cache LRU en Python desde cero a 3,1-3,2 tok/s de decode y 4,0 tok/s de prefill; refactorizacion de `RingBuf` a `Generic[T]` con `RLock` a 2,9 tok/s de decode y 8,9 tok/s de prefill.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en GPU; el autor reporta ejecucion en CPU pura con 7,03 GiB de RAM utilizable y una espina residente de 1,60 GiB, dejando aproximadamente 3 GiB libres al sistema operativo.
- Almacenamiento: 48,53 GB de descarga, idealmente en SSD NVMe; la latencia de decode depende directamente del ancho de banda de disco (166-353 MiB por token).
- GPU recomendadas: no disponibles; el repositorio no documenta soporte GPU. Alternativas para el modelo base sin cuantizar no estan cubiertas en la informacion proporcionada.
- Encaje en GPU consumer: no disponible; el caso de uso declarado es CPU con 8 GB de RAM.
- Opciones de despliegue: fork propio de `llama.cpp` en github.com/asystemoffields/stratamoe, con `llama-bench` y `llama-cli` y presets `adaptive` y `exact`. No se documenta soporte en vLLM, Ollama o TGI.
- Latencia y throughput: 4,40 tok/s de decode y 8,92 tok/s de prefill en el equipo de referencia; el modo `exact` baja a 2,96 tok/s de decode.
- Nota: el preset `bitaudit` no es aplicable a modelos con estado recurrente Gated DeltaNet; el autor indica que se sustituye automaticamente por `adaptive`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (StrataMoE v3) | 79,67B totales / 3B activos | 262.144 | 4,40 tok/s decode en CPU 8 GB (benchmark del autor) | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| `Qwen/Qwen3-Coder-Next` (original) | 79,67B totales / 3B activos | 262.144 | No disponible en la informacion | Apache-2.0 | Hugging Face |
| `unsloth/Qwen3-Coder-Next-GGUF` | Mismo modelo base, cuantizaciones GGUF | 262.144 | No disponible; requiere memoria GB de disco | Apache-2.0 | Hugging Face |

Otros modelos de codigo comparables (por ejemplo, series Qwen3-Coder de menor tamano) no aparecen en la informacion proporcionada, por lo que no se incluyen cifras.

## Limitaciones y advertencias

- Es una cuantizacion de proposito especifico, no un modelo nuevo: la calidad final depende del `Q4_K_M` de origen y, en modo `adaptive`, la reconstruccion de expertos no es bit a bit exacta.
- El proyecto es muy reciente (creado y actualizado el mismo dia) y tiene 0 descargas y 0 likes; no hay evidencia de la comunidad sobre estabilidad o correctitud.
- El contenedor `.v2.stmoe` y el runtime son propietarios y requieren un fork de `llama.cpp` distinto del oficial.
- El rendimiento es de 3-4 tok/s en el equipo de referencia: adecuado para uso interactivo unico, no para produccion concurrente ni pipelines de alto volumen.
- El autor advierte que el modo `bitaudit` no funciona con el estado recurrente Gated DeltaNet y se degrada a `adaptive`; no hay verificacion independiente de la reconstruccion sin perdida declarada.
- Solo se declara ingles; el comportamiento en castellano u otros idiomas no esta documentado.
- La licencia Apache-2.0 cubre el modelo base, pero el software de empaquetado (StrataMoE) no incluye terminos de licencia en la informacion disponible.
- Riesgo de alucinacion propio de los modelos de codigo; no se han publicado evaluaciones formales de seguridad, sesgos ni tasas de error.

## Enlaces

- Hugging Face: https://huggingface.co/Asystemoffields/Qwen3-Coder-Next-80B-A3B-StrataMoE
- Runtime y codigo fuente: https://github.com/asystemoffields/stratamoe
- GGUF de origen: https://huggingface.co/unsloth/Qwen3-Coder-Next-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
