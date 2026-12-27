# EryriLabs/EryriLabs-cymraeg-35B-A3B-GGUF

## Resumen

EryriLabs Cymraeg 35B-A3B (GGUF) es una publicacion cuantizada en formato GGUF de un ajuste posterior (post-training) en lengua galesa sobre el modelo base Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, bajo licencia Apache 2.0. Lo desarrolla EryriLabs (Dwain Barnes) como proyecto independiente de investigacion abierta orientado al gales (cymraeg), con el objetivo de mejorar la fluidez, la terminologia del sector publico y las mutaciones consonant**icas** naturales (treigladau) respecto al modelo base.

La relevancia practica del artefacto es que redistribuye un backbone MoE de 35B en dos ficheros GGUF que caben en una unica GPU de 24 GB: un backbone cuantizado con imatrix en IQ4_XS (18,1 GiB) y una tabla de embeddings por capa (PLE o engram) en IQ4_NL (10,7 GiB) que se descarga en RAM del sistema. El autor reporta 18,8 GB de VRAM usados y 65-75 tokens por segundo en una RTX 3090, lo que permite ejecutar un modelo MoE grande en hardware de consumo.

El modelo se publica para generacion de texto en gales e ingles, con soporte de peticiones tipo servidor de llama.cpp, plantilla Jinja y un parametro de esfuerzo de razonamiento. Su valor diferencial no es el rendimiento bruto, sino la combinacion de acceso en una sola tarjeta y un ajuste especifico en una lengua de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE); el pipeline de entrenamiento cita proyecciones de atencion completa y GatedDeltaNet |
| Parametros totales | ~35B segun el autor; los metadatos del Hub informan de 20.480.458.752 parametros de pesos completos |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | 16.384 tokens en la configuracion de ejemplo del autor (`-c 16384`); no se indica el maximo arquitectonico |
| Tipos de cuantizacion | IQ4_XS (backbone, imatrix) e IQ4_NL (tabla PLE/engram) |
| Idiomas soportados | Gales (cy) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: backbone de 18,1 GiB y engram de 10,7 GiB, ambos necesarios) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer MoE con 35B parametros totales y unos 3B activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. La model card menciona proyecciones de atencion completa junto a GatedDeltaNet, y el repositorio GGUF separa una tabla de embeddings por capa (per-layer embeddings o engram) que debe cargarse como fichero adicional. La cuantizacion del backbone se realizo con `llama.cpp` build b13361 mediante imatrix.

El post-entrenamiento se estructura en dos fases. La fase 1 es preentrenamiento continuado en gales (CPT) con 16,67 millones de tokens empaquetados en bloques de 1.024 tokens y decontaminados con n-gramas de 10 contra CymraegBench, sobre diez dominios limpios: Gobierno de Gales, Senedd, Gobierno britanico en gales, prosa del sector publico, memorias de traduccion, prosa de informacion al paciente del NHS/Cwm Taf, transcripciones habladas del norte y del sur, y TermCymru. Se usan LoRA hibridas (`r=32`, `use_rslora=True`) sobre atencion y GatedDeltaNet. La perplejidad en validacion retenida cae un 43,5 % (9,74 a 5,50).

La fase 2 es SFT orientado a fluidez con 3.617 filas conversacionales y de prosa en gales, libres de contaminacion OOV y sin APIs cerradas, combinando prosa Apache 2.0, definiciones y ejemplos de TermCymru (OGL v3.0) y datos generados por reglas de mutaciones, respuestas si/no, registro e idiomaticos. La perdida de evaluacion en validacion baja un 30,0 % (1,71 a 1,20). El resultado se fusiona a escala calibrada de 0,55 para equilibrar la ganancia en vocabulario y fluidez galesa con las capacidades de razonamiento e instrucciones del base Qwen 4. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en gales e ingles, con enfasis en prosa larga, registro del sector publico y terminologia oficial.
- Aplicacion de mutaciones consonant**icas** (treigladau), expresiones idiomaticas y control de registro, mediante datos SFT generados por reglas.
- Razonamiento y respuesta a cuestiones de opcion multiple en gales (el autor reporta buenos resultados en ARC gales, COPA-cy, MGSM-cy).
- Traduccion gales-ingles con calidad medida por BLEU en el banco del autor.
- Modo de razonamiento configurable mediante el parametro `--reasoning-effort` de `llama-server`, incluido el valor `low` usado en evaluacion.
- Compatibilidad con plantilla Jinja (`--jinja`), lo que permite formatos de chat basados en plantillas en llama.cpp.
- No se documentan capacidades de vision, audio ni tool calling/function calling especificas; deben considerarse no disponibles salvo verificacion propia.

