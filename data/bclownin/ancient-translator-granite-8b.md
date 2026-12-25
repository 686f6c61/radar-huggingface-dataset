# bclownin/ancient-translator-granite-8b

## Resumen

`bclownin/ancient-translator-granite-8b` (etiquetado internamente como `FT2-G8`) es un adaptador LoRA de PEFT para el modelo base `ibm-granite/granite-4.2-8b` de IBM, orientado a la traduccion automatica de idiomas antiguos a lenguas modernas. Lo firma el usuario `bclownin` y cubre pares como acadio (transliterado) a ingles, egipcio antiguo (transliterado) a aleman, griego antiguo a ingles, latin a ingles, copto a ingles y siríaco clasico a ingles. La mezcla de entrenamiento declarada (`mix-v5`) contiene 74.952 filas paralelas.

El modelo es relevante porque ataca un nicho con poca cobertura en modelos generales: lenguas de bajo recurso historico con escritura transliterada. El adaptador pesa 198,0 MB en FP32 (49.479.680 parametros entrenables, `r=16`, `lora_alpha=32`), de modo que la inferencia se hace cargando el Granite 8B completo en bf16 o cuantizado y superponiendo el LoRA. El autor reporta resultados competitivos en chrF2 en las direcciones con más datos, aunque las direcciones con menos filas (copto, siríaco) no tienen evaluacion publicada.

Segun la informacion disponible, la revision del modelo base usada es `a7042144125ce5ae64f89610e8289647fc000b9a` y la licencia declarada es Apache 2.0. El contexto maximo, los tipos de cuantizacion probados y el numero de parametros activos del modelo base no están detallados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Granite 4.2 8B) + adaptador LoRA (PEFT) |
| Parametros totales | Modelo base Granite 4.2 8B; adaptador 49.479.680 parametros entrenables |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador publicado en safetensors FP32, 198,0 MB) |
| Idiomas soportados | akk (acadio), egy (egipcio antiguo), grc (griego antiguo), la (latin), cop (copto), syr (siríaco clasico), en, de |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA); el modelo base se descarga aparte |

| Dato adicional | Valor |
|---|---|
| Libreria | peft (transformers + peft) |
| Modelo base | `ibm-granite/granite-4.2-8b` |
| Revision del base | `a7042144125ce5ae64f89610e8289647fc000b9a` |
| Dataset de entrenamiento | `mix-v5`, 74.952 filas paralelas |
| Configuracion LoRA | r=16, lora_alpha=32 |
| Tamano del repo | 0,2 GB |
| Descargas / likes | 39 / 0 |
| Creado / actualizado | 2026-12-01 / 2026-12-21 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA montado sobre un Granite 4.2 de 8.000 millones de parametros. No se publican detalles del preentrenamiento del base en la informacion disponible; si se detalla la configuracion del adaptador: `r=16`, `lora_alpha=32`, 49.479.680 parametros entrenables y un peso final de 198,0 MB en precision FP32. La inferencia recomendada es zero-shot (`k=0`), con plantilla de chat de Granite y `enable_thinking=False` (es decir, sin etiquetas think en la salida).

El entrenamiento se realizo sobre `mix-v5`, con 74.952 pares paralelos repartidos de forma desigual entre direcciones: 25.109 filas griego antiguo a ingles, 17.634 acadio a ingles, 17.633 egipcio a aleman, 13.624 latin a ingles, 944 copto a ingles y solo 8 filas siríaco clasico a ingles. Esa distribucion explica el rendimiento observado: las tres direcciones con decenas de miles de filas obtienen resultados solidos, mientras que copto y siríaco se etiquetan como experimentales o sin evaluar. No se mencionan en la informacion proporcionada fases de RLHF, DPO ni otras tecnicas de alineacion adicionales.

La innovacion principal no es arquitectonica sino de evaluacion: el autor usa un conjunto limpio (`CE1` / `CE1b`) con exclusion de coincidencias y remuestreo bootstrap por clusters de familia (2.000 resampleos, semilla 1729) para dar intervalos de confianza al 95 % en chrF2 con `char_order=6, word_order=0, beta=2`.

## Capacidades

