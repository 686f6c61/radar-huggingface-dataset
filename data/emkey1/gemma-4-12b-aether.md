# emkey1/Gemma-4-12B-Aether

## Resumen

Gemma-4-12B-Aether es un ajuste fino por LoRA del modelo google/gemma-4-12B-it, desarrollado por el usuario emkey1 y publicado en Hugging Face. Su proposito es especializar el modelo base en la generacion de programas escritos en Aether, un lenguaje de programacion pequeno, de tipado estatico, con efectos explicitos (bloques `fx { }`), contratos (`@pre` / `@post`), registros con metodos, arrays, arrays bidimensionales, mapas (`Map[Text, T]`) y una API integrada de JSON/TOON. Aether es un lenguaje nuevo que los modelos generalistas desconocen, por lo que normalmente requieren una guia de unos 14K tokens en cada prompt; este ajuste incorpora ese conocimiento directamente en los pesos.

El modelo tiene 11.959.730.224 parametros (aproximadamente 12B) y se distribuye en formato safetensors en bf16, con un repositorio de 71,8 GB. Existe una version int8 de 12 GB pensada para Ollama y un adaptador LoRA separado. La licencia es Apache 2.0 y el unico idioma declarado es el ingles. La version actual (actualizada el 2026-12-10) sustituye a una primera release e incorpora 298 pares de entrenamiento adicionales extraidos de tareas en las que la primera version fallaba.

Es relevante para desarrolladores que trabajen con Aether o que necesiten un modelo compacto capaz de escribir codigo en ese lenguaje sin guia en el prompt, especialmente en entornos con memoria limitada. El autor advierte explicitamente de que se trata de un especialista: fuera de Aether, el modelo escribe Python notablemente peor que el base y no debe usarse como modelo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma4_unified), ajuste fino LoRA fusionado en los pesos base |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos publicados), int8 (repositorio separado para Ollama) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); int8 en repositorio aparte; adaptador LoRA en repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un transformer decoder-only de la familia Gemma 4, y se obtiene mediante un ajuste fino con LoRA cuyos pesos se fusionan posteriormente en los pesos base en bf16. La arquitectura subyacente es la del modelo base (etiquetada como gemma4_unified en los tags de Hugging Face); no se detallan en la informacion disponible innovaciones adicionales como atencion lineal o decodificacion especulativa.

El entrenamiento se realizo sobre pares de tareas de programacion en Aether. La receta de la version actual es la misma que la de la primera release, con 298 pares adicionales extraidos de tareas nuevas que la primera version resolvia incorrectamente. Segun la model card, el objetivo es que el modelo escriba programas Aether correctos sin necesidad de incluir la guia de 14K tokens en el prompt. No se especifica el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas de RLHF o DPO. Los resultados se evaluaron con el compilador de Aether 1.0 (version de lenguaje 2026-10-30-1), con temperatura 0, semilla 42, una muestra por tarea y hasta dos rondas de reparacion en las que el modelo ve el diagnostico del compilador y la salida observada.

## Capacidades