## Casos de uso

- Servicio local de redaccion en gales: desplegar `llama-server` en una unica GPU de 24 GB con las dos piezas GGUF permite generar articulos, notas de prensa y comunicados en gales con terminologia del sector publico, gracias a la ventana de 16.384 tokens y al ajuste sobre corpus administrativos y de TermCymru.
- Atencion al ciudadano en administraciones galesas: el modelo responde en gales con registro formal y control de mutaciones, y su despliegue en una sola tarjeta facilita entornos on-premise con datos sensibles sin depender de APIs cerradas.
- Traduccion asistida de material institucional: el modelo en marca un BLEU de 51,74 en CymraegBench v0.1 segun el autor, lo que lo hace util como primera pasada en flujos de traduccion humana de documentos publicos y memorias de traduccion.
- Imparticion y estudio de gales para aprendices: con 93,0 % en `arc-welsh-easy`, 90,0 % en `copa-cy` y modo de razonamiento configurable, puede usarse como generador de explicaciones y ejercicios graduados, siempre con revision humana.
- Investigacion en lenguas de bajos recursos: el repositorio documenta todo el pipeline (CPT con LoRA hibrida, SFT sin APIs cerradas) y resultados reproducibles, sirviendo de referencia metodologica para otros idiomas minoritarios.
- Evaluacion comparativa de cuantizaciones: al publicar un IQ4_XS acompañado de su tabla engram, permite medir de forma controlada la perdida de calidad al comprimir un MoE de 35B de dos GPU a una sola tarjeta de 24 GB.
- Generacion de resumenes con fidelidad documental: el autor reporta 91,3 % en `ccc-crynhoi-dyfynnu` con fidelidad factual y citas completas, aplicable a resumenes internos de actas y expedientes.
- Chat conversacional многturno ofimatico: los datos SFT incluyen conversaciones multirru**t**urno, de modo que el modelo es apto para asistentes internos de correo y borradores con contexto moderado.

## Benchmarks y rendimiento

CymraegBench v0.1, ejecucion local reproducible con `BangorAI/cymraeg-bench`, 26 suites (19 principales y 7 de auditoria linguistica CCC, 2.053 casos), `--seed 1 --max-cases 100`, `reasoning_effort = low`, 0,10 % invalido y 100,0 % de cobertura.

| Modelo | General | Razonamiento | Gales practico | BLEU traduccion | Hardware |
|---|---:|---:|---:|---:|---|
| EryriLabs Cymraeg 35B-A3B (IQ4_XS, este repo) | 68,20 | 76,51 | 59,89 | 51,74 | Una GPU de 24 GB (18,8 GB VRAM) |
| EryriLabs Cymraeg 30B (Q4_K_M) | 71,40 | no disponible | no disponible | 60,71 | Una GPU de 24 GB (17,5 GB VRAM) |
| EryriLabs Cymraeg 12B (Q8_0, referencia AIsteddfod) | 62,14 | 59,84 | 64,44 | 48,94 | Una GPU de 24 GB |

Por suite, con IQ4_XS: `arc-welsh-easy` 93,0 %, `welsh-toxigen` 91,0 %, `copa-cy` 90,0 %, `mgsm-cy` 89,0 %, `arc-welsh-challenge` 87,0 %, `welsh-registers` 82,0 %, `welsh-lexicon` 48,0 % (+9 puntos sobre el base Qwen4-35B-A3B), `welsh-yes-no` 61,0 % (+4), `ccc-termau` 87,5 % (+6,25), `ccc-priod-ddull` 90,6 % y `ccc-crynhoi-dyfynnu` 91,3 %.

Pruebas de fluidez en texto largo (60 peticiones en gales, `oov.py`) frente al base Qwen4-35B-A3B en UD-Q4_K_XL (36,2 GB en dos GPU):

| Metrica | Base | Este modelo | Cambio |
|---|---:|---:|---:|
| Palabras desconocidas o inventadas por 1.000 | 50,3 | 32,3 | -36 % |
| Intrusiones de ingles por 1.000 | 10,8 | 8,1 | -25 % |
| Cortes prematuros (de 60) | 49 | 10 | -80 % |
| Respuestas vacias (de 60) | 9 | 1 | -89 % |

