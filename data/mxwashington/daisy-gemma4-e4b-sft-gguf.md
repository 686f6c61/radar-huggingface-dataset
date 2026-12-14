# mxwashington/daisy-gemma4-e4b-sft-gguf

## Resumen

Daisy Gemma 4 E4B SFT es un ajuste fino (SFT) del modelo google/gemma-4-E4B-it, publicado por el usuario mxwashington en Hugging Face y distribuido exclusivamente en formato GGUF (cuantizacion Q4_K_M). El autor lo presenta explicitamente como un artefacto de investigacion, no como un modelo listo para produccion: forma parte de un estudio de roleplay de tres niveles (270M, E2B y E4B) en el que se comparan variantes ajustadas frente a los modelos base originales.

El dato mas relevante de la model card es que se trata de un resultado negativo documentado: el modelo base original (Stock) supero claramente a este ajuste en la evaluacion interna del autor, con una media Sol de 67,22 frente a 58,21 y una delta de calidad emparejada de -8,70 puntos en 23 pares. Ademas, el cumplimiento del rango de longitud de 40 a 100 palabras cayo de 80/120 a 25/120. El autor recomienda usar el modelo base como referencia real.

El modelo cuenta con aproximadamente 7.463 millones de parametros segun los metadatos del Hub, aunque el tamano del repositorio es de 5,3 GB (coherente con la cuantizacion Q4_K_M de un modelo de mayor tamano en BF16, ya que el checkpoint BF16 de referencia ocupa unos 15,99 GB). La licencia declarada es Apache 2.0 y el unico idioma de trabajo verificado en las pruebas es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E4B-it); detalles internos no disponibles |
| Parametros totales | 7.463.013.674 (metadatos del Hub); el checkpoint BF16 de referencia ocupa 15.992.595.884 bytes |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (verificado en las pruebas del autor con llama.cpp) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado); matrices de importancia (imatrix) ajustadas solo con texto de entrenamiento |
| Idiomas soportados | no disponible (las pruebas documentadas son en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (text-only); no se selecciono formato de respaldo adicional |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del checkpoint google/gemma-4-E4B-it. La model card no detalla la arquitectura interna del modelo base ni la composicion del dataset de ajuste; unicamente indica que las matrices de importancia usadas para la cuantizacion se ajustaron con texto de entrenamiento exclusivamente y que no se utilizo el paquete de desarrollo bloqueado. No se documenta el numero de tokens de entrenamiento, el uso de RLHF/DPO ni innovaciones tecnicas especificas del ajuste.

La conversion a GGUF se realizo desde el checkpoint aprobado con SHA-256 `7006dd12b11a97f7d18cc35f7c9123a0ae849ab4505ec1003dfe41da2221b866`, usando `ggml-org/llama.cpp` en el commit `88405c1afe4557e6e90e078650d94d61a3a568aa` (runtime oficial b13171 y conversor correspondiente). La verificacion de cuantizacion reporta una perplejidad BF16 de 38,1075 frente a 37,7788 en Q4_K_M (delta relativa de -0,86%) sobre una porcion de validacion privada de cuatro fragmentos de 256 tokens; el autor advierte que es un diagnostico direccional, no una puntuacion de roleplay retenida. Las pruebas de humo se ejecutaron en una GPU L4 con contexto de 8.192 y guarda de 1.024 tokens generados, con ocho turnos de respuesta verificados por GGUF que terminaron con el ID nativo EOT 106 sin fugas de pensamiento, protocolo ni `unused49`.

## Capacidades

- Generacion de texto conversacional orientada a roleplay (proposito declarado del ajuste).
- Conversaciones multi-turno con contexto de hasta 8.192 tokens.
- Modo de razonamiento desactivable mediante `enable_thinking=False` en la plantilla de chat (etiquetas think presentes en el modelo base).
- Compatibilidad con plantillas Jinja (`--jinja`) en llama.cpp.
- Soporte de function calling / tool calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas; las pruebas del autor miden agencia mecanica y continuidad, con resultados inferiores al modelo base.
- Capacidades multilingues: no disponibles; solo se documentan pruebas en ingles.
- Vision y audio: no disponibles (los GGUF exportados son text-only).

## Casos de uso

- Investigacion de resultados negativos en SFT: el modelo sirve como caso documentado de regresion frente al modelo base, util para estudiar como el ajuste fino degrada el cumplimiento de instrucciones y la agencia del jugador en tareas de roleplay.
- Comparacion de tecnicas de cuantizacion: el par BF16/Q4_K_M con perplejidad medida (-0,86% relativa) permite evaluar el impacto de la cuantizacion en un modelo conversacional pequeno.
- Reproduccion de pipelines de conversion GGUF: el SHA-256 del checkpoint, el commit de llama.cpp y los comandos exactos permiten reproducir la exportacion paso a paso.
- Pruebas de humo de runtimes: los comandos de `llama-server` y `llama-cli` con muestreo de paridad (temperatura 0,7, top-p 0,9, min-p 0,05, top-k desactivado) sirven para validar builds de llama.cpp b13171 o posteriores.
- Experimentos de roleplay controlado en local: con contexto de 8.192 tokens y plantilla Jinja, puede usarse en entornos de investigacion donde se acepten sus fallos conocidos de estado de roleplay y seguimiento de instrucciones.
- Evaluacion de importacion en Ollama: la model card verifica la creacion del modelo con `ollama create` en Ollama 0.40.22, util para validar flujos de empaquetado de GGUF.

## Benchmarks y rendimiento

La model card incluye una evaluacion interna de seis brazos (eval_v2) sobre 24 briefs independientes con cinco beats bloqueados y control fijo frente a jugador adaptativo determinista. La inferencia se realizo con contexto de 8.192, guarda de 1.024 tokens, temperatura 0,7, top-p 0,9, min-p 0,05, top-k desactivado y semilla base 0. Los resultados del brazo Daisy-E4B frente a E4B Stock son:

| Metrica | E4B Stock | Daisy-E4B |
|---|---|---|
| Bytes BF16 | 15.992.595.884 | 15.882.477.500 |
| Bytes estimados Q4_0 | 4.497.855.462 | 4.466.886.678 |
| Completos duros A/F | 24/24 / 24/24 | 24/24 / 24/24 |
| Cortes A/F | 0 / 0 | 0 / 0 |
| Respuestas vacias A/F | 0 / 0 | 0 / 0 |
| Bucles de 4-gramas A/F | 0 / 0 | 6 / 3 |
| Agencia mecanica A/F | 6 / 13 | 10 / 8 |
| Cumplimiento 40-100 palabras A/F | 80/120 / 78/120 | 25/120 / 29/120 |
| Palabras medianas A/F | 42,0 / 43,0 | 35,0 / 35,5 |
| Sol validos / elegibles | 23/24 | 24/24 |
| Media Sol (validos) | 67,22 | 58,21 |
| Delta de calidad emparejada | referencia | -8,70 (23 pares) |
| Agencia Sol | 3/23 (13,0%) | 3/24 (12,5%) |
| Continuidad Sol | 11/23 (47,8%) | 19/24 (79,2%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 5.302.268.800 bytes (unos 5,3 GB); con contexto de 8.192 tokens y guarda de 1.024 tokens generados hay que anadir la memoria de la cache KV, no caracterizada por el autor.
- GPU recomendadas: el autor verifico las pruebas de humo en una NVIDIA L4; no se documentan otras GPU.
- Cabe en GPU de consumo: el tamano del archivo (5,3 GB) es compatible con GPU de 8 GB o mas en cuantizacion Q4_K_M, aunque el autor no lo confirma ni caracteriza el uso de memoria.
- Opciones de despliegue: llama.cpp b13171 o posterior (`llama-server` y `llama-cli`), y Ollama 0.40.22 mediante `ollama create` con un Modelfile.
- Latencia y throughput: no caracterizados por el autor; la model card indica explicitamente que no se establecen velocidad ni uso de memoria en dispositivos moviles ni en entornos no CUDA.
- Parametros de muestreo de paridad: temperatura 0,7, top-p 0,9, min-p 0,05, top-k desactivado; tambien se verifico temperatura 1,0, top-p 0,95, top-k 64, min-p 0,0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media Sol (eval_v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Daisy-E4B (este modelo) | 7.463.013.674 (metadatos Hub) | 8.192 | 58,21 | Apache 2.0 | GGUF Q4_K_M |
| google/gemma-4-E4B-it (Stock) | checkpoint BF16 de 15,99 GB | 8.192 (en la evaluacion) | 67,22 | Apache 2.0 (segun este repo) | Modelo base original |
| Daisy-E2B | checkpoint BF16 de 10,21 GB | 8.192 (en la evaluacion) | 53,29 | Apache 2.0 (segun este repo) | Brazo del mismo estudio |
| 270M Daisy E3 | checkpoint BF16 de 536 MB | 8.192 (en la evaluacion) | 41,18 | no disponible | Brazo del mismo estudio |

El modelo base google/gemma-4-E4B-it supera a este ajuste en la evaluacion del propio autor (67,22 frente a 58,21 de media Sol, con -8,70 puntos emparejados en 23 pares), por lo que la comparativa interna es desfavorable a este artefacto. No se dispone de comparaciones con modelos externos de la misma categoria.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor lo declara explicitamente no listo para produccion y advierte de fallos esperables en estado de roleplay, seguimiento de instrucciones y agencia del jugador.
- Regresion frente al modelo base: el Stock supero al ajuste con -8,70 puntos de calidad emparejada y siete indicadores de continuidad adicionales a favor del Stock.
- Cumplimiento de longitud degradado: el rango de 40 a 100 palabras cayo de 80/120 a 25/120, con mediana de palabras de 42 a 35 sin cortes.
- Bucles de 4-gramas: el ajuste muestra 6/3 bucles en modo adaptativo/fijo frente a 0/0 del Stock.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Idiomas: no se especifican idiomas soportados; las pruebas son en ingles.
- Licencia: Apache 2.0 declarada, pero el autor no detalla restricciones adicionales para uso comercial; al ser un artefacto de investigacion, conviene verificar los terminos del modelo base google/gemma-4-E4B-it antes de cualquier uso.
- Verificacion limitada: las pruebas de humo son ocho turnos de respuesta por GGUF y el autor indica que no son nuevas puntuaciones Sol ni garantias sobre prompts arbitrarios.
- Memoria y rendimiento no caracterizados: no se establecen latencia, throughput ni uso de memoria en produccion.
- Metadatos incompletos: pipeline no disponible e idiomas no disponibles en el Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mxwashington/daisy-gemma4-e4b-sft-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp (commit `88405c1afe4557e6e90e078650d94d61a3a568aa`, runtime b13171)
- Ollama: https://ollama.com (version verificada 0.40.22)
- SHA-256 del checkpoint: `7006dd12b11a97f7d18cc35f7c9123a0ae849ab4505ec1003dfe41da2221b866`
