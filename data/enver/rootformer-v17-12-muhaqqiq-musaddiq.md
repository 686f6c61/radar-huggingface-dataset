# enver/rootformer-v17.12-muhaqqiq-musaddiq

## Resumen

Rootformer-27B Stage 17.12, publicado con el nombre `Al-Muḥaqqiq al-Muṣaddiq` (المُحَقِّقُ المُصَدِّق), es un modelo de traducción de árabe clásico y árabe estándar moderno (MSA) a inglés desarrollado por el usuario `enver` en Hugging Face. Se construye como un ajuste fino del modelo base Qwen/Qwen3.8-27B y está orientado específicamente al patrimonio textual árabe (al-Turāth): teología, jurisprudencia, hadiz, retórica y lexicografía coránica. Su relevancia actual radica en que aborda un nicho muy poco cubierto por los modelos generalistas: la traducción fiable de textos árabes premodernos, con especial énfasis en la cita coránica verificable y en la morfología de raíces árabes.

El modelo se distribuye como un lanzamiento "standalone" con pesos en bfloat16 fusionados (12 shards safetensors, 50,10 GB) listos para servir con vLLM en FP8, sin configuraciones de cuantización conflictivas. Incluye una capa léxica contextual denominada "Sībawayh-Khalīl Layer-0" con 143.110 formas clásicas y un modo de pre-generación del Muṣḥaf para anclar citas coránicas antes de traducir. Según la model card, alcanza 2.420,4 tok/s en una H100 80GB.

Los datos disponibles indican 26.895.998.464 parámetros reales (aproximadamente 26,9 mil millones) según los safetensors del repositorio, con licencia Apache 2.0 y soporte declarado para árabe e inglés. La información sobre arquitectura interna, contexto y proceso de entrenamiento es escasa en la documentación proporcionada, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.8-27B); detalles internos no disponibles |
| Parametros totales | 26.895.998.464 (aprox. 26,9 B, segun safetensors) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (servido con vLLM); pesos publicados en bfloat16; otras cuantizaciones no disponibles |
| Idiomas soportados | Arabe (clasico y estandar moderno) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (12 shards bfloat16 fusionados, 50,10 GB); libreria vLLM |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer de aproximadamente 27.000 millones de parametros, y se presenta como un ajuste fino orientado a traduccion arabe-ingles. La model card describe una tecnica de fusion de pesos denominada "Exact Weight-Space Basin Souping", que combina linealmente dos etapas previas (0,50 x Stage 17.11 + 0,50 x Stage 17.10). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Entre las innovaciones declaradas destacan tres: una capa lexica contextual "Sibawayh-Khalil Layer-0" con 143.110 formas clasicas que opera sin tokenizacion BPE (modo "bpe-free"), un runtime de pre-generacion del Mushaf y de la anotacion Lisan/Dabt que funciona sin GPU, y un mecanismo de citacion coranica anclada en el propio modelo ("Direct-in-Model Zero-Hallucination Qur'anic Citation Mastery"). La model card afirma que este ultimo permite abstenerse de inventar numeros de versiculo cuando la fuente arabe no los contiene. No se detalla la arquitectura exacta de atencion ni si incorpora decodificacion especulativa.

## Capacidades

