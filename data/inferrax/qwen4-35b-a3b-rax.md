# Inferrax/Qwen4-35B-A3B-rax

## Resumen

Inferrax/Qwen4-35B-A3B-rax es un checkpoint empaquetado en formato `.rax` v1 del modelo Qwen4-35B-A3B, un transformer híbrido de tipo MoE (mezcla de expertos) con 35.000 millones de parámetros totales y 3.000 millones activos por token. Lo publica el usuario Inferrax como paquete "pull-and-run" para el motor Inferrax, orientado específicamente a Apple Silicon (Metal), e incluye el modelo borrador DFlash2 (`block_size=8`) para decodificación especulativa, que se adjunta automáticamente.

El modelo combina capas GatedDeltaNet con atención GQA dispersa (Sparse-QSA), e incorpora una torre de visión ViT en coma flotante nativa con MRoPE 3D intercalado, lo que le permite procesar imagen y texto. Su relevancia ahora mismo radica en que permite ejecutar un MoE multimodal de 35B en Macs con 16-24 GiB de RAM mediante límites acotados de expertos (`--expert-cap`) y caché KV cuantizada a int8, con cifras publicadas de hasta 320,6 tok/s en decodificación corta y 5.771 tok/s de prefill a 61K de contexto en un M5 Max.

