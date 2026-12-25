# jdziat/Inkling-2-Mini-QTIP-FLUTE-BITCOS-GGUF

## Resumen

Inkling-2-Mini-QTIP-FLUTE-BITCOS-GGUF es un conjunto de builds GGUF de precision multiple, cuantizados y post-entrenados, derivados del modelo base thinkingmachines/Inkling-2-Mini (26.070.385.152 parametros de pesos completos segun los metadatos del Hub). El autor del repositorio es jdziat, y la variante se publica bajo licencia Apache 2.0 con orientacion exclusivamente textual (ingles) y etiqueta de pipeline text-generation.

El modelo base es un MoE de bucle recurrente (recurrent-loop) con 128 expertos, segun la model card. La propuesta de este repositorio es ofrecer el mismo modelo en una escalera de precisiones que va desde Q8_0 (25,91 GiB) hasta cuantizaciones ultrabajas como FLUTE 4-bit con Super-Experts (14,42 GiB), QTIP 2-bit hibrido (10,17 GiB) y BITCOS ternario (9,00 GiB), junto con cabezas de borrador para decodificacion especulativa (DFlash, DFlash2L y EAGLE-3).

La relevancia practica es concreta: la model card reporta que la build FLUTE4-SE4-RLVR, con 14,42 GiB y modo effort=low, obtiene 60,91 % en LiveCodeBench v5, 94,5 %/88,4 % en HumanEval/HumanEval+ y 91,5 %/77,8 % en MBPP/MBPP+, superando —siempre segun el autor— modelos BF16 de unos 65 GiB en esas mismas pruebas. Todo ello supeditado a una dependencia critica de runtime: el motor Newt; el llama.cpp upstream no soporta la arquitectura inkling2_loop ni los kernels FLUTE, QTIP, BITCOS, AllPQ4_1 o DFlash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de bucle recurrente (recurrent-loop) con 128 expertos, segun la model card; arquitectura interna denominada inkling2_loop |
| Parametros totales | 26.070.385.152 (26,07 B) segun metadatos del Hub; la model card cita 26,4 B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como valor nominal; la tabla de la model card usa 16K tokens como referencia de VRAM estimada |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_XL, Q4_K_M, FLUTE 4-bit con Super-Experts, PolarQuant PQ4_1 (AllPQ4_1), QTIP 2-bit hibrido con Super-Experts, BITCOS ternario con Super-Experts; las cabezas de borrador en Q8_0 y F16 |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (requiere el motor Newt; incompatible con llama.cpp upstream y Ollama) |

Tamanos de los ficheros publicados (segun la model card): Q8_0 25,91 GiB; Q6_K 21,88 GiB; Q4_K_XL 18,88 GiB; Q4_K_M 16,28 GiB; FLUTE4-SE4-RLVR 14,42 GiB; AllPQ4_1-RLVR 12,65 GiB; QTIP2-4HP-SE4-RLVR 10,17 GiB; BITCOS-SE4-RLVR 9,00 GiB. El tamano total del repositorio en el Hub es de 152,5 GB.

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts con 128 expertos y un mecanismo de bucle recurrente (recurrent-loop), segun la model card, lo que explica el identificador de arquitectura inkling2_loop que implementa Newt. Las builds de este repositorio anaden, sobre la cuantizacion, una tecnica de "Super-Experts" (sufijo SE4) aplicada a las variantes de baja precision (FLUTE4, QTIP2 y BITCOS), cuyo detalle interno no se describe en la informacion disponible. Ademas, se distribuyen cabezas de decodificacion especulativa emparejadas: DFlash, DFlash2L (dos capas) y EAGLE-3, de 120 MiB en Q8_0 y 226 MiB en F16 para la variante DFlash2L.

El repositorio declara ser un finetune del base_model thinkingmachines/Inkling-2-Mini y etiqueta las builds como "Post-Trained" y "RLVR" (reforzado con recompensa verificable), si bien no se detalla en la informacion proporcionada la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases adicionales de RLHF o DPO. Las builds son exclusivamente de texto: la model card indica que el codificador de vision queda excluido. La model card tambien menciona la etiqueta think del modelo base, pero no documenta en detalle su funcionamiento en estas builds.

## Capacidades

