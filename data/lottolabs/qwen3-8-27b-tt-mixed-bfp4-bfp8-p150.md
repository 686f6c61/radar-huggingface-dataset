# Lottolabs/Qwen3.8-27B-TT-Mixed-BFP4-BFP8-P150

## Resumen

Lottolabs/Qwen3.8-27B-TT-Mixed-BFP4-BFP8-P150 es un checkpoint cuantizado de forma mixta (BFP4/BFP8 con GPTQ) derivado de Qwen/Qwen3.8-27B, acompañado de un runtime personalizado para una única tarjeta Tenstorrent Blackhole P150. No es un formato estándar: no es GGUF, AWQ, AutoGPTQ/GPTQModel int4, bitsandbytes ni NVFP4, y no se puede cargar con `transformers.from_pretrained()` ni mediante Inference Providers alojados. Es una release experimental de comunidad de Lottolabs, sin relación oficial con Qwen ni con Tenstorrent.

El modelo está pensado para ejecutar un LLM multimodal de 27B parámetros (texto, imagen y vídeo) con contexto nativo de 262 144 tokens sobre un único acelerador P150 con 34,18 GB de DRAM. Para encajar en ese presupuesto de memoria combina cuantización mixta por capas (BFP8 en las matrices GDN `in_proj`, BFP4 vía GPTQ en `lm_head`), caché KV en BFP8 (o V rotada con Hadamard en BFP4 para el perfil de 262K), decodificación especulativa DFlash2 con 5 capas drafter y prefix caching.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de cuantización hardware-specific sobre Tenstorrent, con auditorías de calidad publicadas (KL y dPPL frente a una línea base todo-BFP8) y pruebas de recarga bit-exactas. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B) con capas GDN; runtime Tenstorrent tt-metal/ttnn |
| Parametros totales | 27B (según el nombre del modelo base; no se detalla desglose) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 262 144 tokens (perfil `262k` por defecto); perfil alternativo de 131 072 tokens |
| Tipos de cuantizacion | Mixta BFP4/BFP8: BFP8 en matrices GDN `in_proj_{qkv,z,a,b}`, BFP4 vía GPTQ en `lm_head`, KV BFP8 o V rotada BFP4 (`bfp8_v4r`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint nativo Tenstorrent; no compatible con Transformers, GGUF, AWQ ni bitsandbytes) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen/Qwen3.8-27B (revisión `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`), un transformer con capas GDN. Lottolabs no entrena el modelo: aplica una cuantización mixta hardware-aware y publica un runtime propio sobre tt-metal/ttnn para Blackhole P150. La cuantización se decide por capas: las 48 matrices `in_proj_{qkv,z,a,b}` de las capas GDN se mantienen en BFP8 (una prueba previa con BFP4 en esas matrices empeoró el KL de 0,0581 a 0,0825, +42 %, y fue revertida), mientras que `lm_head` usa BFP4 con GPTQ.

