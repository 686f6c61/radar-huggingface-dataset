# 1bit-MONSTER/Mistral-7B-Instruct-v0.2-GGUF

## Resumen

Repositorio espejo del GGUF cuantizado en Q4_K_M de Mistral-7B-Instruct-v0.2, publicado por el usuario 1bit-MONSTER. No se trata de un modelo entrenado por este autor, sino de una recarga sin modificaciones de los bytes generados por TheBloke en una revisión concreta de su repositorio. El modelo original es el instruct de 7,24 mil millones de parámetros de Mistral AI, con arquitectura transformer densa y ventana de contexto de 32 768 tokens.

La relevancia de este repositorio es operativa: acompaña al fichero con mediciones reproducibles de rendimiento y de fidelidad de la cuantización, orientadas al motor propio de 1bit sobre hardware AMD Strix Halo (Ryzen AI Max+ 395 y GPU Radeon 8060S). El autor declara explícitamente que el fichero queda por debajo de su propio umbral de calidad (94,3 % de coincidencia top-1 frente a BF16, con un umbral del 95 %) y recomienda usar Q8_0 o superior si se busca máxima calidad, reservando este Q4_K_M para despliegues con restricciones severas de memoria.

Con 302 descargas y 0 likes en el momento de la consulta, es un repositorio de nicho, útil sobre todo para quien vaya a usar el motor de 1bit o quiera contrastar cifras de throughput en Strix Halo, no como fuente canónica del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador denso (Mistral-7B-Instruct-v0.2); no disponible en detalle en la información proporcionada |
| Parametros totales | 7.241.732.096 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q4_K_M (único fichero incluido en el repo); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (`mistral-7b-instruct-v0.2.Q4_K_M.gguf`) |

Datos adicionales del repositorio: tamaño del repo 4,4 GB, creado el 26 de septiembre de 2026 y actualizado el 28 de diciembre de 2026. Pipeline no disponible.

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-7B-Instruct-v0.2 de Mistral AI, un transformer decodificador denso de 7,24 mil millones de parámetros ajustado para instrucciones. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens, ni si se emplearon RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas específicas más allá de las propias del modelo base.

Este repositorio no aporta entrenamiento ni conversión propios: es un espejo de los ficheros de TheBloke en la revisión `3a6fbf4a41a1d52e415a4958cde6856d34b2db93`, sin recuantizar ni reescribir la model card original. Lo que sí aporta el autor es una validación empírica de la cuantización Q4_K_M: frente al BF16 del modelo original, sobre 16 ventanas de 512 tokens de wikitext-2 en CPU (medición del 29 de noviembre de 2026), obtiene un 94,3 % de coincidencia top-1 y una divergencia KL media de 0,0154. El autor fija su barra de calidad para cuantizaciones anunciadas en el 95 %, por lo que marca este fichero como por debajo de su estándar.

## Capacidades

- Generación de texto conversacional en formato instruct (etiqueta `conversational` en el Hub).
- Razonamiento y respuesta a instrucciones en inglés, propias del modelo base; el resto de idiomas no está documentado en la información disponible.
- Capacidad de código y matemáticas heredada del modelo base, sin cifras verificadas en esta ficha.
- Ejecución local mediante llama.cpp y motores compatibles con GGUF.
- Compatible con endpoints (`endpoints_compatible`), lo que permite servirlo detrás de APIs compatibles con el formato GGUF.
- No se documenta soporte de tool calling, function calling, modo agente ni visión en la información proporcionada.

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el repositorio incluye el comando `1bit serve -m mistral-7b-instruct-v0.2.Q4_K_M.gguf --device hrx` y cifras medidas en Ryzen AI Max+ 395, por lo que es directamente utilizable en ese escenario sin ajustes.
- Asistente conversacional en hardware con poca memoria: con 4,4 GB de pesos en Q4_K_M, cabe en GPUs de consumo de 8 GB de VRAM o en configuraciones con descarga parcial a CPU.
- Evaluación de calidad de cuantizaciones: las métricas de coincidencia top-1 y divergencia KL publicadas sirven como referencia para comparar otros ficheros Q4_K_M del mismo modelo.
- Prototipado de aplicaciones de chat en local: el formato GGUF se integra con llama.cpp, Ollama y servidores compatibles, lo que permite montar una API de chat sin infraestructura en la nube.
- Benchmarking de motores de inferencia: las cifras de pp512 y tg128 en Strix Halo permiten contrastar el rendimiento del motor de 1bit frente a otras implementaciones (por ejemplo, el backend Vulkan anterior, que daba 1 192 tok/s de pp512 y 38,0 tok/s de tg128).
- Reproducción de entornos con requisitos de trazabilidad: al ser un espejo fijado a una revisión concreta de TheBloke, permite construir pipelines reproducibles con versión de pesos bloqueada.

