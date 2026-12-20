# exa-quants/Gemma-4-31B-IT-Assistant-MLX-4bit

## Resumen

Gemma-4-31B-IT-Assistant-MLX-4bit es una cuantizacion en 4 bits del modelo borrador (drafter) de prediccion multi-token de Google DeepMind para Gemma 4 31B IT, empaquetada en formato MLX por el usuario exa-quants para su uso con el runtime oMLX. No es un modelo generativo autonomo: es un asistente de decodificacion especulativa que propone varios tokens por ronda y deja que Gemma 4 31B los verifique en una sola pasada, de modo que la salida final es identica a la del modelo objetivo.

El modelo original tiene 4 capas, 470 millones de parametros y un tamano oculto de 1.024; lee el ultimo estado oculto del modelo objetivo, comparte su cache KV y utiliza sus embeddings de entrada, mientras que su propia embedding atada puntua el siguiente token. La cuantizacion reduce el repositorio a 264 MB (frente a 939 MB en BF16) mediante cuantizacion afin de 4 bits con grupo de 64, aplicada tanto a las 22 capas lineales como a la embedding de 262.144 x 1.024, que representa el 57 % de los pesos.

Su relevancia practica es el ahorro de latencia sin coste de calidad: el autor reporta aproximadamente 2,2x de velocidad con el asistente BF16 de Google en pruebas sobre un M3 Ultra, y esta version de 4 bits busca el mismo efecto con una huella de memoria mucho menor en equipos Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 4 capas para prediccion multi-token (MTP), con tamano oculto 1.024 |
| Parametros totales | 470 M (modelo original google/gemma-4-31B-it-assistant) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (comparte la cache KV del modelo objetivo) |
| Tipos de cuantizacion | Afin 4 bits, grupo de 64; normas y escalares de capa en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Gemma 4) |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El asistente es un drafter de prediccion multi-token disenado especificamente para Gemma 4 31B IT. Consta de 4 capas con tamano oculto de 1.024 que consumen el ultimo estado oculto del modelo objetivo y reutilizan su cache KV, proponiendo un pequeno lote de tokens por ronda; su embedding atada, de 262.144 x 1.024, actua tambien como cabeza de salida para puntuar el siguiente token. El modelo objetivo verifica las propuestas en una unica pasada y conserva unicamente las que acepta, por lo que la precision del asistente solo afecta a la tasa de aceptacion, nunca al texto generado.

La cuantizacion de exa-quants aplica formato afin de 4 bits con grupo de 64 a 22 capas lineales (q/o de atencion y gate/up/down del MLP, con proyecciones previas y posteriores) y a la embedding, mientras que las normas y los escalares de capa permanecen en BF16. Segun la model card, todos los tensores BF16 son identicos byte a byte a los de Google y el mayor error relativo de los tensores cuantizados es del 12 %. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Prediccion multi-token especulativa para acelerar la inferencia de Gemma 4 31B IT en oMLX.
- Verificacion en una sola pasada por parte del modelo objetivo, con salida identica a la decodificacion normal.
- Reutilizacion de la cache KV y de los embeddings de entrada del modelo objetivo.
- Compatibilidad con cualquier cuantizacion o fine-tune de Gemma 4 31B IT, aunque con posible menor tasa de aceptacion en fine-tunes.
- Integracion en oMLX mediante la opcion VLM MTP, seleccionando esta carpeta como modelo borrador.
- No soporta guided grammar, presupuesto de razonamiento (thinking budget) ni penalizaciones de repeticion o presencia en modo especulativo: esas peticiones revierten a decodificacion normal.

## Casos de uso

- Aceleracion de respuestas largas de codigo en local: al emparejarlo con Gemma 4 31B IT en oMLX, las respuestas extensas de programacion se generan con la misma salida pero en menos tiempo, gracias a la verificacion en una sola pasada del modelo objetivo.
- Despliegue en Apple Silicon con memoria limitada: los 264 MB del asistente permiten anadir decodificacion especulativa a un modelo de 31B en un Mac con memoria unificada sin comprometer espacio para el modelo principal.
- Asistentes conversacionales interactivos: la reduccion de latencia por token mejora la percepcion de fluidez en chats multi-turno donde el usuario espera respuestas largas.
- Generacion de documentacion tecnica y resumenes extensos: al no alterar la salida del modelo objetivo, es adecuado para tareas donde la fidelidad del texto es critica y solo se busca reducir el tiempo de espera.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como banco de pruebas para medir tasas de aceptacion y speedups en distintos niveles de cuantizacion (4, 6 y 8 bits).
- Integracion en pipelines de generacion por lotes en local: permite procesar peticiones secuenciales con menor latencia media sin cambiar el modelo base ni el prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una aceleracion aproximada de 2,2x con el asistente BF16 de Google en pruebas sobre un M3 Ultra, sin cifras de benchmarks estandar.

## Requisitos de hardware

- VRAM o memoria unificada para el asistente: 264 MB en 4 bits (939 MB en BF16 el original).
- Memoria adicional necesaria para el modelo objetivo Gemma 4 31B IT, que no se incluye en este repositorio (tamano del repo: 0,3 GB).
- GPU recomendadas: Apple Silicon con MLX (el autor cita un M3 Ultra); no se indica compatibilidad con GPU NVIDIA o AMD.
- Cabe en equipos consumer Apple Silicon con memoria unificada suficiente para el modelo de 31B mas el asistente.
- Opciones de despliegue: oMLX con la opcion VLM MTP activada y la compresion de cache KV desactivada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la unica referencia es el speedup de aproximadamente 2,2x reportado por el autor con el asistente BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-IT-Assistant-MLX-4bit (este) | 470 M | No disponible | 4 bits, grupo 64 | Apache 2.0 | Hugging Face (exa-quants) |
| Gemma-4-31B-IT-Assistant-MLX-8bit | 470 M | No disponible | 8 bits | Apache 2.0 | Hugging Face (exa-quants) |
| Gemma-4-31B-IT-Assistant-MLX-6bit | 470 M | No disponible | 6 bits | Apache 2.0 | Hugging Face (exa-quants) |
| google/gemma-4-31B-it-assistant | 470 M | No disponible | BF16 | Apache 2.0 | Hugging Face (Google) |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Gemma 4 31B IT como modelo objetivo y el runtime oMLX; no puede usarse para generar texto por si solo.
- No es compatible con la compresion de cache KV de oMLX cuando se activa VLM MTP.
- Las peticiones con guided grammar, thinking budget o penalizaciones de repeticion/presencia revierten a decodificacion normal y pierden la aceleracion.
- La tasa de aceptacion puede bajar al emparejarlo con fine-tunes del modelo objetivo, ya que el asistente se entreno sobre la version original.
- La version QAT de Gemma 4 31B tiene su propio asistente (google/gemma-4-31B-it-qat-q4_0-unquantized-assistant); este no esta pensado para ella.
- El mayor error relativo de los tensores cuantizados es del 12 %, lo que puede reducir la tasa de aceptacion frente al BF16 original.
- Licencia Apache 2.0 heredada de Gemma 4; se recomienda revisar el enlace de licencia de Gemma 4 para condiciones adicionales de uso.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del asistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Assistant-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-assistant
- Modelo objetivo: https://huggingface.co/google/gemma-4-31B-it
- Version 8 bits: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Assistant-MLX-8bit
- Version 6 bits: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Assistant-MLX-6bit
- Runtime oMLX: https://github.com/jundot/omlx
- Documentacion MTP de Google: https://ai.google.dev/gemma/docs/mtp/mtp
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