El runtime incorpora decodificación especulativa DFlash2 con 5 capas drafter (en BFP4), prefix caching y captura de trazas de prefill en bloques de 2048 tokens. La release `s27v12-20261203` libera unos 156 MB de DRAM eliminando subidas duplicadas de `q_proj`/`k_proj`/`v_proj` en las capas drafter (~89 MB) y deduplicando las tablas `cos_table`/`sin_table` de 128 a 64 columnas (~67 MB), lo que permite usar KV BFP8 sin rotación en el perfil de 262K. No se aportan datos sobre tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto, razonamiento, código y matemáticas heredados de Qwen3.8-27B.
- Entrada multimodal: texto, imagen y vídeo (pipeline `image-text-to-text`; se verifica con peticiones de visión de 512×512).
- Contexto largo nativo de 262 144 tokens con prefix caching.
- Decodificación especulativa DFlash2 (drafter de 5 capas en BFP4) para acelerar la generación.
- Perfiles de ejecución seleccionables: `8k`, `128k` y `262k`.
- No se documenta soporte de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Procesamiento de documentos largos con imágenes: el perfil de 262K permite introducir manuales, informes o expedientes completos junto con figuras y hacer preguntas sobre el conjunto sin trocear el contexto.
- Análisis de vídeo y flujos visuales: el pipeline `image-text-to-text` acepta vídeo como entrada, útil para resumir grabaciones o extraer eventos de clips.
- Investigación en cuantización hardware-specific: el repositorio publica auditorías KL/dPPL frente a una línea base todo-BFP8, lo que lo convierte en un banco de pruebas reproducible para estudiar el impacto de BFP4 en `lm_head` y de la rotación Hadamard en la caché V.
- Evaluación de despliegue en Tenstorrent: sirve para validar tt-metal/ttnn, DFlash2 y prefix caching sobre una única P150 antes de llevar cargas a producción en ese hardware.
- Generación de código asistida con contexto de repositorio: con 128K o 262K tokens se pueden incluir varios ficheros y trazas de error; el perfil `128k` evita el coste de calidad de la V rotada.
- Chat multi-turno de baja latencia: la decodificación especulativa DFlash2 y el prefix caching reducen el coste de turnos repetidos con prefijos compartidos, aunque el perfil `262k` aplica penalización de calidad a todas las peticiones, incluidas las conversaciones cortas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí se publican métricas de fidelidad de cuantización frente a una línea base todo-BFP8 (`all8`), con 34 registros y 42 129 tokens puntuados:

| Variante (KV BF16, `--vs-bfp8`) | Chat KL / dPPL | Instruct KL / dPPL | Code KL / dPPL | All KL / dPPL / Top-1 |
|---|---|---|---|---|
| `s27v9` (BFP8 GDN + BFP8 `lm_head`) | 0,0759 / +1,08 % | 0,0130 / +0,75 % | 0,0479 / +3,74 % | 0,0581 / +2,57 % / 92,22 % |
| `s27v10` (BFP4 GDN + BFP4 `lm_head`) | 0,1216 / +7,34 % | 0,0181 / +0,75 % | 0,0581 / +4,67 % | 0,0825 / +5,61 % / 90,45 % |
| `s27v11` (BFP8 GDN + GPTQ BFP4 `lm_head`) | 0,0813 / +0,75 % | 0,0158 / +0,78 % | 0,0496 / +3,97 % | 0,0613 / +2,57 % / 91,65 % |

Coste medido de la caché V rotada BFP4 (`bfp8_v4r`) frente a KV BFP8 sin rotación, en el perfil `262k`:

| Métrica | `bfp8` (sin rotar) | `bfp8_v4r` (rotada) | Diferencia |
|---|---|---|---|
| All KL | 0,0816 | 0,0881 | +8,0 % |
| Chat KL | 0,1207 | 0,1343 | +11,3 % |
| Chat dPPL | +8,56 % | +13,42 % | +4,86 pp |
| All dPPL | +6,05 % | +8,00 % | +1,95 pp |
| All Top-1 | 90,51 % | 90,19 % | −0,32 pp |

En la release `s27v12`, la limpieza de DRAM elimina esa penalización en el perfil `262k`: All KL pasa de 0,0881 a 0,0816 (−7,4 %) y Chat KL de 0,1343 a 0,1207 (−10,1 %). Todas las pruebas de recarga bit-exacta (`exact_logits_equal=True`, 95/95 tokens) pasan en las cuatro variantes.

## Requisitos de hardware

