# Jundot/DeepSeek-V4.1-Flash-1214-oQ2h-mtp

## Resumen

DeepSeek-V4.1-Flash-1214-oQ2h-mtp es un checkpoint cuantizado en formato oQh trellis (oQh v2) del modelo DeepSeek-V4.1-Flash-1214, un modelo vision-language de arquitectura mixture-of-experts (MoE) desarrollado por DeepSeek. La cuantización la firma Jundot mediante su herramienta oQ, orientada a comprimir modelos grandes a baja precision manteniendo la calidad. El modelo base integra 551.881B parametros en el language model, 196.614B en tablas Engram de n-gramas y un modulo MTP (multi-token prediction) de 14.225B, ademas de un encoder de vision de 0.485B; en total 763.205B parametros logicos.

La relevancia de este checkpoint radica en que reduce el modelo a una media efectiva de 2.686 bits por peso (excluyendo las tablas Engram) o 3.282 bits/weight para el conjunto completo, ocupando 313.128 GB / 291.623 GiB en disco, con un modo de carga que deja las tablas Engram (122.884 GB) en SSD y mantiene 190.2 GB / 177.2 GiB en memoria. Respecto a la variante oQe de referencia, el checkpoint oQh reduce la KL en Aya un 57% y en codigo un 75% a igual tamano.

Es un checkpoint especializado para el runtime oMLX (version 0.8.6rc2 o posterior) en hardware Apple Silicon. El pipeline declarado es image-text-to-text, con licencia MIT heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) vision-language con tablas Engram de n-gramas y modulo MTP |
| Parametros totales | 763.205B logicos (551.881B language model + 196.614B Engram + 14.225B MTP + 0.485B vision) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 2-bit, 2.5-bit, 3-bit y 6-bit (row scale); MXFP4 group 32; MXFP8 group 32; affine 8-bit group 64; Engram affine 4-bit group 32; BF16; FP32 |
| Idiomas soportados | no disponible (la evaluacion Aya cubre 7 idiomas) |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (formato oQh trellis v2); requiere oMLX 0.8.6rc2+ |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un MoE de tipo vision-language que incorpora tablas Engram de n-gramas (196.614B parametros logicos) para almacenar estadisticas de secuencias, un encoder de vision de 0.485B y una cabeza MTP de 14.225B que permite decodificacion especulativa multi-token. La variante 1214 se presenta como una actualizacion sobre DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017 con mejores resultados en coding-agent, tareas de horizonte largo, research-math y tool calling paralelo.

La cuantizacion oQh emplea codigos trellis en lugar de niveles uniformemente espaciados, lo que conserva mas calidad por bit; el planificador oQ elige la precision por tensor, de modo que el tamano resultante es similar al de oQe al mismo nivel. La distribucion de bits muestra que el 37.392% de los pesos logicos (285.380B) se almacena en trellis 2.5-bit y el 16.025% (122.306B) en trellis 2-bit, mientras que las tablas Engram se guardan en affine 4-bit group 32 (196.614B, 25.762%). Los pesos en BF16 y FP32 son residuales (3.399B y 0.042B respectivamente). El decodificado es unos pocos por ciento mas lento que oQe. Datos de entrenamiento del modelo base (tokens, composicion, RLHF/DPO) no disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (con etiquetas think, desactivables).
- Capacidades de vision: el pipeline es image-text-to-text y el checkpoint incluye el encoder de vision.
- Generacion de codigo y tareas de coding-agent.
- Razonamiento matematico de investigacion (research-math).
- Tool calling / function calling con soporte de llamadas paralelas.
- Razonamiento multi-paso y tareas de horizonte largo.
- Decodificacion especulativa mediante la cabeza MTP incluida.
- Multilingue: la evaluacion Aya del autor cubre 7 idiomas, aunque la lista oficial de idiomas no esta disponible.

## Casos de uso