- Generacion de programas en Aether: el modelo escribe codigo con efectos explicitos, contratos `@pre` / `@post`, registros con metodos, arrays, arrays 2D, mapas y la API JSON/TOON sin guia en el prompt.
- Procesamiento de datos TOON: una de las suites de evaluacion se centra en tareas de procesamiento de datos TOON, en las que el modelo obtiene 13 de 14 en primer intento (bf16).
- Algoritmia: resuelve tareas algoritmicas (19 de 19 en primer intento con bf16 en la suite de algoritmos).
- Razonamiento multi-paso con reparacion: puede corregir sus propios programas a partir de los diagnosticos del compilador en hasta dos rondas de reparacion.
- Capacidad multimodal heredada: los tags incluyen image-text-to-text, aunque la model card no documenta ni evalua capacidades de vision.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo Aether en produccion: el modelo permite generar programas Aether sin incluir la guia de 14K tokens en cada prompt, lo que reduce el coste por peticion y simplifica la integracion en pipelines de generacion de codigo. Es adecuado porque el ajuste incorpora el conocimiento del lenguaje en los pesos.
- Asistentes de programacion especializados en Aether: integrado en un IDE o en un chatbot de soporte, puede responder preguntas y proponer soluciones en Aether con contexto de compilacion, aprovechando su capacidad de reparar codigo a partir de diagnosticos.
- Correccion automatica de programas: dado un programa Aether con errores y la salida del compilador, el modelo puede generar una version corregida en una o dos rondas de reparacion, segun el protocolo de evaluacion descrito.
- Procesamiento de datos TOON: la suite de evaluacion especifica de TOON sugiere su uso para transformar y manipular datos en ese formato mediante programas Aether, con 13 de 14 tareas resueltas en primer intento en bf16.
- Despliegue en hardware limitado: la version int8 de 12 GB permite ejecutar el modelo en equipos con menos memoria que los modelos hermanos de mayor tamano (por ejemplo, el MoE de 35B en 4 bits ocupa 20,9 GB), lo que lo hace util para entornos de desarrollo locales.
- Generacion de ejercicios y tests de Aether: puede producir programas de ejemplo y casos de prueba para el lenguaje, util para mantener suites de validacion o material docente.
- Evaluacion de herramientas del lenguaje: sirve como modelo de referencia para comparar el rendimiento de compiladores o entornos de Aether, ya que el autor publica resultados reproducibles con semilla fija.

## Benchmarks y rendimiento

Los resultados publicados en la model card usan temperatura 0, semilla 42, una muestra por tarea y hasta dos rondas de reparacion. Las columnas muestran primer intento (y entre parentesis, tras reparacion). La comparacion es contra el modelo base sin guia y el modelo base con una guia de 14K tokens en el prompt.

| Suite | Tareas | Base sin guia | Este modelo bf16 | Este modelo int8 | Base + guia 14K |
|---|---:|---:|---:|---:|---:|
| core | 35 | 0 (3) | 33 (34) | 33 (34) | 29 (35) |
| hard: TOON data processing | 14 | 0 (0) | 13 (14) | 12 (14) | 3 (11) |
| hard: other | 5 | 0 (0) | 0 (3) | 0 (2) | 2 (4) |
| algorithms | 19 | 0 (1) | 19 (19) | 18 (18) | 14 (17) |
| **total principal** | **73** | **0 (4)** | **65 (70), 89%** | **63 (68), 86%** | **48 (67)** |
| held-out: surface | 15 | 0 (0) | 10 (12) | 10 (11) | 10 (13) |
| held-out: algorithmic | 14 | 0 (0) | 11 (11) | 10 (11) | 6 (11) |
| held-out: specification | 12 | 0 (0) | 8 (9) | 8 (8) | 6 (8) |
| held-out: TOON / memory streams | 12 | 0 (0) | 4 (5) | 4 (4) | 4 (9) |
| **total held-out** | **53** | **0 (0)** | **33 (37), 62%** | **32 (34), 60%** | **26 (41)** |

Datos adicionales de la model card:
- En 1.026 tareas nuevas a int8, dos ejecuciones de esta receta fallan 134 y 141 primeros intentos, frente a 188 y 163 de dos ejecuciones de la primera release (unas 3,7 puntos menos de media). Cuatro de esas tareas resultaron defectuosas y, sin ellas, los fallos son 132 y 139 frente a 185 y 161 sobre 1.022 tareas.
- Con dos rondas de reparacion, 55 de los 134 fallos de este modelo pasan (15 en el primer intento y 40 mediante reparacion).
- En las 126 tareas de benchmark, el modelo esta a la par de la primera release: 95 frente a 93 en primer intento y 102 frente a 106 tras reparacion, sin diferencias significativas.
- Una segunda semilla no publicada de la misma receta difiere en 15 de 126 primeros intentos y puntua 99 (109) a 16 bits, lo que indica que diferencias de pocas tareas entre filas son poco significativas.
- El modelo hermano MoE de 35B en 4 bits (20,9 GB) obtiene puntuaciones similares en las 126 tareas de benchmark y genera unas 5,6 veces mas rapido; a tamano completo es claramente mejor en las suites held-out.

