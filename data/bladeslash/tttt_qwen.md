# bladeslash/TTTT_Qwen

## Resumen

TTTT_Qwen es un ajuste fino del modelo Qwen3-0.6B-Base (596.049.920 parámetros) realizado por el usuario bladeslash. El proceso consta de dos fases: primero un entrenamiento continuado (CPT) con todos los parámetros sobre hilos del tablón /lgbt/ (también conocido como /tttt/) de 4chan, y después tres ramas independientes de ajuste con LoRA para instrucciones y conversación. El repositorio raíz aloja el checkpoint instruct final, mientras que el resto de fases, cuantizaciones GGUF y ficheros Modelfile de Ollama conviven en el mismo repositorio.

El modelo está orientado a generación de texto en inglés (etiqueta `en`), con una ventana de contexto de 32.768 tokens y licencia Apache 2.0. Su interés es principalmente experimental: sirve como caso de estudio de adaptación de dominio mediante CPT sobre datos no moderados de foro, seguido de alineamiento por SFT con LoRA, y demuestra un flujo completo de publicación con artefactos de inferencia listos para usar (GGUF Q8_0/BF16, Modelfiles de Ollama y soporte para `transformers`).

Dado su tamaño reducido y su naturaleza de experimento de nicho (con 0 descargas y 0 likes en el momento de la consulta), es relevante para quienes investigan sobre ajuste de modelos pequeños a dominios muy específicos, estilos conversacionales informales o evaluaciones de seguridad de modelos entrenados con datos de imageboards.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (`Qwen3ForCausalLM`), 28 capas, hidden size 1024, intermediate 3072, GQA con 16 cabezas de consulta y 8 de clave/valor, `head_dim=128`, `rope_theta=1.000.000` |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (los Modelfiles de Ollama usan `num_ctx=4096` por defecto) |
| Tipos de cuantizacion | GGUF Q8_0 y BF16 incluidos en el repositorio; pesos safetensors en `bfloat16` |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`bfloat16`) y GGUF (`Q8_0` y `BF16`) |

Datos adicionales: vocabulario de 151.936 entradas (embeddings atados, 151.669 entradas en el tokenizador). `bos_token_id=151643`, `eos_token_id=151643`, `pad_token_id=null` en `config.json`; en `tokenizer_config.json`, `eos_token="<|endoftext|>"`, `pad_token="<|endoftext|>"`, `bos_token=null`. Tamaño total del repositorio: 10,4 GB.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B-Base y conserva la arquitectura Qwen3 de tipo decoder-only con atención por grupos (GQA) y RoPE de 1.000.000 de theta. La primera fase consistió en un entrenamiento continuado (CPT) con todos los parámetros sobre hilos de /lgbt/ (datos del dataset `adamo1139/Fal7acy_4chan_archive_JSONL`), finalizando en el paso 686 (`final_model/`). A partir de ese checkpoint se derivaron tres ramas LoRA independientes:

- `sft_model/`: SFT v1, detenida tras 150 pasos y con el mejor paso 100 fusionado.
- `sft_model_v2/`: SFT v2, 250 pasos y mejor paso 200 fusionado.
- Repositorio raíz (`instruct_model`): mezcla de instrucciones y chat, 312 pasos, mejor paso 312 fusionado; es el checkpoint cargado por defecto con `transformers`.

La mezcla de entrenamiento del modelo instruct contiene 9.000 ejemplos en formato `### User:`/`### Assistant:` (procedentes de `yahma/alpaca-cleaned`, según las etiquetas del repositorio) y 1.000 ejemplos de hilos crudos; ningún ejemplo incluye mensaje de sistema. Los directorios `final_model/`, `sft_model/` y `sft_model_v2/` emplean una plantilla de chat de paso directo (concatenación literal de contenidos), mientras que la raíz usa la plantilla `simple-chat`. En `training/` se incluyen estadísticas de datasets, registros del Trainer y curva de pérdida por etapas.

## Capacidades

