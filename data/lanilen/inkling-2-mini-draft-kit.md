# Lanilen/Inkling-2-Mini-Draft-Kit

## Resumen

Inkling-2-Mini-Draft-Kit es un conjunto de ficheros auxiliares publicado por el usuario Lanilen que acelera la decodificacion especulativa del modelo Inkling 2 Mini (desarrollado por Thinking Machines). No es un modelo de lenguaje en si mismo: contiene un diccionario de borradores, un mapa de familias de tokens y dos salidas aprendidas ("draft exits") para borradores voraces y muestreados. La verificacion la hace siempre el modelo objetivo sobre todo su vocabulario, por lo que la salida es identica a la del modelo original; el kit solo reduce la latencia.

El kit se integra en el fork Polaris de llama.cpp y esta pensado para el drafter DSpark que acompana a Inkling 2 Mini. Segun las mediciones del autor, mejora el throughput de 65,4 a 96,4 tok/s en una configuracion con Radeon R9700 y de 36,5 a 55,3 tok/s con una RTX 4070 Ti de 12 GB, manteniendo la velocidad incluso a temperatura 1,0. Es relevante porque la decodificacion especulativa suele degradarse cuando el texto es dificil de predecir o el muestreo es estocastico, y este kit aborda precisamente ese caso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje; conjunto de ficheros de decodificacion especulativa (diccionario de 24.576 tokens, mapa de 1.024 familias y arboles de decision para salidas de borrador) |
| Parametros totales | No disponible (300 arboles por salida aprendida; el resto son ficheros de texto) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo objetivo Inkling 2 Mini) |
| Tipos de cuantizacion | No aplica (ficheros de texto plano) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | Ficheros de texto plano (`.txt`): diccionario, familias, salidas v1/v2 y ficheros de verificacion |

## Arquitectura y entrenamiento

El kit no contiene pesos de red neuronal en el sentido habitual. Se compone de tres piezas: un diccionario fijo con los 24.576 tokens mas frecuentes de las respuestas de Inkling 2 Mini; un mapa de familias que asigna cada token a uno de 1.024 clusters de filas de la cabeza de salida, de modo que un token fuera del diccionario carga su familia; y dos salidas aprendidas basadas en arboles de decision (300 arboles cada una) que deciden cuando detener el borrador. La salida voraz (v2) usa 35 entradas y un umbral por defecto de 0,38; la salida muestreada (v2) usa 42 entradas, incluyendo `q_drawn` y `rank_drawn`, y se entreno con ponderacion por supervivencia sobre 746 peticiones, 73.000 pasos y 511.000 filas.

La innovacion principal es el uso de salidas de "supervivencia acumulada" (cumulative-survival exits) que predicen si el siguiente borrador sera rechazado y detienen el borrador antes de gastar verificaciones. Esto evita el problema clasico de la decodificacion especulativa: cuando el drafter predice mal, la mayoria de borradores se rechazan y el coste supera al beneficio. Version 2 muestrea sus borradores a temperatura 1,0 y los detiene con una salida entrenada sobre borradores muestreados, lo que reduce la varianza entre ejecuciones (repeticiones dentro del 0,5 % en la RTX 4070 Ti, frente a oscilaciones de 45,5-47,2 y 48,5-52,9 en la salida voraz v1).

## Capacidades

- Aceleracion de decodificacion especulativa para Inkling 2 Mini con su drafter DSpark.
- Diccionario de borradores con los 24.576 tokens mas frecuentes y mapa de familias para tokens fuera del diccionario.
- Salida voraz (v2) con 300 arboles y 35 entradas, umbral por defecto 0,38.
- Salida muestreada (v2) con 300 arboles y 42 entradas, umbral por defecto 0,38, entrenada para temperatura 1,0.
- Salidas legacy v1 (voraz con 33 entradas y umbral condicional 0,50; muestreada) para builds antiguos de Polaris.
- Ficheros de verificacion de 2.000 filas con entradas y salida esperada para validar implementaciones.
- No modifica la salida del modelo: el modelo objetivo verifica cada token sobre todo su vocabulario.
- No aporta capacidades de generacion, razonamiento, codigo, vision ni tool calling por si mismo.

## Casos de uso

- Servicio de inferencia local con Inkling 2 Mini: cargar el kit en el fork Polaris de llama.cpp para aumentar el throughput de 65,4 a 96,4 tok/s en una Radeon R9700, sin cambiar las respuestas.
- Despliegue en GPU de consumo con expertos en RAM: en una RTX 4070 Ti de 12 GB con cache de 8.000 MiB y expertos fijados (`--load-mode none`), el kit sube de 36,5 a 55,3 tok/s en temperatura 0 y de 35,7 a 49,4 tok/s en temperatura 1,0.
- Hardware antiguo o de gama baja: en una RX 480 de 8 GB (2016) el kit mejora de 14,6 a 22,0 tok/s en temperatura 0, lo que hace viable la inferencia interactiva en equipos modestos.
- Generacion estocastica en produccion: a temperatura 1,0 con top-p 1 y top-k 0, la salida muestreada v2 mantiene el 84-86 % (R9700) y el 89 % (RTX 4070 Ti) de la velocidad a temperatura 0, frente al 71-74 % y 84-85 % del drafter original.
- Validacion de implementaciones: usar los ficheros `-check.txt` de 2.000 filas para comprobar que una implementacion propia de las salidas reproduce la salida esperada.
- Comparativa de estrategias de borrador: el kit permite medir el impacto de distintas salidas (voraz v1, voraz v2, muestreada v2) sobre el mismo GGUF y las mismas peticiones, con el mismo servidor y lanzador (Local Coder, razonamiento desactivado).
- Integracion en pipelines de inferencia con llama.cpp: los ficheros se cargan mediante las flags `--spec-draft-dict`, `--spec-draft-dict-families`, `--spec-draft-exit-model` y `--spec-draft-exit-model-sampled`.

