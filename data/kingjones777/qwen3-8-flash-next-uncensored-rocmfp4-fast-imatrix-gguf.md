# kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-imatrix-GGUF

## Resumen

Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-imatrix-GGUF es una cuantizacion GGUF de 4 bits publicada por kingjones777 sobre los pesos del modelo Qwen3.8-Flash-Next en su variante sin censura (orcarouter/Qwen3.8-Flash-Next-Uncensored). El paquete emplea el formato propietario ROCmFP4 y una receta de cuantizacion "FAST" calibrada con una matriz de importancia (imatrix), orientada a ejecucion local en GPUs AMD con arquitectura RDNA 3.5, en concreto el Ryzen AI Max+ 395 (gfx1151, "Strix Halo") con 128 GiB de memoria unificada.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de investigacion y despliegue: elimina los mecanismos de rechazo del modelo base y lo empaqueta para un ecosistema de inferencia muy concreto (Super Roc, fork de llama.cpp con tipos ROCmFP4 y soporte de la arquitectura `qwen4exp`). El repositorio ocupa 95,3 GB y se distribuye en tres shards GGUF, con un proyector multimodal BF16 separado.

El modelo base subyacente es un Qwen de la familia 3.8 con arquitectura experimental `qwen4exp`, ventana de contexto configurable de hasta 131.072 tokens y cabeza de prediccion multi-token (MTP). No se dispone de datos verificados sobre el numero de parametros totales ni activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen, variante experimental `qwen4exp` (soporte de decodificacion especulativa MTP) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configuracion medida en Super Roc) |
| Tipos de cuantizacion | ROCmFP4 4 bits, receta FAST con matriz de importancia (imatrix); proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (campo `license: other` en la model card) |
| Formato de pesos | GGUF (3 shards) + `mmproj` BF16 para vision |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen identificado en el repositorio como `qwen4exp`. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Si se documenta la existencia de una cabeza de prediccion multi-token (MTP) que puede activarse como drafter para decodificacion especulativa mediante `--spec-type draft-mtp`.

La innovacion tecnica de este repositorio no esta en el entrenamiento, sino en la cuantizacion y el runtime. Se aplica una receta de cuantizacion a 4 bits en formato ROCmFP4 (tipos de tensor propios del proyecto ROCmFPX) calibrada con una matriz de importancia derivada de un conjunto de calibracion, lo que segun el autor reduce la perplejidad frente a la variante FAST sin imatrix con el mismo tamano y velocidad. El artefacto requiere un fork especifico de llama.cpp (`kingjones30/ROCmFPX`, rama `main`) porque el llama.cpp upstream no incluye conjuntamente la arquitectura `qwen4exp` y los tipos ROCmFP4. La model card indica que deben aplicarse dos parches incluidos antes de compilar: `qwen4exp-qsa-checkpoint-fix.patch` siempre, y `qwen4exp-mtp-graph-fork.patch` si se quiere usar `--spec-type draft-mtp`.

Los pesos derivan de una variante "uncensored" del modelo, en la que se ha eliminado el comportamiento de rechazo. El autor lo declara explicitamente como artefacto de investigacion y advierte de que no anade capacidades, solo retira barreras de seguridad.

## Capacidades

- Generacion de texto en conversaciones multi-turno con contexto de hasta 131.072 tokens.
- Modo de razonamiento ("thinking") activable por peticion mediante `chat_template_kwargs.enable_thinking`; desactivado por defecto en el comando de ejemplo.
- Vision: el repositorio incluye un proyector multimodal BF16 (`mmproj-Qwen3.8-Flash-Next-Uncensored-BF16.gguf`) y la model card reporta "Vision: pass" en la bateria de pruebas.
- Tool calling / function calling: la model card reporta 7/8 en modo requerido y 7/8 en modo automatico sobre su conjunto de pruebas.
- Generacion de codigo, con una tasa medida de 33,3 tok/s en la prueba de codigo del autor.
- Cache de prompt: en la segunda vuelta de una conversacion se reutilizaron 6.961 de 6.986 tokens de prompt.
- Decodificacion especulativa opcional con la cabeza MTP del propio modelo (drafter desactivado en las mediciones publicadas).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Comportamiento sin rechazo: el modelo no aplica filtros de contenido, por diseno.

