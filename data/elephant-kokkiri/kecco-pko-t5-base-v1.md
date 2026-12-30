# elephant-kokkiri/kecco-pko-t5-base-v1

## Resumen

`kecco-pko-t5-base-v1` es un modelo de correccion gramatical del coreano (GEC, *grammatical error correction*) de tipo seq2seq. Lo desarrolla el usuario `elephant-kokkiri` y deriva de `paust/pko-t5-base`, un T5 base de 275 millones de parametros con tokenizador BPE byte-level de 50.000 entradas. El modelo ocupa 275.579.136 parametros segun los metadatos del Hub y pesa aproximadamente 0,6 GB en el repositorio, con versiones de 550 MB en `bf16` y unos 275 MB en `INT8`.

Resuelve un problema muy concreto: detectar y reescribir errores ortograficos, morfologicos y de seleccion de particulas en frases coreanas manteniendo la intencion original. Su propuesta de valor es el compromiso entre calidad y coste: el autor lo disena para inferencia rapida en CPU, portatil y entornos edge o navegador, sin necesidad de GPU de gama alta, y declara que supera en la metrica F0.5 a otras lineas base abiertas de GEC coreano como `Soyoung97/gec_kr` (KoBART de 124M) o `nllb-200-ko-gec-3.3B` (3.300M), con mucho menos peso. La fecha de creacion en el Hub es el 30 de diciembre de 2026, por lo que se trata de un lanzamiento reciente y con un historial de adopcion muy limitado (0 descargas, 0 *likes*).

