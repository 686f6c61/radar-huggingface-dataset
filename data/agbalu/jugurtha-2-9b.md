# agbalu/Jugurtha-2-9B

## Resumen

Jugurtha-2-9B es un modelo de lenguaje causal de tipo transformer desarrollado por agbalu, orientado a la generacion de texto en cabileño (taqbaylit, codigo `kab`, escritura latina) con capacidad de razonamiento nativo en cadena de pensamiento. Es la segunda generacion y una ampliacion de escala de Jugurtha-4B, pasando de 4,2B a 8,95B parametros en la torre de texto. Su proposito es cubrir un nicho de bajos recursos: el bereber/amazigh en general y el cabileño en particular, con ortografia canonica latina bereber (`ɣ ɛ ḥ ḍ ṣ ṭ ẓ ṛ č ǧ ţ`).

El modelo se presenta como "soberano", con una plantilla de sistema en taqbaylit integrada directamente en el tokenizer, que incluye identidad, pureza linguistica y barreras anti-alucinacion. Mantiene retencion multilingue en ingles y frances (BPC en held-out de 0,993 y 1,258 respectivamente) y declara un "orthography gap" de 0,0000, es decir, sin deriva fonemica al generar texto cabileño. Los metadatos del Hub indican 9.653.104.368 parametros totales de pesos, aunque la model card declara 8.953.803.264 parametros en la torre de texto.

Es relevante ahora porque, segun el autor, es el primer modelo amazigh que supera el 80% en clasificacion de temas SIB-200 (80,81%) y establece nuevos registros en traduccion bidireccional FLORES+ (`kab→eng` 49,45 chrF++ / 27,86 BLEU; `eng→kab` 30,80 chrF++ / 7,62 BLEU). La licencia es comunitaria y no permite uso comercial sin acuerdo de pago.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm), familia qwen3_5 segun tags del Hub |
| Parametros totales | 9.653.104.368 (metadatos del Hub); 8.953.803.264 en la torre de texto segun la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | kab (cabileño), en, fr |
| Licencia | agbalu-community-model-1.0 (licencia comunitaria; uso comercial requiere acuerdo aparte) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La model card describe un modelo causal de generacion de texto construido sobre la familia `qwen3_5` (segun los tags del Hub) y cargable con `transformers` estandar, sin necesidad de `trust_remote_code`, en BF16 y con `device_map="auto"`. La torre de texto tiene 8.953.803.264 parametros, un incremento del 112,9% respecto a los 4.205.751.296 de Jugurtha-4B. El modelo expone una etiqueta `image-text-to-text` en el Hub, aunque la model card se centra en la generacion de texto y no detalla un modulo de vision.

El entrenamiento incluye ajuste por instrucciones y modo de razonamiento con etiquetas think, conmutables por peticion mediante el parametro `enable_thinking`. La model card menciona la plantilla de sistema "soberana" integrada en el tokenizer, pero no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO. Como metricas de retencion, declara BPC en held-out de 1,587 en cabileño (2.000 documentos, perplejidad 9,38 sobre 240k caracteres), 0,993 en ingles (832 documentos, perplejidad 17,99) y 1,258 en frances (2.691 documentos, perplejidad 24,76).

## Capacidades

- Generacion de texto conversacional en cabileño (taqbaylit) con ortografia latina bereber canonica.
- Razonamiento en cadena de pensamiento nativo en taqbaylit, con modo de razonamiento activable o desactivable por peticion (`enable_thinking`) mediante etiquetas think.
- Clasificacion de temas en cabileño (SIB-200, 7-shot).
- Traduccion bidireccional cabileño-ingles, con mejor rendimiento en `kab→eng` que en `eng→kab`.
- Retencion multilingue en ingles y frances, con perplejidades declaradas de 17,99 y 24,76 respectivamente.
- Comprension lectora y asistencia conversacional en cabileño (usos previstos declarados por el autor).
- Plantilla de sistema integrada en el tokenizer con identidad, pureza linguistica y barreras anti-alucinacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision, audio u otras modalidades: no disponible en la informacion proporcionada (el tag `image-text-to-text` aparece en el Hub, pero la model card no detalla vision).

## Casos de uso