Todos los datos provienen de la propia model card del autor; no hay resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM: 18,1 GiB para el backbone IQ4_XS; con la tabla engram en RAM, el autor mide 18,8 GB de VRAM en una RTX 3090 de 24 GB con unos 5,8 GB libres.
- RAM del sistema: al menos 16 GB libres para mantiene la tabla engram IQ4_NL (10,7 GiB) en memoria; imprescindible usar `-ot per_layer_token_embd=CPU --lazy-mode off` para evitar el paginado perezoso desde disco (el autor lo cifra en unas 60 veces mas lento).
- GPU: una unica tarjeta de 24 GB (RTX 3090 verificada). No se indica compatibilidad con tarjetas de 16 GB ni con configuraciones multi-GPU; el base sin comprimir ocupaba 36,2 GB en dos GPU.
- Despliegue: `llama.cpp` build b13361+ con `llama-server`, `--ple` para la tabla engram, `--jinja`, `-ngl 99`, `--reasoning-effort low`, `-c 16384` y `-t 8`. No se documenta despliegue en vLLM ni TGI con este formato.
- Rendimiento reportado: 65-75 tokens por segundo por slot en RTX 3090 con la configuracion anterior.
- Almacenamiento: repositorio de 31,0 GB; los dos ficheros GGUF deben estar en el mismo directorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CymraegBench v0.1 (general) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| EryriLabs Cymraeg 35B-A3B IQ4_XS | ~35B totales, ~3B activos | 16.384 tokens en configuracion de ejemplo | 68,20 | Apache 2.0 | GGUF en Hugging Face |
| EryriLabs Cymraeg 30B Q4_K_M | no disponible | no disponible | 71,40 | no disponible | GGUF en Hugging Face |
| EryriLabs Cymraeg 12B Q8_0 | no disponible | no disponible | 62,14 | no disponible | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | ~35B totales, ~3B activos | no disponible | no publicado en la ficha; el autor cita mejoras de +4 a +9 puntos en algunas suites | Apache 2.0 | Pesos base y cuantizaciones de terceros |

Frente al 30B del mismo autor, este modelo sacrifica unos 3,2 puntos de general y 9 puntos de BLEU a cambio de un backbone mas pequeno (18,1 GiB frente a 17,5 GB) y mayor velocidad de generacion; el 30B es la opcion recomendada por el autor para maxima fluidez en prosa larga y traduccion en una sola tarjeta.

## Limitaciones y advertencias

- Sesgos: entrenado sobre corpus institucionales galeses (gobierno, Senedd, sanidad), por lo que el registro tiende a ser administrativo y puede no representar variantes coloquiales; el propio autor separa transcripciones del norte y del sur, senal de variacion dialectal.
- Alucinacion: es un modelo de lenguaje sin mecanismo de verificacion; aunque el autor reporta fidelidad factual y citas en tareas de resumen, las palabras inventadas siguen presentes (32,3 por 1.000 en pruebas de texto largo).
- Cobertura linguistica limitada a gales e ingles; no se declaran otros idiomas.
- Vocabulario gales debil en pruebas especificas: `welsh-lexicon` 48,0 %, muy por debajo del resto de suites, y `welsh-yes-no` 61,0 %.
- Suites de consulta estrecha (`welsh-cefr`, `welsh-bilingual-placenames`, `welsh-obscenities`) no se entrenaron deliberadamente con generadores sinteticos, por lo que su rendimiento sera bajo.
- La cuantizacion IQ4_XS reduce precision en razonamiento abstracto frente a UD-Q4_K_XL de dos GPU; el autor lo reconoce explicitamente en sus compromisos conocidos.
- Licencia Apache 2.0, con obligacion de atribucion: la seccion 4(d) exige conservar la atribucion a Dwain Barnes (EryriLabs) en el fichero `NOTICE` en redistribuciones y obras derivadas. Uso comercial permitido con esa condicion.
- Publicacion de aficion e investigacion independiente, distribuida "tal cual" y bajo responsabilidad del usuario; no hay soporte comercial ni garantias.
- Requiere una GPU de 24 GB y mas de 16 GB de RAM libre; sin la configuracion correcta (`--lazy-mode off`) el rendimiento cae drasticamente por paginado desde disco.
- El repositorio publica 0 likes y 865 descargas en la fecha de consulta, y los benchmarks son autoevaluados; no hay verificacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EryriLabs/EryriLabs-cymraeg-35B-A3B-GGUF
- Sitio web del autor (EryriLabs Welsh AI): https://asiant.ai/
- Perfil del autor en Hugging Face: https://huggingface.co/EryriLabs
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B
- Modelo relacionado (30B GGUF): https://huggingface.co/EryriLabs/EryriLabs-cymraeg-30B-GGUF
- Banco de evaluacion citado: https://huggingface.co/BangorAI/cymraeg-bench
- Tablas de evaluacion (ruta interna del repositorio): `./eval/cymraegbench-v0.1`
