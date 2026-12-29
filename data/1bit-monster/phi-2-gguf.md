# 1bit-MONSTER/phi-2-GGUF

## Resumen

`1bit-MONSTER/phi-2-GGUF` es un espejo (re-host) del fichero `phi-2.Q4_K_M.gguf` de TheBloke, generado a partir de `microsoft/phi-2`. No introduce ninguna cuantizacion ni conversion nueva: publica los bytes originales de la revision fijada de TheBloke y anade mediciones propias del motor 1bit sobre AMD Strix Halo. El modelo subyacente es phi-2, un transformer denso de 2.779.683.840 parametros (2,78 mil millones) con licencia MIT.

El interes practico del repositorio es doble: por un lado ofrece un GGUF Q4_K_M de ~1,8 GB listo para llama.cpp u otros runtimes compatibles con GGUF; por otro, el propio autor advierte de que la calidad medida de ese fichero queda por debajo de su umbral interno (89,9 % de coincidencia top-1 y KLD media de 0,0383 frente al BF16 de phi-2, con umbral exigido del 95 %), y recomienda Q8_0 o superior cuando la calidad sea prioritaria.

Es relevante ahora como ejemplo de ficha de cuantizacion "honesta": incluye avisos explicitos sobre degradacion de calidad y sobre un fallo conocido de backend (la ruta GPU HRX da texto incorrecto con este modelo en la version 2026.49-rc1 del motor 1bit, mientras que el backend CPU funciona correctamente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base: microsoft/phi-2); no disponible en el repositorio el detalle de capas y dimensiones |
| Parametros totales | 2.779.683.840 (2,78 mil millones) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (unico fichero publicado: `phi-2.Q4_K_M.gguf`) |
| Idiomas soportados | No disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento: es un espejo de la cuantizacion de TheBloke sobre `microsoft/phi-2`. El modelo base es un transformer denso de 2,78 mil millones de parametros con licencia MIT; el autor no aporta datos sobre corpus, numero de tokens, composicion del dataset ni si hubo etapas de RLHF o DPO, por lo que todos esos datos deben consultarse en la model card de `microsoft/phi-2`.

La unica innovacion tecnica documentada en este repositorio no es de arquitectura, sino de proceso: publicar el fichero sin re-cuantizar y acompanarlo de una evaluacion de fidelidad frente al BF16 original (16 ventanas de 512 tokens sobre wikitext-2, ejecucion en CPU, medida el 2026-11-29). El resultado, 89,9 % de coincidencia top-1 y KLD media de 0,0383, se situa por debajo del umbral de calidad del autor (95 %), lo que conduce a la recomendacion explicita de usar Q8_0 o una cuantizacion mayor si se busca fidelidad. Tambien se documenta que el backend Vulkan del motor 1bit fue eliminado y que las cifras medidas con el (pp512 3210 tok/s, tg128 91,3 tok/s) estan pendientes de re-medicion en la ruta HRX.

## Capacidades

- Generacion de texto autoregresiva en formato GGUF, compatible con el formato de endpoints (la etiqueta `endpoints_compatible` indica compatibilidad con endpoints de inferencia).
- Ejecucion en el motor 1bit mediante la ruta llama.cpp GGUF (`1bit serve -m phi-2.Q4_K_M.gguf --device hrx`), y en cualquier otro runtime que lea GGUF.
- Backend CPU verificado como correcto por el autor en el fichero publicado.
- Backend GPU HRX marcado como defectuoso para este modelo en la version 2026.49-rc1 del motor.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada para este repositorio.

## Casos de uso

- Inferencia local en CPU: el fichero Q4_K_M de aproximadamente 1,8 GB puede ejecutarse en CPU con llama.cpp o con el motor 1bit (`--device cpu`), lo que permite prototipar generacion de texto en equipos sin GPU dedicada.
- Pruebas de integracion de runtimes GGUF: util para validar cargadores, tokenizadores y pipelines de servidor compatibles con GGUF antes de pasar a un fichero de mayor calidad.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye una medicion reproducible frente a BF16 (16 x 512 wikitext-2), lo que sirve como referencia para comparar Q4_K_M con Q8_0 u otras variantes del mismo modelo.
- Reproduccion de incidentes de backend: al documentar el fallo de la ruta HRX en el motor 1bit, el fichero sirve como caso de regresion para depurar diferencias entre backend GPU y CPU.
- Despliegue en AMD Strix Halo (Ryzen AI MAX+ 395): el repositorio esta orientado a este hardware, con guia propia del autor para ejecutar LLM locales en Linux.
- Elaboracion de bancos de pruebas de fidelidad de cuantizacion: las metricas publicadas (top-1 y KLD) permiten construir un metodo de control de calidad para espejos de cuantizaciones de terceros.
- Uso docente o de laboratorio con modelos de menos de 3 mil millones de parametros y licencia permisiva MIT, donde el coste de distribucion del fichero (1,8 GB) es reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas proporcionadas son de fidelidad de cuantizacion y de rendimiento del motor:

| Metrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 frente a BF16 | 89,9 % | 16 x 512 wikitext-2, CPU, 2026-11-29 |
| KLD media frente a BF16 | 0,0383 | 16 x 512 wikitext-2, CPU, 2026-11-29 |
| Umbral de calidad del autor | 95 % de coincidencia top-1 | El fichero no lo alcanza |
| pp512 | 3210 tok/s | Strix Halo, backend Vulkan (retirado), 2026-09 |
| tg128 | 91,3 tok/s | Strix Halo, backend Vulkan (retirado), 2026-09 |

## Requisitos de hardware

- VRAM/RAM para inferencia: el repositorio ocupa 1,8 GB y contiene un unico fichero Q4_K_M, por lo que la huella aproximada del fichero es de ese orden; el autor no publica consumo de VRAM medido.
- GPU recomendadas: no disponibles. El repositorio esta orientado a AMD Strix Halo (Ryzen AI MAX+ 395, GPU Radeon 8060S y NPU XDNA 2) en Linux.
- GPU de consumo: no se indica compatibilidad concreta con RTX 4090 ni otras; por tamano del fichero (1,8 GB) es candidato razonable para GPU de consumo, pero el dato no esta publicado en la informacion proporcionada.
- Opciones de despliegue: motor 1bit (`1bit serve -m phi-2.Q4_K_M.gguf --device hrx`) y ruta llama.cpp GGUF; no se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: pp512 3210 tok/s y tg128 91,3 tok/s en Strix Halo con el backend Vulkan (retirado); las cifras para la ruta HRX actual estan pendientes de re-medicion.
- Advertencia de backend: en 1bit OS v2026.49-rc1 la ruta GPU HRX produce texto incorrecto sin devolver error; usar `--device cpu` hasta que se corrija el issue upstream.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/phi-2-GGUF (este) | 2,78 mil millones | GGUF | Q4_K_M | MIT | HF, 429 descargas, 0 likes |
| TheBloke/phi-2-GGUF (origen) | 2,78 mil millones | GGUF | Multiple (incluye Q4_K_M) | MIT | HF (origen de los bytes re-alojados) |
| microsoft/phi-2 (base) | 2,78 mil millones | Safetensors (según model card del base; no detallado aquí) | BF16 (pesos de referencia) | MIT | HF |

No se dispone en la informacion proporcionada de comparativas contra otras familias de modelos similares en tamano o tarea, ni de mediciones de calidad del fichero Q4_K_M frente a las cuantizaciones alternativas del propio TheBloke.

## Limitaciones y advertencias

- Calidad por debajo del umbral del autor: 89,9 % de coincidencia top-1 frente al 95 % exigido; el propio repositorio recomienda Q8_0 o superior para uso con calidad.
- Fallo conocido de backend: la ruta GPU HRX da texto incorrecto sin error en 1bit OS v2026.49-rc1; usar CPU hasta que se resuelva el issue 3580 del motor.
- Cifras de rendimiento obsoletas: las mediciones Vulkan (pp512 y tg128) corresponden a un backend ya retirado y no estan re-medidas en HRX.
- Datos ausentes en el repositorio: longitud de contexto, idiomas soportados, composicion del entrenamiento y resultados de benchmarks de tareas no estan documentados aqui; deben consultarse en `microsoft/phi-2`.
- Licencia MIT: permisiva, sin restricciones de uso comercial declaradas en la informacion disponible.
- Es un espejo de terceros: el autor declara no haber re-cuantizado ni modificado los bytes de TheBloke, por lo que cualquier problema de conversión o de la cuantizacion original se hereda.
- Riesgo de alucinacion y sesgos: no se publican analisis especificos en el repositorio; al ser una cuantizacion Q4_K_M, la degradacion numerica puede amplificar errores frente al BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/phi-2-GGUF
- Modelo base: https://huggingface.co/microsoft/phi-2
- Cuantizacion original: https://huggingface.co/TheBloke/phi-2-GGUF
- Revision fijada de TheBloke: https://huggingface.co/TheBloke/phi-2-GGUF@5a454d977c6438bb9fb2df233c8ca70f21c87420
- Motor 1bit (codigo, Apache-2.0): https://github.com/1bit-MONSTER/engine
- Issue del backend HRX: https://github.com/1bit-MONSTER/engine/issues/3580
- Guia Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Notas semanales (raw CSV): https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Familia 1bit-MONSTER: https://huggingface.co/1bit-MONSTER
- Punto de entrada de la familia: https://huggingface.co/1bit-MONSTER#start-here