La arquitectura declara 40 capas, `hidden_size=2048`, vocabulario de 248.320 tokens y una longitud máxima de posición de 1M. Los pesos están en precisión nativa de 4 bits para el MoE (afín con grupo de 64, routers y gates de 8 bits) y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: GatedDeltaNet + Sparse-QSA GQA, con torre de visión ViT en float nativo y MRoPE 3D intercalado |
| Parametros totales | 35B (denominación del modelo; 3.263 tensores en el repo) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | Hasta 1M posiciones máximas declaradas; 131K y 65K recomendados en los ejemplos de despliegue |
| Tipos de cuantizacion | Pesos nativos 4-bit afín (MoE, `g64`, routers/gates de 8 bits); KV cache int8 opcional; borrador DFlash2 en mxfp4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rax` v1 (256-byte alineado, SHA-256 por shard), 8 shards + `manifest.rax.json`; repo de 30,69 GiB (29,94 GiB pesos + 0,74 GiB DFlash2) |

Detalles adicionales del layout: 40 capas, `hidden_size=2048`, `vocab=248,320`, 2.366 tensores BF16, 894 U32 y 3 I64. Repo de 33,0 GB en Hugging Face.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que alterna mecanismos de atención lineal (GatedDeltaNet) con atención GQA dispersa (Sparse-QSA) dentro de un bloque MoE de 35B totales y 3B activos. Esta combinación de estado recurrente y atención dispersa está pensada para reducir el coste de contexto largo: la model card reporta prefill de 5.771 tok/s a 61K y 5.014 tok/s a 113K con 0 B de swap en macOS, y un 100 % de acierto en la prueba needle de 4K a 113K. La torre de visión es un ViT en float nativo con MRoPE 3D intercalado, y el repositorio incluye `preprocessor_config.json` para el pipeline `image-text-to-text`.

El checkpoint se distribuye ya cuantizado de forma nativa a 4 bits en la parte MoE (cuantización afín con grupo de 64 y routers/gates a 8 bits), lo que explica que 35B de parámetros ocupen 29,94 GiB en disco. No se indica en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. Sí se documenta el mecanismo de decodificación especulativa: un modelo borrador DFlash2 de 5 capas, con `block_size=8`, que opera sobre las capas `[19, 23, 27, 31, 35]` y se adjunta automáticamente al servir el modelo con Inferrax. También se publican métricas de fidelidad entre motores: 0,01862 de Mean KLD en FP32 y 0,02029 en FP16 frente a Apple MLX FP32, con un 94,3 % de Top-1.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline declarado `conversational`).
- Comprensión de imagen y texto (`image-text-to-text`) mediante torre ViT propia con MRoPE 3D.
- Razonamiento con modo de pensamiento configurable: el CLI `inferrax chat` acepta `--thinking medium`, lo que implica niveles de esfuerzo de razonamiento.
- Generación de código: los benchmarks propios incluyen un conjunto de prompts de programación ("coding decode", 128 tokens de salida).
- Contexto largo con gradación de rendimiento: se publican pruebas de aguja (needle) de 4K a 113K con resultado del 100 %.
- Decodificación especulativa integrada (DFlash2, `block_size=8`) sin configuración manual.
- Servidor compatible con las APIs de OpenAI y Anthropic (`/v1/chat/completions`), lo que facilita el uso de clientes estándar.
- Caché de prefijo persistente en SSD entre sesiones y entre reinicios del servidor, con 0 B de RAM en reposo.
- Atención a ráfagas concurrentes de prefijo compartido: 4 peticiones de 16K con TTFT medio de 0,31 s en caliente y 110,6 tok/s agregados.
- El repositorio incluye lanzadores de CLI para agentes (`claude`, `opencode`, `codex`, `xerxes`, `hermes`), lo que confirma compatibilidad con flujos agénticos.
- No se especifica soporte de tool calling ni function calling de forma explícita en la información disponible.

## Casos de uso

- Asistente de programación local en Mac: el modelo alcanza 320,6 tok/s en decodificación corta con DFlash2 y arranque en frío de 0,22 s, por lo que sirve como backend de un asistente tipo chat de código sin salir del portátil. Se lanzaría con `inferrax chat --thinking medium` o mediante `inferrax launch claude`/`opencode`/`codex`.
- Revisión de código y consultas sobre repositorios grandes: con 1M de longitud máxima declarada y 5.014 tok/s de prefill a 113K, es viable pegar árboles de proyecto o documentos extensos y preguntar sobre ellos con una fidelidad de recuperación del 100 % en la prueba needle publicada.
- Servidor de inferencia compatible OpenAI para equipos pequeños: `inferrax serve` expone `/v1/chat/completions`, de modo que herramientas existentes que hablan la API de OpenAI se conectan sin cambios; la caché de prefijo en SSD reduce un prompt de 7K de 4,54 s a 1,05 s entre reinicios.
- Análisis de capturas y documentos escaneados: al ser un modelo `image-text-to-text` con torre ViT nativa, se puede usar para extracción de datos de facturas, tickets o capturas de pantalla combinando entrada de imagen con preguntas de texto.
- Atención al cliente o chat productivo con pocos usuarios concurrentes: el soporte de ráfagas de prefijo compartido (4 peticiones de 16K con TTFT caliente de 0,31 s) encaja con sesiones que comparten un contexto largo común, como un manual de producto.
- Despliegue en portátiles con poca memoria: con `--expert-cap 4g` el modelo cabe en 8,0-8,6 GiB de RAM y rinde 31-32 tok/s, suficiente para uso interactivo en un Mac de 16 GiB sin swap.
- Flujos agénticos locales con herramientas externas: los lanzadores incluidos invocan CLIs de agentes sobre el servidor local; la combinación de pensamiento configurable y contexto largo permite iteraciones multi-paso sobre el sistema de archivos o el historial del repositorio.
- Evaluación de contexto extremadamente largo en investigación: la caché KV en int8, el límite de longitud configurable a 65K/131K y las métricas de KLD frente a MLX permiten estudios de degradación de atención sin necesidad de GPUs dedicadas.

## Benchmarks y rendimiento

Datos publicados por el autor en Apple M5 Max (GPU de 40 núcleos, CPU de 18 núcleos, 64 GiB de memoria unificada, macOS 27.3, Metal 4.1 NAX), build de release, decodificación voraz, memoria máxima según Mach `phys_footprint` y 0 B de swap. Decodificación con 128 tokens de salida:

| Motor y modo | Decode código | TTFT código | Decode chat | TTFT chat | Arranque en frío | Pico físico |
|---|---:|---:|---:|---:|---:|---:|
| `mlx-rs` (SSD PLE) | 77,1 tok/s | 259,9 ms | 76,7 tok/s | 225,1 ms | 2,3–3,1 s | 19,80 GiB |
| Apple MLX (`mlx 0.32.5`, completo) | 81,5 tok/s | 55,4 ms | 84,9 tok/s | 65,4 ms | ~4,5 s | 19,72 GiB |
| Inferrax | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | 0,22 s (destacado del autor) | no disponible en el extracto |

Otras cifras publicadas en los puntos destacados de la model card:

| Metrica | Valor |
|---|---:|
| Decode corto de código (modo con DFlash2) | hasta 320,6 tok/s (288,0 tok/s con KV en FP16) |
| Arranque en frío | 0,22 s (frente a 16,7–24,6 s en LM Studio) |
| Prefill a 61K | 5.771 tok/s, TTFT 10,63 s |
| Prefill a 113K | 5.014 tok/s, TTFT 22,58 s, decode 212,6 tok/s |
| Aguja (needle) de 4K a 113K | 100 % de acierto |
| RAM con `--expert-cap 4g` | 8,0–8,6 GiB, 31–32 tok/s |
| RAM con `--expert-cap 8g` | 12,0–13,0 GiB, 47–49 tok/s |
| Caché de prefijo SSD (prompt de 7K) | de 4,54 s a 1,05 s (4,34x), bit-exact |
| Ráfaga de 4x16K con prefijo compartido | TTFT medio caliente 0,31 s, 110,6 tok/s agregados, 0 B de swap |
| KLD FP32 / FP16 frente a MLX FP32 | 0,01862 / 0,02029; 94,3 % de Top-1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, DocVQA u otros) en la información disponible.

## Requisitos de hardware

- Plataforma soportada: el motor Inferrax está orientado a Apple Silicon (macOS) con Metal; se compila con `cargo build --release --locked` desde el repositorio de GitHub del proyecto. No se documenta soporte para NVIDIA/ROCm en la información disponible.
- Memoria recomendada según la guía del autor:
  - Mac de 16-24 GiB (M1-M5): `--expert-cap 4g` o `--expert-cap 8g --kv-cache int8 --cc 1`, con pico esperado de 8,0-13,0 GiB.
  - Mac de 32-36 GiB (M1-M5 Pro): `--expert-cap 16g --kv-cache int8 --cc 2 --max-model-len 131k`, con pico de 18,0-22,0 GiB.
  - Mac de 48-128 GiB (Max/Ultra): `--kv-cache int8 --cc 4 --max-model-len 131k` con DFlash2 auto-adjuntado, con pico de 19,0-25,7 GiB.
- Disco: el repositorio ocupa 30,69 GiB (pesos `.rax` + borrador); los ejemplos recomiendan además una caché de prefijo en disco de 32 GiB.
- VRAM en GPU dedicada: no disponible; el modelo no está publicado para CUDA en esta información.
- Opciones de despliegue: `inferrax serve` (API OpenAI y Anthropic en el puerto 8080), `inferrax chat` (chat interactivo en terminal), `inferrax inspect --verify` (verificación SHA-256 de los 8 shards) y `inferrax launch` para CLIs de agentes. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint concreto.
- Rendimiento y latencia: según la tabla de benchmarks anterior; TTFT de 55-260 ms en prompts cortos con motores MLX y prefill de hasta 5.771 tok/s en contexto largo en un M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento publicado | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Inferrax/Qwen4-35B-A3B-rax | 35B / 3B | Hasta 1M declarados; 131K recomendado | 320,6 tok/s decode corto, 5.771 tok/s prefill a 61K (M5 Max) | Apache 2.0 | `.rax` v1, motor Inferrax (Apple Silicon) |
| Qwen4-35B-A3B (checkpoint original) | 35B / 3B | Hasta 1M declarados | No disponible en esta información | No disponible en esta información | No disponible en esta información |
| Apple MLX (misma arquitectura, ejecución completa) | 35B / 3B | No disponible en el extracto | 81,5 tok/s decode de código, ~4,5 s de arranque, 19,72 GiB de pico | No disponible en esta información | Ejecución directa con `mlx 0.32.5` |
| `mlx-rs` (SSD PLE) | 35B / 3B | No disponible en el extracto | 77,1 tok/s decode de código, 2,3-3,1 s de arranque, 19,80 GiB de pico | No disponible en esta información | Motor `mlx-rs` |

La comparativa se limita a los motores de inferencia que el propio autor mide en la model card; no hay datos de modelos de terceros de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no hay información sobre evaluación de sesgos ni sobre la composición del dataset de entrenamiento.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; como todo modelo generativo, puede producir contenido incorrecto, especialmente en contextos muy largos más allá de los 113K medidos.
- Idiomas: la model card no lista idiomas soportados y el campo de idiomas del repositorio figura como no disponible, por lo que no se puede garantizar calidad multilingüe.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios; conviene revisar las obligaciones de redistribución si se empaqueta junto con el motor Inferrax, cuya licencia no consta en esta información.
- Dependencia del motor: el checkpoint usa el formato `.rax` v1 y la librería `inferrax`, por lo que no es consumible directamente por runtime estándar de Hugging Face (transformers, vLLM, llama.cpp) sin conversión.
- Plataforma: orientado a Apple Silicon; no hay ruta CUDA documentada.
- Rendimiento degradado con presupuestos de memoria bajos: con `--expert-cap 4g` la tasa cae a 31-32 tok/s frente a 47-49 tok/s con `--expert-cap 8g` y 212,6 tok/s en el escenario largo de 113K en un M5 Max.
- Contexto efectivo: aunque se declara 1M de posición máxima, los ejemplos de servicio recomiendan 131K o 65K; las pruebas de aguja solo cubren hasta 113K.
- Repositorio recién creado (0 descargas, 0 likes) y etiquetado como posiblemente privado en el flujo de acceso con token de Hugging Face; el proyecto pide `HF_TOKEN` si el repositorio es privado.
- Cuantización a 4 bits nativa: los autores reportan 0,01862 de KLD FP32 frente a MLX FP32 y 94,3 % de Top-1, lo que implica una pérdida medible de fidelidad respecto al modelo de referencia completo.
- Los enlaces de assets (logo, GIF y PNG de benchmarks) no se han verificado; no dependen del funcionamiento del modelo.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Inferrax/Qwen4-35B-A3B-rax
- Motor Inferrax (GitHub): https://github.com/erfanzar/inferrax
- Manifiesto de shards (relativo al repo): `manifest.rax.json`
- Assets de benchmarks y logo (relativos al repo): `assets/logo-dark.png`, `assets/bench-qwen4.gif`, `assets/bench-qwen4-dark.png`
- Modelos inference adicionales: no disponibles en la información proporcionada.