## Benchmarks y rendimiento

Datos de rendimiento medidos por el autor (Strix Halo, AMD Ryzen AI Max+ 395, GPU Radeon 8060S, llama.cpp build `5776842df`, `--device HRX0 -ngl 99`, `llama-bench -p 512 -n 128 -r 3`, 27 de noviembre de 2026):

| Metrica | Valor |
|---|---|
| pp512 (prefill) | 2.052 ± 6 tok/s |
| tg128 (generacion) | 48 ± 0,1 tok/s |
| pp512 con backend Vulkan anterior (septiembre 2026) | 1.192 tok/s |
| tg128 con backend Vulkan anterior | 38,0 tok/s |
| Coincidencia top-1 vs BF16 | 94,3 % (16 × 512 tokens de wikitext-2, CPU) |
| Divergencia KL media vs BF16 | 0,0154 |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible. Las cifras anteriores corresponden a rendimiento de inferencia y fidelidad de la cuantización, no a capacidad del modelo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,4 GB de pesos en Q4_K_M; el overhead de contexto y de la caché KV depende de la ventana configurada y no está documentado aquí.
- GPU de consumo: cabe en tarjetas de 8 GB o más (por ejemplo, RTX 3060/4060 de 8 GB, RTX 4070, RTX 4090); no se especifican cifras para cada una.
- Hardware verificado por el autor: AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo), usando el motor de 1bit con `--device hrx` y `-ngl 99`.
- Opciones de despliegue: llama.cpp con GGUF, motor 1bit (`1bit serve`), y otras herramientas compatibles con GGUF como Ollama o servidores de endpoints marcados como compatibles; no se ha verificado en TGI ni vLLM en la información disponible.
- Latencia y throughput: 2.052 ± 6 tok/s de prefill y 48 ± 0,1 tok/s de generación en Strix Halo con llama.cpp; para otras GPUs no hay datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| 1bit-MONSTER/Mistral-7B-Instruct-v0.2-GGUF (Q4_K_M) | 7,24 M | No disponible en esta ficha | Apache 2.0 | Hub, 302 descargas | Espejo de TheBloke; rendimiento medido en Strix Halo |
| TheBloke/Mistral-7B-Instruct-v0.2-GGUF | 7,24 M | No disponible en esta ficha | Apache 2.0 | Hub (fuente original de estos bytes) | Ofrece múltiples cuantizaciones; es la fuente de los ficheros re-alojados |
| mistralai/Mistral-7B-Instruct-v0.2 (BF16) | 7,24 M | No disponible en esta ficha | Apache 2.0 | Hub | Pesos sin cuantizar; referencia de calidad frente a la que se mide Q4_K_M |

Comparativa de rendimiento entre estos modelos no disponible más allá de los datos de fidelidad de cuantización recogidos arriba.

## Limitaciones y advertencias

- El propio autor marca el fichero como por debajo de su umbral de calidad: 94,3 % de coincidencia top-1 frente a BF16, por debajo del 95 % que exige. Recomienda Q8_0 o superior si la calidad es prioritaria.
- La cuantización Q4_K_M introduce degradación medible en la generación; la divergencia KL media de 0,0154 debe tenerse en cuenta en tareas sensibles.
- No se dispone de información sobre sesgos del modelo, idiomas soportados fuera del inglés ni evaluación de alucinación en la documentación proporcionada.
- El repositorio es un espejo no oficial de terceros: no hay garantía de mantenimiento ni de parcheo de errores por parte del autor original de los pesos.
- Las mediciones de rendimiento se tomaron en una única máquina compartida, por lo que la varianza en otros sistemas puede ser distinta.
- Licencia Apache 2.0: permite uso comercial, aunque conviene revisar los términos del modelo base de Mistral AI antes de desplegarlo en producción.

## Enlaces

- [Hugging Face: 1bit-MONSTER/Mistral-7B-Instruct-v0.2-GGUF](https://huggingface.co/1bit-MONSTER/Mistral-7B-Instruct-v0.2-GGUF)
- [Modelo base: mistralai/Mistral-7B-Instruct-v0.2](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2)
- [Cuantizacion original: TheBloke/Mistral-7B-Instruct-v0.2-GGUF](https://huggingface.co/TheBloke/Mistral-7B-Instruct-v0.2-GGUF)
- [Motor 1bit en GitHub](https://github.com/1bit-MONSTER/engine)
- [Guia para Strix Halo](https://1bit.gg/strix-halo.html)
- [Modelos medidos](https://1bit.gg/models.html)
- [Metodologia de medicion](https://1bit.gg/bench.html)
- [Notas semanales en Hugging Face](https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones)