## Requisitos de hardware

- VRAM estimada: unos 24 GB para inferencia en bf16 (12B parametros a 2 bytes por parametro, mas overhead de activaciones y cache KV); unos 12 GB para la version int8.
- GPU recomendadas: A100 40 GB o H100 para bf16 sin restricciones de contexto; RTX 4090 (24 GB) para bf16 con contexto moderado; GPUs de 12-16 GB para la version int8.
- Cabe en GPU de consumo: si, en RTX 4090 para bf16 y en GPUs de 12 GB o mas para int8.
- Opciones de despliegue: transformers (libreria declarada), Ollama mediante el repositorio int8, y previsiblemente vLLM o TGI al ser compatible con endpoints, aunque la model card solo menciona explicitamente Ollama y transformers.
- Latencia y throughput: no disponibles de forma directa; la model card indica que el MoE hermano de 35B en 4 bits genera unas 5,6 veces mas rapido en el mismo Mac, y que este modelo consumio 29 GB de memoria durante una pasada de scoring frente a 21 GB de la primera release a 8 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Aether | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-Aether (este) | ~12B | no disponible | 89% en suite principal (bf16), 62% en held-out | apache-2.0 | Hugging Face, int8 para Ollama |
| google/gemma-4-12B-it (base) | ~12B | no disponible | 0% sin guia; 48/73 en suite principal con guia de 14K | apache-2.0 (segun el modelo base referenciado) | Hugging Face |
| emkey1/Qwen3.6-35B-A3B-Aether | 35B totales (MoE, A3B) | no disponible | similar en 126 tareas de benchmark a 4 bits; mejor a tamano completo en held-out | no disponible | Hugging Face |
| emkey1/Qwen3.8-27B-Aether | 27B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a la familia Aether del mismo autor y al modelo base, ya que no se dispone de datos de otros modelos especializados en Aether.

## Limitaciones y advertencias

- Es un especialista en Aether: el autor advierte que escribe Python mucho peor que el modelo base y probablemente peor codigo en otros lenguajes. Para cualquier uso fuera de Aether debe usarse el modelo base.
- Riesgo de alucinacion en APIs o construcciones del lenguaje: aunque el modelo conoce Aether, sigue siendo un modelo de lenguaje y puede generar programas sintacticamente invalidos; el protocolo de evaluacion incluye rondas de reparacion precisamente por ello.
- Idiomas: solo se declara ingles; no hay evidencia de buen rendimiento en castellano u otros idiomas.
- Longitud de contexto: no documentada en la informacion disponible, lo que impide planificar cargas con prompts largos.
- Sesgos: no se documentan sesgos conocidos en la model card.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-12B-it, ya que los terminos de Gemma pueden imponer restricciones adicionales.
- El modelo fue seleccionado sobre las mismas tareas en las que se mide la mejora frente a la primera release, por lo que esa comparacion sobreestima la diferencia; el tamano real de la ganancia es incierto.
- Cuatro de las 1.026 tareas de evaluacion son defectuosas (su salida esperada contradice el enunciado) y el resto de tareas no ha sido revisado.
- La memoria durante el scoring (29 GB a 8 bits) es superior a la de la primera release (21 GB), lo que puede afectar a despliegues ajustados.
- No hay datos publicados sobre tool calling, agentes, vision o modo thinking, pese a los tags multimodales del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emkey1/Gemma-4-12B-Aether
- Version int8 para Ollama: https://huggingface.co/emkey1/Gemma-4-12B-Aether-int8
- Adaptador LoRA: https://huggingface.co/emkey1/Gemma-4-12B-Aether-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Hermano MoE de 35B: https://huggingface.co/emkey1/Qwen3.6-35B-A3B-Aether
- Hermano de 27B: https://huggingface.co/emkey1/Qwen3.8-27B-Aether
- Repositorio del lenguaje Aether: https://github.com/emkey1/aether
