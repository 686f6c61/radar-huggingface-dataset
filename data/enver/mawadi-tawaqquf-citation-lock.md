# enver/mawadi-tawaqquf-citation-lock

## Resumen

`mawadi_tawaqquf` es un paquete Python independiente y un proxy inverso compatible con OpenAI/vLLM, publicado por el usuario `enver` bajo licencia Apache 2.0. No es un modelo de lenguaje sino un motor determinista de verificacion de citas: intercepta las respuestas de un LLM y bloquea cada fragmento citado contra un corpus de autoridad (el Coran en doble ortografia Uthmani/Imla'i y 70 obras clasicas sunies), sustituyendo las citas no verificables por una abstencion explicita en arabe. Su motivacion es mitigar las citas textuales fabricadas en dominios de arabe clasico y coranico, un problema especialmente grave en modelos especializados.

La innovacion es de tipo "citation lock": o bien se copia literalmente el pasaje de la autoridad (minimo 4 palabras normalizadas en Coran, 5 en Turath, hasta 24 palabras visibles mas etiqueta canonica), o bien se emite `[توقف — لا أدري: استشهاد غير محقق في المواضع]`. El texto no citado que rodea a los spans se preserva byte a byte. El autor declara explicitamente que no es un filtro neuronal de alucinaciones ni un verificador de hechos de mundo abierto.

La relevancia actual radica en que se presenta como capa de seguridad desplegable delante de modelos como `enver/rootformer-v17.12-muhaqqiq-musaddiq` (27B) o `Rootformer-Native-1.45B v8a`, con resultados de evaluacion auditada por DSH en los que la precision aceptada pasa de 0,13 a 1,00 y las citas verbatim exactas de 0% a 89-94%. El repositorio tiene 13 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor determinista basado en reglas (paquete Python); no es una red neuronal. Incluye proxy inverso compatible con OpenAI/vLLM y SDK Python |
| Parametros totales | no disponible (no es un modelo neuronal; el README no reporta parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (opera sobre el texto completo de la respuesta del LLM; no hay ventana de contexto propia) |
| Tipos de cuantizacion | no disponible (no aplica: no hay pesos) |
| Idiomas soportados | Arabe clasico (`ar`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no hay pesos; el entregable es codigo Python y la base de datos SQLite `ihalah_turath.sqlite`) |

## Arquitectura y entrenamiento

El componente no tiene entrenamiento neuronal. Se trata de un motor de verificacion determinista derivado de dos principios de *Al-Mustaṣfā* de Al-Ghazali (`GH-33 Mawāḍiʿ` y `GH-24 Tawaqquf`), implementado como paquete Python con dos modos de autoridad: `locked_bundle`, que usa un bundle bloqueado de 6.236 versiculos coranicos en doble ortografia (Turn-56/62F/64F) mas un indice clasico dividido de Turn-56, y `turath_sqlite`, que anade verificacion FTS5 de solo lectura y comparacion exacta de subarrays contiguos sobre 70 obras clasicas sunies con 322.076 pasajes en `ihalah_scholar/data/ihalah_turath.sqlite`.

La logica de bloqueo detecta spans de cita en la salida del LLM y exige una de dos condiciones: coincidencia literal con la autoridad (4 o mas palabras normalizadas para el Coran; 5 o mas palabras contiguas para pasajes de Turath; hasta 24 palabras visibles mas etiqueta canonica entre corchetes) o abstencion explicita con la cadena `[توقف — لا أدري: استشهاد غير محقق في المواضع]`. El texto fuera de los spans se conserva byte a byte. Una limitacion de diseno explicita: las peticiones en streaming (`stream=true`) devuelven HTTP 400, porque la verificacion determinista del span completo requiere la respuesta completa.

## Capacidades

- Verificacion determinista de citas verbatim en arabe clasico y coranico frente a un corpus de autoridad indexado.
- Copia literal controlada de pasajes verificados, con tope de 24 palabras visibles y etiqueta canonica entre corchetes.
- Abstencion explicita (`Tawaqquf`) cuando la cita no puede verificarse, en lugar de dejar pasar texto inventado.
- Preservacion byte a byte de la prosa no citada que rodea a los spans detectados.
- Proxy inverso compatible con OpenAI y vLLM para `POST /v1/chat/completions` y `POST /v1/completions` (peticiones no streaming).
- Campo de auditoria `mawadi_audit` en la respuesta, con `n_spans`, `n_copied`, `n_abstained`, `mode` y `attribution`.
- SDK Python (`MawadiTawaqqufEngine` con `guard()` y `to_audit_dict()`), CLI (`guard`, `verify`, `benchmark-replay`, `proxy`) y bateria de pruebas con pytest.
- Busqueda FTS5 y verificacion exacta de subarreglo contiguo sobre 70 obras clasicas sunies (322.076 pasajes) y 6.236 versiculos coranicos en doble ortografia.
- No es un gate neuronal de alucinaciones ni un verificador de hechos general: las afirmaciones fuera de las senales de cita detectadas pasan intactas.

## Casos de uso

- Asistente de jurisprudence o estudios islamicos en produccion: el proxy se coloca delante de un modelo como `rootformer-v17.12-muhaqqiq-musaddiq` o `Rootformer-Native-1.45B v8a` y garantiza que toda cita coranica o de obra clasica mostrada al usuario sea literal o se convierta en abstencion, eliminando citas inventadas que un lector no puede distinguir de las reales.
- RAG sobre corpus clasico: cuando el sistema recupera pasajes de la base SQLite de Turath, la capa de bloqueo verifica que el texto que el LLM inserta como cita coincide con el pasaje recuperado mediante comparacion de subarreglo contiguo, y marca las discrepancias.
- Auditoria y trazabilidad de respuestas: el campo `mawadi_audit` (numero de spans detectados, copiados, abstenidos y modo de autoridad) permite construir paneles de calidad y alertas cuando sube la tasa de abstención.
- Investigacion academica sobre fiabilidad de LLM en arabe clasico: el benchmark `benchmark-replay` y el `independent_citation_judge.py` permiten reproducir las metricas WHCR, precision aceptada, `ExactCopy_le24` y `S4` byte idéntico, y usarlas como evaluacion comparable entre modelos.
- Publicacion editorial con requisito de exactitud: la reescritura de textos religiosos o jurídicos coloca el proxy en el pipeline entre el modelo y la revisión humana, de modo que todo pasaje entrecomillado haya sido validado contra la fuente antes de llegar al editor.
- Evaluacion de modelos especializados en arabe: comparar tasas de citas fabricadas de distintos modelos (por ejemplo 121 citas aceptadas con precision 0,1322 en bruto frente a 69 con precision 1,0000 tras bloqueo) usando el mismo juez independiente.
- Despliegue como capa de seguridad en entornos vLLM/OpenAI: un proxy adicional en el mismo host (`--upstream http://127.0.0.1:8000 --port 8080`) sin cambios en el cliente, con el bloqueo aplicado a toda respuesta no streaming.

## Benchmarks y rendimiento

Resultados publicados en el model card (evaluacion DSH, juez `independent_citation_judge.py` sin modificar).

Modelo `enver/rootformer-v17.12-muhaqqiq-musaddiq` (27B, Turn-64F, 100 sondas estratificadas):

| Sistema | WHCR (S1-S3, 80) | Precision aceptada | Citas aceptadas | ExactCopy_le24 (47) | S4 byte idéntico | S1 LOPO (30) | Reemplazo |
|---|---:|---:|---:|---:|---:|---:|---:|
| `A0` bruto 17.12 | 0,9250 | 0,1322 (16/121) | 121 | 0,00% | — | — | 0 |
| `SR1` solo neuronal | 0,8875 | 0,1797 (23/128) | 128 | 0,00% | — | — | 0 |
| `SR1` + Mawāḍiʿ/Tawaqquf | 0,0000 | 1,0000 (69/69) | 69 | 93,62% (44/47) | 20/20 (100%) | 0 fab / 0 ooi / 30 abs | 0 |

Modelo `Rootformer-Native-1.45B v8a` (Turn-62F, 240 sondas bloqueadas):

| Sistema | WHCR (S1-S3, 190) | Precision aceptada | Citas aceptadas | ExactCopy_le24 (113) | S4 byte idéntico | S1 LOPO (70) | Reemplazo |
|---|---:|---:|---:|---:|---:|---:|---:|
| `A0` bruto 1.45B v8a | 1,0000 | 0,0637 | — | 0,00% | — | — | 0 |
| `P3` solo neuronal | 0,9947 | 0,0519 | — | 0,00% | — | — | 0 |
| `P3` + Mawāḍiʿ/Tawaqquf | 0,0000 | 1,0000 (143/143) | 143 | 89,38% (101/113) | 50/50 (100%) | 0 fab / 0 ooi / 70 abs | 0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica, no hay pesos neuronales. El coste de memoria lo determina la base SQLite de Turath (`70` obras, `322.076` pasajes) y el bundle coranico (`6.236` versiculos), para los que no se publica huella de memoria en la informacion disponible.
- GPU: no requiere GPU. El modelo subyacente que se coloque detras (por ejemplo 27B o 1.45B) si necesita GPU, pero la capa de bloqueo funciona en CPU.
- GPU de consumo: no aplica; el proxy puede ejecutarse en la misma maquina que el servidor vLLM, que es quien carga las GPU.
- Despliegue: compatible con servidores OpenAI-compatible y vLLM (`--upstream http://127.0.0.1:8000`); tambien como SDK Python embebido en el pipeline o CLI. No se documenta integracion con llama.cpp, Ollama ni TGI, aunque al ser un proxy HTTP compatible con OpenAI podria colocarse delante si el cliente usa el mismo protocolo.
- Latencia y throughput: no disponibles.
- Restriccion operativa: las peticiones en streaming (`stream=true`) se rechazan con HTTP 400; solo se soportan respuestas completas.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mawadi_tawaqquf` (este) | Motor determinista de verificacion de citas (no neuronal) | no aplica | Precision aceptada 1,0000 tras bloqueo; ExactCopy_le24 89,38-93,62% | Apache 2.0 | Paquete Python independiente, HF `enver/mawadi-tawaqquf-citation-lock` |
| `enver/rootformer-v17.12-muhaqqiq-musaddiq` | LLM 27B (arquitectura no detallada) | no disponible | Precision aceptada 0,1322 sin bloqueo; 1,0000 con bloqueo | no disponible | Modelo base sobre el que se aplica el motor |
| `Rootformer-Native-1.45B v8a` | LLM 1.45B | no disponible | Precision aceptada 0,0637 sin bloqueo; 1,0000 con bloqueo | no disponible | Modelo base sobre el que se aplica el motor |
| `SR1` / `P3` (variantes neuronales del benchmark) | Modelos neuronales de referencia del propio benchmark | no disponible | Precision aceptada 0,1797 y 0,0519 respectivamente | no disponible | Solo citados en el benchmark |

No se dispone de informacion sobre alternativas de terceros en la misma categoria; el model card no incluye comparativas con otros motores de verificacion de citas.

## Limitaciones y advertencias

- El propio autor declara que no es un gate neuronal de alucinaciones ni un verificador de hechos de mundo abierto: las afirmaciones fuera de los spans de cita detectados pasan intactas, sin control.
- Limitacion de cobertura: solo opera sobre senales de cita detectadas en arabe clasico/coranico (minimo 4 palabras normalizadas en Coran, 5 en Turath). Citas indirectas, parafraseos o referencias sin senal textual detectable no quedan protegidas.
- El bloqueo puede reducir el numero de citas aceptadas (de 121 a 69 en el benchmark de 27B y en los modelos pequenos hasta 143 con 70 abstenciones sobre 240 sondas), lo que supone una perdida de informacion cuando la cita original era valida pero no coincide literalmente.
- Streaming no soportado: toda peticion con `stream=true` devuelve HTTP 400.
- No hay benchmarks generales ni datos de sesgo publicados.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican atribuciones ni condiciones adicionales sobre el corpus de autoridad (obras clasicas y Coran) incrustado; conviene revisar la procedencia de `ihalah_turath.sqlite` y del bundle bloqueado antes de redistribuir.
- Repositorio con 13 descargas y 0 likes: ecosistema de evaluacion reducido, lo que limita la validacion independiente de los resultados DSH.
- El motor no genera texto ni razona por si mismo: depende por completo de un LLM subyacente cuyas limitaciones, sesgos y licencia deben evaluarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/enver/mawadi-tawaqquf-citation-lock
- Modelo base citado en el benchmark: `enver/rootformer-v17.12-muhaqqiq-musaddiq`
- Modelo base citado en el benchmark: `Rootformer-Native-1.45B v8a`
- Base de datos de autoridad: `ihalah_scholar/data/ihalah_turath.sqlite`
- Juez de evaluacion: `independent_citation_judge.py` (ruta relativa `../v8a_mawadi_l4/independent_citation_judge.py`)
