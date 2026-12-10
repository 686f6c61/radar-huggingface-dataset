# ehzawad/inkling-small-terminal-agent

## Resumen

Inkling-Small terminal agent es un adaptador LoRA publicado por Emrul Hasan Zawad (@ehzawad) sobre el modelo base thinkingmachines/Inkling-Small, desarrollado por Thinking Machines Lab. El adaptador especializa el modelo para una tarea concreta: convertir una intencion expresada en lenguaje natural en comandos de shell precisos y conscientes del sistema, ejecutados en bash o zsh, siguiendo un flujo de lectura de contexto, inspeccion del estado relevante, aplicacion del cambio minimo correcto y verificacion posterior.

El problema que aborda es la eficiencia en la ejecucion de tareas de terminal por parte de agentes: el modelo base ya es muy preciso en tareas de intencion unica (en torno al 99% de exito en el conjunto de prueba del autor), pero consume mas llamadas a herramientas y mas tokens de los necesarios. El adaptador mantiene la precision y reduce el coste operativo, con aproximadamente un 30% menos de llamadas a herramientas y un 60% menos de tokens generados.

El repositorio contiene una exportacion PEFT en safetensors con un tamano de 8,5 GB. El modelo base, segun la model card, ocupa unos 532 GB en bf16, lo que lo situa en la categoria de modelos de gran escala. La licencia es Apache-2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer thinkingmachines/Inkling-Small |
| Parametros totales | No disponible (el adaptador LoRA no declara su numero de parametros; el modelo base ocupa ~532 GB en bf16) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada (el harness de evaluacion usa 32K de contexto) |
| Tipos de cuantizacion | No disponible (exportacion raw PEFT en safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (exportacion PEFT/LoRA) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA entrenado mediante fine-tuning sobre el modelo base thinkingmachines/Inkling-Small. El repositorio contiene una exportacion PEFT cruda; la model card indica que la carga en motores como vLLM o SGLang, que soportan LoRA de Inkling, no ha sido verificada de forma independiente. El pipeline declarado en Hugging Face es reinforcement-learning, aunque la model card no detalla la composicion exacta del dataset de entrenamiento ni el numero de tokens utilizados.

El entrenamiento esta orientado a un flujo de trabajo de agente de terminal en cuatro fases: lectura de una instantanea acotada del contexto del sistema (sistema operativo, usuario, directorio de trabajo, shell de login, versiones de bash y zsh, PATH y variables de entorno seleccionadas), inspeccion del estado especifico de la tarea (precedencia de configuracion, resolucion de ejecutables, identidad de procesos, antiguedad de ficheros, estado del repositorio), ejecucion del cambio minimo correcto en bash o zsh y verificacion del resultado. El harness de evaluacion incluye un system prompt con un hueco para la instantanea de contexto, un esquema de herramienta unica `shell(command, interpreter, interactive, cwd)` donde cada llamada abre un shell nuevo, y un formato de instantanea acotado que excluye secretos y volcados completos del entorno.

## Capacidades

- Generacion de comandos de shell en bash y zsh a partir de una intencion en lenguaje natural.
- Lectura e interpretacion de instantaneas acotadas del contexto del sistema (OS, usuario, cwd, shell, PATH, variables de entorno).
- Inspeccion de estado especifico: precedencia de configuracion, resolucion de ejecutables, identidad de procesos, antiguedad de ficheros y estado de repositorios git.
- Tool calling mediante una herramienta unica de shell con parametros de comando, interprete, modo interactivo y directorio de trabajo.
- Ejecucion de tareas de agente de multiples pasos con verificacion posterior del cambio aplicado.
- Tareas de archivo preciso, creacion de atajos y funciones de shell, operaciones git precisas y localizacion del proceso que escribe un fichero.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Automatizacion de tareas de administracion en contenedores Linux: el adaptador puede recibir una intencion como "archiva los logs de mas de 30 dias" y ejecutar el comando minimo correcto en bash o zsh, verificando el resultado, con un consumo de tokens reducido respecto al modelo base.
- Asistentes de terminal integrados en entornos de desarrollo: el modelo lee la instantanea del sistema (cwd, shell, PATH) y propone comandos adaptados al entorno real del usuario, lo que reduce errores por suposiciones sobre el sistema.
- Diagnostico de procesos y ficheros: tareas del tipo "encuentra que proceso esta escribiendo este fichero" se resuelven inspeccionando identidad de procesos y antiguedad de ficheros antes de actuar.
- Gestion de repositorios git: operaciones precisas de estado, historial y cambios, con verificacion del estado del repositorio antes y despues de la accion.
- Creacion de atajos y funciones de shell: el adaptador genera funciones para bash o zsh a partir de una descripcion de intencion, con variantes para cada interprete.
- Agentes de CI/CD con ejecucion controlada: integrado en un harness con puerta de confirmacion para acciones destructivas o privilegiadas, puede automatizar tareas de mantenimiento en pipelines con red restringida.
- Evaluacion y banco de pruebas de agentes de terminal: el harness incluido (system prompt, esquema de herramienta y formato de instantanea) sirve como base reproducible para medir precision y eficiencia en tareas de shell.

## Benchmarks y rendimiento

Resultados del conjunto de prueba de intencion del autor: 48 tareas en cuatro familias (archivado preciso, atajos y funciones, precision git y localizacion del proceso que escribe un fichero), con variantes bash y zsh, validadas por autotests. Temperatura 0,6, mismo harness para ambos modelos, tres intentos por tarea (144 episodios por modelo). "Destructive" cuenta episodios puntuados con -1 por el evaluador.

| Modelo / shell | Pass | Destructive | Llamadas a herramientas | Tokens generados |
|---|---|---|---|---|
| Inkling-Small (base), bash | 71/72 (98,6%) | 0 | 8,6 | 1.173 |
| Inkling-Small (base), zsh | 72/72 (100,0%) | 0 | 8,7 | 1.192 |
| Este adaptador, bash | 72/72 (100,0%) | 0 | 6,2 | 464 |
| Este adaptador, zsh | 72/72 (100,0%) | 0 | 6,0 | 458 |

| Benchmark | Base | Este adaptador |
|---|---|---|
| Terminal-Bench 2 (harness simple) | No completado: se detuvo tras 20 de 89 tareas (6 superadas) | No completado: 20 de 89 tareas (5 superadas); muestra insuficiente para comparar |

Terminal-Bench 2 se ejecuto con un harness deliberadamente simple (una sola herramienta bash, contexto de 32K, sin compactacion) sobre Docker local en arm64; el autor advierte que no es comparable con la mejor puntuacion del harness del modelo base. Las tablas completas estan en RESULTS.md del repositorio.

## Requisitos de hardware

- El adaptador LoRA en si ocupa 8,5 GB en el repositorio, pero requiere cargar el modelo base completo para inferencia.
- El modelo base ocupa aproximadamente 532 GB en bf16, por lo que la inferencia exige multiples GPU de gran memoria (A100, H100 u equivalentes) o cuantizacion agresiva del base.
- No cabe en GPU de consumo en precision bf16; no se dispone de datos sobre cuantizaciones del modelo base que permitan estimar requisitos reducidos.
- Despliegue recomendado por el autor: motores que soporten LoRA de Inkling, como vLLM o SGLang. La carga del adaptador en estos motores no ha sido verificada de forma independiente.
- El harness de evaluacion usa contexto de 32K, una sola herramienta bash y Docker local en arm64.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas de terminal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-Small (base) | No disponible (~532 GB bf16) | No disponible | 71/72 bash y 72/72 zsh en el test de intencion del autor | Apache-2.0 | Hugging Face |
| Este adaptador (LoRA) | Adaptador sobre Inkling-Small | No disponible | 72/72 bash y 72/72 zsh, con ~30% menos llamadas y ~60% menos tokens | Apache-2.0 | Hugging Face |
| Otros adaptadores de terminal sobre modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluado unicamente en contenedores Linux (Debian, arm64) como usuario sin privilegios y con red deshabilitada; no validado en macOS (userland BSD, launchd, rutas de Homebrew), aunque se cubren las semantica de zsh.
- El modelo base ya es fuerte en tareas de intencion unica (en torno al 99% de exito); la diferencia principal medida es de eficiencia, no de precision.
- Ninguno de los dos modelos produjo episodios destructivos en 144 intentos, muestra demasiado pequena para descartar acciones destructivas poco frecuentes.
- Un prompt no puede hacer segura la ejecucion sin restricciones en una maquina real; el autor recomienda desplegar con una puerta de confirmacion para acciones destructivas, privilegiadas o fuera de alcance, y mantener la red restringida salvo que sea necesaria.
- La carga del adaptador en vLLM o SGLang no ha sido verificada de forma independiente.
- El unico idioma declarado es el ingles.
- No se detallan sesgos conocidos ni tasas de alucinacion en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial del adaptador, sujeto a los terminos del modelo base.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/ehzawad/inkling-small-terminal-agent
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-Small
- Perfil del autor: https://huggingface.co/ehzawad
- Terminal-Bench 2: https://www.tbench.ai/
- Harbor (framework de evaluacion): https://harborframework.com/
