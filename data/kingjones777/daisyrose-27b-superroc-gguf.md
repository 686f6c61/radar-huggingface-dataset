# kingjones777/DaisyRose-27B-SuperRoc-GGUF

## Resumen

DaisyRose-27B-SuperRoc-GGUF es una coleccion de cuantizaciones GGUF en precision reducida (ROCmFP4/ROCmFP5) del modelo RadixArk/DaisyRose-27B, un modelo multimodal de razonamiento derivado de Qwen3.8-27B. El repositorio lo mantiene el usuario kingjones777 y esta pensado para ejecutarse con el motor de inferencia Super Roc sobre hardware AMD, en particular el chip Ryzen AI Max+ 395 (Strix Halo, gfx1151), con el que se han medido velocidades de hasta 760 tok/s en procesamiento de prompt y 80 tok/s en generacion.

El modelo base DaisyRose-27B fue desarrollado por RadixArk aplicando exclusivamente aprendizaje por refuerzo (RL) sobre Qwen3.8-27B, manteniendo arquitectura, tokenizador y plantilla de chat de la base. El entrenamiento consistio en 18 dias de RL sobre aproximadamente 1.200 tareas largas de agentes. El modelo ocupa unos 27.320 millones de parametros y soporta tool calling, razonamiento multimodal y transcripciones de contexto largo (hasta 131.072 tokens segun la configuracion de arranque documentada en la model card).

Su relevancia ahora radica en que democratiza el uso de un modelo de 27B en hardware AMD de consumo con memoria unificada: el repositorio ofrece tres variantes (LEAN, FAST y COHERENT) con distintos equilibrios de tamano, velocidad y fidelidad al modelo original, y libera bajo licencia Apache-2.0 pesos y receta de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8-27B (multimodal, con bloque MTP integrado para decodificacion especulativa) |
| Parametros totales | 27.320.697.856 (27,32 B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 131.072 tokens (valor de `--context` documentado en el arranque de ejemplo) |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits/peso), ROCmFP5, Q6_K, Q8_0, FP32 en capas recurrentes, normas y escalas; media de 4,48 bits/peso en la variante LEAN |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con archivos auxiliares `.recipe.json` y un `mmproj` separado para vision) |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion sobre el modelo base RadixArk/DaisyRose-27B, que a su vez parte de Qwen/Qwen3.8-27B. Se conservan la arquitectura, el tokenizador y la plantilla de chat del original. El modelo es multimodal (mencionado como tal en la model card del repositorio) y mantiene el bloque MTP (Multi-Token Prediction) del modelo base, que el motor Super Roc aprovecha para decodificacion especulativa junto al drafter z-lab Qwen3.8-27B-DFlash2.

El entrenamiento de DaisyRose-27B fue exclusivamente por refuerzo, sobre unas 1.200 tareas largas de agentes, durante 18 dias, sin modificaciones de arquitectura. El repositorio SuperRoc-GGUF no reentrena el modelo: optimiza pesos para GPUs AMD ROCm con un formato propietario ROCmFP4 (4,25 bits por peso con una escala por cada 32 pesos) y ROCmFP5, combinado con Q6_K/Q8_0 en embeddings, cabezales y capas sensibles. La model card reporta evaluaciones de fidelidad al modelo original medidas como coincidencia del siguiente token (hasta 97,1 % en la variante COHERENT sobre 10.341 posiciones de prosa, codigo y chats en ingles) y precision de tool calling (96 de 96 llamadas correctas en LEAN y FAST, 93 de 96 en COHERENT).

## Capacidades

- Generacion de texto y razonamiento, con soporte de modo pensamiento desactivable (temperature 0 en las mediciones).
- Tool calling y function calling: la model card reporta 96/96 llamadas correctas en LEAN y FAST y 93/96 en COHERENT.
- Comportamiento de agente en tareas largas: heredado del entrenamiento RL sobre tareas de agentes.
- Capacidades multimodales: el arranque requiere un archivo `mmproj` (vision) al cargar el modelo con Super Roc.
- Procesamiento de contexto largo: configuracion documentada con `--context 131072`.
- Decodificacion especulativa: compatible con drafter Qwen3.8-27B-DFlash2 y con el bloque MTP integrado.
- Conversacion multi-turno: el repositorio esta etiquetado como `conversational` y `endpoints_compatible`.
- Idiomas soportados: no disponible (los datos de coincidencia de siguiente token son sobre textos en ingles).