- Generacion de texto en ingles con foco declarado en codigo, razonamiento y llamada a herramientas.
- Razonamiento de tipo "loop-free", segun la model card, en las builds post-entrenadas.
- Generacion y finalizacion de codigo: la model card reporta resultados en HumanEval, HumanEval+, MBPP, MBPP+ y LiveCodeBench v5.
- Tool calling y function calling: la model card afirma una fiabilidad de tool calling del 100 % en pruebas estructuradas de herramientas.
- Decodificacion especulativa mediante cabezas emparejadas DFlash, DFlash2L y EAGLE-3.
- Cuantizacion extrema hasta 2 bits (QTIP) y ternario (BITCOS) con bajadas moderadas de calidad metricamente reportadas.
- Capacidades multimodales: no disponibles en estas builds (cabeza de vision excluida).
- Soporte multilingue: limitado a ingles.
- Capacidades de audio: no disponibles.

## Casos de uso

- Autocompletado y generacion de codigo en equipos de desarrollo con GPU de 24 GB: la build FLUTE4-SE4-RLVR (14,42 GiB) deja margen para contexto de 16K en una RTX 4090 y, con la cabeza DFlash2L-Q8_0 de 120 MiB, alcanza 106,4-106,8 t/s segun la model card, lo que permite completado casi interactivo en editores.
- Asistente de codigo local en portatiles o estaciones con GPU de 16 GB: la build QTIP2-4HP-SE4-RLVR (10,17 GiB) con DFlash2L cabe en 12,35 GiB de VRAM estimada y reporta 80,1 t/s, util para asistentes de programacion en local sin dependencia de servicios en la nube.
- Despliegue en GPU de 12 GB: la build BITCOS-SE4-RLVR (9,00 GiB) permite ejecutar el modelo con contexto de 16K usando unos 11,3 GiB de VRAM estimada, adecuada para entornos de prototipado o machines de gama media.
- Agentes con llamada a herramientas: la combinacion declarada de tool calling fiable al 100 % y razonamiento sin bucles encaja en pipelines agente-herramienta (consulta de API, ejecucion de comandos, recuperacion de datos) en entornos cerrados.
- Evaluacion y experimentacion en investigacion sobre cuantizacion: la escalera Q8_0 a BITCOS permite comparar calidad y velocidad para medir el impacto de FLUTE, QTIP, PolarQuant y BITCOS sobre un mismo modelo base con pesos publicados.
- Inferencia de referencia de alta fidelidad: la build Q8_0 (25,91 GiB) sirve como referencia casi sin perdida para validar y calibrar las builds de menor precision en pipelines de evaluacion interna.
- Generacion de tests y revision de codigo en CI/CD: como el modelo puntua en EvalPlus (HumanEval+ / MBPP+), puede integrarse en pasos de revision automatizada de parches o generacion de pruebas unitarias ejecutando el runtime Newt dentro de un contenedor con GPU.

## Benchmarks y rendimiento

Datos reportados en la model card del autor (no verificados de forma independiente). Las cifras de modelos de comparacion provienen de la propia model card.

| Modelo / build | Precision y tamano | LiveCodeBench v5 | HumanEval | HumanEval+ | MBPP | MBPP+ |
|---|---|---:|---:|---:|---:|---:|
| Inkling-2-Mini FLUTE4-SE4-RLVR | 4-bit FLUTE + Super-Experts, 14,42 GiB | 60,91 % | 94,5 % | 88,4 % | 91,5 % | 77,8 % |
| Inkling-2-Mini QTIP2-4HP-SE4-RLVR | 2-bit QTIP hibrido, 10,17 GiB | 55,0 % | 95,1 % | 87,8 % | no disponible | no disponible |
| DeepSeek-R1-Distill-Qwen-32B (BF16) | BF16, ~65 GiB | 57,2 % | no disponible | no disponible | no disponible | no disponible |
| o1-mini | no disponible | 53,8 % | no disponible | no disponible | no disponible | no disponible |
| Qwen2.5-Coder-32B (BF16) | BF16, ~65 GiB | no disponible | 92,7 % | 87,2 % | no disponible | no disponible |

