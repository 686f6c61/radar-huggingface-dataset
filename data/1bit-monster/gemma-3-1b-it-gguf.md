# 1bit-MONSTER/gemma-3-1b-it-GGUF

## Resumen
Repositorio espejo en Hugging Face del modelo Gemma 3 1B Instruct en formato GGUF cuantizado a Q4_K_M, publicado por el usuario 1bit-MONSTER. El modelo original es desarrollado por Google y esta disenado para generacion de texto conversacional de baja latencia en entornos con recursos limitados. La version re-alojada no ha sido convertida ni cuantizada por el autor del repositorio: se trata de los bytes exactos del fichero Q4_K_M producido por el proyecto ggml-org, reempaquetados junto con mediciones de rendimiento en hardware AMD Strix Halo.

El interes de este repositorio reside en el detalle de las pruebas de calidad y rendimiento publicadas. El propio autor advierte de que la cuantizacion Q4_K_M queda por debajo de su umbral de calidad (88,5 % de coincidencia en top-1 y KLD media de 0,0664 frente al F16 de referencia, cuando su criterio es del 95 %), y recomienda usar Q8_0 o superior si se prioriza fidelidad. Ademas, se publican cifras de `pp512` y `tg128` medidas con el motor 1bit en un Ryzen AI Max+ 395, lo que ofrece una referencia util para despliegues locales.

