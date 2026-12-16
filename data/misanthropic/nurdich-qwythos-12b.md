# MisAnthropic/nurdich-qwythos-12b

## Resumen

`nurdich-qwythos-12b` es un modelo de lenguaje de 12,87 mil millones de parametros (en BF16 multimodal) creado por MisAnthropic mediante una fusion de tipo frankenmerge con replicacion de capas (`passthrough` en mergekit) a partir de dos modelos de 9B de la familia Qwen3.5. El resultado expande el backbone de texto de 32 a 48 capas, partiendo de la configuracion base de `empero-ai/Qwythos-9B-Claude-Mythos-5-1M` y de las capas iniciales de `nurdich/Qwen3.8-9B-Distill-uncensored-heretic`.

La arquitectura es `Qwen3_5ForConditionalGeneration`, un transformer hibrido que combina atencion lineal y atencion completa con un intervalo de atencion completa cada 4 capas. El modelo hereda una ventana de contexto configurada de 1.048.576 tokens (1M) mediante escalado YaRN con factor 4,0 sobre una longitud original de 262.144 tokens, lo que lo hace relevante para tareas de contexto largo a coste de parametros moderado.

No se ha aplicado entrenamiento posterior a la fusion, por lo que el modelo es un checkpoint crudo pensado como base para fine-tuning o preentrenamiento continuado. La evaluacion formal es escasa: el autor solo reporta comprobaciones de coherencia en `llama-cli` y una prueba de agente superada, sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (hibrida: `linear_attention` + `full_attention`, `full_attention_interval: 4`) |
| Parametros totales | 12.869.594.608 (12,87B) en BF16 multimodal; 12.413.584.128 (~12,41B) en GGUF solo texto |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) via YaRN, `factor: 4.0`, `original_max_position_embeddings: 262144` |
| Tipos de cuantizacion | GGUF `Q4_K_M` (~7,27 GiB, 5,0279 BPW) y BF16; otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (Hugging Face) y GGUF (`llama.cpp`) |

Desglose de parametros (BF16, multimodal): lenguaje (48 capas + embeddings/norms) 11.396.465.408 (~11,40B); `lm_head` 1.017.118.720 (~1,02B); encoder de vision (`visual`) 456.010.480 (~0,46B). Tamano oculto: 4096. Tamano del repositorio: 25,8 GB.

## Arquitectura y entrenamiento

El modelo es un transformer hibrido con atencion lineal y atencion completa intercaladas en bloques de 3x `linear_attention` + 1x `full_attention`, estructura nativa de Qwen3.5. Se construyo con `merge_method: passthrough` en mergekit, sin entrenamiento posterior: tres bloques de 16 capas cada uno, con limites en multiplos de 4 para preservar la estructura de bloques. El bloque 1 toma las capas `[0, 16]` de `nurdich/Qwen3.8-9B-Distill-uncensored-heretic`; el bloque 2 toma `[8, 24]` de `empero-ai/Qwythos-9B-Claude-Mythos-5-1M`; el bloque 3 toma `[16, 32]` del mismo modelo base. Los embeddings, `lm_head`, norms y el encoder de vision provienen integramente de `empero-ai/Qwythos-9B-Claude-Mythos-5-1M`.