La model card indica que los resultados de Inkling-2-Mini se obtienen con effort=low. No se aportan resultados de MMLU, GSM8K ni otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada por build (contexto de 16K, segun la model card): BITCOS 9,00 GiB de fichero y ~11,3 GiB de VRAM; QTIP2 10,17 GiB y ~12,35 GiB; AllPQ4_1 12,65 GiB y ~14,8 GiB; FLUTE4 14,42 GiB y 16,59 GiB; Q4_K_M 16,28 GiB y ~18,4 GiB; Q4_K_XL 18,88 GiB y ~21,0 GiB; Q6_K 21,88 GiB y ~24,0 GiB; Q8_0 25,91 GiB y ~28,1 GiB.
- GPU recomendadas segun el propio autor: RTX 4090 (24 GB) para FLUTE4, Q4_K_XL, Q6_K y Q8_0; GPU de 16 GB para QTIP2 y AllPQ4_1; GPU de 12 GB para BITCOS; 32-48 GB para Q8_0 como referencia.
- Cabe en GPU de consumo: si, en RTX 4090 para todas las builds hasta Q8_0 (25,91 GiB, ajustado), y en GPUs de 16 GB y 12 GB con las builds de baja precision.
- Opciones de despliegue: exclusivamente el motor Newt (ultima release desde github.com/jdziat/newt). La model card advierte de que llama.cpp upstream no soporta inkling2_loop, FLUTE, QTIP, BITCOS, AllPQ4_1 ni DFlash; tampoco se indica soporte de Ollama, vLLM ni TGI.
- Rendimiento y latencia reportados (RTX 4090): 75,7 t/s en FLUTE4 sin borrador y 106,4 t/s con DFlash2L-Q8_0 (+49 %); 64,7 t/s en QTIP2 y 80,1 t/s con DFlash2L (+24 %). No se reportan latencias p50/p95 ni throughput para lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini FLUTE4-SE4-RLVR (esta ficha) | 26,07 B (MoE, 128 expertos) | no disponible (16K en estimaciones) | 60,91 % LCB v5, 94,5 %/88,4 % HE/HE+, 14,42 GiB | Apache 2.0 | GGUF en Hugging Face, runtime Newt |
| DeepSeek-R1-Distill-Qwen-32B | 32 B, denso | no disponible | 57,2 % LCB v5 (segun la model card) | no disponible en la informacion | BF16 ~65 GiB |
| Qwen2.5-Coder-32B | 32 B, denso | no disponible | 92,7 %/87,2 % HE/HE+ (segun la model card) | no disponible en la informacion | BF16 ~65 GiB |
| o1-mini | no disponible (cerrado) | no disponible | 53,8 % LCB v5 (segun la model card) | propietaria | API |

La comparacion debe leerse con cautela: el Inkling-2-Mini aparece en cuantizaciones de 10-15 GiB frente a modelos BF16 de ~65 GiB, de modo que la ventaja que se declara es de densidad calidad/memoria y velocidad en GPU de consumo, no necesariamente de calidad absoluta. No se dispone de comparativas de contexto ni de benchmarks generalistas.

## Limitaciones y advertencias

- Solo texto: el codificador de vision esta excluido de estas builds; no sirven para tareas multimodal.
- Solo ingles: el campo language del Hub y el de la model card declaran unicamente en; el rendimiento en castellano no esta evaluado ni garantizado.
- Dependencia obligatoria de Newt: las builds no cargan en llama.cpp upstream ni en Ollama, lo que restringe las opciones de despliegue en produccion y exige mantener actualizado el runtime.
- Cabezas especulativas emparejadas: DFlash/DFlash2L/EAGLE-3 deben corresponder al objetivo (FLUTE4 con FLUTE4, QTIP2 con QTIP2); mezclarlas reduce la tasa de aceptacion segun la model card.
- Calidad a 2 bits y ternario: las builds BITCOS y QTIP2 sacrifican precision; la model card recomienda subir a QTIP2 (16 GB) o FLUTE4 (24 GB) si hay VRAM disponible. Los resultados de esas builds no estan reportados para todos los benchmarks en la informacion disponible.
- Riesgo de alucinacion: no se documentan tasas de alucinacion ni evaluaciones de factibilidad; en contextos de codigo y agentes conviene validar las salidas con ejecucion real.
- Sesgos: no se publica analisis de sesgos ni evaluacion de seguridad en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial y redistribucion con las obligaciones habituales de atribucion y aviso; no se detallan restricciones adicionales, pero el modelo baseline thinkingmachines/Inkling-2-Mini debe verificarse por separado.
- Datos no verificados: los benchmarks y cifras de velocidad provienen integramente de la model card del autor del repositorio y no se han reproducido de forma independiente.
- Cifras de parametros discrepantes: 26,07 B en metadatos del Hub frente a 26,4 B en la model card; falta el dato de parametros activos del MoE.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jdziat/Inkling-2-Mini-QTIP-FLUTE-BITCOS-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime Newt (repositorio): https://github.com/jdziat/newt
- Runtime Newt (releases): https://github.com/jdziat/newt/releases
- Recursos graficos citados en la model card: assets/benchmarks.png y assets/hardware_fit.png (rutas relativas al repositorio; no se ha verificado la URL absoluta)