Es relevante para equipos que necesiten normalizacion de texto en coreano en *pipelines* baratos: enriquecimiento de datos de entrenamiento, limpieza de corpus de usuarios o preprocesado en navegador donde no cabe un modelo multibillon. La licencia MIT y la dependencia de arquitectura T5 estandar facilitan su integracion en la infraestructura existente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (seq2seq encoder-decoder, variante pko-t5-base) |
| Parametros totales | 275.579.136 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bf16` (550 MB), `INT8` (~275 MB) |
| Idiomas soportados | coreano (`ko`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (transformers) |
| Modelo base | `paust/pko-t5-base` |
| Tokenizador | BPE byte-level de 50.000 entradas (sin tokens `<unk>` en coreano, segun el autor) |
| Cabezas de salida | `lm_head` sin atar (`tie_word_embeddings = false`) |
| Prefijo de tarea obligatorio | `"문법 교정: "` |

## Arquitectura y entrenamiento

La arquitectura es la de un T5 base seq2seq con encoder y decoder, heredada de `paust/pko-t5-base`, de 275M de parametros. Como en T5 v1.1, la matriz de proyeccion `lm_head.weight` no esta atada a los embeddings y las salidas del decoder no se escalan por `sqrt(d_model)`; el autor advierte explicitamente de este detalle a quienes carguen `model.safetensors` con `candle-transformers`.

El entrenamiento se realizo en dos fases mediante destilacion de conocimiento a nivel de secuencia (SeqKD) desde un modelo mayor, `kecco-midm2-mini-v1`:

- **Fase 1 (pretratamiento SeqKD):** 446.048 pares sinteticos generados localmente a partir de `kecco-midm2-mini-v1`.
- **Fase 2 (ajuste fino):** 57.915 pares de consenso `2-de-3` entre multiples familias, con un 72% de ejemplos editados y un 28% de controles sin errores. Segun el autor, no se emplearon corpus de aprendizaje no comerciales.

Las pares sin errores actuan como controles para limitar la tasa de falsos positivos sobre frases correctas. No se documenta el uso de RLHF, DPO ni otras optimizaciones por preferencia. Tampoco se especifican el numero de tokens de entrenamiento, la longitud maxima de secuencia ni el esquema de decodificacion usado durante el ajuste.

## Capacidades

- Correccion gramatical de frases coreanas: ortografia, espaciado, particulas (`하고`/`에서`), terminaciones verbales y concordancias, devolviendo una frase reescrita completa.
- Generacion seq2seq condicionada por un prefijo de tarea (`"문법 교정: "`), sistema habitual en modelos T5 afinados.
- Decodificacion configurable: greedy y beam search (benchmarks con `Beam=4`); el autor recomienda `max_new_tokens` de al menos `len(sentence) * 2 + 24`.
- Capacidad de preservar frases ya correctas (controles sin error), aunque con una tasa de falsos positivos documentada del 12,05%.
- Ejecucion offline en CPU, portatil, edge y navegador, segun declara el autor.
- No dispone de vision, audio, soporte de tool calling, modo de razonamiento (etiquetas think) ni capacidades de agente multi-paso, por su naturaleza de modelo seq2seq especializado.

## Casos de uso

- **Normalizacion de datos de usuario para entrenamiento:** limpiar reseñas, foros o tweets en coreano antes de construir corpus de ajuste, filtrando errores de espaciado y particulas con un modelo de 275M que se ejecuta por lotes en CPU sin coste de GPU.
- **Preprocesado de texto en navegador o extension:** el modelo cabe en unos 275 MB en INT8, lo que permite corregir comentarios mientras el usuario escribe directamente en cliente, sin enviar texto a servidores.
- **Asistencia a estudiantes de coreano como lengua extranjera:** devolver la frase corregida en una aplicacion de aprendizaje, con el prefijo `"문법 교정: "`; el bajo coste permite procesar cada envio de forma interactiva aunque la latencia no se haya publicado.
- **Enriquecimiento de motores de busqueda internos:** corregir consultas antes de indexar o antes de lanzar la busqueda, lo que reduce la dispersion de variantes ortograficas en un indice coreano.
- **Limpieza de corpus para traduccion automatica:** aplicar GEC como paso previo a un NMT coreano-ingles, dado que parte de los errores de salida traducida se originan en el texto fuente.
- **Validacion en CI de contenido editorial:** enviar cada entrada de un CMS a traves del modelo y marcar cambios; el peso contenido permite ejecutarlo sobre un contenedor con CPU y una imagen pequena.
- **Destilacion posterior a modelos mayores:** usar sus pares o su salida como datos de arranque (el propio autor aprovecha la cadena `kecco-midm2-mini-v1` -> `kecco-pko-t5-base-v1`) para entrenar variantes mas pequenas o con menos idiomas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre KoLLA v2 (1.418 frases, 249 sin errores). La metrica principal es el F0.5 con precision y recall, mas la tasa de falsos positivos sobre frases sin error (No-Error FPR).

| Modelo | Parametros | Decodificacion | Core F0.5 | Precision | Recall | No-Error FPR |
|---|---|---:|---:|---:|---:|---:|
| `kecco-pko-t5-base-v1` | 275M | Beam=4 | 0.4917 | 0.5660 | 0.3224 | 12.05% |
| `kecco-pko-t5-base-v1` | 275M | Greedy | 0.4782 | 0.5506 | 0.3135 | 11.65% |
| `kecco-pko-t5-large-v1` | 780M | Beam=4 | 0.5292 | 0.5926 | 0.3706 | 13.65% |
| `kecco-midm2-mini-v1` | 2.31B | Greedy | 0.6005 | 0.6684 | 0.4271 | 12.05% |
| `Soyoung97/gec_kr` (KoBART) | 124M | Beam=4 | 0.4398 | 0.4664 | 0.3574 | 20.88% |
| `sionic-ai/nllb-200-ko-gec-3.3B` | 3.3B | Beam=4 | 0.3480 | 0.4412 | 0.1841 | 19.28% |

La tabla se compone de modelos de la misma familia (las tres variantes `kecco-*`) y dos lineas base abiertas de GEC coreano. No se han publicado en la informacion disponible resultados de benchmarks generales tipo MMLU, HumanEval o GSM8K, ni mediciones de latencia o *throughput*.

## Requisitos de hardware

- VRAM estimada: ~550 MB en `bf16` y ~275 MB en `INT8` para los pesos; anadir la memoria del pico de activaciones, dependiente de la longitud de frase y de `num_beams`.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090 o incluso una GPU integrada; tambien en CPU moderna sin GPU dedicada, objetivo declarado por el autor.
- GPU de centro de datos (A100, H100) innecesarias para un modelo de 275M, salvo para procesar lotes muy grandes con un `throughput` elevado.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM`; empaquetado en TGI (el Hub lo marca como `text-generation-inference` y `endpoints_compatible`); conversion a `candle` (con `tie_word_embeddings = false`); la arquitectura T5 es compatible con `llama.cpp`/`ollama` o `vLLM` en principio, aunque no se ha publicado configuracion oficial para esos motores.
- Latencia y `throughput`: no disponibles. El autor solo afirma que esta disenado para inferencia rapida y offline en CPU, portatil y edge.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F0.5 (KoLLA v2) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `kecco-pko-t5-base-v1` | 275M | no disponible | 0.4917 (Beam=4) | MIT | Hugging Face, creado en 2026 |
| `kecco-pko-t5-large-v1` | 780M | no disponible | 0.5292 (Beam=4) | no disponible | Hugging Face |
| `kecco-midm2-mini-v1` | 2.31B | no disponible | 0.6005 (Greedy) | no disponible | Hugging Face (modelo origen de la destilacion) |
| `Soyoung97/gec_kr` (KoBART) | 124M | no disponible | 0.4398 (Beam=4) | no disponible | Hugging Face |
| `sionic-ai/nllb-200-ko-gec-3.3B` | 3.3B | no disponible | 0.3480 (Beam=4) | no disponible | Hugging Face |