- Hardware objetivo único: una tarjeta Tenstorrent Blackhole P150 con 34,18 GB de DRAM. No hay soporte para GPU NVIDIA/AMD ni para Apple Silicon.
- Consumo medido tras el warmup completo en el perfil `262k` con KV BFP8: `paged_kv_bytes = 9,13 GB`, `allocated = 33,34 GB`, `free = 842 MB` (bloque libre mayor de 553,6 MB).
- En `s27v11`, el perfil `262k` con KV BFP8 completo no cabía: pico de 34,17 GB frente a 34,18 GB disponibles, con un déficit de 54,5 MB durante la captura de trazas de prefill en bloques de 2048 tokens. Por eso se usaba la V rotada BFP4, que ahorra 2,15 GB. `s27v12` lo resuelve liberando ~156 MB.
- No cabe en ninguna GPU de consumo: el checkpoint ocupa 118 GB en el repositorio y el despliegue requiere el runtime Tenstorrent.
- Opciones de despliegue: exclusivamente el runtime propio `tt-model serve` con imágenes Docker `lottolabs/qwen27b-tt-p150:ctx5-s27v12` (perfiles `8k` y `128k`) y `lottolabs/qwen27b-tt-p150:ctx6-kv4-s27v12` (perfil `262k`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas; solo se indica que la limpieza de DRAM de `s27v12` no introduce pérdida de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware |
|---|---|---|---|---|---|
| Lottolabs/Qwen3.8-27B-TT-Mixed-BFP4-BFP8-P150 | 27B | 262 144 | Mixta BFP4/BFP8 + GPTQ | Apache 2.0 | Tenstorrent Blackhole P150 |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | BF16 (original) | Apache 2.0 | GPU estándar |
| Checkpoints GGUF/AWQ de Qwen3.8-27B | 27B | depende del runtime | GGUF Q4/Q8, AWQ int4 | Apache 2.0 | GPU/CPU con llama.cpp, vLLM |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto, formato y hardware. Frente al modelo base, esta release sacrifica portabilidad a cambio de ejecución en un único P150; frente a cuantizaciones GGUF/AWQ, ofrece métricas de fidelidad publicadas (KL/dPPL) pero queda restringida al runtime Tenstorrent.

## Limitaciones y advertencias

- Release experimental de comunidad: no es oficial de Qwen ni de Tenstorrent y no hay garantía de mantenimiento.
- No compatible con `transformers.from_pretrained()`, Inference Providers alojados, GGUF, AWQ, AutoGPTQ/GPTQModel int4, bitsandbytes ni NVFP4. Cualquier intento de cargarlo fuera del runtime Tenstorrent fallará.
- El perfil `262k` en releases anteriores (`s27v11` y previas) aplicaba la penalización de la V rotada BFP4 a todas las peticiones, incluidas las conversaciones cortas; en `s27v12` se corrige, pero conviene verificar la imagen Docker en uso.
- Margen de memoria muy ajustado: 842 MB libres tras el warmup en el perfil `262k`. Cualquier aumento de la longitud de contexto, del tamaño de imagen o de las capas drafter puede provocar OOM.
- La cuantización BFP4 en `lm_head` introduce una degradación medible frente a BFP8 (All KL 0,0581 → 0,0613 en `s27v11`); en código el dPPL sube un 3,97 %.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de seguridad, sesgo ni alucinación en la información disponible; son los heredados del modelo base Qwen3.8-27B, no auditados aquí.
- Idiomas soportados: no disponibles en la ficha; no se puede asumir cobertura multilingüe sin verificarla.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el runtime Tenstorrent pueden tener condiciones propias que deben revisarse por separado.
- El repositorio ocupa 118 GB, lo que implica un coste de almacenamiento y descarga considerable para un despliegue de un solo acelerador.

## Enlaces

- Hugging Face: https://huggingface.co/Lottolabs/Qwen3.8-27B-TT-Mixed-BFP4-BFP8-P150
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Evidencia de calidad citada en la model card: `evidence/quality/audit-s27v11-bf16-vs-bfp8.txt` (ruta dentro del repositorio)
- Pruebas de recarga: `checkpoint/equivalence*.json` y `proofs-262k/equivalence*.json` (rutas dentro del repositorio)
- Imágenes de runtime: `lottolabs/qwen27b-tt-p150:ctx5-s27v12` y `lottolabs/qwen27b-tt-p150:ctx6-kv4-s27v12` (incluidas en `runtime-image.tar.gz` del repositorio)
