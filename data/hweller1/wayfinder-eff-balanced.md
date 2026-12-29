# hweller1/wayfinder-eff-balanced

## Resumen
wayfinder-eff-balanced es un modelo especializado en busqueda de codigo para agentes de programacion, desarrollado por el usuario hweller1 sobre la base de Qwen/Qwen4-35B-A3B. Su funcion no es editar codigo, sino localizar y reportar los ficheros relevantes de un repositorio a partir de un brief de tarea de entre 120 y 185 palabras. Esta disenado para alimentar a un segundo modelo (un agente de codificacion que aplica los cambios), de modo que el coste total por tarea resuelta sea menor que usando modelos frontera como buscadores.

Se trata de un modelo de mezcla de expertos (MoE) con 56.823.261.843 parametros totales segun los metadatos del Hub y 35B en la nomenclatura del base (A3B sugiere 3B activos, dato no confirmado explicitamente). El autor entrenó mediante LoRA fusionado sobre Qwen4-35B-A3B y después 25 pasos de GRPO. El resultado mas destacado, aunque el propio autor advierte que no esta confirmado, es que la pipeline con estos pesos resolvio 134 de 176 tareas frente a 125 de GPT-6.1 Sol y 123 de Claude Sonnet 5.5, con un coste por tarea resuelta de 0,42 USD frente a 0,51 y 0,60 USD respectivamente.

La relevancia actual reside en la especializacion: en lugar de competir por capacidad general, el modelo reduce la ventana de tokens y turnos necesarios para encontrar ficheros, lo que abarata las pipelines agénticas de codigo. La licencia dual (apache-2.0-and-muse-model-license) y el soporte unicamente en ingles limitan su uso directo en segun que entornos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer; tag `qwen4_moe` |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | No disponible explicitamente; el sufijo A3B del base sugiere aproximadamente 3.000 millones |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `apache-2.0-and-muse-model-license` (licencia dual; ver LICENSE-MUSE-SPARK-OPEN.md) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Parte de Qwen4-35B-A3B, un modelo MoE de la familia Qwen4. Sobre el se aplico un ajuste supervisado con LoRA de rango 64, durante 2 epocas con tasa de aprendizaje 5e-5, sobre aproximadamente 1.350 transcripciones de busqueda generadas por Muse Spark Open, que cubren 340 tareas en 150 repositorios publicos. Solo se conservaron las transcripciones que encontraban todos los ficheros correctos con evidencia y en un numero razonable de turnos, lo que actua como filtro de calidad. Los LoRA se fusionaron en los pesos finales (tag `lora-merged`).

Tras el SFT se aplicaron 25 pasos de GRPO con 16 tareas por paso, 4 busquedas por tarea y tasa de aprendizaje 6e- (el valor queda truncado en la información disponible). El aprendizaje por refuerzo redujo el numero de tokens de busqueda un 29% manteniendo el recall y descendio la proporcion de ficheros correctos que el modelo habia abierto pero dejaba de reportar (de 19,2% a 11,8%); como contrapartida, aumento la proporcion de ficheros reportados que nunca habia leido (de 4,8% a 11,8%). El autor indica que una repeticion del entrenamiento rindio peor (121 tareas resueltas frente a 134), por lo que la mejora sobre modelos frontera debe leerse como no confirmada.

## Capacidades
- Localizacion de ficheros relevante en un repositorio a partir de un brief de tarea en ingles de 120 a 185 palabras.
- Uso de herramientas (tag `tool-use`) para explorar el repositorio y reportar una lista de ficheros.
- Razonamiento multi-paso: el benchmark de busqueda registra una media de 6,4 turnos por busqueda.
- Comportamiento agéntico y de subagente (tags `agentic` y `subagent`): esta disenado para operar como buscador subordinado de un agente de codificacion.
- Capacidad de vision segun el tag `image-text-to-text` de la pipeline, aunque no se documenta ninguna capacidad multimodal en la model card.
- No edita codigo: su salida es la lista de ficheros con evidencia.
- Rendimiento con modulo de cascada: combinacion de su lista con resultados de busqueda por indice y reordenacion posterior (recall 0,803 con cascada frente a 0,789 sin cascada).

