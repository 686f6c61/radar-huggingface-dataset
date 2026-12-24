# Freddiex/wintermute-v1

## Resumen

Wintermute v1 es un arnés de agente neuronal experimental publicado por el usuario Freddiex y construido sobre los pesos base del Spotlight VM de Percepta AI. La propuesta separa tres responsabilidades: un modelo de lenguaje externo (configurado vía OpenRouter, con DeepSeek V4.1 Flash en el piloto en vivo y `qwen/qwen3-coder` como respaldo) decide cómo resolver la tarea del usuario, mientras un pequeño transformer Spotlight construido ejecuta las continuaciones de control del arnés y las rutinas de herramientas, y servicios nativos del sistema realizan los efectos físicos (operaciones reales de ficheros, procesos Python y Bash).

El interés del proyecto es de investigación: evalúa si un arnés neuronal puede sustituir a un arnés de software convencional en trabajo multi-paso y mide el coste de ejecución de esa sustitución. El autor delimita explícitamente el alcance: la versión 0 demuestra viabilidad en un panel de desarrollo seleccionado, no equivalencia general ni superioridad en resolución de tareas. Los experimentos de coeficientes de la v1 reportan reducciones del 11,90 % en tokens de ejecución neuronal y del 12,17 % en tiempo medio de ejecución neuronal en una prueba de Fibonacci.

La relevancia práctica es limitada para producción y alta para investigación: el repositorio publica código, pesos y un binario Linux x86-64 congelado, pero no incluye los pesos del modelo trabajador externo, no funciona en macOS ni Windows y no constituye un sandbox para Python o Bash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Spotlight construido sobre Spotlight VM (Percepta AI); arnes neuronal con modelo trabajador externo desacoplado |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (etiqueta del repositorio); el paquete de release incluye un binario Linux x86-64 precompilado |

Otros datos de ficha: ID `Freddiex/wintermute-v1`, modelo base `percepta-ai/spotlight-vm`, 0 descargas, 0 likes, pipeline no disponible, tamano del repositorio 0.0 GB, creado el 12 de noviembre de 2026 y actualizado el 14 de diciembre de 2026.

## Arquitectura y entrenamiento

Wintermute no es un modelo de lenguaje generativo al uso, sino un arnes: el razonamiento de la tarea lo aporta un LLM externo servido por OpenRouter, y los pesos locales de Spotlight VM ejecutan las continuaciones del arnes y las rutinas de herramientas mediante un programa invitado de agente, una tabla de busqueda de programa fijo construida, integracion con el host y una politica de ciclo de vida. La memoria y los mecanismos de Spotlight VM, asi como componentes del compilador de Transformer VM, provienen de Percepta AI; el autor anade el programa invitado, la integracion con el sistema operativo, la CLI y la evaluacion comparativa.

No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. El proyecto se presenta como investigacion sobre "neural execution": un arnes neuronal que coordina terminal, reparacion de repositorios y flujos cientificos, con servicios nativos ejecutando los efectos fisicos. La parte experimental v1 consiste en ediciones de coeficientes post-construccion y controles de compilador que redujeron el numero de tokens de ejecucion neuronal un 11,90 % y el tiempo medio de ejecucion neuronal un 12,17 %; las transformaciones equivalentes de IR de compilador recuperaron el mismo programa de instrucciones y los mismos recuentos de pasos en la prueba realizada. Esas optimizaciones no estan aplicadas al binario distribuido.

## Capacidades

- Generacion de texto y razonamiento: no en el modelo local, sino delegado en el LLM trabajador externo configurable por el usuario.
- Ejecucion de codigo de control de arnes: continuaciones de control y procedimientos de herramientas ejecutados por el transformer Spotlight.
- Efectos reales en el host: operaciones de ficheros, procesos Python y procesos Bash reales, ejecutados con los permisos del usuario del proceso.
- Tool calling y function calling: implicitos en el diseno del arnes, que propone acciones desde el modelo externo y las ejecuta en local.
- Razonamiento multi-paso y agentes: si, es el objetivo central del proyecto (flujos de terminal, reparacion de repositorio y flujos cientificos).
- Modo interactivo de chat: el binario arranca en chat si se lanza sin tarea, con comandos `/help`, `/status` y `/exit` y cancelacion cooperativa con Ctrl-C.
- Autenticacion local: subcomando `auth set` que lee la clave sin eco y la guarda en un fichero de credenciales solo accesible por el propietario; la variable `OPENROUTER_API_KEY` tiene prioridad.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Vision, audio, modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Reparacion automatizada de repositorios: el arnes coordina acciones propuestas por el modelo trabajador, ejecuta comandos en el repositorio real y puede encadenar pasos de diagnostico, edicion y verificacion. Es adecuado porque los efectos fisicos se realizan mediante servicios nativos y no mediante simulado.
- Orquestacion de terminal en entornos de desarrollo: la CLI puede lanzarse con una instruccion y ejecutar programas Python y Bash reales, lo que permite automatizar tareas como la generacion y ejecucion de un programa de Fibonacci, caso que aparece en el quickstart.
- Experimentacion en investigacion sobre arneses neuronales: sirve de banco de pruebas para medir coste de ejecucion neuronal frente a arneses de software, con metricas de tokens y tiempo medio de ejecucion neuronal.
- Reproduccion de resultados de edicion de coeficientes: los experimentos v1 de reescritura post-construccion y control de compilador se pueden reproducir para verificar que las transformaciones de IR recuperan el mismo programa de instrucciones y recuentos de paso.
- Flujos cientificos con pasos de shell: el piloto en vivo citado incluye flujos cientificos donde el arnes coordina comandos y procesos locales; es adecuado en entornos controlados con datos no sensibles.
- Evaluacion con el adaptador Astra: los resultados de benchmarks se grabaron con configuraciones fijadas de OpenAI Responses; sirven para comparar configuraciones, teniendo en cuenta que esos ejecutables y entornos no estan incluidos en el paquete.
- Integracion como componente de un pipeline de agentes: el reparto entre LLM externo y arnes local permite cambiar el trabajador (DeepSeek V4.1 Flash, `qwen/qwen3-coder`) sin tocar la logica de ejecucion local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un adaptador de benchmark Astra con configuraciones registradas mediante OpenAI Responses, pero no incluye cifras de MMLU, HumanEval, GSM8K ni similares. Las unicas metricas cuantitativas aportadas son las del experimento de edicion de coeficientes: reduccion del 11,90 % en tokens de ejecucion neuronal y del 12,17 % en tiempo medio de ejecucion neuronal, con recuperacion del mismo programa de instrucciones y recuentos de pasos mediante transformaciones equivalentes de IR de compilador.