- Traduccion acadio (transliterado) a ingles: direccion con mejor resultado declarado (chrF2 46,26 en CE1).
- Traduccion egipcio antiguo (transliterado) a aleman: unica ganadora del autor en CE1 (chrF2 37,52).
- Traduccion griego antiguo a ingles: se apoya en 25.109 filas; rinde fuerte en papireos CE1 (53,59) y algo menos en CE1b (41,04).
- Traduccion latin a ingles: 13.624 filas, chrF2 30,79 en CE1b (zero-shot).
- Traduccion copto a ingles: incluida pero sin evaluacion (944 filas).
- Traduccion siríaco clasico a ingles: experimental, solo 8 filas de entrenamiento.
- Prompt de traduccion controlado con instrucciones en lenguaje natural y salida limitada al texto traducido.
- Compatible con el modo de razonamiento del base, aunque el autor recomienda desactivarlo (`enable_thinking=False`) para traduccion.
- No se documentan capacidades de vision, audio, tool calling ni agentes para este adaptador.

## Casos de uso

- Digitalizacion de archivos de tablillas acadias: el adaptador convierte transliteraciones acadias a ingles con chrF2 46,26 en el conjunto de evaluación, lo que permite clasificar y filtrar rapidamente miles de documentos antes de la revision filologica manual.
- Edicion de textos egipcios antiguos para publicaciones en aleman: al ser la única direccion ganadora declarada en `egy-de` (37,52 chrF2), encaja en flujos editoriales germanoparlantes que requieren borradores de traduccion con salida controlada.
- Analisis de papireos griegos: en el subconjunto de 44 papireos de CE1 obtiene 53,59 chrF2; resulta util como primer paseo de traduccion en proyectos de papirologia online.
- Procesamiento de corpus latinos para humanidades digitales: con 52 segmentos CE1b y 30,79 chrF2, sirve para preanotar colecciones (CTS) antes de revision humana, sobre todo cuando se dispone de corpus de referencia en ingles.
- Enriquecimiento de catalogos bibliotecarios y museisticos: un pipeline que enruta por idioma fuente y llama al adaptador con el prompt fijo reduce costes frente a traductores humanos en tareas de indizacion por palabras clave.
- Investigacion comparativa de modelos de bajo recurso: el repositorio incluye benchmarks y intervalos de confianza reproducibles, lo que lo hace util como punto de partida para experimentos de LoRA en lenguas antiguas.
- Generacion de datos sinteticos paralelos: las traducciones zero-shot con decodificacion voraz pueden filtrarse por chrF y usarse como semilla para aumentar el dataset en las direcciones con mas datos (akk, egy, grc, la).

## Benchmarks y rendimiento

Resultados declarados por el autor con chrF2 greedy (zero-shot `k=0`) y decodificacion determinista:

| Benchmark y direccion | Items | FT2-G8 (8B) | FT1b (3B) | FT2-G12 (12B) | Granite 8B stock | Gemma 4 31B (k=0 / k=3) |
|---|---:|---:|---:|---:|---:|---:|
| CE1 `akk-en` (gated) | 300 | **46,26** [42,79; 49,98] | 42,66 | 45,73 | 12,6 | 24,5 / 28,29 |
| CE1 `egy-de` (gated) | 300 | **37,52** [34,63; 40,81] | 35,06 | 35,03 | 9,6 | 25,3 / 27,23 |
| CE1 `grc-en` (descriptivo) | 44 | 53,59 [48,32; 58,29] | 49,96 | **54,55** | 34,9 | 49,4 / 49,94 |
| CE1b `grc-en` (gated) | 50 | 41,04 [39,13; 42,83] | 39,16 | **42,72** | 36,6 | 44,0 / 43,82 |
| CE1b `lat-en` (gated) | 52 | 30,79 [23,42; 38,96] | 29,35 | **32,15** | 28,7 | 33,0 / 33,01 |

Datos adicionales:

| Metrica | Valor |
|---|---|
| Macro CE1 (`akk-en`, `egy-de`) | 41,89 [39,61; 44,38] frente a 38,86 de FT1b, 40,38 de FT2-G12 y 27,76 de Gemma 31B k=3 |
| CE1 hits-excluded `akk-en` (n=258) | 43,77 (+19,10 frente a Gemma 31B k=0) |
| CE1 hits-excluded `egy-de` (n=292) | 37,36 (+12,13 frente a Gemma 31B k=0) |
| Ganancia frente a FT1b (3B) akk-en | +3,60 [2,24; 5,01] |
| Ganancia frente a FT1b (3B) egy-de | +2,47 [0,30; 4,47] |
| Ganancia frente a FT2-G12 (12B) egy-de | +2,49 [0,42; 4,89] |
| Biblica (300 versiculos) griego NT | 62,49 |
| Biblica (300 versiculos) latin | 54,80 |
| Biblica (300 versiculos) LXX | 55,93 |

No hay cifras de MMLU, HumanEval ni GSM8K; las metricas publicadas son exclusivamente de traduccion.