## Casos de uso

- Despliegue en un Ryzen AI Max+ 395 con 128 GB: el modelo LEAN ocupa 15,3 GB y alcanza 760 tok/s de preprocesado y 80 tok/s de generacion, lo que permite ejecutar un modelo de 27 B localmente en un equipo de escritorio sin GPU dedicada.
- Agentes de codigo en pipelines automatizados: la combinacion de tool calling (96/96 en LEAN/FAST) y decodificacion especulativa lo hace apto para tareas de reparacion de codigo, refactorizacion y ejecucion de comandos multi-paso.
- Analisis de documentos largos: con contexto configurable hasta 131.072 tokens se pueden cargar contratos, informes o bases de codigo extensas en una unica ventana.
- Asistentes de chat con memoria extendida: la etiqueta `conversational` y la plantilla de chat heredada de Qwen3.8-27B permiten conversaciones multi-turno con historial largo.
- Automatizacion de tareas con vision: el `mmproj` separado habilita entrada de imagenes; util en flujos de captura de pantalla, lectura de documentos escaneados o generacion asistida a partir de capturas.
- Prototipado e investigacion sobre hardware AMD ROCm: la variante COHERENT (97,1 % de coincidencia de siguiente token) permite experimentos de evaluacion de agentes con fidelidad casi identica al modelo de referencia en precision completa.
- Servidores de inferencia locales sobre Strix Halo: el motor Super Roc expone servidor HTTP (`superroc serve`) compatible con endpoints, apto para entornos de desarrollo cerrados o sin conectividad cloud.

## Benchmarks y rendimiento

Datos publicados en la model card del repositorio (Ryzen AI Max+ 395, gfx1151, 128 GB, perfil "performance", ~140 W):

| Variante | Archivo | Tamano | Preprocesado hasta | Generacion hasta | Coincidencia siguiente token |
|---|---|---:|---:|---:|---:|
| LEAN | `DaisyRose-27B-ROCmFP4-LEAN-w3.gguf` | 15,3 GB | 760 tok/s | 80,0 tok/s | 94,3 % |
| FAST | `DaisyRose-27B-ROCmFP5-FAST-w3.gguf` | 17,4 GB | 601 tok/s | 72,0 tok/s | 96,4 % |
| COHERENT | `DaisyRose-27B-ROCmFP5-COHERENT-w3.gguf` | 18,4 GB | 578 tok/s | 63,0 tok/s | 97,1 % |
| Anterior | `DaisyRose-27B-MTP-Q4_0-ROCmFP4-FAST-imatrix.gguf` | 15,3 GB | no disponible | no disponible | 93,0 % |

| Prompt / generacion, tok/s | prosa 4K | codigo 4K | prosa 32K | codigo 32K |
|---|---:|---:|---:|---:|
| LEAN | 760 / 28,0 | 748 / 47,1 | 660 / 27,2 | 625 / 41,3 |
| FAST | 601 / 25,0 | 588 / 44,7 | 538 / 23,4 | 516 / 42,6 |
| COHERENT | 578 / 25,2 | 567 / 48,0 | 521 / 23,4 | 500 / 38,5 |

Otros datos reportados:
- Precision de tool calling: 96/96 llamadas correctas con LEAN y FAST, 93/96 con COHERENT.
- Perplejidad (archivo anterior, documento tecnico ingles de 11K tokens, contexto 4096): 5,31 frente a 5,24 del Q4_K_M estandar del mismo modelo.
- Velocidad en la version anterior de Super Roc (release 0.20.0): 574,8 tok/s de preprocesado, 24,81 tok/s de generacion, 40,5 tok/s en codigo.

