# exa-quants/gemma-4-31B-it-assistant-MLX-6bit

## Resumen

`exa-quants/gemma-4-31B-it-assistant-MLX-6bit` es una cuantizacion en 6 bits del modelo asistente MTP (multi-token prediction) de Google DeepMind para Gemma 4 31B IT, publicada por el usuario exa-quants en formato MLX. No es un modelo generativo autonomo: es un drafter de decodificacion especulativa que propone varios tokens por ronda y que el modelo objetivo (Gemma 4 31B IT) verifica en una sola pasada, aceptando solo las predicciones coincidentes. El resultado es una aceleracion de la inferencia sin alterar la salida final del modelo objetivo.

El modelo original tiene 4 capas, 470 millones de parametros y un tamano oculto de 1.024; lee el ultimo estado oculto del modelo objetivo y comparte su cache KV. Esta version cuantiza a 6 bits afines con grupo de 64 las 22 capas lineales y el embedding de tokens (262.144 x 1.024, tambien usado como cabeza de salida), dejando normas y escalares en BF16. El repositorio ocupa 382 MB frente a los 939 MB del BF16 original, con un error relativo maximo de pesos del 3,1 %.

Su relevancia es practica: permite acelerar Gemma 4 31B IT en Apple Silicon mediante oMLX (el autor reporta aproximadamente 2,2x de velocidad con el asistente BF16 en un M3 Ultra) manteniendo respuestas identicas al modelo objetivo. La precision del asistente solo afecta a la tasa de aceptacion de las propuestas, nunca al contenido generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer drafter MTP de 4 capas (multi-token prediction), comparte cache KV con el modelo objetivo |
| Parametros totales | 470 millones (modelo original); recuento del repo sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo objetivo Gemma 4 31B IT) |
| Tipos de cuantizacion | Affine 6-bit, group size 64 (pesos lineales y embedding); normas y escalares en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (heredada de Gemma 4) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El asistente original `google/gemma-4-31B-it-assistant` (revision `627c5ec1`) es un drafter de prediccion multi-token de Google DeepMind disenado especificamente para Gemma 4 31B IT. Consta de 4 capas con tamano oculto de 1.024 y 470 millones de parametros. Recibe los embeddings de entrada del modelo objetivo, lee su ultimo estado oculto y comparte su cache KV, proponiendo unos pocos tokens por ronda; su propio embedding atado puntua el siguiente token.

Esta version cuantizada aplica cuantizacion afina de 6 bits con grupo de 64 a 22 capas lineales (4 capas con proyecciones q/o de atencion y gate/up/down de MLP, pre y post-proyeccion) y al embedding de tokens, que representa el 57 % de los pesos y por eso tambien se cuantiza. Los tensores BF16 son identicos byte a byte a los de Google y el error relativo maximo de los tensores cuantizados es del 3,1 %. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Decodificacion especulativa multi-token: propone varios tokens por ronda que el modelo objetivo verifica en una sola pasada.
- Aceleracion de inferencia sin cambios en la salida: la precision del asistente solo afecta a la tasa de aceptacion, no al texto generado.
- Integracion con oMLX mediante la opcion VLM MTP, que requiere desactivar la compresion de cache KV.
- Compatibilidad con cualquier cuantizacion o fine-tune de Gemma 4 31B IT como modelo objetivo (con posible menor tasa de aceptacion en fine-tunes).
- No es un modelo de generacion autonoma: no genera texto por si solo ni soporta tool calling, agentes, vision o audio de forma independiente.
- El modelo original esta entrenado sobre Gemma 4 31B IT; el release QAT de Gemma 4 31B tiene su propio asistente (`google/gemma-4-31B-it-qat-q4_0-unquantized-assistant`).

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: desplegar este asistente junto a Gemma 4 31B IT en oMLX permite reducir la latencia de generacion manteniendo respuestas identicas, gracias a la verificacion especulativa en una sola pasada.
- Generacion de codigo interactiva: en tareas de completado o asistencia de codigo con respuestas largas, el asistente propone tokens que el modelo objetivo valida, logrando aproximadamente 2,2x de velocidad segun las pruebas del autor con el asistente BF16 en un M3 Ultra.
- Servicio de chat de baja latencia: al no alterar la salida del modelo objetivo, es adecuado para entornos donde la consistencia de respuestas es critica y se busca reducir el tiempo hasta el primer token y el throughput.
- Evaluacion comparativa de cuantizaciones: los niveles 4-bit, 6-bit y 8-bit publicados por el mismo autor permiten medir el compromiso entre tamano en disco y tasa de aceptacion del drafter.
- Integracion en pipelines de inferencia con modelos ajustados: puede emparejarse con fine-tunes de Gemma 4 31B IT para acelerar su despliegue, asumiendo una posible reduccion de la tasa de aceptacion.
- Ahorro de memoria en equipos con VRAM limitada: la version 6-bit ocupa 382 MB frente a 939 MB del BF16, facilitando co-alojar el asistente y el modelo objetivo en el mismo dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta una aceleracion aproximada de 2,2x con el asistente BF16 en un M3 Ultra, sin cifras de tasa de aceptacion ni de throughput para esta cuantizacion de 6 bits.