## Casos de uso

- Inferencia local en Ryzen AI Max+ 395: es el escenario principal para el que se construye el artefacto. Con 128 GiB de memoria unificada y el motor Super Roc, el modelo cabe completo con contexto de 131.072 tokens y ofrece 1.449,9 tok/s de procesamiento de prompt en p1k y 34,03 tok/s de generacion en la medicion de la version 0.20.2.
- Asistente de codigo en estacion de trabajo AMD: la combinacion de tool calling (7/8 en las pruebas del autor), generacion de codigo a 33,3 tok/s y contexto largo permite integrarlo en flujos de edicion de repositorios completos sin salir del equipo.
- Analisis de documentos extensos con vision: el proyector multimodal BF16 y la ventana de 131.072 tokens permiten pasar contratos, informes o capturas junto con texto largo en una sola peticion.
- Investigacion sobre seguridad y alineacion: al ser una variante sin rechazo, sirve para estudiar el comportamiento de modelos sin guardrails, comparar tasas de rechazo frente al modelo base y evaluar riesgos antes de desplegar variantes alineadas.
- Evaluacion de cuantizacion: el par de repositorios FAST con y sin imatrix permite medir el impacto de la calibracion por matriz de importancia en perplejidad sobre WikiText-2 con el mismo tamano y velocidad.
- Agentes multi-paso en local: el soporte de tool calling, el modo thinking por peticion y la cache de prompt (6.961 de 6.986 tokens reutilizados en la segunda vuelta) reducen el coste de bucles de agente sobre el mismo contexto.
- Prototipado de pipelines de inferencia en AMD: el fork ROCmFPX y los tipos ROCmFP4 son la base para probar formatos de 4 bits nativos en gfx1151, gfx1100-1103, gfx1150, gfx1152 y gfx1200-1201 (build de vista previa).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas de motor y de calidad de cuantizacion:

| Metrica | Valor | Entorno |
|---|---|---|
| Procesamiento de prompt (p1k) | 1.449,9 tok/s | Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.2, 2026-11-24 |
| Procesamiento de prompt (p8k) | 1.558,4 tok/s | mismo entorno |
| Generacion (p1k) | 34,03 tok/s | mismo entorno |
| Generacion (p8k) | 33,15 tok/s | mismo entorno |
| Generacion de codigo | 33,3 tok/s (media de 2 prompts) | mismo entorno |
| Tool calls (requerido / automatico) | 7/8 / 7/8 | mismo entorno |
| Cache de prompt, turno 2 | 6.961 / 6.986 tokens | mismo entorno |
| Tiempo de carga | 13 s | mismo entorno |
| Vision | pass | mismo entorno |
| Procesamiento de prompt, 8.192 tokens | 2.171 tok/s | Super Roc 0.22.8, benchmark de motor, build STRIX_LEAN (hcq8, ssmf32) |
| Procesamiento de prompt, 2.048 tokens | 2.063 tok/s | mismo benchmark |
| Generacion | 86,5 tok/s | Lemonade Super Roc 0.26.6, mediana de tres primeras peticiones sin cache |
| Procesamiento de prompt via Lemonade, 14.400-22.200 tokens | 1.909 tok/s | Lemonade, build con ROCm 10.2, 2026-12-20 |