- Asistencia conversacional en cabileño: el modelo esta ajustado por instrucciones y mantiene coherencia multi-turno, por lo que puede gestionar dialogos en taqbaylit con respuestas en ortografia canonica. Es adecuado para aplicaciones comunitarias de atencion y educacion en lengua cabileña.
- Traduccion cabileño-ingles en produccion editorial: con 49,45 chrF++ y 27,86 BLEU en FLORES+ `kab→eng`, puede usarse como primera pasada de traduccion para contenidos en cabileño antes de revision humana, especialmente en textos informativos y noticias.
- Clasificacion y etiquetado de contenidos en cabileño: con 80,81% de accuracy en SIB-200 (7-shot) sobre 7 temas de noticias, sirve para enrutar y categorizar articulos o publicaciones en taqbaylit en pipelines de gestion documental.
- Investigacion en lenguas de bajos recursos: es un punto de partida para experimentos de NLP en bereber/amazigh, con pesos abiertos en safetensors y carga estandar en `transformers`, lo que facilita fine-tuning y evaluacion reproducible.
- Razonamiento explicable en cabileño: el modo de razonamiento con etiquetas think permite obtener cadenas de pensamiento en taqbaylit para tareas educativas o de verificacion, activable o desactivable segun la peticion.
- Preservacion linguistica y ortografica: el "orthography gap" de 0,0000 y la escritura nativa de caracteres bereberes (`ɣ ɛ ḥ ḍ ṣ ṭ ẓ ṛ č ǧ ţ`) lo hacen util para generar material didactico y corpus normalizados en cabileño.
- Asistencia multilingue en contextos norteafricanos: la retencion de ingles (PPL 17,99) y frances (PPL 24,76) permite usarlo en entornos bilingues o trilingues donde se combine cabileño con frances o ingles.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Dataset | Metrica | Jugurtha-2-9B | Jugurtha-4B (gen. 1) |
|---|---|---|---|---|
| Clasificacion de temas (kab) | SIB-200 (`kab_Latn`, 7-shot) | Accuracy | 80,81% | 73,74% |
| Traduccion kab→eng | FLORES+ devtest | chrF++ | 49,45 | 46,17 |
| Traduccion kab→eng | FLORES+ devtest | BLEU | 27,86 | 23,79 |
| Traduccion eng→kab | FLORES+ devtest | chrF++ | 30,80 | 28,77 |
| Traduccion eng→kab | FLORES+ devtest | BLEU | 7,62 | 6,73 |
| Brecha ortografica | FLORES+ (normalizado − bruto) | chrF++ | 0,0000 | 0,00 |

Notas de la model card: la probabilidad aleatoria en SIB-200 es 14,29%; el modelo se presenta como el primer LLM amazigh por encima del 80% en SIB-200. En held-out, BPC de 1,587 en cabileño (perplejidad 9,38), 0,993 en ingles (perplejidad 17,99) y 1,258 en frances (perplejidad 24,76).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 9.653.104.368 parametros en BF16, el peso completo ocupa aproximadamente 19,3 GB (coincide con el tamano del repo), por lo que se necesita al menos esa cantidad de VRAM mas margen para el contexto y la cache KV.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, una GPU de 24 GB (por ejemplo, RTX 4090) no permite cargar los pesos en BF16 completos; seria necesario cuantizar o usar varias GPU. GPUs de centro de datos como A100 40/80 GB o H100 permitirian carga en BF16 con `device_map="auto"`.
- Cabe en GPU de consumo: no se indica compatibilidad con cuantizacion en la model card; no disponible.
- Opciones de despliegue: carga estandar con `transformers` (BF16, `device_map="auto"`, sin `trust_remote_code`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (torre de texto) | Contexto | SIB-200 kab (7-shot) | FLORES+ kab→eng (chrF++ / BLEU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Jugurtha-2-9B | 8.953.803.264 | no disponible | 80,81% | 49,45 / 27,86 | agbalu-community-model-1.0 (no comercial sin acuerdo) | Hugging Face, safetensors |
| Jugurtha-4B | 4.205.751.296 | no disponible | 73,74% | 46,17 / 23,79 | no disponible | Hugging Face |
| Otros modelos amazigh/cabileño | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos en la informacion proporcionada es con la generacion anterior, Jugurtha-4B, que muestra una mejora de +7,07 puntos en SIB-200, +3,28 chrF++ y +4,07 BLEU en `kab→eng`, y +2,03 chrF++ y +0,89 BLEU en `eng→kab`. No se dispone de datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Licencia restrictiva: la agbalu-community-model-1.0 es gratuita para desarrollo personal no comercial, educacion, investigacion y uso comunitario; el uso empresarial, servicios de pago, trabajo para clientes y salidas monetizadas requieren un acuerdo comercial de pago. Los ejemplos de uso no conceden permiso comercial.
- Terminos upstream: la model card advierte de que se aplican tambien los terminos de los modelos subyacentes; no se detalla cuales son en la informacion disponible.
- Rendimiento asimetrico en traduccion: `eng→kab` obtiene 30,80 chrF++ / 7,62 BLEU, muy inferior a `kab→eng` (49,45 / 27,86), por lo que la generacion en cabileño desde ingles es menos fiable.
- Riesgo de alucinacion: la model card menciona barreras anti-alucinacion integradas en la plantilla de sistema, pero no aporta tasas de alucinacion medidas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Cobertura limitada de idiomas: solo kab, en y fr; no se declara soporte de otras lenguas bereberes ni de arabe.
- Longitud de contexto no disponible: no se puede evaluar el rendimiento en tareas de contexto largo.
- Datos de benchmarks no verificados: el model-index marca `verified: false`, y los resultados son declarados por el autor.
- Requisitos de hardware no documentados: no se indican opciones de cuantizacion ni despliegue optimizado, lo que dificulta el uso en produccion con GPU de consumo.
- Fecha de creacion y actualizacion en el Hub (2026-10-28 y 2026-12-18) son posteriores a la fecha de consulta habitual; conviene verificar la vigencia de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Jugurtha-2-9B
- Licencia del modelo: https://huggingface.co/agbalu/Jugurtha-2-9B/resolve/main/LICENSE-MODEL
- Licencia en el repositorio: https://huggingface.co/agbalu/Jugurtha-2-9B/blob/main/LICENSE-MODEL
- Generacion anterior (Jugurtha-4B): https://huggingface.co/agbalu/Jugurtha-4B
- Contacto para acuerdo comercial: abderahmane.ainouche.ai@gmail.com
- Dataset SIB-200: https://huggingface.co/datasets/Davlan/sib200
- Dataset FLORES+: https://huggingface.co/datasets/openlanguagedata/flores_plus
