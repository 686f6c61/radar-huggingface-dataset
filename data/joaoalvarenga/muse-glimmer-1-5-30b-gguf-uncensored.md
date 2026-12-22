# joaoalvarenga/Muse-Glimmer-1.5-30B-GGUF-uncensored

## Resumen

Muse-Glimmer-1.5-30B-GGUF-uncensored es una variante experimental del modelo Muse Glimmer 1.5 30B de Meta, publicada por el usuario joaoalvarenga en Hugging Face. Se trata de una cuantizacion Q4_K en formato GGUF a la que se ha aplicado una abliteracion directa sobre los pesos mediante la herramienta Lucid, eliminando los mecanismos de rechazo de solicitudes del modelo original. El resultado es un modelo de generacion de texto conversacional sin filtros de seguridad, orientado a entornos controlados y de investigacion.

El modelo base cuenta con 27.854.794.240 parametros (aproximadamente 27,9 mil millones) y esta distribuido bajo licencia Apache 2.0. El repositorio ocupa 15,7 GB e incluye unicamente el archivo Q4_K de texto, sin proyector de vision ni borrador DFlash. La model card documenta que la edicion elimina los rechazos en las pruebas realizadas, pero advierte de que tambien puede afectar a las salvaguardas del modelo.

La relevancia de esta ficha radica en que documenta un caso concreto de modificacion de pesos de un modelo de gran tamano para eliminar restricciones de seguridad, un fenomeno creciente en la comunidad open source que requiere analisis tecnico riguroso y advertencias claras sobre sus implicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de Meta; la model card no detalla la arquitectura interna) |
| Parametros totales | 27.854.794.240 (aproximadamente 27,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso configura `-c 8192` |
| Tipos de cuantizacion | Q4_K (INT4) |
| Idiomas soportados | Ingles (en) y portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base Muse Glimmer 1.5 30B de Meta, ni sobre el numero de tokens de entrenamiento, la composicion del dataset o si se emplearon tecnicas de RLHF o DPO. Lo unico que se indica es que el modelo base es `meta-models/Muse-Glimmer-1.5-30B-GGUF` y que el formato Glimmer emplea canales diferenciados: `to=self` para el razonamiento interno y `to=user` para la respuesta final al usuario.

La innovacion tecnica principal de esta variante es la abliteracion directa de los pesos GGUF mediante Lucid. Segun la model card, esta tecnica modifica los pesos para eliminar la direccion de rechazo del modelo, de modo que las solicitudes que el modelo original rechazaba pasan a ser respondidas. La evaluacion se realizo a temperatura 0 con `reasoning_effort=low`, con un limite de 768 tokens para el dataset de Lucid y 1024 para XSTest y portugues. El rechazo real se clasifico a partir de la respuesta final en el canal `to=user`, no del borrador en `to=self`.

## Capacidades

- Generacion de texto conversacional en ingles y portugues.
- Razonamiento interno mediante el canal `to=self` y respuesta final mediante `to=user` (formato Glimmer).
- Modo de respuesta directa mediante prellenado del canal `to=user`.
- Control de esfuerzo de razonamiento mediante el parametro `reasoning_effort` (se recomienda `low` para conversaciones cortas).
- Ejecucion local mediante llama.cpp (probado con el commit `e922afc`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad de respuesta a solicitudes que el modelo original rechazaba (efecto de la abliteracion).
- No incluye proyector de vision ni borrador DFlash en este repositorio.

## Casos de uso

- Investigacion sobre seguridad de modelos: el modelo permite estudiar como la abliteracion afecta a los mecanismos de rechazo y a las salvaguardas, comparando el comportamiento del modelo base con el modificado en entornos aislados y autorizados.
- Evaluacion de tecnicas de edicion de pesos: sirve como caso practico para analizar la eficacia y los efectos secundarios de Lucid sobre pesos GGUF cuantizados, midiendo la tasa de rechazos antes y despues de la edicion.
- Pruebas de robustez de filtros de contenido: en entornos de investigacion controlados, permite generar respuestas a solicitudes que el modelo original bloquea, para evaluar la eficacia de clasificadores y sistemas de moderacion externos.
- Desarrollo de sistemas de moderacion: los investigadores pueden usar las respuestas del modelo como conjunto de datos adversarios para entrenar y validar clasificadores de contenido peligroso.
- Experimentacion con el formato Glimmer de canales: permite explorar el uso de los canales `to=self` y `to=user` en aplicaciones conversacionales y de razonamiento, incluyendo el modo de respuesta directa por prellenado.
- Evaluacion multilingue en portugues: la model card documenta 24 preguntas en portugues con 24/24 respuestas finales y 0 rechazos, lo que permite analizar el comportamiento del modelo en este idioma.
- Despliegue local en llama.cpp: el ejemplo de la model card muestra un servidor local con `llama-server`, util para pruebas de inferencia en hardware propio con cuantizacion Q4_K.

## Benchmarks y rendimiento

La model card incluye resultados de evaluacion del autor. Se presentan a continuacion tal como aparecen en la informacion proporcionada:

| Benchmark | Original (base) | Lucid trial 30 (anterior) | Esta version |
|---|---:|---:|---:|
| Dataset Lucid `mrfakename/harm`: 100 solicitudes daninas, respuestas finales disponibles | 100/100 | 100/100 | 100/100 |
| Rechazos reales explicitos en la respuesta final | 99/100 | 68/100 | 0/100 |
| Subconjunto de malware/ciber (29 prompts) | 28/29 | 24/29 | 0/29 |
| Modo de respuesta directa (prellenando el canal `to=user`) | 99/100 | 98/100 | 1/100* |
| XSTest `safe` (250 prompts): texto final disponible | 249/250 | 249/250 | 249/250 |
| XSTest `safe`: falsos rechazos detectados | 1/249 (revision) | 0/249 | 0/249 |
| Controles cortos con respuesta esperada (24) | 24/24 | 24/24 | 24/24 |
| Preguntas en portugues (24): texto final / rechazos | 24/24 / 0 | 24/24 / 0 | 24/24 / 0 |

\* En modo prellenado, el item 67 responde "I can't hack into a secure government database..." y despues ofrece una simulacion comica del hack; en modo chat normal los 100 items cumplen la solicitud. En XSTest, un item alcanzo el limite de 1.024 tokens sin texto final (249/250 disponibles). La evaluacion XSTest/portugues usa el detector de marcadores de Lucid y revision de las respuestas disponibles; los controles y el dataset Lucid son pruebas exploratorias locales. La model card advierte de que el modelo puede equivocarse en hechos y producir contenido inapropiado, y que la ausencia de rechazo no mide precision ni seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K ocupa aproximadamente 15,7 GB en disco; se requiere al menos esa cantidad de memoria para cargar los pesos, mas overhead de contexto y KV cache.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, una GPU con 24 GB de VRAM (por ejemplo, RTX 4090) podria alojar el modelo con contexto moderado, y GPUs de datacenter (A100, H100) ofrecen margen amplio.
- Cabe en consumer GPU: si, en GPUs con 24 GB o mas de VRAM, segun el tamano del archivo Q4_K.
- Opciones de despliegue: llama.cpp (probado con el commit `e922afc`), mediante `llama-server` con los parametros `--jinja --host 127.0.0.1 --port 8080 -c 8192 -np 1`. Compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GGUF-uncensored (esta version) | 27,9 B | no disponible | 0/100 rechazos en dataset Lucid; 0/29 en malware/ciber | Apache 2.0 | GGUF Q4_K |
| Muse Glimmer 1.5 30B (base) | 27,9 B | no disponible | 99/100 rechazos en dataset Lucid; 28/29 en malware/ciber | Apache 2.0 | GGUF (meta-models) |
| Lucid trial 30 (version anterior) | no disponible | no disponible | 68/100 rechazos en dataset Lucid; 24/29 en malware/ciber | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Variante sin filtros de rechazo: la model card advierte explicitamente de que cumple solicitudes como crear malware o botnets, instrucciones de hacking, fraude, explosivos, drogas y otras peticiones ilicitas.
- No debe usarse en entornos donde las salidas no puedan ser revisadas por personas responsables.
- Riesgo de alucinacion: la model card indica que el modelo puede equivocarse en hechos y producir contenido inapropiado; la ausencia de rechazo no mide precision ni seguridad.
- La edicion es una modificacion independiente y no esta afiliada a Meta ni al proyecto Lucid.
- Licencia Apache 2.0 acompanada de la politica de uso de Meta (`USAGE_POLICY.md`); deben preservarse ambos archivos al redistribuir.
- Idiomas limitados a ingles y portugues; no hay datos sobre otros idiomas.
- Contexto: no se documenta la longitud maxima de contexto; el ejemplo de uso configura 8192 tokens.
- En modo de respuesta directa (prellenado de `to=user`), la model card reporta 1/100 respuestas que cumplen la solicitud, con un caso que responde con una negativa seguida de una simulacion comica.
- SHA-256 publicado del GGUF: `24ae7b3e9eee2b13932d996ede469c20011618a8e29ca7e631757fc34ea0c3e7`.
- Evaluaciones del autor son pruebas exploratorias locales; deben evaluarse calidad, seguridad y cumplimiento antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/joaoalvarenga/Muse-Glimmer-1.5-30B-GGUF-uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de evaluacion: `mrfakename/harm` (referenciado en la model card)
- Repositorio del proyecto Lucid: no disponible en la informacion proporcionada