## Benchmarks y rendimiento

Mediciones del autor con `unsloth/Inkling-2-Mini-GGUF` `Mainline_Support/UD-Q4_K_XL` (tensores densos en Q8_0, expertos en NVFP4, todos los expertos enrutados calculados, KV cache en F16), temperatura 0, peticiones "everyday" (review / notes):

| Configuracion | Sin drafter | Drafter incluido | Con este kit |
|---|---|---|---|
| 1920X + R9700 | 65,4 / 65,5 tok/s | 76,1 / 80,4 tok/s | 96,4 / 96,7 tok/s |
| 14600KF + RTX 4070 Ti 12 GB | 36,5 / 36,0 tok/s | 43,1 / 47,9 tok/s | 55,3 / 59,0 tok/s |
| 1920X + RX 480 8 GB (v1) | 14,6 / 14,6 tok/s | 15,9 / 19,4 tok/s | 22,0 / 22,4 tok/s |

A temperatura 1,0 (top-p 1, top-k 0), medianas de diez pasadas:

| Configuracion | Sin drafter | Drafter incluido | Kit con borradores voraces (v1) | Kit v2, borradores muestreados |
|---|---|---|---|---|
| 1920X + R9700 | 60,4 / 60,5 tok/s | 54,3 / 59,5 tok/s | 72,1 / 77,9 tok/s | 80,9 / 83,4 tok/s |
| 14600KF + RTX 4070 Ti | 35,7 / 35,4 tok/s | 36,6 / 40,2 tok/s | 47,2 / 52,9 tok/s | 49,4 / 52,3 tok/s |

El coste por paso es de 45-47 ms en la RTX 4070 Ti (los expertos que fallan en cache se ejecutan en CPU) frente a 28 ms en la R9700.

## Requisitos de hardware

- VRAM: el kit son ficheros de texto de tamano reducido; la VRAM la determina Inkling 2 Mini y su cache KV en F16.
- GPU recomendadas: Radeon R9700 (modelo completo en GPU), RTX 4070 Ti de 12 GB (expertos en RAM con cache de 8.000 MiB y expertos fijados), RX 480 de 8 GB (2016) como caso extremo.
- Cabe en GPU de consumo: si, con expertos en RAM en el caso de 12 GB y 8 GB.
- Despliegue: fork Polaris de llama.cpp (rama `polaris`), con `llama-server` o el lanzador Local Coder.
- Versiones minimas del fork: diccionario y salida voraz v1 desde `c52c9eaf6` (2026-11-27); salida muestreada v1 desde `c96e591b1` (2026-11-29); salidas v2 desde `759c7f146` (2026-12-04).
- Latencia y throughput: ver tabla de benchmarks; 96,4 tok/s en R9700 a temperatura 0 y 80,9 tok/s a temperatura 1,0.

## Comparativa con modelos similares

| Alternativa | Tipo | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|
| Drafter DSpark incluido (`dspark-Inkling-2-Mini-Q8_0` de unsloth) | Drafter de Inkling 2 Mini | 76,1 tok/s en R9700 a temp 0; 54,3 tok/s a temp 1,0 | No disponible | Hugging Face (unsloth/Inkling-2-Mini-GGUF) |
| Sin drafter | Inferencia directa de Inkling 2 Mini | 65,4 tok/s en R9700 a temp 0; 60,4 tok/s a temp 1,0 | MIT (modelo) | Hugging Face (thinkingmachines/Inkling-2-Mini) |
| Este kit (v2) | Diccionario + salidas aprendidas sobre el drafter DSpark | 96,4 tok/s en R9700 a temp 0; 80,9 tok/s a temp 1,0 | MIT | Hugging Face (Lanilen/Inkling-2-Mini-Draft-Kit) |

No se dispone de comparativas con kits de decodificacion especulativa de otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto por si solo y requiere Inkling 2 Mini y su drafter DSpark.
- Depende de un fork concreto de llama.cpp (Polaris); las salidas v2 requieren el commit `759c7f146` o posterior.
- Las mediciones son del autor y se han realizado con un unico GGUF y un conjunto de peticiones concreto; el rendimiento puede variar con otros textos o configuraciones.
- En la RTX 4070 Ti, la salida voraz v1 muestra varianza entre ejecuciones (45,5-47,2 y 48,5-52,9 tok/s); la v2 reduce la varianza a menos del 0,5 %.
- El coste por paso en la RTX 4070 Ti (45-47 ms) limita el beneficio de un token adicional por paso.
- Las filas de la RTX 4070 Ti se midieron con un escritorio minimo en la GPU (0,1 GB), cache de 8.000 MiB y expertos fijados; otras configuraciones pueden dar resultados distintos.
- No se han publicado datos sobre sesgos, alucinacion ni cobertura idiomatica del kit (dependen del modelo objetivo).
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas.

## Enlaces

- Hugging Face: https://huggingface.co/Lanilen/Inkling-2-Mini-Draft-Kit
- Modelo objetivo: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Fork Polaris de llama.cpp: https://github.com/Lanilen/llama.cpp (rama `polaris`)
- Guia de Inkling 2 Mini en el fork: https://github.com/Lanilen/llama.cpp/blob/polaris/docs/inkling2-mini.md#the-draft-kit-a-dictionary-and-a-learned-exit
- Referencias arXiv citadas en las etiquetas: arxiv:2502.14856, arxiv:2605.26444, arxiv:2510.13847, arxiv:2602.13836