## Casos de uso
- Agentes de codificacion en produccion: integrado como subagente buscador de un agente principal (por ejemplo Claude Opus 5.5), recibe el brief y devuelve los ficheros a editar; en las pruebas del autor la pipeline resolvio el 76% de 88 tareas con 0,020 USD de coste de busqueda por tarea y 141k tokens de busqueda.
- Reduccion de costes en pipelines CI/CD conectadas a repositorios: al necesitar unos 139k tokens y 6,4 turnos por busqueda, se abaratan las ejecuciones automaticas frente a un modelo general (679k tokens y 29,3 turnos en Agents-A1-35B).
- Revision de cambios guiada por issue o pull request: dado un brief corto del cambio deseado, devuelve los ficheros que la implementacion real toca, util como paso previo a la generacion de parches.
- Navegacion de repositorios grandes para desarrolladores: el modelo explora el arbol de ficheros con herramientas y evita la lectura completa del repositorio en el contexto del agente principal.
- Combinacion con busqueda por indice (cascada): util como recuperador semantico complementario a un indice lexico, mejorando el recall agregado (0,789 a 0,803).
- Evaluacion interna de agentes de codigo: sirve como referencia para medir recall de localizacion, tokens por busqueda y coste por tarea resuelta en tareas retenidas.

## Benchmarks y rendimiento

### Rendimiento de agente de codificacion, 88 tareas (cada pipeline ejecutada 176 veces)

| Pipeline de busqueda | Resueltas | Coste por tarea resuelta | Coste de busqueda por tarea | Tokens de busqueda |
|---|---|---|---|---|
| wayfinder-eff-balanced + cascada | 134 (76%) | 0,42 USD | 0,020 USD | 141k |
| Repeticion del entrenamiento + cascada | 121 (69%) | 0,48 USD | 0,023 USD | 166k |
| GPT-6.1 Sol + cascada | 125 (71%) | 0,51 USD | 0,064 USD | 52k |
| Claude Sonnet 5.5 + cascada | 123 (70%) | 0,60 USD | 0,127 USD | 89k |
| GPT-6.1 Sol | 121 (69%) | 0,53 USD | 0,064 USD | 52k |
| Claude Sonnet 5.5 | 121 (69%) | 0,60 USD | 0,127 USD | 89k |
| Punto de partida supervisado + cascada | 115 (65%) | 0,51 USD | 0,030 USD | 228k |

### Localizacion de ficheros, 200 tareas retenidas (sin agente de codificacion)

| Modelo de busqueda | Recall | Recall con cascada | Tokens de busqueda | Turnos |
|---|---|---|---|---|
| GPT-6.1 Sol | 0,833 | 0,815 | 85k | 6,4 |
| Claude Sonnet 5.5 | 0,818 | 0,830 | 123k | 7,2 |
| wayfinder-eff-balanced | 0,789 | 0,803 | 139k | 6,4 |
| Punto de partida supervisado | 0,778 | 0,804 | 196k | 8,2 |
| Agents-A1-35B | 0,702 | 0,783 | 679k | 29,3 |

### Across Wayfinder models (200 tareas retenidas, mismo scorer)