No hay datos publicados sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en los modelos originales. Tampoco se ha realizado preentrenamiento continuado tras la fusion, por lo que las capas replicadas no estan adaptadas al nuevo profundidad. El autor lo describe como candidato para fine-tuning o preentrenamiento continuado (depth upscaling completo).

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos.
- Capacidad multimodal de entrada imagen-texto a texto (`image-text-to-text`), con encoder de vision de ~0,46B de parametros.
- Ventana de contexto de 1M tokens, adecuada para documentos extensos y conversaciones de largo alcance.
- Soporte multilingue (ingles y otros idiomas, segun la model card).
- Compatible con endpoints y con el pipeline `text-generation` de Hugging Face.
- Exportacion a GGUF para inferencia en `llama.cpp`, con proyector de vision `mmproj-Qwen3.5-9B-BF16.gguf` compatible.
- El autor reporta que el modelo supero una prueba de agente (agentic sanity check), aunque sin detalle de la metodologia.
- No se documenta soporte explicito de tool calling ni de modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Analisis de documentos de contexto largo: el modelo puede procesar hasta 1M tokens, lo que permite resumir, extraer informacion o responder preguntas sobre libros completos, expedientes o bases de codigo sin trocear el contenido.
- Atencion al cliente automatizada: la ventana de 1M tokens permite mantener conversaciones multi-turno con historial extenso y documentacion de producto integrada en el mismo contexto.
- Generacion y revision de codigo en pipelines de desarrollo: como modelo base para fine-tuning en tareas de programacion, aprovechando la arquitectura hibrida de atencion lineal para reducir coste en secuencias largas.
- Preentrenamiento continuado y depth upscaling: el checkpoint se ofrece explicitamente como punto de partida para convertir las capas replicadas en un modelo de 12B totalmente adaptado mediante entrenamiento adicional.
- Procesamiento de imagenes con texto asociado: el encoder de vision permite tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados y respuesta visual a preguntas.
- Investigacion sobre fusiones de modelos: sirve como caso de estudio reproducible de frankenmerge con replicacion de capas y de su efecto en coherencia y perplejidad.
- Despliegue en entornos con recursos limitados: la version GGUF `Q4_K_M` (~7,27 GiB) permite ejecutar el modelo en GPUs de consumo y en CPUs con `llama.cpp`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las pruebas formales, las de needle-in-a-haystack para contexto largo, las mediciones de perplejidad y evaluaciones mas amplias estan pendientes. Solo se reportan comprobaciones de coherencia en `llama-cli` (carga limpia sin discrepancias de tensores y generacion coherente) y una prueba de agente superada, sin cifras.

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 26 GB para los pesos (12,87B parametros x 2 bytes), mas overhead de activaciones y cache KV; se recomienda un minimo de 32 GB.
- VRAM estimada en GGUF `Q4_K_M`: ~7,27 GiB de pesos, aproximadamente 8-10 GB con contexto moderado; el contexto de 1M tokens incrementa notablemente el consumo de cache KV.
- GPUs recomendadas para BF16: A100 40/80 GB, H100, o dos RTX 4090 de 24 GB en configuracion multi-GPU.
- Cabe en GPU de consumo en cuantizacion `Q4_K_M`: si, en RTX 4090 (24 GB) con holgura y en GPUs de 12-16 GB con contexto reducido.
- Opciones de despliegue: `llama.cpp` (GGUF verificado en `llama-cli`), Hugging Face `transformers` (safetensors), endpoints compatibles de Hugging Face; vLLM, TGI y Ollama no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `nurdich-qwythos-12b` | 12,87B (BF16) / 12,41B (GGUF) | 1M (YaRN) | Apache 2.0 | Hugging Face + GGUF | Frankenmerge sin entrenamiento posterior |
| `empero-ai/Qwythos-9B-Claude-Mythos-5-1M` (base) | ~9B | 1M (configuracion heredada) | no disponible en la informacion | Hugging Face | Modelo base del que se toman embeddings, `lm_head`, vision y bloques 2-3 |
| `nurdich/Qwen3.8-9B-Distill-uncensored-heretic` (base) | ~9B | no disponible | no disponible en la informacion | Hugging Face | Modelo base del bloque 1 (capas 0-16) |
| `qwythos-nurdich-12b` | ~12B | 256K | no disponible en la informacion | Hugging Face | Permutacion alternativa del mismo merge con contexto de 256K |

Los modelos de 9B base son los comparables mas directos; el 12B anade 16 capas replicadas y hereda la ventana de 1M del modelo de empero-ai. No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Al ser un frankenmerge `passthrough` sin entrenamiento posterior, pueden aparecer repeticiones ocasionales y mezcla de estilos en inferencia directa.
- Las capas replicadas no estan adaptadas a la nueva profundidad; el rendimiento real puede no escalar de forma proporcional al aumento de parametros.
- No hay benchmarks ni mediciones de perplejidad publicadas que respalden la calidad del modelo.
- La ventana de 1M tokens es una configuracion de YaRN heredada; no se ha verificado su comportamiento efectivo con pruebas de needle-in-a-haystack.
- Riesgo de alucinacion no cuantificado; el modelo base incluye una variante "uncensored", lo que puede reducir las salvaguardas de contenido.
- El soporte multilingue esta declarado pero no se detalla que idiomas ni con que calidad.
- La licencia Apache 2.0 se hereda de los modelos base; conviene verificar las condiciones de los modelos originales antes de uso comercial.
- El proyector de vision (`mmproj-Qwen3.5-9B-BF16.gguf`) es el original de Qwen3.5-9B y su compatibilidad con las 48 capas no se ha evaluado formalmente.
- El modelo tiene muy poca traccion (112 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que la comunidad no ha validado su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MisAnthropic/nurdich-qwythos-12b
- GGUF y proyector de vision: https://huggingface.co/MisAnthropic/qwythos-12b-frankenmerge-gguf
- Modelo base 1: https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M
- Modelo base 2: https://huggingface.co/nurdich/Qwen3.8-9B-Distill-uncensored-heretic
- Permutacion de 256K: `qwythos-nurdich-12b` (referenciada en la model card, sin URL directa en la informacion disponible)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
