# 1bit-MONSTER/MiniCPM5-2B-GGUF

## Resumen

MiniCPM5-2B-GGUF es un espejo (re-host) del repositorio oficial de cuantizaciones GGUF de MiniCPM5-2B, publicado por el usuario 1bit-MONSTER. El modelo base, MiniCPM5-2B, lo desarrolla OpenBMB y es un modelo conversacional de aproximadamente 2.516 millones de parametros (2,5B) con licencia Apache 2.0. Este repositorio no introduce ninguna cuantizacion propia: redistribuye sin cambios el archivo `MiniCPM5-2B-Q4_K_M.gguf` generado por OpenBMB, en la revision `8ad02b78` de `openbmb/MiniCPM5-2B-GGUF`.

La relevancia de este espejo es que anade mediciones de rendimiento sobre hardware concreto (AMD Ryzen AI Max+ 395 / Radeon 8060S, apodado Strix Halo) usando el motor de inferencia propio del autor, 1bit engine, sobre llama.cpp con backend Vulkan/HRX. Ademas, el autor advierte explicitamente de que la calidad de esta cuantizacion Q4_K_M queda por debajo de su umbral interno de aceptacion, lo que convierte a este repositorio en una referencia util para decidir entre Q4_K_M y cuantizaciones mayores (Q8_0 o superiores).