- Generación de texto en inglés con estilo conversacional e informal, aprendido de hilos de foro.
- Continuación de hilos con formato específico de /lgbt/ (cabecera `### /lgbt/ Thread <id>`, marcadores de post y respuestas).
- Conversación multiturno con la plantilla `### User:` / `### Assistant:` en el checkpoint instruct.
- Razonamiento y resolución de instrucciones genéricas, heredado del ajuste sobre `alpaca-cleaned`.
- Plantillas compatibles con `transformers`, `text-generation-inference` y Ollama (Modelfiles incluidos).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación de ajuste de dominio en modelos pequeños: replicar el pipeline CPT + LoRA SFT sobre otros foros o dominios, usando `final_model/` como ejemplo de checkpoint intermedio y los registros de `training/` para analizar la curva de pérdida.
- Evaluación de seguridad y alineamiento: analizar cómo el entrenamiento sobre datos no moderados de imageboard afecta a las respuestas del modelo, sirviendo como referencia para estudios de deriva estilística y contenido sensible.
- Experimentación con estilo y registro: generar texto con jerga, humor negro o registro coloquial propio de foros, útil para estudios de estilometría o generación creativa de nicho.
- Generación conversacional ligera en local: con cuantización Q8_0 (609,82 MiB) el modelo puede ejecutarse en CPU, portátil o equipos sin GPU mediante Ollama, con el Modelfile `Modelfile.tttt-qwen-instruct` para conversación o los Modelfiles de plantilla cruda para continuar hilos.
- Base para nuevos experimentos de instrucción: partir de `sft_model_v2/` o de la raíz como punto de inicio de nuevos ciclos LoRA sin repetir el CPT completo, ahorrando coste computacional.
- Prototipado de herramientas sobre modelos de paso directo: usar los checkpoints SFT con la plantilla de concatenación literal como ejemplo de integración mínima en pipelines de `transformers` o `text-generation-inference`.
- Banco de pruebas de cuantización: comparar el comportamiento de las variantes Q8_0 y BF16 disponibles en el repositorio (BF16 de 1,20 GB frente a Q8_0 de 639,4 MB) sobre el mismo checkpoint CPT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 596.049.920 parámetros; en `bfloat16` los pesos safetensors ocupan aproximadamente 1,2 GB (el GGUF `base-bf16` mide 1.142,68 MiB / 1,20 GB) y en Q8_0 unos 610 MiB (609,82 MiB / 639,4 MB). Con la caché KV a 32.768 tokens la huella crece; los Modelfiles limitan `num_ctx=4096` para contenerla.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM puede alojar la inferencia en BF16 con contexto moderado.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU actual (por ejemplo, RTX 3060, RTX 4060 o superiores) y también en CPU mediante llama.cpp u Ollama con las cuantizaciones Q8_0.
- Opciones de despliegue: `transformers` (librería declarada, versión de configuración 5.27.1 en raíz/SFT y 5.24.1 en `final_model/`), `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible`), Ollama (con los Modelfiles incluidos) y llama.cpp/GGUF (ficheros Q8_0 y BF16 en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TTTT_Qwen (este) | 596.049.920 | 32.768 | sin benchmarks publicados | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Qwen3-0.6B-Base (modelo base) | ~0,6 B (tamano del checkpoint base) | 32.768 (según la model card) | sin datos en la información disponible | Apache 2.0 (heredada) | Hugging Face |
| Qwen3-0.6B (variante instructiva general) | ~0,6 B | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo detalla el modelo base y este ajuste; no hay datos de rendimiento comparado con alternativas de la misma categoría. Para alineamiento con instrucciones en inglés a este tamaño pueden considerarse otros modelos de la familia Qwen3, pero no se dispone en la información de sus especificaciones concretas.

## Limitaciones y advertencias

- Entrenado sobre hilos no moderados de /lgbt/ de 4chan: las salidas pueden contener lenguaje maduro, jerga coloquial, humor negro y temas sensibles, según el propio aviso del autor.
- No debe usarse como fuente de consejo factual, médico o de salud mental.
- Riesgo de alucinación: es un modelo de 0,6 B sin benchmarks de fiabilidad; se espera un rendimiento limitado en tareas factuales y razonamiento complejo.
- Cobertura de idioma: solo inglés (`en`); no hay garantía de comportamiento en castellano ni en otros idiomas.
- Formato de prompt muy específico: la plantilla de los checkpoints CPT y SFT es de paso directo (concatenación literal); usar una plantilla de chat estándar puede degradar la salida. Solo la raíz incorpora `simple-chat`, y los Modelfiles de plantilla cruda exigen `TEMPLATE "{{ .Prompt }}"` y `PARAMETER stop "<|endoftext|>"`.
- Discrepancias de configuración: `final_model/config.json` tiene `use_cache: false` (heredado del entrenamiento), y `pad_token_id` es `null` en `config.json` mientras que `tokenizer_config.json` define `pad_token="<|endoftext|>"`.
- Contexto práctico reducido en Ollama: los Modelfiles fijan `num_ctx=4096` frente a los 32.768 tokens máximos.
- Licencia Apache 2.0: permite uso comercial, pero el aviso del autor restringe la finalidad a investigación, experimentación y uso creativo o de aficionado, por lo que conviene revisar la adecuación para producción.
- Modelo de nicho con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni benchmarks que respalden su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/bladeslash/TTTT_Qwen
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Dataset de CPT: https://huggingface.co/datasets/adamo1139/Fal7acy_4chan_archive_JSONL
- Dataset de instrucciones: https://huggingface.co/datasets/yahma/alpaca-cleaned