Nota: las cifras de 2.171 tok/s, 2.063 tok/s y 86,5 tok/s corresponden a la build STRIX_LEAN del mismo modelo, no necesariamente a los ficheros de este repositorio, que usan la receta FAST imatrix sobre los pesos sin censura. La comparativa de perplejidad sobre WikiText-2 raw con `-c 512` aparece truncada en la model card: solo se indica que la variante con imatrix tiene una perplejidad mediblemente inferior a la variante FAST sin imatrix, sin cifras completas disponibles.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 95,3 GB en disco entre los tres shards GGUF y el proyector multimodal BF16. El autor indica que con menos memoria que el modelo se pueden mantener algunas capas en memoria de sistema, a menor velocidad. El recuento de parametros no esta verificado, por lo que no se infiere un requisito de VRAM a partir de el.
- GPU objetivo principal: AMD Ryzen AI Max+ 395 (gfx1151, Strix Halo) con 128 GiB de memoria unificada, el chip para el que Super Roc esta ajustado.
- GPUs AMD con build de vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). No hay velocidades publicadas para estos chips.
- GPUs NVIDIA: no disponible; el formato ROCmFP4 y el runtime asociado son especificos de AMD.
- Cabe en GPU de consumo: no disponible como dato verificado; el tamano del paquete (95,3 GB) excede la VRAM de cualquier GPU de consumo individual.
- Opciones de despliegue: Super Roc (motor local para Strix Halo), Lemonade como cliente, y llama.cpp mediante el fork `kingjones30/ROCmFPX` compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`. El llama.cpp upstream no carga estos ficheros.
- Version de ROCm: la model card recomienda ROCm 7.13; con ROCm 10.2 el procesamiento de prompt cae aproximadamente un 8 % (1.909 frente a 2.062 tok/s en Lemonade), con generacion similar.
- Latencia y throughput: 13 s de carga; 1.449,9-1.558,4 tok/s de prompt y 33-34 tok/s de generacion en Super Roc 0.20.2; hasta 2.171 tok/s de prompt y 86,5 tok/s de generacion en las builds STRIX_LEAN mas recientes con Lemonade.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (Qwen3.8-Flash-Next-Uncensored ROCmFP4 FAST imatrix) | no disponible | 131.072 tokens | 1.449,9-2.171 tok/s prompt; 34-86,5 tok/s generacion en Strix Halo | qwen-community-1.0 | Hugging Face, 1.559 descargas |
| Qwen3.8-Flash-Next-Uncensored ROCmFP4 FAST (sin imatrix) | no disponible | no disponible | Misma receta, mismo tamano y velocidad; perplejidad superior segun la model card | qwen-community-1.0 | Hugging Face (enlazado desde la model card) |
| Qwen/Qwen3.8-Flash-Next (base, alineado) | no disponible | no disponible | No disponible | qwen-community-1.0 | Hugging Face |
| orcarouter/Qwen3.8-Flash-Next-Uncensored (base sin cuantizar) | no disponible | no disponible | No disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo tiene el comportamiento de rechazo eliminado. El propio autor lo califica de artefacto de investigacion y advierte de que no anade capacidades, solo retira barreras de seguridad. No es apto para despliegues orientados al publico sin controles adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de tasas de alucinacion; al tratarse de una cuantizacion de 4 bits, cabe esperar degradacion adicional frente a los pesos originales, aunque no cuantificada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue.
- Restricciones de licencia: `qwen-community-1.0` con el campo `license: other`. Las condiciones exactas de uso comercial no aparecen en la informacion proporcionada y deben consultarse en el texto de la licencia antes de cualquier despliegue productivo.
- Dependencia de runtime no estandar: no funciona con llama.cpp upstream. Requiere el fork `kingjones30/ROCmFPX`, la aplicacion de parches antes de compilar y, para el modo especulativo, `qwen4exp-mtp-graph-fork.patch`.
- Compatibilidad de hardware muy restringida: las cifras publicadas son para gfx1151; el resto de GPUs AMD solo tienen build de vista previa sin velocidades verificadas, y no hay soporte documentado para NVIDIA.
- Regresion con ROCm 10.2: el procesamiento de prompt cae cerca de un 8 % respecto a ROCm 7.13; se recomienda compilar con ROCm 7.13 hasta que se corrija.
- El recuento de parametros no esta verificado y no debe usarse para inferir requisitos de memoria.
- La comparativa de perplejidad de la model card esta truncada, por lo que la mejora de calidad atribuida a la imatrix no puede verificarse con cifras completas.
- El repositorio pesa 95,3 GB; la descarga y el almacenamiento son considerables y el despliegue en equipos con menos memoria que el modelo implica offload parcial a memoria de sistema con la consiguiente perdida de velocidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-imatrix-GGUF
- Variante FAST sin imatrix: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-GGUF
- Fork de llama.cpp con ROCmFP4 y qwen4exp: https://github.com/kingjones30/ROCmFPX
- ROCmFPX upstream: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Build de vista previa para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad: https://github.com/kingjones30/superroc/issues/4
- Video de velocidad: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-imatrix-GGUF/resolve/main/media/qwen3.8-flash-next.mp4
