# beileng/rewrite4-medium-iq4xs

## Resumen

`rewrite4-medium-iq4xs` es una cuantizacion GGUF en formato IQ4_XS del modelo `rewrite4-medium` (serie rewrite4), desarrollado por el usuario beileng a partir del modelo base `Qwen/Qwen3.8-27B`. Se trata de un modelo denso de 27B parametros especializado en una tarea muy concreta: la reescritura de texto en chino para eliminar el estilo "AI" (denominado en la model card como "去 AI 味" o eliminacion del tono de plantilla), aplicada a novelas web, novelas chinas y textos de rol.

El modelo no esta pensado para creacion ni continuacion de texto desde cero, sino para reescribir pasajes existentes preservando la estructura, los estados de interfaz y las etiquetas HTML. Esta cuantizacion concreta (IQ4_XS, aproximadamente 13.4 GiB) esta orientada a ejecucion local con `llama.cpp` en GPU de 16 GiB, e incluye la cabeza MTP de decodificacion especulativa embebida (`blk.64.nextn.*`).

Su relevancia actual es practica: permite ejecutar un modelo de 27B con calidad de reescritura especializada en hardware de consumo, con un backend complementario open source (`bei-leng/rewrite`) que aporta localizacion de cuerpo de texto (`locate`) y puntuacion a nivel de frase (`JEVnovel`). El autor indica que la generacion posterior (`rewrite4-flash`, basada en `Qwen/Qwen4-35B-A3B` con RL online GRM + BRPO) supera a este modelo en calidad, velocidad y facilidad de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.8-27B), con cabeza MTP de decodificacion especulativa embebida |
| Parametros totales | 27.320.697.856 (27B) |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (esta version); el repositorio del autor publica ademas BF16, FP8, NVFP4, Q8_0, Q4_K_M, Q3_K_M e IQ3_XS |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 (los terminos concretos quedan sujetos a la normativa oficial de Qwen) |
| Formato de pesos | GGUF (`rewrite4-medium-IQ4_XS.gguf`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso heredado de `Qwen/Qwen3.8-27B`, con 27.320.697.856 parametros totales. Sobre ese base se anade una cabeza MTP (multi-token prediction) para decodificacion especulativa, que esta cuantizacion conserva embebida bajo las claves `blk.64.nextn.*`. No se dispone de datos publicados sobre numero de capas, dimension de la atencion, mecanismos de atencion concreta ni sobre la ventana de contexto maxima.

En cuanto al entrenamiento, la model card indica que `rewrite4-medium` se entrena sobre el modelo base Qwen con el conjunto de datos `v15` y que el proceso incluyo dos fases de entrenamiento; los detalles de construccion del dataset, los rangos de rango (rank) del SVD por capas, los ajustes de parametros de muestreo y la destilacion MTP se recogen en el documento `TECHNICAL_REPORT.md` del repositorio, no reproducido en la informacion disponible. La cuantizacion IQ4_XS se genero a partir de una matriz de importancia calculada con un conjunto de calibracion de cuatro dominios (v15) y una receta de precision mixta v2.

## Capacidades

- Generacion de texto orientada especificamente a reescritura en chino de novelas, novelas web y textos de rol, con enfasis en eliminar el estilo de plantilla ("AI 八股").
- Conservacion sin perdida de estados de interfaz (status bars) y etiquetas HTML durante la reescritura.
- Mejora declarada en expresiones de dominios marginales o poco frecuentes.
- Consistencia de persona narrativa y de hablante.
- Consistencia multilingue dentro de los textos procesados (aunque el idioma soportado es solo chino como idioma principal).
- Decodificacion especulativa mediante cabeza MTP incluida en el propio GGUF.
- Compatible con `llama.cpp` y con endpoints compatibles segun las etiquetas del repositorio.
- No se mencionan capacidades de tool calling, function calling, agentes, razonamiento multimodal, vision ni audio.

## Casos de uso

- Reescritura de capitulos de novela web en chino: el modelo toma un pasaje generado por otro LLM o por una plantilla y lo reescribe para eliminar formulaciones rigidas y repetitivas, manteniendo el contenido semantico. Es el proposito declarado del modelo.
- Limpieza de plantillas editoriales en volumen: procesado por lotes de capitulos previamente generados con un LLM comercial, reduciendo el estilo reconocible de plantilla antes de publicacion.
- Integracion con SillyTavern: la model card describe la integracion del modelo con el backend `bei-leng/rewrite`, que ofrece conexion de un solo paso con SillyTavern (酒馆) para reescritura de mensajes dentro de sesiones de rol.
- Escritura asistida en aplicaciones web: el backend proporciona un modo de reescritura en navegador, pensado para que un usuario edite la salida del modelo antes de incorporarla.
- Servicio de reescritura expuesto como API: el backend puede exponer un puerto de API de reescritura, lo que facilita insertarlo como microservicio en pipelines editoriales propios.
- Preprocesado con localizacion y puntuacion: el backend incorpora `locate` para localizar el cuerpo de texto y `JEVnovel` para puntuar frase a frase, de modo que el modelo actua solo sobre los fragmentos seleccionados, evitando reescrituras no deseadas de encabezados o codigo.
- Despliegue local sin nube: con 13.4 GiB de pesos, un usuario con GPU de 16 GiB puede ejecutar el modelo en local con `llama.cpp`, util para flujos editoriales con material sensible que no debe salir del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite las evaluaciones completas al documento `TECHNICAL_REPORT.md` del repositorio, que no se incluye en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: la model card indica que el archivo ocupa aproximadamente 13.4 GiB (14.4 GB de repositorio) y que "16 GiB de tarjeta grafica de consumo puede ejecutar el modelo completo". El margen para KV cache y contexto adicional es limitado a 16 GiB.
- GPU recomendadas por version: BF16 (50.9 GiB) requiere A100 80GB o H100; FP8 (28.3 GiB) esta orientada a GPUs de 48 GiB o mas; NVFP4 (18.3 GiB) es para GPUs Blackwell con vLLM; Q8_0 (27.1 GiB) para 32 GiB o mas; Q4_K_M (15.8 GiB) para 24 GiB; IQ4_XS (13.4 GiB) y Q3_K_M (12.8 GiB) para 16 GiB; IQ3_XS (11.4 GiB) para 12 GiB.
- GPU de consumo: si, la version IQ4_XS cabe en tarjetas de 16 GiB de consumo (por ejemplo clase RTX 4060 Ti 16G o 4070 Ti Super), segun la indicacion del autor.
- Opciones de despliegue: `llama.cpp` (formato GGUF, tags de la model card), servidor de inferencia expuesto via el backend `bei-leng/rewrite`; para los formatos BF16/FP8/NVFP4, el repositorio apunta a vLLM con GPU correspondientes. No se mencionan Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card senala que la cabeza MTP permite acelerar la decodificacion y que existe una cabeza externa opcional DFlash2 Draft (3.6 GiB) cuya ganancia de aceleracion se califica de "limitada".
- Advertencia de muestreo del autor: usar `min_p` como unico criterio de truncacion, con `top_p = 1.0`, `top_k = 0` y `repeat_penalty = 1.0`, y sin activar `presence_penalty` ni `frequency_penalty`. Ademas, cada generacion tiene su propio system prompt y debe usarse el correspondiente a esta version.

## Comparativa con modelos similares

| Modelo | Parametros | Formato y tamano | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| `rewrite4-medium-iq4xs` (este) | 27B densos | GGUF IQ4_XS, ~13.4 GiB | No disponible | Apache-2.0 | Publicado |
| `rewrite4-medium-bf16` | 27B densos | BF16, 50.9 GiB | No disponible | Apache-2.0 | Publicado, calidad de referencia |
| `rewrite4-flash` (checkpoint intermedio con GRM + BRPO) | MoE sobre Qwen4-35B-A3B, 3B activos | Varios: NVFP4, Q4_K_M, Q3_K_M | No disponible | No especificada en la informacion | Recomendado por el autor frente a este |
| Alternativas generalistas de reescritura en chino | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion |

Segun el propio autor, `rewrite4-flash` supera a `rewrite4-medium` en tres ejes: eliminacion de formulas de plantilla, consistencia de persona y hablante, estabilidad logica y dominios marginales, y es mas facil de desplegar en端侧 ("en el borde") porque solo activa 3B por token y su tabla PLE de 20.5B puede residir en memoria del sistema. Para nuevos despliegues, el autor recomienda migrar a `rewrite4-flash`.

## Limitaciones y advertencias

- Tarea unica: no es un modelo de creacion ni de continuacion; forzarle esa tarea puede producir salidas degradadas. Su proposito declarado es solo reescritura.
- Idioma: la ficha del repositorio declara solo chino (zh). El soporte real de otros idiomas no esta documentado.
- Contexto: la longitud de contexto no esta publicada, lo que impide dimensionar con seguridad tareas de capitulos enteros.
- Muestreo estricto: el autor requiere desactivar `top_p`, `top_k` y penalizaciones de repeticion, usando unicamente `min_p`. Omitir esto puede degradar el resultado de forma significativa.
- Prompt de sistema especifico: cada generacion de la serie rewrite tiene su propio system prompt; usar uno de otra version puede empeorar la calidad.
- Licencia: los pesos se publican bajo Apache-2.0, pero la model card indica que los terminos concretos quedan sujetos a la normativa oficial de Qwen, por lo que conviene revisar esa capa para uso comercial.
- Uso declarado: "solo con fines de investigacion"; el autor pide no usarlo para generacion ilegal.
- Alucinacion: no hay datos publicados sobre tasas de alucinacion ni evaluaciones de fidelidad en la informacion disponible. En tareas de reescritura de ficcion el riesgo estructural principal es la deriva de contenido, no verificable sin benchmarks.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible.
- Cuantizacion: IQ4_XS es una cuantizacion agresiva con matriz de importancia; no hay datos publicados de la degradacion de calidad frente a BF16 en esta informacion.
- Version superada: el autor indica explicitamente que la generacion `rewrite4-flash` es superior y que este modelo queda como version heredada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Informe tecnico (dentro del repo): https://huggingface.co/beileng/rewrite4-medium-iq4xs/blob/main/TECHNICAL_REPORT.md
- Backend de reescritura: https://github.com/bei-leng/rewrite
- Coleccion rewrite4-medium: https://huggingface.co/collections/beileng/rewrite4-medium-6b12d7539eeb5c5782b1138e
- Coleccion rewrite4-flash (GRM + BRPO): https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Versiones alternativas: https://huggingface.co/beileng/rewrite4-medium-bf16 , https://huggingface.co/beileng/rewrite4-medium-fp8 , https://huggingface.co/beileng/rewrite4-medium-nvfp4 , https://huggingface.co/beileng/rewrite4-medium-q8_0 , https://huggingface.co/beileng/rewrite4-medium-q4km , https://huggingface.co/beileng/rewrite4-medium-q3km , https://huggingface.co/beileng/rewrite4-medium-iq3xs , https://huggingface.co/beileng/rewrite4-medium-dflash2
- Rewrite4-flash recomendado por el autor: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4 , https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km , https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- Ficha en el Hub de `llama.cpp` / GGUF (libreria declarada): https://huggingface.co/beileng/rewrite4-medium-iq4xs/tree/main