| Modelo de busqueda | Base | Recall, lista propia | Recall con cascada | Tokens por busqueda | Turnos por busqueda |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B, sin ajuste | Qwen3.6 | 0,706 | 0,801 | 340k | 13,9 |
| wayfinder-qwen (copia reentrenada) | Qwen3.6 | 0,758 | 0,796 | 213k | 7,9 |
| wayfinder-qwen-eff | Qwen3.6 | 0,762 | 0,793 | 106k | 5,3 |
| wayfinder-eff-balanced | Qwen4 | 0,786 | 0,803 | 139k | 6,4 |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. Con 56.823.261.843 parametros totales y un repo de 113,7 GB en safetensors, la carga en precision nativa requiere del orden de 100 GB de memoria; no hay tablas de cuantizacion publicadas.
- GPU recomendadas: no disponibles en la información; por tamano del checkpoint se requiere hardware de clase centro de datos (multi-GPU tipo H100/A100 o superior). No es una recomendacion confirmada.
- GPU de consumo: con los datos disponibles no cabe en consumer GPU (RTX 4090, 24 GB) en precision nativa; ninguna cuantizacion documentada permite afirmar lo contrario.
- Opciones de despliegue: la libreria es `transformers` y el modelo es compatible con endpoints (`endpoints_compatible`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles a nivel de inferencia individual. Como proxy de coste, el autor indica 0,020 USD por tarea de busqueda con batch grande y 0,060 USD por tarea con batch pequeno (0,47 USD por tarea resuelta), con 141k tokens de busqueda por tarea en el pipeline de agente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recall (lista propia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wayfinder-eff-balanced | 56.823.261.843 (MoE) | No disponible | 0,789 | apache-2.0 + Muse Model License | Hugging Face, 190 descargas |
| wayfinder-qwen-eff | No disponible | No disponible | 0,762 | No disponible | Hugging Face (familia Wayfinder) |
| Agents-A1-35B | 35B | No disponible | 0,702 | No disponible | No disponible |
| GPT-6.1 Sol | No disponible | No disponible | 0,833 | Propietaria | API comercial |
| Claude Sonnet 5.5 | No disponible | No disponible | 0,818 | Propietaria | API comercial |

En recall puro el modelo queda por detras de GPT-6.1 Sol y Claude Sonnet 5.5, pero la comparacion relevante es de pipeline completa: con cascada alcanza 134 tareas resueltas y un coste de 0,42 USD por tarea resuelta frente a 0,51 USD de Sol y 0,60 USD de Sonnet. La ventaja procede principalmente del coste de busqueda mas bajo, ya que el coste del coder por tarea resuelta difiere solo entre un 5% y un 9% frente a los modelos frontera, dentro del ruido.

## Limitaciones y advertencias
- Solo ingles: el campo `language` indica `en`, por lo que los briefs en castellano no estan soportados de forma declarada.
- No edita codigo: su utilidad depende de un agente de codificacion separado; no es un modelo autonomo de programacion.
- El propio autor califica la mejora en tareas resueltas como no confirmada: una repeticion del entrenamiento resolvio 121 tareas (frente a 134) y quedo al nivel de Sol y Sonnet.
- Con cascada aplicada a los modelos frontera, la ventaja sobre Sol es de 5,1 puntos (intervalo 95% de 0,0 a +10,8), calificada como borderline; sobre Sonnet es de 6,2 puntos (+1,1 a +11,9).
- El coste de busqueda asume un batch grande; en batch pequeno sube a 0,060 USD por tarea y 0,47 USD por tarea resuelta, y la ventaja de coste sobre Sol + cascada deja de ser significativa (7% menor, intervalo de -16% a +3%).
- Alucinacion en el informe de ficheros: tras el RL, el modelo reporta mas ficheros que nunca ha abierto (11,8% de las busquedas frente a 4,8% antes), aunque deja de descartar ficheros correctos que si habia abierto (baja de 19,2% a 11,8%).
- Restricciones de licencia: es una licencia dual (apache-2.0 y Muse Spark Open); deben revisarse los terminos de uso comercial en LICENSE-MUSE-SPARK-OPEN.md antes de desplegar.
- No hay datos publicados sobre longitud de contexto, cuantizaciones, sesgos o requisitos de hardware; cualquier decision de despliegue en produccion requiere esa verificacion previa.
- 0 likes y 190 descargas en el Hub a fecha de la ficha indican un modelo muy reciente (creado el 26 de diciembre de 2026) y escasamente validado por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/hweller1/wayfinder-eff-balanced
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Muse Spark Open: https://huggingface.co/hweller1/wayfinder-eff-balanced/blob/main/LICENSE-MUSE-SPARK-OPEN.md
