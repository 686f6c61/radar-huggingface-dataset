# acara-ai/DFlash2-Swedish

## Resumen

DFlash2-Swedish es un modelo borrador (draft model) de decodificacion especulativa publicado por acara-ai, afinado especificamente para acelerar la generacion en sueco del modelo Qwen4-35B-A3B. No es un modelo de chat autonomo: propone tokens candidatos que el modelo objetivo (Qwen4-35B-A3B) verifica, de modo que las respuestas finales provienen siempre de Qwen4 y no de este fichero.

El modelo parte del drafter DFlash2 de RadixArk (RadixArk/Qwen4-35B-A3B-Dflash2) y se ha entrenado adicionalmente con 5.000 respuestas generadas por Qwen4 a preguntas sinteticas, de las cuales aproximadamente un tercio de las 4.000 ultimas son en ingles, JSON y codigo para no degradar el rendimiento en esos dominios. Con 395.158.784 parametros (~395 M) y contexto no disponible, ocupa un repositorio de 1,0 GB y se distribuye en GGUF (Q4_K_M, 230 MiB) y safetensors.

Su relevancia es practica: en las pruebas del autor con Gufo 0.45.0 y el GGUF UD-Q4_K_XL de Qwen4-35B-A3B sobre un Ryzen AI Max+ 395, mejora el throughput en sueco de 76,0 a 96,4 tokens por segundo (un 26,8 % mas) y en codigo de 148,4 a 175,1 tokens por segundo, con un total agregado de 100,7 a 118,0 tokens por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (draft model para decodificacion especulativa, derivado de DFlash2); no se detalla el diseño interno |
| Parametros totales | 395.158.784 (~395 M) |
| Parametros activos | No aplica (no es un modelo MoE; el modelo base Qwen4-35B-A3B si lo es) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, 230 MiB) y pesos completos en safetensors |
| Idiomas soportados | Sueco (sv), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento

El modelo es un drafter para decodificacion especulativa: predice varios tokens futuros que el modelo objetivo Qwen4-35B-A3B valida en paralelo, obteniendo el mismo texto cometido con menos pasos de verificacion. La arquitectura concreta del drafter no se detalla en la informacion disponible; el autor indica que proviene de RadixArk/Qwen4-35B-A3B-Dflash2 y que se cuantizo a partir del GGUF publico gufo-org/Qwen4-35B-A3B-DFlash2-GGUF.

El reentrenamiento utilizo exclusivamente 5.000 respuestas de Qwen4 a preguntas sinteticas; no se emplearon conversaciones reales, datos privados ni datos personales. En las 4.000 respuestas finales, aproximadamente un tercio son en ingles, JSON y codigo para preservar el rendimiento en esos tipos de contenido. Tras el reentrenamiento se cuantizo a Q4_K_M. La model card no menciona RLHF, DPO ni otras tecnicas de alineacion.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa en sueco, ingles, JSON y codigo.
- Aceleracion de inferencia: en las pruebas del autor eleva el throughput del modelo objetivo en todas las categorias medidas salvo en edicion, donde queda practicamente igual.
- Soporte de salida conversacional en el pipeline text-generation, pero solo como borrador del modelo objetivo.
- Mejora la tasa de aceptacion en sueco: palabras adivinadas por ronda de 1,56 a 2,07 frente al drafter original.
- No incluye razonamiento, vision, audio ni tool calling propios: esas capacidades pertenecen al modelo objetivo Qwen4-35B-A3B.
- Compatibilidad declarada con endpoints (tag endpoints_compatible) y con el motor Gufo.

## Casos de uso

- Aplicaciones de chat en sueco: sirve como drafter de Qwen4-35B-A3B para responder usuarios suecos con mayor velocidad (96,4 frente a 76,0 tokens por segundo en la prueba del autor) sin cambiar la calidad del texto, ya que Qwen4 verifica cada token.
- Generacion de codigo asistida en entornos con GPU de gama consumer: mejora la salida en codigo de 148,4 a 175,1 tokens por segundo, util para autocompletado o generacion de fragmentos en editores integrados.
- Produccion de JSON estructurado: con 112,4 frente a 100,7 tokens por segundo en la prueba, es adecuado para pipelines que extraen datos o generan respuestas con esquemas JSON en flujos de procesamiento por lotes.
- Despliegue en equipos con 128 GB de memoria unificada (por ejemplo Ryzen AI Max+ 395): el drafter ocupa solo 230 MiB en Q4_K_M, por lo que cabe junto al modelo objetivo cuantizado y aporta ganancia de velocidad sin desalojarlo.
- Ajuste fino posterior: los pesos completos en safetensors permiten a otros equipos continuar el entrenamiento para otros dominios (JSON, codigo, ingles) o exportar a nuevos formatos.
- Edicion de texto en sueco: la prueba obtiene 214,6 frente a 205,5 tokens por segundo del drafter original, aprovechable en tareas de correccion o reescritura dentro de una aplicacion local.
- Investigacion sobre decodificacion especulativa: es un caso de estudio reproducible (modelo, cuantizacion y motor documentados) para medir tasas de aceptacion y throughput por idioma y dominio.