## Requisitos de hardware

- VRAM estimada para el asistente: 382 MB en disco para los pesos cuantizados a 6 bits; el consumo en memoria durante la inferencia depende del runtime MLX y de la cache KV compartida con el modelo objetivo.
- GPU recomendadas: Apple Silicon (M-series) con oMLX, unico runtime soportado segun la model card; el autor cita un M3 Ultra en sus pruebas.
- Cabe en GPU de consumo: si, en cualquier Apple Silicon con memoria unificada suficiente para el modelo objetivo Gemma 4 31B IT mas el asistente.
- Opciones de despliegue: oMLX con la opcion VLM MTP activada y la compresion de cache KV desactivada. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: aproximadamente 2,2x de aceleracion con el asistente BF16 en un M3 Ultra; no hay datos especificos para la version 6-bit.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| exa-quants/gemma-4-31B-it-assistant-MLX-6bit | 470M (original) | MLX safetensors, 6-bit group 64 | 382 MB | Apache 2.0 | Esta ficha; error relativo maximo 3,1 % |
| exa-quants/gemma-4-31B-it-assistant-MLX-8bit | 470M (original) | MLX safetensors, 8-bit | No disponible | Apache 2.0 | Mayor precision, mayor tamano |
| exa-quants/gemma-4-31B-it-assistant-MLX-4bit | 470M (original) | MLX safetensors, 4-bit | No disponible | Apache 2.0 | Menor tamano, menor tasa de aceptacion esperada |
| google/gemma-4-31B-it-assistant | 470M | BF16 | 939 MB | Apache 2.0 | Original de Google DeepMind, revision `627c5ec1` |
| google/gemma-4-31B-it-qat-q4_0-unquantized-assistant | No disponible | No disponible | No disponible | Apache 2.0 | Asistente especifico para el release QAT de Gemma 4 31B |

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como drafter junto a Gemma 4 31B IT en oMLX; no genera texto por si solo.
- Requiere desactivar la compresion de cache KV en oMLX, ya que no puede combinarse con VLM MTP.
- Las solicitudes con gramatica guiada, presupuesto de razonamiento o penalizaciones de repeticion/presencia vuelven a decodificacion normal, perdiendo la aceleracion.
- Entrenado sobre Gemma 4 31B IT original: con fine-tunes la tasa de aceptacion puede ser menor.
- El release QAT de Gemma 4 31B tiene su propio asistente; usar este con ese modelo objetivo puede no ser optimo.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Al ser una cuantizacion de 6 bits, el error relativo maximo de pesos es del 3,1 %, lo que puede reducir la tasa de aceptacion frente al BF16, aunque nunca altera la salida del modelo objetivo.
- Licencia Apache 2.0 heredada de Gemma 4; deben revisarse los terminos de la licencia de Gemma 4 enlazada por el autor para uso comercial.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados especificos de este asistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exa-quants/gemma-4-31B-it-assistant-MLX-6bit
- Version 8-bit: https://huggingface.co/exa-quants/gemma-4-31B-it-assistant-MLX-8bit
- Version 4-bit: https://huggingface.co/exa-quants/gemma-4-31B-it-assistant-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-assistant
- Modelo objetivo Gemma 4 31B IT: https://huggingface.co/google/gemma-4-31B-it
- Asistente del release QAT: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized-assistant
- Runtime oMLX: https://github.com/jundot/omlx
- Documentacion MTP de Google: https://ai.google.dev/gemma/docs/mtp/mtp
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