- Traduccion de arabe clasico (al-Turath) a ingles en generos como Kalam y falsafa, Usul al-fiqh y mantiq, adab y balagha, hadiz y riyal, fiqh y tafsir.
- Traduccion de arabe estandar moderno a ingles, evaluada en FLORES-200 y NTREX-128.
- Citacion coranica anclada: generacion de referencias con formato `[Q. SuraName S:A]` y abstencion cuando no hay base en el texto fuente.
- Analisis morfologico y de raices arabes mediante la capa Layer-0, comparada en la model card con CAMeL Tools, Qalsadi y Tashaphyne.
- Modo de pre-generacion del Mushaf y anotacion Lisan/Dabt sin GPU.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a arabe e ingles segun los metadatos.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Traduccion de corpus de patrimonio arabe para proyectos de humanidades digitales: el modelo esta ajustado sobre 60 obras clasicas y 6 generos, con un chrF++ de 62,590 en 200 capitulos no vistos, lo que lo hace adecuado para digitalizar y traducir fondos de bibliotecas historicas.
- Investigacion en estudios islamicos con citas verificables: el modo de citacion coranica anclada permite generar referencias `[Q. Sura S:A]` con cero citas erroneas en el modo de pre-generacion del Mushaf (67/80 de recall exacto), util para publicaciones academicas que requieren trazabilidad.
- Traduccion asistida de tratados de fiqh y usul al-fiqh: el genero de teoria legal y logica obtiene el segundo mejor chrF++ (65,559) y una mejora de +0,642 respecto a la etapa anterior, lo que lo hace idoneo para despachos de traduccion juridica especializada.
- Analisis morfologico y lexicografico de textos arabes: la capa Layer-0 con 143.110 formas clasicas permite enriquecer ediciones criticas y glosarios sin depender de herramientas externas de CPU.
- Servicio de traduccion de alto rendimiento en produccion: con vLLM en FP8 sobre una H100 80GB alcanza 2.420,4 tok/s y 1.605,3 tok/s en FLORES-200, adecuado para pipelines de traduccion por lotes.
- Traduccion de articulos de prensa y documentacion oficial en MSA: los resultados en NTREX-128 (BLEU 33,803, chrF++ 59,594) lo sitúan como opcion para medios y organismos que publiquen en arabe e ingles.
- Generacion de ediciones bilingues anotadas: la combinacion de traduccion, citacion coranica y morfologia permite producir textos paralelos con notas lexicas y referencias verificadas.

## Benchmarks y rendimiento

Resultados publicados en la model card (vLLM 0.34.0, FP8, 1x NVIDIA H100 80GB):

| Benchmark | Modo | Oraciones | BLEU | chrF++ | Throughput |
|---|---|---:|---:|---:|---:|
| FLORES-200 devtest (arb_Arab -> eng_Latn) | Plain BPE | 1.012 | 39,562 | 63,453 | 1.605,3 tok/s |
| FLORES-200 devtest (arb_Arab -> eng_Latn) | Layer-0 bpe-free | 1.012 | 39,178 | 63,210 | 1.469,4 tok/s |
| NTREX-128 (arb -> eng) | Plain BPE | 1.997 | 33,803 | 59,594 | 1.527,4 tok/s |
| NTREX-128 (arb -> eng) | Layer-0 bpe-free | 1.997 | 33,328 | 59,265 | 1.517,6 tok/s |

Evaluacion de arabe clasico por suites:

| Suite | Stage 17.10 | Stage 17.11 | Stage 17.12 |
|---|---:|---:|---:|
| Suite 1 Track 1 v1.0 (36 zero-hint) | 34/36 | 33/36 | 34/36 (94,4 %) |
| Suite 1 Track 1 v1.1 (56 zero-hint) | 46/56 | 47/56 | 48/56 (85,7 %) |
| Suite 1B Production Grounded | 56/56 | 56/56 | 55/56 (98,2 %) |
| Suite 2 Held-Out 8-Ch 6-Genre (chrF++ / BLEU) | 63,508 / 40,35 | 62,903 / 39,95 | 63,255 / 40,33 |
| Suite 3 8 Blind Razi (vs Ref / vs Frontier) | 60,987 / 60,688 | 62,343 / 60,383 | 61,631 / 61,085 |
| Suite 4 200 Frozen Unseen Chapters (chrF++) | 62,675 | 61,777 | 62,590 (BLEU 39,276) |
| Suite 5A 50 Unseen Passages (zero-hint citations) | ~52 % drifted | 48/50 (96 %, 6 err) | 41/50 (82,0 %, 16 err) |
| Suite 5B 50 Unseen Passages (Pre-Gen Mushaf) | — | 74/80 (0 err) | 67/80 (83,8 %, 0 err) |

Desglose por genero en 200 capitulos no vistos:

