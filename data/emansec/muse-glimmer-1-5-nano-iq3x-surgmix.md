# Emansec/Muse-Glimmer-1.5-Nano-IQ3X-SurgMix

## Resumen

Muse Glimmer 1.5 Nano IQ3X-SurgMix es una cuantización GGUF de precisión mixta del modelo `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored`, publicada por Emansec. El modelo base tiene 27,85B parámetros de texto y 52 capas, y esta versión reduce el peso de 27,58 GiB (`Q8_0`) a 12,68 GiB, un 54,0% menos, sin podar capas ni neuronas. La cuantización combina `IQ3_XXS`, `IQ4_XS`, `IQ4_NL`, `Q6_K` y `Q8_0` según la sensibilidad de cada matriz, calibrada con una importance matrix de 52 capas.

El interés práctico está en que permite ejecutar un modelo de casi 28B parámetros con contexto declarado de 1M tokens y decodificación especulativa DFlash-2 en una única GPU de 16–24 GB, algo que el `Q8_0` original no permite (más de 27,6 GiB de VRAM). El autor reporta 30/30 en su benchmark interno `bench30` y una deriva de perplejidad WikiText-2 del +3,06% frente al `Q8_0`.

Es una ficha de cuantización, no de un modelo nuevo: la arquitectura, el entrenamiento y las capacidades heredadas provienen del modelo base, del que no se dispone de información detallada en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas con atención GQA (ratio 16:1); detalles del modelo base no disponibles |
| Parametros totales | 27.854.794.240 (27,85B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1M tokens (según el autor) |
| Tipos de cuantizacion | GGUF mixta: `IQ3_XXS`, `IQ4_XS`, `IQ4_NL`, `Q6_K`, `Q8_0`; incluye drafter DFlash-2 INT4-Q4_K |
| Idiomas soportados | Inglés, portugués y multilingüe (según etiquetas del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La cuantización preserva las 52 capas completas del modelo base, con 27,85B parámetros de texto. El reparto de bytes del modelo original es asimétrico: los bloques FFN (`gate`, `up`, `down`) concentran el 74,4% de los pesos (20,73B parámetros), la atención el 15,9% (4,43B, con `k`/`v` en solo el 0,64% gracias a GQA 16:1) y el vocabulario (`token_embd` y `output`) el 9,7% (2,69B).

La metodología SurgMix aplica cuatro reglas: (1) importance matrix sin fallos en las 52 capas más `output.weight`, con 40 chunks de `c=512` sobre un corpus mixto de inglés, Python, CUDA, matemáticas, JSON y portugués; (2) capas frontera y bisagra (`L0`, `L36`, `L51`) en `IQ4_NL` a 4,50 bpw; (3) matrices que escriben en el flujo residual (`attn_output`, `ffn_down`) en `IQ4_XS` a 4,25 bpw para evitar error acumulado y preservar los taps de DFlash-2 en `[L1, L13, L25, L37, L49]`; (4) proyecciones redundantes (`ffn_gate/up`, `attn_q/k/v/gate`) en `IQ3_XXS`, con vocabulario protegido (`token_embd` en `Q8_0`, `output` en `Q6_K`). No se modifica el tokenizer ni la arquitectura.

El repositorio incluye además el drafter DFlash-2 INT4-Q4_K de decodificación especulativa por difusión de bloques, que predice varios tokens por paso en lugar de uno autorregresivo. No se dispone de datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional en inglés, portugués y multilingüe.
- Razonamiento y respuesta a instrucciones heredados del modelo base (sin detalles publicados).
- Contexto largo declarado de 1M tokens, con prueba de recuperación tipo needle a 8K superada según el autor.
- Decodificación especulativa mediante el drafter DFlash-2 incluido, con puntos de extracción en cinco capas.
- Modelo "uncensored" según el nombre y las etiquetas del modelo base: menor rechazo de contenido sensible, sin garantías formales.
- Compatible con `llama.cpp` y `llama-server`; etiqueta `endpoints_compatible`.
- No se documentan tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Inferencia local de un modelo de 27,85B en GPU de consumo: con 12,68 GiB de pesos y 14,33 GiB de VRAM totales con DFlash-2, cabe en tarjetas de 16–24 GB donde el `Q8_0` no entra.
- Procesamiento de documentos largos: el contexto de 1M tokens permite analizar libros, expedientes o bases de código completas en una sola pasada, con la recuperación verificada a 8K por el autor.
- Generación de código en local: el corpus de calibración incluye Python y CUDA, y el modelo mantiene el vocabulario en `Q8_0` para evitar deriva en tokens raros de código.
- Asistentes conversacionales multilingües inglés-portugués: el modelo declara soporte para ambos idiomas y multilingüe, adecuado para atención al usuario en esos mercados.
- Despliegue en servidores con presupuesto de VRAM ajustado: `llama-server` con DFlash-2 reporta 72–79 tok/s en el benchmark `seppia_best` a 1M de contexto sobre una NVIDIA L4 de 23 GB.
- Experimentación con decodificación especulativa: el repositorio incluye el drafter DFlash-2, útil para investigar técnicas de difusión de bloques frente a decodificación autorregresiva.
- Entornos con requisitos de contenido permisivo: la variante "uncensored" del modelo base reduce los rechazos en aplicaciones creativas o de investigación.

## Benchmarks y rendimiento

Datos publicados por el autor (GPU NVIDIA L4 de 23 GB, `llama-server`):

| Metrica | Q8_0 (52L) | GSQ-RCO-IQ4_NL (4-bit) | Nano IQ3X-SurgMix |
|---|---:|---:|---:|
| Tamano GGUF | 27,58 GiB (29,61 GB) | 17,00 GiB (18,26 GB) | 12,68 GiB (13,61 GB, -54,0%) |
| VRAM con DFlash-2 | >27,6 GiB (OOM en 23 GB) | 18,65 GiB | 14,33 GiB |
| Perplejidad WikiText-2 (20 ch, c=2048) | 5,7066 ± 0,0967 | 5,7380 ± 0,0974 (+0,55%) | 5,8811 ± 0,0991 (+3,06%) |
| `bench30` greedy | 30/30 (100%) | 30/30 (100%) | 30/30 (100%) |
| `Needle 8K` (1M, L4) | n/a | 19,05 tok/s (PASS) | 22,12 tok/s (+16,1%, PASS) |
| `seppia_best d7` JSON (1M) | n/a | 65,49 tok/s | 72,24 tok/s (+10,3%) |
| `seppia_best d15` pico (1M) | n/a | 73,95 tok/s | 78,86 tok/s (+6,6%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 12,68 GiB de pesos; 14,33 GiB totales con DFlash-2 en `llama-server` según el autor.
- GPU recomendadas: NVIDIA L4 (23 GB) validada por el autor; cualquier GPU de 16–24 GB debería ser suficiente para los pesos, con margen para contexto KV.
- Cabe en GPU de consumo de 16 GB o más (por ejemplo, RTX 4080/4090 de 16–24 GB); no cabe en tarjetas de 8–12 GB sin reducir contexto o comprimir `token_embd` a `Q4_K`/`IQ4_NL` (ahorro adicional de 0,63 GiB, ~12,04 GiB totales).
- Despliegue: `llama.cpp` / `llama-server`; el drafter DFlash-2 requiere el motor CUDA `seppia_best` según la documentación.
- Rendimiento estimado en L4: 22,12 tok/s en `Needle 8K`, 72,24 tok/s en `seppia_best d7` JSON y 78,86 tok/s de pico en `d15`, todos con contexto de 1M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---:|---:|---|---|
| Muse Glimmer 1.5 Nano IQ3X-SurgMix | 27,85B | 1M | 12,68 GiB | Apache 2.0 | Cuantización mixta con DFlash-2 incluido |
| Muse Glimmer 1.5 30B Uncensored (`Q8_0`) | 27,85B | 1M | 27,58 GiB | Apache 2.0 | Modelo base sin cuantizar; no cabe en 23 GB |
| GSQ-RCO-IQ4_NL (4-bit) | 27,85B | 1M | 17,00 GiB | Apache 2.0 | Alternativa uniforme 4-bit del mismo estudio; +0,55% PPL, más lenta |
| Otros modelos de ~30B en GGUF | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- La cuantización introduce una deriva de perplejidad del +3,06% frente a `Q8_0`, dentro del margen del 5% declarado por el autor pero no nula.
- Los benchmarks son internos del autor (`bench30`, `seppia_best`, `Needle 8K`) y se midieron en una sola GPU (L4); no hay evaluación independiente ni benchmarks estándar.
- El modelo base es "uncensored": puede generar contenido sensible o inapropiado y no incorpora salvaguardas estándar; requiere filtros propios en producción.
- El contexto de 1M tokens es una declaración del autor; la prueba de recuperación publicada solo llega a 8K, por lo que el rendimiento real a contextos muy largos no está verificado.
- La licencia Apache 2.0 del repositorio de cuantización no garantiza por sí sola que el modelo base tenga los mismos términos; conviene revisar la licencia de `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored`.
- El uso de DFlash-2 y el motor `seppia_best` está documentado solo para CUDA; en otros backends el rendimiento será inferior.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: es una publicación reciente sin validación comunitaria.
- No se documentan sesgos conocidos del modelo base ni su composición de datos de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Emansec/Muse-Glimmer-1.5-Nano-IQ3X-SurgMix
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- GitHub del autor: https://github.com/emansecio
- LinkedIn del autor: https://www.linkedin.com/in/thiagovelsa
