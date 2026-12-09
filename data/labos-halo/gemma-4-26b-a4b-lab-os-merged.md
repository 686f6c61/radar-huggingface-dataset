# labos-halo/gemma-4-26b-a4b-lab-os-merged

## Resumen

Lab OS Gemma es un ajuste fino por LoRA del modelo instruction-tuned Gemma 4 26B-A4B de Google, desarrollado por el equipo labos-halo para la competicion White Circle Halo (pista ft-gemma). El modelo esta especializado en operar un laboratorio simulado: lee el estado de instrumentos, comprueba limites operativos, actua mediante llamadas a herramientas (tool calls) y verifica las lecturas de retorno (readbacks). El repositorio contiene el checkpoint fusionado en BF16, con el adaptador LoRA integrado en los pesos base.

El modelo resuelve el problema de la automatizacion de instrumentacion cientifica en entornos simulados, un dominio donde los modelos generalistas rinden muy por debajo de lo necesario. Segun la model card, el ajuste eleva la puntuacion media de seis suites simuladas de 0,0147 (Gemma base) a 0,6559, una diferencia de +0,6412 medida en una ejecucion emparejada de tres semillas. Se trata de una medicion del equipo, no de una puntuacion de juez externo.

La relevancia actual reside en su enfoque: demuestra que un ajuste fino relativamente corto (50 actualizaciones sobre una mezcla de 400 filas) puede transformar el comportamiento de un modelo MoE de 25.800 millones de parametros totales en tareas de control instrumental con tool calling. No obstante, todas las capacidades estan validadas exclusivamente sobre instrumentos simulados, sin hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Gemma 4 26B-A4B) |
| Parametros totales | 25.805.936.206 (25,8 mil millones) |
| Parametros activos | 4 mil millones (aproximado segun el sufijo A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 26B-A4B instruction-tuned: un transformer con mezcla de expertos (MoE) de 25,8 mil millones de parametros totales y aproximadamente 4 mil millones activos por token. Sobre esta base se aplico un ajuste fino por LoRA que se fusiono posteriormente en los pesos, dando lugar al checkpoint BF16 publicado.

El entrenamiento continuo desde el checkpoint F3ePot u100 durante 50 actualizaciones sobre una mezcla compartida de 400 filas (TRAIN mix 9e13c77b). El prefijo del checkpoint registra 124 exposiciones objetivo y 276 exposiciones de replay, e incluye la suite CSTR pero ninguna fila de Manual2Driver. Todas las filas de entrenamiento son episodios de laboratorio simulados generados por profesores programados y por un adaptador anterior del modelo base; no se utilizaron datos de instrumentos reales. La linaje completo es W-PP-4000, R6d-B step 100, F3 u300, F3r u80, F3e u100, F3ePot u100 y finalmente f3w2rftr6 u50. El adaptador LoRA independiente ocupa 974.663.680 bytes.

## Capacidades

- Control de instrumentacion simulada: lectura de estado, comprobacion de limites y verificacion de readbacks en suites de HPLC, PPMS, potenciostato, CSTR y ScreenCheck.
- Tool calling / function calling para actuar sobre el entorno simulado.
- Razonamiento multi-paso orientado a agentes: planificacion de acciones, ejecucion y validacion del resultado.
- Generacion de texto conversacional en ingles.
- Capacidad multimodal image-text-to-text heredada del modelo base (segun los tags del repositorio).
- No resuelve la suite Manual2Driver: puntuacion de 0 tanto en el modelo base como en el ajustado, en todas las ejecuciones registradas.

## Casos de uso

- Automatizacion de cromatografia liquida (HPLC) en simulacion: el modelo alcanza 0,9484 en esta suite, por lo que es adecuado para prototipar flujos de control de gradientes, presiones y verificacion de lecturas antes de trasladar la logica a un sistema real.
- Control de potenciostatos en entornos de laboratorio simulado: con 0,6624 en la suite correspondiente, sirve para disenar secuencias de voltametria y comprobacion de limites de corriente en un banco de pruebas.
- Operacion de reactores CSTR simulados: su puntuacion de 0,8367 lo hace util para entrenar y validar politicas de control de temperatura, caudal y concentracion en un simulador antes de desplegar en planta.
- Verificacion de pantallas y parametros (ScreenCheck): con 0,9167, puede integrarse en pipelines de validacion que comprueban que los valores mostrados por un instrumento coinciden con los esperados.
- Investigacion en agentes con tool calling: sirve como caso de estudio de ajuste fino por LoRA para dotar a un MoE de comportamiento agentico verificable en dominios acotados.
- Generacion de datos sinteticos de episodios de laboratorio: el modelo puede producir trayectorias de interaccion instrumento-agente para aumentar datasets de entrenamiento en simulacion.
- Prototipado de asistentes de laboratorio en ingles: util para equipos que necesitan un agente conversacional que consulte estado de instrumentos y proponga acciones dentro de un sandbox.

## Benchmarks y rendimiento

Resultados de la ejecucion emparejada de tres semillas (`20261209T111352Z-42f36f3f`), con decodificacion greedy, cuatro casos por suite y ocho workers. Puntuaciones de 0 a 1:

| Suite | Gemma base | f3w2rftr6 u50 | Diferencia |
|---|---:|---:|---:|
| HPLC | 0,0801 | 0,9484 | +0,8683 |
| PPMS | 0,0080 | 0,5709 | +0,5629 |
| Potentiostat | 0 | 0,6624 | +0,6624 |
| CSTR | 0 | 0,8367 | +0,8367 |
| Manual2Driver | 0 | 0 | 0,0000 |
| ScreenCheck | 0 | 0,9167 | +0,9167 |
| Media equiponderada | 0,014690 | 0,655857 | +0,641167 |

Medias por semilla en la ejecucion fresca:

| Semilla | Gemma base | f3w2rftr6 u50 |
|---|---:|---:|
| 1 | 0,020044 | 0,670352 |
| 2 | 0,010977 | 0,671465 |
| 3 | 0,013050 | 0,625753 |

Tiempos de pared de la ejecucion fresca: 677,0 s para el modelo base y 485,2 s para el ajustado. Existe ademas una criba suplementaria del equipo (COMPASS, n=4) sobre casos de entrenamiento simulados, con media de 0,67273, no emparejada con el modelo base. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 52 GB solo para pesos, mas memoria para KV cache y overhead; se recomienda un minimo de 80 GB.
- En cuantizacion de 8 bits: alrededor de 26 GB de pesos, viable en una A100 de 40 GB o H100.
- En cuantizacion de 4 bits: alrededor de 13-15 GB de pesos, podria caber en GPUs de consumo como RTX 4090 (24 GB) o RTX 3090 (24 GB), con margen limitado para contexto.
- GPU recomendadas: A100 80 GB, H100 80 GB para BF16; A100 40 GB o L40S para 8 bits.
- Opciones de despliegue: el autor documenta evaluacion con vLLM (variable `VLLM_MODEL`); al ser un checkpoint transformers con safetensors, tambien es compatible con TGI y, tras conversion, con llama.cpp u Ollama.
- Latencia y throughput: no disponibles de forma desagregada; el unico dato es el tiempo total de pared de la evaluacion (485,2 s para el modelo ajustado frente a 677,0 s del base en el mismo harness).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| labos-halo/gemma-4-26b-a4b-lab-os-merged | 25,8 mil M (4 mil M activos) | no disponible | Control instrumental simulado (LoRA fusionado) | apache-2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it | 25,8 mil M (4 mil M activos) | no disponible | Proposito general instruction-tuned | licencia Gemma 4 | Hugging Face |
| labos-halo/gemma-4-26b-a4b-lab-os-lora | 25,8 mil M base + adaptador | no disponible | Mismo ajuste, solo adaptador LoRA | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks estandar que permitan comparar con modelos de la misma categoria en tareas generales; la unica comparacion publicada es contra el modelo base en las seis suites simuladas.

## Limitaciones y advertencias

- Todas las evaluaciones se realizaron sobre instrumentos simulados; un resultado alto no garantiza transferencia a hardware real.
- La suite Manual2Driver no se resuelve: puntuacion de 0 en todas las ejecuciones, tanto en el modelo base como en el ajustado.
- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta validado.
- Riesgo de alucinacion en la interpretacion de estados de instrumento no cubiertos por el entrenamiento, dado el dominio estrecho de las 400 filas de entrenamiento.
- La puntuacion principal es una medicion del equipo, no una evaluacion de juez independiente; la criba COMPASS no esta emparejada con el modelo base.
- La procedencia del checkpoint Pot c191 conserva una advertencia (WARN) heredada segun la model card.
- El adaptador LoRA solo debe usarse con la revision exacta del modelo base `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`.
- La licencia apache-2.0 se declara junto con un enlace a la licencia de Gemma 4 de Google; conviene revisar las condiciones de uso comercial del modelo base antes de un despliegue en produccion.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que limita la evidencia de uso comunitario.

## Enlaces

- Hugging Face (checkpoint fusionado): https://huggingface.co/labos-halo/gemma-4-26b-a4b-lab-os-merged
- Adaptador LoRA: https://huggingface.co/labos-halo/gemma-4-26b-a4b-lab-os-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio Halo: https://github.com/whitecircle/halo
- Pagina del proyecto: https://labos-halo-lab-os.static.hf.space/
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