## Requisitos de hardware

- VRAM estimada: el adaptador es ligero (198 MB FP32), pero hay que cargar el Granite 4.2 8B. En bf16, unas 16 GB de VRAM; en FP16 igual; con cuantizacion 8 bits se puede bajar a ~8-9 GB y en 4 bits a ~5-6 GB. No se publican cifras especificas del autor.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para produccion; una RTX 4090 de 24 GB admite el modelo en bf16 con batching moderado.
- Consumer GPU: cabe en RTX 4090, 4080, 4070 Ti con cuantizacion 4 u 8 bits; en GPUs de 16 GB (RTX 4060 Ti, RTX 5070) es posible con cuantizacion 8 bits y contexto corto.
- Despliegue: PEFT + Transformers es la ruta oficial documentada. Para servidores se puede montar en vLLM o TGI si se fusiona el adaptador en el modelo base o se soporta LoRA dinamico; llama.cpp y Ollama no contemplan por defecto adaptadores PEFT, aunque pueden servir si se exporta el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles.
- Detalles de inferencia recomendados: `max_new_tokens=256`, decodificacion voraz (`do_sample=False`), `enable_thinking=False`, `add_special_tokens=False` y EOS configurado con `eos_token_id` y `<|end_of_text|>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bclownin/ancient-translator-granite-8b` (FT2-G8) | 8B + LoRA | no disponible | Macro CE1 41,89; mejor en akk-en y egy-de | Apache 2.0 | Hugging Face, 39 descargas |
| `FT1b` (3B) del mismo autor | 3B | no disponible | Macro CE1 38,86 | no disponible | no disponible |
| `FT2-G12` (12B) del mismo autor | 12B | no disponible | Macro CE1 40,38; mejor en grc-en y lat-en | no disponible | no disponible |
| `bclownin/ancient-translator-minicpm5-2b-greco-roman` | 2B + LoRA | no disponible | checkpoint dedicado a griego y latin, metricas no detalladas | no disponible | Hugging Face |
| `ibm-granite/granite-4.2-8b` (stock) | 8B | no disponible | chrF2 9,6-36,6 en los mismos pares | Apache 2.0 | Hugging Face, referencia publica |
| `Gemma 4 31B` (stock) | 31B | no disponible | chrF2 24,5-33,0 en los mismos pares | no disponible en la informacion | referencia citada |

Conclusion de la comparativa: el adaptador es mejor que el Granite 8B sin ajuste en todas las direcciones evaluadas y supera a Gemma 4 31B en acadio e egipcio, aunque este ultimo se impone en latin zero-shot (33,01 frente a 30,79) y empata en griego.

## Limitaciones y advertencias

- Evaluacion sesgada por direccion: akk, egy, grc y la tienen decenas de miles de filas; copto (944) y siríaco (8) no tienen datos de evaluacion y el siríaco se declara experimental.
- Las transliteraciones pueden contener convenciones variables segun la fuente (especialmente en acadio y egipcio); el adaptador se entrenó sobre una mezcla concreta y no se detalla su normalizacion.
- Riesgo de alucinacion literal en frases largas o poeticas: los benchmarks estan en chrF2 y no penalizan explicitamente contenido inventado.
- La salida recomendada es solo traduccion; si el modelo base activa el modo de razonamiento, puede devolver razonamiento intermedio y romper el formato esperado, de ahi la recomendacion de `enable_thinking=False`.
- No se publican tasas de alucinacion, sesgo ni cobertura por genero o periodo dentro de cada lengua.
- Requiere cargar el base Granite 4.2 8B con revision fijada (`a7042144125ce5ae64f89610e8289647fc000b9a`); usar otras revisiones invalida las metricas reportadas.
- Licencia Apache 2.0 favorable a uso comercial, pero la informacion sobre condiciones de uso del modelo base no viene detallada en el repo; conviene revisar la licencia de `ibm-granite/granite-4.2-8b` antes de produccion.
- Repositorio con muy pocas descargas (39) y validaciones limitadas: conviene hacer evaluacion propia con un held-out antes de desplegar en produccion.
- No dispone de documentacion sobre cuantizacion, tool calling, agentes ni interfaz via API estandar; el flujo documentado es PEFT + Transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bclownin/ancient-translator-granite-8b
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Informe tecnico del autor: https://huggingface.co/bclownin/ancient-corpus-technical-report
- Checkpoint greco-romano relacionado: https://huggingface.co/bclownin/ancient-translator-minicpm5-2b-greco-roman
- Repo GitHub del autor: https://github.com/b-clown-code/ancient-text-research