Por su tamano (2,5B parametros) y formato GGUF, el modelo esta orientado a inferencia local en equipos de consumo o en aceleradores integrados, con un peso en disco de aproximadamente 1,6 GB para el archivo Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM5-2B de OpenBMB; no se detalla en la informacion proporcionada) |
| Parametros totales | 2.516.756.480 (2,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido en este repo); el repo oficial del modelo base ofrece F16 y otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`MiniCPM5-2B-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base MiniCPM5-2B en la documentacion proporcionada. La model card de este repositorio es un espejo de cuantizacion y no describe la arquitectura, los datos de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del modelo base.

Lo unico relevante a nivel tecnico es que el archivo redistribuido es una cuantizacion Q4_K_M generada por OpenBMB, sin reconversion ni modificacion por parte de 1bit-MONSTER. El autor reporta una medicion de fidelidad de la cuantizacion frente al F16 de referencia: 86,5 % de coincidencia en el top-1 (KLD media de 0,0682) sobre 8 ventanas de 512 tokens de wikitext-2, medido en CPU con `llama-perplexity --kl-divergence`. Su umbral de calidad para una cuantizacion publicitada es del 95 %, por lo que marca este archivo como por debajo de su estandar y recomienda Q8_0 o superior para usos sensibles a la calidad.

## Capacidades

- Generacion de texto conversacional (el tag del Hub indica `conversational`).
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- Ejecucion en llama.cpp y en el motor 1bit engine mediante el formato GGUF.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o multimodalidad: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible.

## Casos de uso

- Inferencia local en equipos de consumo: con 2,5B parametros y un archivo Q4_K_M de aproximadamente 1,6 GB, el modelo cabe en GPU integradas y en GPUs de gama media, lo que permite desplegar un asistente conversacional sin conexion a la nube.
- Prototipado rapido de aplicaciones conversacionales: al ser compatible con endpoints y con llama.cpp, se puede integrar en servicios HTTP locales para pruebas de chat multi-turno antes de migrar a un modelo mayor.
- Evaluacion de cuantizaciones: este repositorio incluye metricas de fidelidad (top-1 y KLD frente a F16) que permiten comparar Q4_K_M con Q8_0 y decidir el compromiso tamano/calidad para un caso concreto.
- Benchmarking de hardware: las cifras publicadas (pp512 de 2.777 tok/s y tg128 de 112 tok/s en Ryzen AI Max+ 395 con Radeon 8060S) sirven como referencia para validar el rendimiento de llama.cpp en Strix Halo.
- Despliegue en el motor 1bit engine: el comando `1bit serve -m MiniCPM5-2B-Q4_K_M.gguf --device hrx` permite levantar el modelo en el stack HRX del autor, util para entornos donde ya se usa ese motor.
- Educacion e investigacion: un modelo de 2,5B con licencia Apache 2.0 es adecuado para experimentos de fine-tuning ligero, analisis de cuantizacion y docencia sobre despliegue local de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta mediciones de rendimiento de inferencia y fidelidad de cuantizacion:

| Metrica | Valor | Contexto |
|---|---|---|
| pp512 (prefill) | 2.777 ± 312 tok/s | Ryzen AI Max+ 395 (Radeon 8060S), llama.cpp build 5776842df, `--device HRX0 -ngl 99`, `llama-bench -p 512 -n 128 -r 3`, 2026-11-27 |
| tg128 (generacion) | 112 ± 1,1 tok/s | Mismas condiciones que pp512 |
| pp512 (Vulkan, version anterior) | 4.179 tok/s | Backend Vulkan del motor, septiembre de 2026 (backend retirado) |
| tg128 (Vulkan, version anterior) | 106 tok/s | Mismas condiciones |
| Coincidencia top-1 frente a F16 | 86,5 % | 8 ventanas de 512 tokens de wikitext-2, CPU, 2026-12-16 |
| KLD media frente a F16 | 0,0682 | Mismas condiciones |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB para el archivo Q4_K_M (tamano del repo), mas el overhead de contexto y del runtime de llama.cpp; el valor exacto no esta publicado.
- GPU recomendadas: el autor ha medido sobre AMD Ryzen AI Max+ 395 con grafica integrada Radeon 8060S (Strix Halo). No se publican mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, por el tamano del archivo (1,6 GB) es esperable que quepa en cualquier GPU con 4 GB o mas de VRAM, aunque no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: llama.cpp (ruta GGUF), 1bit engine (`1bit serve -m MiniCPM5-2B-Q4_K_M.gguf --device hrx`), y en general cualquier runtime compatible con GGUF; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: pp512 de 2.777 ± 312 tok/s y tg128 de 112 ± 1,1 tok/s en Ryzen AI Max+ 395 con llama.cpp build 5776842df; con el backend Vulkan retirado se midieron 4.179 tok/s de prefill y 106 tok/s de generacion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo de referencia estructural, el propio repositorio menciona que el modelo base pertenece a la familia MiniCPM de OpenBMB y que el autor agrupa este espejo junto a las familias SmolLM y OLMo en su catalogo, pero sin cifras que permitan comparar parametros, contexto, rendimiento o licencia de forma rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-2B (este espejo, Q4_K_M) | 2,5B | no disponible | Apache 2.0 | GGUF en este repo y en el oficial de OpenBMB |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del autor: el propio publicador advierte de que Q4_K_M alcanza un 86,5 % de coincidencia top-1 frente al F16 (KLD media 0,0682), lejos de su estandar del 95 %; recomienda Q8_0 o superior para usos donde la calidad sea critica.
- Es un espejo, no una cuantizacion propia: los bytes son identicos a los de `openbmb/MiniCPM5-2B-GGUF` en la revision `8ad02b78`; cualquier incidencia de calidad debe reportarse al repositorio original.
- Riesgo de alucinacion: no hay datos publicados sobre tasas de alucinacion ni evaluaciones de fiabilidad del modelo base.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Idiomas y contexto: no se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar un comportamiento multilingue o conversaciones de contexto largo.
- Licencia: Apache 2.0, permisiva para uso comercial, pero heredada del modelo base; conviene revisar los terminos del repositorio oficial de OpenBMB.
- Mediciones de rendimiento en un unico entorno: las cifras de throughput provienen de una sola maquina compartida (Ryzen AI Max+ 395) y de una build concreta de llama.cpp, por lo que no son extrapolables a otros equipos.
- Compatibilidad de backend: el backend Vulkan del motor 1bit fue retirado; las cifras antiguas (4.179 tok/s de prefill) no son reproducibles con la version actual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/MiniCPM5-2B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/openbmb/MiniCPM5-2B
- Cuantizaciones oficiales GGUF del modelo base: https://huggingface.co/openbmb/MiniCPM5-2B-GGUF
- Motor de inferencia 1bit engine: https://github.com/1bit-MONSTER/engine
- Catalogo de familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