- Agentes de codigo en local: el modelo soporta tool calling paralelo y coding-agent, por lo que puede orquestar ediciones multi-archivo y ejecutar tareas de CI/CD con la cabeza MTP acelerando la generacion.
- Asistente de investigacion matematica: el checkpoint mantiene mejoras especificas en research-math y razonamiento de horizonte largo, adecuado para derivaciones y verificacion simbolica con thinking activado.
- Analisis de documentos con imagenes: al ser vision-language, puede responder preguntas sobre capturas, diagramas o PDF renderizados en un flujo image-text-to-text.
- Atencion al cliente multilingue: la evaluacion Aya en 7 idiomas sugiere capacidad multilingue suficiente para conversaciones multi-turno, aunque la longitud de contexto no esta documentada.
- Despliegue en estaciones Apple Silicon: con el modo SSD N-gram Offload de oMLX, las tablas Engram quedan en SSD y solo 190.2 GB / 177.2 GiB residen en memoria, permitiendo ejecutar el modelo en equipos con memoria unificada alta.
- Evaluacion de cuantizacion: util como referencia para comparar calidad oQh frente a oQe midiendo KL en Aya y codigo Python.
- Generacion de codigo en produccion con requisitos de privacidad: al ejecutarse en local con oMLX, evita enviar prompts a la nube; la licencia MIT facilita la integracion comercial.

## Benchmarks y rendimiento

El autor publica unicamente divergencia KL frente a oQ4e-ngram-mtp (referencia de alta precision), con thinking desactivado:

| Nivel | Tamano oQe / oQh | Aya KL (oQe -> oQh) | Code KL (oQe -> oQh) |
|---|---|---|---|
| oQ2 | 313.3 GB / 313.1 GB | 0.169 -> 0.0719 (-57%) | 0.0128 -> 0.00322 (-75%) |

Aya comprende 304 documentos en 7 idiomas; Code, 64 documentos Python. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria en inferencia: 190.2 GB / 177.2 GiB con SSD N-gram Offload activado (las tablas Engram de 122.884 GB permanecen en SSD). Sin offload, el checkpoint completo ocupa 313.128 GB / 291.623 GiB en disco.
- GPU recomendadas: hardware Apple Silicon con memoria unificada de al menos ~192 GB para el modo con offload; no hay soporte documentado para GPUs NVIDIA.
- Cabe en consumer GPU: no, el requisito de memoria excede cualquier GPU de consumo actual.
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2 o posterior; el formato oQh trellis v2 no es compatible con otros motores MLX.
- Latencia y throughput: no disponibles; el autor indica que el decodificado es unos pocos por ciento mas lento que oQe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-oQ2h-mtp (este) | 763.205B logicos (3.282 bits/weight) | no disponible | Aya KL 0.0719, Code KL 0.00322 | MIT | oMLX 0.8.6rc2+ |
| mlx-community/DeepSeek-V4.1-Flash-1214-oQ2e-mtp | ~763B en oQe 2-bit | no disponible | Aya KL 0.169, Code KL 0.0128 | MIT | Cualquier motor MLX compatible |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 763.205B (BF16/FP8 original) | no disponible | Referencia de alta precision | MIT | Motores que soporten el modelo base |

## Limitaciones y advertencias

- Solo funciona en oMLX 0.8.6rc2 o posterior; versiones anteriores no pueden cargar el formato oQh trellis v2.
- Requiere hardware Apple Silicon con memoria unificada muy alta (~192 GB en modo offload); no es desplegable en GPUs NVIDIA ni en consumer GPU.
- La cuantizacion a 2-3 bits introduce perdida de calidad medible (KL de 0.0719 en Aya y 0.00322 en codigo frente a la referencia FP8), aceptable para muchos usos pero no para tareas que exijan maxima fidelidad.
- Riesgo de alucinacion no evaluado en la informacion disponible; los modelos MoE de este tamano suelen alucinar en dominios poco representados.
- Lista oficial de idiomas y longitud de contexto no disponibles; la evaluacion multilingue se limita a 7 idiomas en Aya.
- El checkpoint se actualizo el 2026-12-18 re-cuantizando los expertos enrutados; descargas anteriores deben repetirse.
- La licencia MIT permite uso comercial, pero el modelo base es de terceros y conviene revisar el LICENSE incluido.
- El decodificado es unos pocos por ciento mas lento que oQe.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/DeepSeek-V4.1-Flash-1214-oQ2h-mtp
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante oQe de referencia: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ2e-mtp
- Repositorio oMLX: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- PR de cuantizacion oQh trellis: https://github.com/jundot/omlx/pull/6211
- PR de sensibilidad de capa oQ: https://github.com/jundot/omlx/pull/6554
