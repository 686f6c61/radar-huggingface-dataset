# bclownin/ancient-translator-granite-8b

## Resumen

Ancient Translator — Granite 4.2 8B (`FT2-G8`) es un adaptador LoRA para el modelo base `ibm-granite/granite-4.2-8b` de IBM, publicado por el usuario bclownin. Su propósito es la traducción automática de lenguas antiguas —acadio transliterado, egipcio antiguo transliterado, griego antiguo, latín, copto y siriaco clásico— hacia inglés o alemán. El adaptador se entrena sobre un conjunto paralelo propio denominado `mix-v5`, con 74.952 filas, y se distribuye como pesos PEFT en safetensors de 198 MB en FP32 (49.479.680 parámetros entrenables, `r=16`, `lora_alpha=32`).

El modelo resuelve un nicho concreto: la traducción de textos de filología clásica y orientalística donde los modelos generalistas rinden muy por debajo de lo aceptable. Según la model card, `FT2-G8` obtiene el mejor resultado global en las dos direcciones principales del conjunto de evaluación CE1: acadio→inglés (46,26 chrF2) y egipcio→alemán (37,52 chrF2), superando a un adaptador de 3B, a un adaptador de 12B y a Gemma 4 31B en modo zero-shot.

Es relevante ahora porque demuestra que un adaptador LoRA pequeño sobre un modelo abierto de 8B puede superar a modelos mucho mayores en dominios especializados, y porque publica una evaluación con intervalos de confianza bootstrap, comparaciones pareadas y una ablación explícita sobre continued pre-training (CPT) que concluye que este no aporta ganancia tras el SFT. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `ibm-granite/granite-4.2-8b` |
| Parametros totales | 49.479.680 parametros entrenables del adaptador (base de 8B congelada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en FP32; el base admite bfloat16) |
| Idiomas soportados | akk (acadio), egy (egipcio antiguo), grc (griego antiguo), la (latin), cop (copto), syr (siriaco clasico), en (ingles), de (aleman) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y `lora_alpha=32` aplicado sobre el modelo `ibm-granite/granite-4.2-8b` en la revision `a7042144125ce5ae64f89610e8289647fc000b9a`. No se modifica la arquitectura del base: se congela y se inyectan matrices de bajo rango en las capas de atencion y proyeccion segun la configuracion PEFT. El entrenamiento se realiza sobre `mix-v5`, un corpus paralelo de 74.952 filas repartidas de forma desigual: 25.109 para griego antiguo→ingles, 17.634 para acadio→ingles, 17.633 para egipcio→aleman, 13.624 para latin→ingles, 944 para copto→ingles y solo 8 para siriaco→ingles.

La model card documenta una ablacion relevante (piloto `T459`): se probo un continued pre-training (CPT) de 15 millones de tokens en dominio antiguo (13,5M de V10 `r5` sobre 8 lenguas antiguas mas 1,5M de replay `oasst2`) seguido de la misma receta de SFT. Aunque el CPT redujo drasticamente el bits-per-character en held-out (acadio de 2,829 a 1,629; egipcio de 6,511 a 3,009), tras el SFT no produjo ganancia en las cuatro direcciones evaluadas (resultado etiquetado como `CPT_NO_GAIN`, macro agrupado +0,30). Por ello la version publicada usa el Granite 8B original sin CPT. La inferencia recomendada es zero-shot (`k=0`) con plantilla de chat de Granite y `enable_thinking=False`, con decodificacion greedy.

## Capacidades

- Traduccion de acadio transliterado a ingles, con el mejor resultado del conjunto de evaluacion CE1 (46,26 chrF2).
- Traduccion de egipcio antiguo transliterado a aleman (37,52 chrF2), unica direccion en la que el modelo gana en CE1.
- Traduccion de griego antiguo a ingles, tanto en papeles (53,59 chrF2 en CE1) como en textos del Canon of the Greek New Testament (41,04 chrF2 en CE1b).
- Traduccion de latin a ingles en modo zero-shot (30,79 chrF2 en CE1b).
- Traduccion de copto a ingles (sin evaluacion publicada, 944 filas de entrenamiento).
- Traduccion experimental de siriaco clasico a ingles (solo 8 filas, marcado como experimental).
- Generacion de texto y razonamiento heredados del modelo base Granite 4.2 8B, aunque no se documentan en la model card.
- Soporte de tool calling y function calling: no documentado para este adaptador (el base podria soportarlo, pero no se especifica).
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues limitadas a los pares listados; no se documenta traduccion entre lenguas antiguas directamente.