| Genero | Capitulos | chrF++ | BLEU | Delta vs S17.8 | Loops | Trunc |
|---|---:|---:|---:|---:|---:|---:|
| Kalam y falsafa | 40 | 66,490 | 43,707 | +0,160 | 0 | 0 |
| Usul al-fiqh y mantiq | 30 | 65,559 | 41,675 | +0,642 | 0 | 0 |
| Adab y balagha | 25 | 63,097 | 40,354 | -0,214 | 0 | 1 |
| Hadiz y riyal | 40 | 62,357 | 39,849 | +0,095 | 0 | 0 |
| Fiqh | 40 | 61,931 | 38,115 | +0,748 | 0 | 0 |
| Tafsir y lexico | 25 | 55,337 | 31,789 | +0,226 | 0 | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos bfloat16 ocupan 50,10 GB, por lo que se necesita al menos una GPU de 80 GB en bfloat16; en FP8 el requisito se reduce aproximadamente a la mitad, aunque la model card no detalla el consumo exacto en FP8.
- GPU recomendadas: 1x NVIDIA H100 80GB es la configuracion de referencia usada en los benchmarks; A100 80GB seria una alternativa plausible, aunque no se confirma en la informacion disponible.
- Viabilidad en GPU de consumo: no disponible. Un modelo de ~27 B en bfloat16 no cabe en GPUs de consumo de 24 GB sin cuantizacion agresiva, que no se documenta.
- Opciones de despliegue: vLLM (libreria declarada, version 0.34.0 en los benchmarks). Otros motores como llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: 2.420,4 tok/s en la suite de integridad de 200 capitulos; 1.605,3 tok/s en FLORES-200 y 1.527,4 tok/s en NTREX-128 en modo BPE plano sobre H100 FP8.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La model card compara el modelo con sus propias etapas anteriores (Stage 17.8, 17.10 y 17.11) y con herramientas de morfologia arabe (CAMeL Tools, Qalsadi, Tashaphyne), pero no con otros modelos de traduccion arabe-ingles de proposito general.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Rootformer-27B Stage 17.12 | ~26,9 B | No disponible | Apache 2.0 | Traduccion ar->en clasico y MSA |
| Qwen/Qwen3.8-27B (base) | ~27 B (segun nombre) | No disponible | No disponible | Modelo generalista |
| CAMeL Tools | Herramienta (no LLM) | N/A | Codigo abierto | Morfologia arabe |
| Qalsadi | Herramienta (no LLM) | N/A | Codigo abierto | Morfologia arabe |
| Tashaphyne | Herramienta (no LLM) | N/A | Codigo abierto | Morfologia arabe |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al estar entrenado sobre corpus de patrimonio islamico, puede heredar sesgos de ese material.
- Riesgo de alucinacion: la model card reporta 16 citas erroneas en el modo zero-hint de 50 pasajes (82,0 % de pasajes sin alucinacion), por lo que la citacion no es infalible sin el modo de pre-generacion del Mushaf.
- Limitaciones de contexto e idioma: solo se declaran arabe e ingles; la longitud de contexto no esta disponible, lo que impide planificar su uso en documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B, cuya licencia no se detalla en la informacion disponible.
- Caveats para produccion: el rendimiento se ha medido unicamente en una H100 80GB con vLLM 0.34.0 en FP8; no hay datos de latencia en otras GPU ni en despliegues con cuantizacion de menor precision.
- El modo bpe-free con Layer-0 reduce ligeramente la calidad respecto al modo BPE plano en FLORES-200 (BLEU 39,178 frente a 39,562) y en NTREX-128 (33,328 frente a 33,803), ademas de bajar el throughput.
- El repositorio tiene 89 descargas y 0 likes en el momento de la consulta, lo que indica una validacion externa limitada por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enver/rootformer-v17.12-muhaqqiq-musaddiq
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Leaderboard TurathBench: https://huggingface.co/spaces/enver/turath-bench-leaderboard
- Dataset de benchmark: https://huggingface.co/datasets/enver/turath-bench-classical-arabic-en
- Benchmark de morfologia frente a CAMeL: https://huggingface.co/datasets/enver/arabic-morphology-benchmark-rootformer-vs-camel
