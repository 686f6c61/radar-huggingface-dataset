# karwin7664/AX-Gemma-4-31B-it-Uncensored-FITQ

## Resumen

AX-Gemma-4-31B-it-Uncensored-FITQ es una coleccion de pesos GGUF cuantizados de forma nativa para el motor de inferencia AmpereXceed-Dense (`axd`), derivada del modelo Gemma 4 31B IT en su variante "uncensored" (Heretic) publicada por el usuario llmfan46. El repositorio lo mantiene karwin7664 y su proposito es ofrecer artefactos listos para ejecutar en GPU con cuantizacion FITQ (una familia de cuantizacion propia del ecosistema `axd`) y un drafter de decodificacion especulativa DFlash incluido.

El modelo base tiene 30.697.345.340 parametros (aproximadamente 31B) y arquitectura densa, segun la etiqueta `amperexceed-dense`. La relevancia de esta publicacion radica en que empaqueta tres ficheros GGUF con distintos niveles de precision (12,05 GiB, 13,75 GiB y 756 MiB para el drafter) verificados en hardware real, con resultados de throughput medidos en una V100, lo que permite desplegar un modelo de 31B en GPUs de 12 a 24 GB.

La model card no documenta la longitud de contexto nativa del modelo base, los idiomas oficialmente soportados ni detalles del proceso de entrenamiento; unicamente indica que la generacion fue verificada en ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta `amperexceed-dense`); detalles internos no disponibles |
| Parametros totales | 30.697.345.340 (aproximadamente 31B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `--ctx 32768` |
| Tipos de cuantizacion | FITQ_T3 (LocalFFN) + FITQ_T3P5 (Attn/GlobFFN); FITQ_T3P5 (LocalFFN) + FITQ_T4 (Attn/GlobFFN/Head); FITQ_T4 para el drafter (SQNR 21,59 dB) |
| Idiomas soportados | No disponible; verificacion E2E en ingles y coreano |
| Licencia | Gemma (`license: gemma`) |
| Formato de pesos | GGUF (cuantizado, para el motor `axd`) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B IT, un transformer denso de aproximadamente 31B parametros. Sobre el se ha aplicado una variante "uncensored" (denominada Heretic) que, segun la nomenclatura del autor original, elimina o reduce las restricciones de rechazo del modelo instructivo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base o en el ajuste posterior.

La innovacion tecnica de este repositorio es el pipeline de cuantizacion FITQ, que aplica precisiones distintas a subconjuntos de capas (LocalFFN, Attention, GlobalFFN y Head) para equilibrar tamano y calidad. Ademas, se incluye un drafter de decodificacion especulativa DFlash de 5 capas con bloque B=16 (`z-lab/gemma-4-31B-it-DFlash`), empaquetado en 756 MiB y cuantizado a FITQ_T4, que acelera la generacion sin perdida de calidad (verificacion "lossless" segun el autor). El motor `axd` soporta CUDA y decodificacion especulativa de forma nativa.

## Capacidades

- Generacion de texto en ingles y coreano (verificado E2E en hardware real).
- Modo instructivo (sufijo IT en el nombre), orientado a seguir instrucciones.
- Comportamiento "uncensored": el ajuste Heretic reduce los rechazos del modelo base, lo que amplia el rango de respuestas generadas.
- Decodificacion especulativa con el drafter DFlash incluido, con factores de aceleracion medidos (E[tau] de 9,81 en codigo y 2,28 en prosa coreana).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Generacion de codigo acelerada en GPU: con el drafter DFlash y la configuracion FITQ_T3P5_T4 se alcanzan 151,88 tok/s en una V100 con prompt de codigo (temperatura 0,0), lo que lo hace adecuado para autocompletado o generacion de codigo en pipelines interactivos.
- Despliegue en GPUs de gama media: la variante FITQ_T3 (12,05 GiB) cabe en una RTX 3060 de 12 GB usando el modo 3-Way Hybrid, permitiendo servir un modelo de 31B en hardware de consumo.
- Servicio de inferencia en produccion con vLLM-like o `axd serve`: el comando documentado (`axd serve --model ... --drafter ... --ctx 32768 --port 8080`) expone una API HTTP con contexto de 32K, apta para asistentes conversacionales.
- Generacion de prosa en coreano: aunque con menor factor especulativo (E[tau]=2,28), el modelo mantiene coherencia en coreano segun la verificacion del autor, adecuado para tareas de redaccion o traduccion en ese idioma.
- Investigacion sobre cuantizacion: los tres niveles FITQ (T3, T3P5, T4) permiten estudiar el compromiso entre tamano (12,05 GiB frente a 13,75 GiB) y calidad (SQNR de 21,59 dB en T4), util para experimentos de compresion de modelos.
- Evaluacion de modelos sin filtros de seguridad: al tratarse de una variante uncensored, es util en entornos de investigacion controlados para estudiar sesgos y comportamientos del modelo base sin restricciones de rechazo.
- Inferencia en A100 o RTX 3090: la variante FITQ_T3P5_T4 (13,75 GiB) cabe completa en VRAM junto con el drafter en GPUs de 24 GB, permitiendo ejecutar el modelo a plena precision cuantizada sin offloading.

## Benchmarks y rendimiento

El autor publica mediciones de throughput reales en una V100 (best-of-3) con el motor `axd`:

| Configuracion | Suite de prompt | Temp | Throughput (tok/s) | Notas |
|---|---|---:|---:|---|
| V100 · FITQ_T3P5_T4 + DFlash | sparkDash EN Code | 0,0 | 151,88 | E[tau]=9,81, lossless |
| V100 · FITQ_T3P5_T4 + DFlash | sparkDash-KO Prose | 0,0 | 34,70 | E[tau]=2,28, lossless |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El SQNR de 21,59 dB corresponde al drafter DFlash en FITQ_T4, no al modelo principal.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,05 GiB para FITQ_T3 (RTX 3060 12 GB en modo 3-Way Hybrid o 16 GB en full-VRAM); 13,75 GiB para FITQ_T3P5_T4 (RTX 3090 24 GB o A100 en full-VRAM con DFlash); el drafter ocupa 756 MiB adicionales.
- GPUs recomendadas: RTX 3060 12 GB (variante T3), RTX 3090 24 GB, A100 y V100 (variante T3P5_T4 con DFlash).
- Cabe en GPU de consumo: si, en RTX 3060 12 GB con la variante FITQ_T3 y modo hibrido; en RTX 3090 24 GB con la variante de mayor precision.
- Opciones de despliegue: motor `axd` (AmpereXceed-Dense) con soporte CUDA; no se documenta compatibilidad con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: 151,88 tok/s en codigo (EN) y 34,70 tok/s en prosa (KO) sobre V100 con decodificacion especulativa activa; sin drafter no se reportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AX-Gemma-4-31B-it-Uncensored-FITQ | 30,7B (denso) | No disponible (ejemplo 32768) | GGUF (FITQ) | Gemma | Incluye drafter DFlash; verificado en V100 |
| llmfan46/gemma-4-31B-it-uncensored-heretic-v1 | 31B (denso) | No disponible | No disponible | Gemma | Modelo base sin cuantizar del que deriva este repo |
| z-lab/gemma-4-31B-it-DFlash | No disponible | No disponible | No disponible | No disponible | Drafter especulativo de 5 capas, B=16, incluido aqui |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "uncensored" (Heretic) reduce los rechazos del modelo base, lo que implica mayor riesgo de generar contenido inapropiado o danoso; no es apta para entornos de produccion sin moderacion adicional.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que midan la fidelidad factual del modelo ni del ajuste Heretic.
- La model card no documenta la longitud de contexto nativa del modelo base; el valor de 32768 aparece solo como parametro de ejemplo en `axd serve`.
- Idiomas oficialmente soportados no disponibles; solo se verifico generacion en ingles y coreano.
- Licencia Gemma: restringe el uso comercial y exige cumplir los terminos de la licencia de Gemma; revisar antes de desplegar en produccion.
- Dependencia del motor `axd` (AmpereXceed-Dense): los pesos FITQ estan disenados para ese runtime y no se garantiza su carga en otros motores GGUF como llama.cpp u Ollama.
- El repositorio tiene 0 likes y 1691 descargas en el momento de la consulta; es un artefacto de la comunidad sin validacion externa independiente.
- Los benchmarks reportados provienen del propio autor y se limitan a una unica GPU (V100) y dos suites de prompt.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/AX-Gemma-4-31B-it-Uncensored-FITQ
- Modelo base: https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v1
- Drafter especulativo: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Motor AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