## Casos de uso

- Digitalizacion de tablillas cuneiformes: el adaptador traduce transliteraciones acadias a ingles con 46,26 chrF2, lo que permite procesar lotes de textos de archivos asiriologicos y generar borradores de traduccion para revision filologica.
- Analisis de papiros griegos: con 53,59 chrF2 en el conjunto CE1 de papiros, es adecuado para pre-traducir fragmentos documentales y literarios antes de la edicion critica.
- Edicion de textos egipcios para publicaciones en aleman: unico modelo del conjunto evaluado que gana en la direccion `egy->de` (37,52 chrF2), util para proyectos germanofonos de egiptologia.
- Corpus patristicos y biblicos en griego y latin: los resultados en el conjunto Bible held-out (62,49 para `grc_nt`, 55,93 para `lxx`, 54,80 para latin) lo hacen util para alinear versiones y generar traducciones de referencia en estudios teologicos.
- Ensenanza de lenguas clasicas: permite generar traducciones de apoyo y glosas para estudiantes de latin y griego, con la ventaja de que el adaptador es pequeno (198 MB) y se puede desplegar en infraestructura modesta.
- Investigacion en linguistica historica: la evaluacion con intervalos de confianza y comparaciones pareadas permite usar el modelo como linea base reproducible en experimentos de traduccion de lenguas de bajos recursos.
- Pre-procesado de archivos documentales coptos: aunque sin evaluacion, las 944 filas de entrenamiento permiten generar borradores para catalogacion de manuscritos coptos.

## Benchmarks y rendimiento

Resultados zero-shot (`k=0`) con chrF2 greedy a nivel de corpus (`sacrebleu`, `char_order=6, word_order=0, beta=2`), intervalos de confianza al 95% con 2.000 remuestreos bootstrap por conglomerados de familia (`seed=1729`).

| Benchmark y direccion | Items | FT2-G8 (8B) | FT1b (3B) | FT2-G12 (12B) | Granite 8B stock | Gemma 4 31B (k=0 / k=3) |
|---|---:|---:|---:|---:|---:|---:|
| CE1 `akk-en` (gated) | 300 | **46,26** [42,79; 49,98] | 42,66 | 45,73 | 12,6 | 24,5 / 28,29 |
| CE1 `egy-de` (gated) | 300 | **37,52** [34,63; 40,81] | 35,06 | 35,03 | 9,6 | 25,3 / 27,23 |
| CE1 `grc-en` (descriptivo) | 44 | 53,59 [48,32; 58,29] | 49,96 | **54,55** | 34,9 | 49,4 / 49,94 |
| CE1b `grc-en` (gated) | 50 | 41,04 [39,13; 42,83] | 39,16 | **42,72** | 36,6 | 44,0 / 43,82 |
| CE1b `lat-en` (gated) | 52 | 30,79 [23,42; 38,96] | 29,35 | **32,15** | 28,7 | 33,0 / 33,01 |

Datos adicionales reportados:

- Macro CE1 (`akk-en`, `egy-de`): 41,89 [39,61; 44,38] frente a FT1b 38,86, FT2-G12 40,38 y Gemma 31B `k=3` 27,76.
- Ganancias pareadas frente a FT1b (3B): +3,60 en `akk-en`, +2,47 en `egy-de`, +3,63 en CE1 `grc-en`, +1,87 en CE1b `grc-en`, +1,44 en CE1b `lat-en`.
- Frente a FT2-G12 (12B) en egipcio: +2,49 [+0,42; +4,89], con FT2-G8 como ganador claro en `egy->de`.
- Frente a Gemma 4 31B `k=0`: +21,7 en `akk-en`, +12,2 en `egy-de`, +4,2 en CE1 `grc-en`.
- CE1 con aciertos excluidos (`n=258 akk`, `n=292 egy`): `akk-en` 43,77 (+19,10 frente a Gemma 31B `k=0`), `egy-de` 37,36 (+12,13).
- Bible held-out descriptivo (300 versiculos): `grc_nt` 62,49, `lat` 54,80, `lxx` 55,93; tasa de arcaismo en CE1b `grc-en` de 0,020.
- Runtime en R9700 con base BF16 y LoRA FP32 sin fusionar, batch 1: 3,40 s/item en CE1 (19/644 truncamientos por longitud), 14,27 s/item en CE1b (0/102), 2,96 s/item en Bible (0/300).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 198 MB en FP32; el modelo base de 8B en bfloat16 requiere aproximadamente 16 GB de VRAM, y en cuantizacion de 8 bits alrededor de 8-9 GB. La model card no publica cifras oficiales de VRAM.
- GPU recomendadas: la model card reporta tiempos en una R9700 (AMD). Por tamano, el base 8B cabe en A100, H100, L40S y RTX 4090; en consumer GPU de 16 GB (RTX 4080, 4090, 4060 Ti 16 GB) es viable en bfloat16.
- Cabe en consumer GPU: si, en tarjetas con 16 GB o mas en bfloat16, y en tarjetas de 8-12 GB con cuantizacion.
- Opciones de despliegue: `transformers` + `peft` (documentado en la model card), vLLM y TGI con soporte de adaptadores LoRA, llama.cpp y Ollama si se fusiona el adaptador en el base y se convierte a GGUF.
- Latencia y throughput: 3,40 s/item en CE1, 14,27 s/item en CE1b y 2,96 s/item en Bible, con batch 1 en R9700, base BF16 y LoRA FP32 sin fusionar. No se reportan cifras con batching ni con cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF2 `akk-en` (CE1) | chrF2 `egy-de` (CE1) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| FT2-G8 (este modelo) | 8B base + LoRA 49,5M | no disponible | **46,26** | **37,52** | Apache 2.0 | Hugging Face |
| FT1b (adaptador 3B) | 3B base + LoRA | no disponible | 42,66 | 35,06 | no disponible | no disponible |
| FT2-G12 (adaptador 12B) | 12B base + LoRA | no disponible | 45,73 | 35,03 | no disponible | no disponible |
| Granite 4.2 8B stock | 8B | no disponible | 12,6 | 9,6 | Apache 2.0 | Hugging Face |
| Gemma 4 31B stock | 31B | no disponible | 24,5 (k=0) / 28,29 (k=3) | 25,3 (k=0) / 27,23 (k=3) | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador solo cubre seis pares de traduccion concretos; no traduce entre lenguas antiguas directamente ni a idiomas distintos de ingles y aleman.
- La direccion `syr-en` se entrena con solo 8 filas y esta marcada como experimental; no debe usarse en produccion.
- La direccion `cop-en` no tiene evaluacion publicada (sin pares CE1/CE1b held-out), por lo que su calidad real es desconocida.
- En `lat-en` el modelo queda por detras de FT2-G12 (32,15) y de Gemma 31B (33,01), y el intervalo de confianza es amplio ([23,42; 38,96]).
- En CE1b `grc-en` y CE1b `lat-en` el adaptador de 12B supera al de 8B; la ventaja de este modelo se concentra en acadio y egipcio.
- No se documentan sesgos conocidos, riesgo de alucinacion ni comportamiento fuera de dominio; al ser un modelo generativo, existe riesgo de producir traducciones plausibles pero incorrectas, especialmente en textos fragmentarios.
- No se especifica la longitud de contexto efectiva del base ni como afecta al rendimiento en textos largos; la model card reporta truncamientos en CE1 (19 de 644).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Granite 4.2 8B debe verificarse por separado para confirmar compatibilidad.
- El adaptador se publica en FP32 y no se ofrecen versiones cuantizadas ni GGUF; para desplegarlo en llama.cpp u Ollama es necesario fusionarlo y convertirlo manualmente.
- El modelo esta pensado para asistir a filologos, no para sustituir la revision experta; las traducciones de lenguas antiguas requieren validacion humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bclownin/ancient-translator-granite-8b
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Revision del base citada: a7042144125ce5ae64f89610e8289647fc000b9a
- Libreria PEFT: https://github.com/huggingface/peft
- SacreBLEU (metrica chrF2): https://github.com/mjpost/sacrebleu