No se han publicado resultados en benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria necesaria: 15,3 GB (LEAN), 17,4 GB (FAST) y 18,4 GB (COHERENT) para los pesos; a ello se suma el drafter DFlash2 en Q4_K_M, el `mmproj` BF16 y la cache KV segun la longitud de contexto configurada con `--context`.
- GPU recomendadas: Ryzen AI Max+ 395 (gfx1151, Strix Halo) es la plataforma medida; la model card indica una preview para RDNA 3 (gfx1100 a gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201).
- Compatibilidad con GPU de consumo: si, en equipos AMD con memoria unificada suficiente (128 GB en la configuracion medida); no se documenta soporte para NVIDIA en esta ficha.
- Motores de despliegue: Super Roc 0.28.1 o superior (requerido explicitamente), con servidor HTTP via `superroc serve`. El formato GGUF es generico, pero los tipos de tensor ROCmFP4/ROCmFP5 no los reconoce Hugging Face ni, presumiblemente, los motores GGUF convencionales.
- Latencia y throughput: los valores medidos arriba (hasta 80 tok/s de generacion en LEAN, 47,1 tok/s en codigo; 760 tok/s de preprocesado). Las cifras dependen del tipo de texto y de la potencia configurada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Formato / disponibilidad |
|---|---:|---|---|---|---|
| DaisyRose-27B-SuperRoc GGUF (LEAN/FAST/COHERENT) | 27,32 B | hasta 131.072 | 760 tok/s preprocesado, 80 tok/s generacion (Strix Halo) | Apache-2.0 | GGUF (ROCmFP4/ROCmFP5), Super Roc |
| RadixArk/DaisyRose-27B | 27,32 B | no disponible | reference en precision completa (no disponible cifras) | Apache-2.0 | safetensors, Hugging Face |
| Cuantizacion Q4_K_M estandar de DaisyRose-27B | 27,32 B | no disponible | perplejidad 5,24 (vs 5,31 en archivo anterior) | Apache-2.0 | GGUF estandar |
| Qwen/Qwen3.8-27B (base) | 27,32 B (inferido) | no disponible | no disponible | no disponible | safetensors |

## Limitaciones y advertencias

- Requiere el motor Super Roc 0.28.1 o posterior; los tipos de tensor ROCmFP4 y ROCmFP5 son propietarios y Hugging Face no los reconoce correctamente (la model card advierte que la etiqueta del Hub puede mostrar otro numero).
- Las cuantizaciones introducen perdida de fidelidad: la coincidencia de siguiente token frente al modelo original baja al 93-94 % en las variantes de menor tamano, con consiguiente riesgo de alucinacion en tareas sensibles.
- Las mediciones de velocidad son sobre Strix Halo con perfil "performance" (~140 W); con limites de potencia inferiores el rendimiento cae.
- Las pruebas de tool calling y fidelidad se realizaron sobre textos y tareas en ingles; no hay datos sobre otros idiomas.
- Soporte para otras GPUs AMD (RDNA 3, RDNA 3.5 y RDNA 4) es una preview, no una plataforma validada.
- El archivo `mmproj` de vision se obtiene de otro repositorio (kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF), lo que introduce una dependencia adicional.
- La licencia Apache-2.0 aplica al modelo base y a los pesos, pero el motor Super Roc y las herramientas de generacion de pesos tienen su propia licencia y terminos no detallados en la informacion disponible.
- La comparativa con modelos alternativos es limitada: no hay cifras publicadas de benchmarks academicos para este modelo ni para sus pares en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/DaisyRose-27B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2-GGUF
- `mmproj` de vision: https://huggingface.co/kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF
- Repositorio del motor Super Roc: https://github.com/kingjones30/superroc/releases/tag/v0.28.1
- Preview AMD: https://github.com/kingjones30/superroc/releases/tag/amd-
- Prompts de evaluacion Strix Benchmarks: https://github.com/JohannesBertens/strix-benchmarks