Con 999.885.952 parametros totales segun los metadatos del Hub, un tamano de repositorio de 0,8 GB y 1.049 descargas en el momento de la consulta, el repositorio esta orientado a quienes ejecutan modelos pequenos en GPUs integradas o equipos de sobremesa con memoria unificada, no a cargas de trabajo de alta capacidad de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base: google/gemma-3-1b-it) |
| Parametros totales | 999.885.952 (según metadatos del Hub) |
| Parametros activos | no aplica (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | GGUF (`gemma-3-1b-it-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento
No se proporciona informacion sobre la arquitectura interna del modelo base en la model card de este repositorio. Se trata de un modelo de 999.885.952 parametros (aproximadamente 1B) identificado como `google/gemma-3-1b-it`, la variante instruct de la familia Gemma 3 de Google. No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

La contribucion tecnica de este repositorio no es el entrenamiento del modelo, sino la cuantizacion y la medicion. El fichero Q4_K_M proviene del proyecto ggml-org (revision `f9c28bcd85737ffc5aef028638d3341d49869c27`) y se re-aloja sin modificaciones. El autor publica una evaluacion de la perdida de calidad introducida por la cuantizacion: 88,5 % de coincidencia en top-1 y una KLD media de 0,0664 frente a `gemma-3-1b-it-f16.gguf` de ggml-org, medida sobre 8 ventanas de 512 tokens de wikitext-2 en CPU con `llama-perplexity --kl-divergence` (16 de diciembre de 2026). Se trata de una metrica util para calibrar expectativas, ya que cae por debajo del umbral del 95 % que el propio autor exige a sus cuantizaciones anunciadas.

## Capacidades
- Generacion de texto conversacional en formato instruct, según los tags `conversational` y `endpoints_compatible`.
- Ejecucion local mediante el motor propio 1bit sobre GPU HRX (ruta llama.cpp GGUF), segun la model card.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Soporte de cuantizacion Q4_K_M con un fichero unico de pesos GGUF.
- Capacidades de razonamiento, codigo o matematicas: no disponible en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponible.
- Modo thinking: no disponible.

## Casos de uso
- Inferencia conversacional en equipos de sobremesa con GPU integrada: el fichero Q4_K_M ocupa aproximadamente 0,8 GB y ha sido medido en un Ryzen AI Max+ 395 (Radeon 8060S) con 139 tok/s de generacion (`tg128`) y 6.646 tok/s de prompt processing (`pp512`), lo que lo hace viable para asistencia local interactiva.
- Prototipado rapido de aplicaciones LLM en Linux: la probabilidad de ejecutar un GGUF de 1B en practicamente cualquier portatil moderno reduce la friccion para pruebas de integracion antes de escalar a modelos mayores.
- Asistentes de voz o chat con requisitos de baja latencia: los 139 tok/s de generacion permiten respuestas casi instantaneas en un entorno local sin coste de API.
- Clasificacion y etiquetado de texto a gran volumen: un modelo instruct de 1B es suficiente para tareas de extraccion, resumen corto o moderacion de contenido, y su bajo coste de memoria permite paralelizar muchas instancias.
- Pipeline de evaluacion de cuantizaciones: este repositorio documenta explicitamente la metodologia (perplexity con KLD sobre wikitext-2) y sirve como referencia reproducible para comparar cuantizaciones del mismo modelo base.
- Despliegue en entornos con memoria unificada (Strix Halo y similares): la model card incluye el comando `1bit serve -m gemma-3-1b-it-Q4_K_M.gguf --device hrx`, orientado a ejecucion en la GPU HRX del ecosistema 1bit.
- Educacion y experimentacion: el tamano reducido y la licencia Gemma permiten estudiar el comportamiento de un modelo instruct de 1B en cursos o laboratorios sin infraestructura dedicada.

## Benchmarks y rendimiento
La model card publica mediciones de rendimiento en hardware concreto (Ryzen AI Max+ 395, Radeon 8060S, 1bit OS payload, llama.cpp build `5776842df`, `--device HRX0 -ngl 99`, `llama-bench -p 512 -n 128 -r 3`):

| Metrica | Valor | Contexto |
|---|---|---|
| pp512 | 6.646 ± 58 tok/s | Strix Halo, HRX, 2026-11-27 |
| tg128 | 139 ± 4,0 tok/s | Strix Halo, HRX, 2026-11-27 |
| pp512 (Vulkan, retirado) | 5.791 tok/s | Strix Halo, 2026-09 |
| tg128 (Vulkan, retirado) | 83,3 tok/s | Strix Halo, 2026-09 |
| Coincidencia top-1 vs F16 | 88,5 % | 8 × 512 wikitext-2, CPU |
| KLD media vs F16 | 0,0664 | 8 × 512 wikitext-2, CPU |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: alrededor de 0,8 GB para el fichero Q4_K_M, segun el tamano del repositorio.
- GPU recomendadas: ninguna especifica en la informacion; el autor ha medido en AMD Ryzen AI Max+ 395 con Radeon 8060S (memoria unificada).
- GPU de consumo: cabe en cualquier GPU consumer moderna con mas de 1 GB de VRAM libre, incluidas integradas; tambien es ejecutable en CPU, como demuestra la medicion de KLD en CPU.
- Opciones de despliegue: el motor 1bit (`1bit serve`), llama.cpp (el formato es GGUF) y cualquier runtime compatible con GGUF (Ollama, etc.).
- Latencia y throughput: 139 tok/s de generacion y 6.646 tok/s de prefill en Strix Halo con el backend HRX; 83,3 tok/s y 5.791 tok/s respectivamente con el backend Vulkan retirado.
- Nota: la model card recomienda usar Q8_0 o superior si se necesita mayor fidelidad respecto al modelo F16 de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/gemma-3-1b-it-GGUF (Q4_K_M) | ~1B (999.885.952) | no disponible | 139 tok/s tg128 en Strix Halo; 88,5 % top-1 vs F16 | Gemma Terms of Use | Hugging Face (1.049 descargas) |
| google/gemma-3-1b-it | ~1B | no disponible | referencia F16 | Gemma Terms of Use | Hugging Face |
| ggml-org/gemma-3-1b-it-GGUF | ~1B | no disponible | origen de los bytes re-alojados | Gemma Terms of Use | Hugging Face |

No se dispone de datos de otros modelos comparables con la misma combinacion de parametros y cuantizacion en la informacion proporcionada.

## Limitaciones y advertencias
- El propio autor califica el fichero Q4_K_M como "por debajo de su umbral de calidad": 88,5 % de coincidencia top-1 y KLD media de 0,0664 frente al F16, cuando su criterio es del 95 %. Para uso sensible a la precision se recomienda Q8_0 o superior.
- No hay informacion sobre sesgos del modelo base ni sobre riesgos de alucinacion en la model card.
- No se especifica la longitud de contexto soportada ni los idiomas cubiertos.
- La licencia es Gemma Terms of Use, sujeta tambien a la Gemma Prohibited Use Policy: existen restricciones de uso, incluido el comercial, que deben revisarse antes de produccion. Los textos de licencia y aviso acompanan al repositorio como `LICENSE` y `NOTICE` sin modificar.
- El contenido del fichero es un re-host de ggml-org en la revision `f9c28bcd85737ffc5aef028638d3341d49869c27`; en caso de actualizaciones del origen, este repositorio podria quedar desactualizado.
- El rendimiento reportado se ha medido en un hardware concreto (Strix Halo) y con el motor 1bit; no debe extrapolarse sin medir en otros entornos.
- La model card advierte de que las mediciones de noviembre de 2026 se tomaron en una maquina compartida con una sola ventana activa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/1bit-MONSTER/gemma-3-1b-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Origen de la cuantizacion: https://huggingface.co/ggml-org/gemma-3-1b-it-GGUF
- Motor 1bit (GitHub): https://github.com/1bit-MONSTER/engine
- Guia Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Notas semanales de laboratorio: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