## Benchmarks y rendimiento

Datos de la model card: tokens por segundo en Gufo 0.45.0 con el GGUF UD-Q4_K_XL de Qwen4-35B-A3B, sobre un Ryzen AI Max+ 395 con 128 GB (Radeon 8060S, gfx1151). Tres rondas, 14 preguntas fuera del conjunto de entrenamiento, temperatura 0. Las 14 respuestas fueron identicas con los tres configuraciones.

| Configuracion | Sueco | Ingles | JSON | Codigo | Edicion | Razonamiento | Total |
|---|---|---|---|---|---|---|---|
| Drafter DFlash2 original | 76,0 | 84,9 | 100,7 | 148,4 | 205,5 | 173,4 | 100,7 |
| **Este drafter** | **96,4** | 91,9 | **112,4** | **175,1** | 214,6 | **179,5** | **118,0** |
| MTP integrado en Qwen4 | 87,2 | **100,8** | 106,3 | 158,2 | **215,6** | 158,7 | 111,0 |

Palabras adivinadas por ronda (prueba separada): sueco 2,07 frente a 1,56 del original; ingles 2,03 frente a 2,08; razonamiento 3,03 frente a 3,18. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque es un modelo borrador y su calidad depende del modelo objetivo.

## Requisitos de hardware

- Memoria: el drafter Q4_K_M ocupa 230 MiB adicionales sobre el modelo objetivo; los pesos completos suman 1,0 GB en el repositorio.
- Hardware probado: un Ryzen AI Max+ 395 con 128 GB de memoria unificada (Radeon 8060S, gfx1151), ejecutando Qwen4-35B-A3B en UD-Q4_K_XL.
- GPU consumer: el drafter en si es muy ligero y cabe en cualquier GPU, pero su uso exige cargar el modelo objetivo de 35B (A3B), que necesita cuantizacion agresiva para GPUs consumer (VRAM estimada no disponible).
- Motor: Gufo 0.45.0 es el unico motor probado; la model card advierte que el GGUF se preparo para Gufo y que otros motores (vLLM, llama.cpp, Ollama, TGI) no se han probado.
- Latencia y throughput: ver tabla de benchmarks; solo hay mediciones en la configuracion indicada.
- Sistemas con GPU de centro de datos (A100, H100) no han sido medidos en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (sueco, tok/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash2-Swedish (este) | 395 M | No disponible | 96,4 | Apache 2.0 | Hugging Face, GGUF y safetensors |
| Drafter DFlash2 original | No disponible | No disponible | 76,0 | Apache 2.0 (heredada) | Hugging Face (RadixArk) y GGUF de gufo-org |
| MTP integrado en Qwen4 | No disponible | No disponible | 87,2 | Depende de Qwen4 | Incluido en el modelo objetivo Qwen4-35B-A3B |

El MTP integrado es preferible en ingles (100,8 frente a 91,9 tokens por segundo) y en edicion; este drafter es mejor en sueco, JSON, codigo, razonamiento y en el total agregado. No se dispone de datos de otros drafters comparables.

## Limitaciones y advertencias

- No es un modelo de chat: genera borradores que Qwen4 verifica; no debe usarse autonomamente.
- Rendimiento en ingles inferior al MTP integrado de Qwen4; el autor recomienda usarlo solo en sueco o en mezclas con JSON y codigo.
- En ingles y razonamiento adivina ligeramente menos palabras por ronda que el drafter original (2,03 frente a 2,08 y 3,03 frente a 3,18), por lo que puede ralentizar esos casos.
- Evaluacion muy limitada: una maquina, un motor, una cuantizacion del modelo objetivo y 14 preguntas; las diferencias pequenas pueden ser ruido estadistico.
- Solo se ha probado en Gufo 0.45.0; otros motores no han sido verificados.
- Idiomas limitados a sueco e ingles; no hay soporte declarado para otros.
- Las respuestas dependen por completo de Qwen4-35B-A3B, incluido su riesgo de alucinacion y sus sesgos.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse tambien la licencia y los terminos de Qwen4-35B-A3B.
- Los datos de entrenamiento son sinteticos (preguntas inventadas y respuestas de Qwen4); pueden reflejar sesgos del modelo objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/acara-ai/DFlash2-Swedish
- Drafter original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- GGUF base de gufo-org: https://huggingface.co/gufo-org/Qwen4-35B-A3B-DFlash2-GGUF
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