## Requisitos de hardware

- VRAM estimada: no disponible; no se publica el tamano de los pesos del transformer Spotlight ni su cuantizacion.
- GPU recomendadas: no disponibles. El proyecto no documenta requisitos de aceleracion; el binario distribuido es Linux x86-64 y depende de glibc, libcurl/TLS, Python 3 y Bash.
- Ejecucion en GPU de consumo: no disponible en la informacion proporcionada.
- Despliegue: binario empaquetado `wintermute-linux-x86_64` extraido de `binaries/wintermute-linux-x86_64.tar.gz`; descarga con la CLI `hf`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Modelo trabajador: se sirve remotamente via OpenRouter, por lo que su inferencia no consume VRAM local; los pesos del trabajador no estan en el repositorio.
- Latencia y throughput: solo se informa de una reduccion relativa del 12,17 % en tiempo medio de ejecucion neuronal en un experimento concreto. El autor advierte que las medias de tiempo transcurrido en vivo no aislaron la sobrecarga neuronal porque las trayectorias del trabajador difieren; las mediciones de coste se hicieron con replay controlado.
- Portabilidad: no es un ejecutable estatico ni multiplataforma; no se documenta soporte para macOS ni Windows.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria (arneses neuronales de ejecucion); el unico punto de referencia citado es el propio Spotlight VM de Percepta AI, que aporta los pesos base y el mecanismo de memoria, y sobre el que Wintermute anade el programa invitado, la integracion con el host y la evaluacion comparativa.

## Limitaciones y advertencias

- Alcance de investigacion: la v0 demuestra viabilidad en un panel de desarrollo seleccionado y no establece equivalencia general ni capacidad superior de resolucion de tareas frente a un arnes de software convencional.
- Coste: las mediciones controladas indican una sobrecarga neuronal sustancial; las comparaciones de tiempo en vivo no aislaron ese coste.
- Seguridad: los comandos del host se ejecutan con los permisos del usuario del proceso y las restricciones de espacio de trabajo sobre las herramientas de ficheros no constituyen un sandbox para Python o Bash. Se recomienda contenedor desechable o entorno aislado para tareas no confiables.
- Dependencia externa obligatoria: el paquete distribuido esta orientado a OpenRouter; `WINTERMUTE_API=openai` no es una instruccion soportada en esta CLI, aunque la rama de desarrollo local si admita OpenAI directo. La disponibilidad de modelos y proveedores depende de OpenRouter.
- Pesos del trabajador no incluidos: el repositorio no contiene los pesos del LLM trabajador y requiere una clave de API configurada localmente.
- Idoneidad de versiones: el binario es la release v0 congelada; el adaptador Astra y las optimizaciones v1 no son mejoras del ejecutable incluido. Las interfaces de aprendizaje y latente compartido son investigacion futura y no capacidades de la release.
- Idiomas: solo ingles.
- Datos tecnicos incompletos: no se publican parametros, contexto, cuantizaciones ni requisitos de VRAM, lo que impide planificar despliegues en produccion.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- Licencia: Apache 2.0, permisiva y apta para uso comercial, pero la responsabilidad sobre el cumplimiento de los terminos de los proveedores externos y sobre los efectos de los comandos ejecutados recae en quien despliega.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Freddiex/wintermute-v1
- Hub de investigacion: https://huggingface.co/Freddiex/wintermute
- Wintermute v2: https://huggingface.co/Freddiex/wintermute-v2
- Wintermute v2.5 (implementacion Rust, quick start recomendado): https://huggingface.co/Freddiex/wintermute-v2#quick-start
- Wintermute v3: https://huggingface.co/Freddiex/wintermute-v3
- Neuromancer: https://huggingface.co/Freddiex/neuromancer
- Modelo base Spotlight VM: https://huggingface.co/percepta-ai/spotlight-vm
- Blog de Percepta AI sobre Spotlight Memory: https://percepta.ai/blog/spotlight-memory
- Blog de Percepta AI "Can LLMs grow their own capabilities?": https://percepta.ai/blog/can-llms-grow-their-own-capabilities