En la comparativa, `kecco-pko-t5-base-v1` se coloca por encima de `Soyoung97/gec_kr` y muy por encima de NLLB afinado, con un FPR de frases correctas bastante menor (12,05% frente a 20,88% y 19,28%) pero por debajo de las variantes `large` y `midm2-mini`, a cambio de un coste varias veces inferior.

## Limitaciones y advertencias

- El modelo es exclusivamente coreano; cualquier entrada en otro idioma esta fuera de su dominio y no se documenta comportamiento.
- Tasa de falsos positivos del 12,05% sobre frases sin error en KoLLA v2: no debe tratarse como filtro automatico en produccion sin revision humana o sin un umbral de confianza adicional.
- Riesgo de alucinacion y de reescritura excesiva: al ser un modelo seq2seq generativo, puede cambiar el significado en casos ambiguos; los numeros de precision (56,6%) y recall (32,2%) indican que deja pasar errores y tambien introduce cambios evitables.
- Requiere el prefijo exacto `"문법 교정: "`; omitirlo degrada la calidad de forma no cuantificada en la ficha.
- No se han publicado resultados sobre conjuntos de evaluacion distintos de KoLLA v2, ni mediciones de sesgo (genero, registro, dialectos) en esta informacion.
- Advertencia tecnica para `candle-transformers`: hay que cargar con `tie_word_embeddings = false` y no aplicar escalado por `sqrt(d_model)` en la salida del decoder, o los resultados seran erroneos.
- Licencia MIT (permisiva, sin restriccion comercial); el modelo base `paust/pko-t5-base` tambien es MIT por PAUST, por lo que la cadena de licencias es compatible.
- La ficha declara que no se usaron corpus de aprendizaje no comerciales, pero no hay auditoria independiente de las dos fuentes de datos destilados; su calidad depende de la de `kecco-midm2-mini-v1`.
- Con 0 descargas y 0 *likes* en el Hub, no hay evidencia de uso comunitario ni de reproduccion por terceros de los benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elephant-kokkiri/kecco-pko-t5-base-v1
- Modelo base: https://huggingface.co/paust/pko-t5-base
- Modelo origen de la destilacion: https://huggingface.co/elephant-kokkiri/kecco-midm2-mini-v1
- Baseline KoBART: https://huggingface.co/Soyoung97/gec_kr
- Baseline NLLB: https://huggingface.co/sionic-ai/nllb-200-ko-gec-3.3B
- Repositorio `candle-transformers`: no disponible (enlace no incluido en la informacion)
- Paper del conjunto KoLLA v2: no disponible (enlace no incluido en la informacion)
