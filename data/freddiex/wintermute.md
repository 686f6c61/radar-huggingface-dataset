# Freddiex/wintermute

## Resumen

Wintermute es un proyecto de investigación de Freddiex que explora si una red neuronal pequeña puede ejecutar el bucle de control de un agente que usa herramientas. A diferencia de un modelo de lenguaje convencional, Wintermute no genera texto: actúa como controlador neural que mantiene el estado de la conversación, coordina las herramientas disponibles (`read`, `grep`, `edit`, `write`, `execute`) y devuelve sus resultados al modelo de lenguaje externo que decide la siguiente acción. El modelo base declarado es `percepta-ai/spotlight-vm`.

El repositorio principal actúa como centro de investigación cruzada entre versiones (v1, v2, v3 y Neuromancer), mientras que los pesos se distribuyen en repositorios separados. La propuesta central es que representar decisiones de orquestación (memoria, planificación, autonomía) de forma neural permita optimizarlas, aprender de la experiencia e integrarlas con el razonamiento del modelo worker, algo que el software convencional ya resuelve pero sin esas propiedades de aprendizaje.

Su relevancia actual radica en que aborda un problema poco cubierto: qué ocurre entre llamadas al modelo cuando terminan tests, vencen plazos o el usuario cancela una tarea. El proyecto publica experimentos controlados con resultados medidos (reducción de tiempo de controlador de 30 s a 203 ms en la versión v2.5) y una comparación entre controlador nativo y controlador neural en tareas de Terminal-Bench y SWE-bench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Controlador neural especializado (procedimientos de herramienta + memoria Spotlight + ejecutor universal); implementación original en Rust con kernels nativos C/SIMD, reimplementado en Rust en v2.5 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el repo principal tiene 0.0 GB; los pesos viven en los repositorios de versión) |

## Arquitectura y entrenamiento

Wintermute no es un transformer generativo al uso, sino un controlador neural que orquesta un agente. La implementación original (v0) es una aplicación Rust que invoca kernels nativos C/SIMD para la inferencia neural. El controlador ejecuta cinco procedimientos de herramienta especializados (`read`, `grep`, `edit`, `write`, `execute`), mantiene estado mutable mediante un componente llamado Spotlight y delega en un ejecutor universal que soporta un conjunto limitado de procedimientos instalados durante la sesión. Los servicios nativos gestionan acceso a red, validación y operaciones físicas de ficheros y procesos.

El modelo base es `percepta-ai/spotlight-vm`. La versión v2.5 reimplementa la inferencia íntegramente en Rust y reduce el número de transiciones neurales un 29,25% respecto a los pesos originales. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si se empleó RLHF o DPO. La innovación técnica destacable es la separación entre el worker (modelo de lenguaje externo que elige acciones) y el controlador neural (que gestiona memoria, coordinación de herramientas y reanudación tras eventos), con la propiedad de que un cambio en un coeficiente del controlador altera qué eventos pasados ve el worker aunque sus respuestas permanezcan fijas.

## Capacidades

- Coordinación de herramientas: ejecuta procedimientos `read`, `grep`, `edit`, `write` y `execute` sobre el entorno del host.
- Gestión de memoria de sesión mediante el componente Spotlight, con estado mutable.
- Orquestación de agentes multi-paso: mantiene el seguimiento de la conversación y decide cuándo volver a invocar al modelo worker.
- Manejo de eventos asíncronos: finalización de tests, vencimiento de plazos y cancelación de tareas por parte del usuario.
- Ejecutor universal para procedimientos instalados dinámicamente durante una sesión.
- Servicios nativos de red, validación y operaciones de ficheros y procesos.
- No genera texto ni razonamiento lingüístico: esa función recae en el modelo worker externo.
- Soporte multilingüe limitado al inglés (`en`).

## Casos de uso

- Orquestación de agentes de código en producción: Wintermute actúa como controlador entre el modelo worker y el entorno, gestionando la ejecución de tests y preparando la siguiente interacción tras un fallo, lo que permite que el worker decida cómo corregir el código.
- Automatización de tareas de edición sobre repositorios: los procedimientos `grep`, `read` y `edit` permiten localizar, leer y modificar ficheros de forma controlada, con validación nativa antes de escribir.
- Evaluación reproducible de controladores de agente: el piloto público compara cuatro implementaciones y permite una edición reversible de la política de memoria, útil para investigación sobre orquestación neural.
- Sistemas con eventos asíncronos: cuando un test termina o vence un plazo entre llamadas al modelo, Wintermute registra el evento y decide cuándo reanudar la interacción, algo que una llamada aislada al modelo no puede hacer.
- Integración en pipelines de CI/CD: el procedimiento `execute` y los servicios de red permiten lanzar comandos y recoger salidas dentro de un flujo automatizado de verificación.
- Investigación sobre memoria y autonomía neural: al exponer decisiones inspeccionables (coeficientes del controlador), permite estudiar cómo cambios en la política de memoria afectan el comportamiento del agente sin modificar el worker.
- Prototipado de agentes con modelos externos heterogéneos: los experimentos usan workers como DeepSeek y Astra, lo que demuestra que el controlador es agnóstico respecto al modelo de lenguaje subyacente.

## Benchmarks y rendimiento

Los resultados publicados comparan controlador nativo frente a controlador neural en intentos en vivo (160 intentos sobre 15 tareas distintas; cada panel cubre cinco tareas seleccionadas y los intentos repetidos limitan la generalización):

| Carga de trabajo | Worker | Nativo | Neural |
|---|---|---:|---:|
| Terminal-Bench 2.1 | DeepSeek | 15/25 | 17/25 |
| Terminal-Bench 2.1 | Astra | 20/25 | 20/25 |
| SWE-bench Verified | Astra | 17/25 | 15/25 |
| Terminal-Bench Science (límites revisados) | Astra | 4/5 | 4/5 |

Rendimiento del controlador (25 intentos grabados de SWE-bench):

| Métrica | Valor |
|---|---|
| Tiempo medio de controlador v0 | 30,00 s |
| Tiempo medio con runtime v2.5 y pesos originales | 288 ms |
| Reducción de transiciones neurales con programa optimizado | 29,25% |
| Tiempo medio tras optimización | 203 ms |
| Aceleración total frente a v0 | 147,85× |
| Referencia nativa (media) | 0,055 ms |

Notas: los tiempos de 500 repeticiones cronometradas reutilizan 25 grabaciones en cuatro configuraciones y cinco rondas, y excluyen arranque, espera del worker y ejecución física de herramientas. Las ediciones grandes siguen siendo costosas: editar el último byte de un fichero de 64 KiB tardó 3,94 s. Además, 16 de los 17 pases neurales con DeepSeek completaron la sesión limpiamente, lo que separa la calificación del grader de la finalización normal de sesión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parámetros totales ni tamaño de pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el proyecto se distribuye como binario Linux x86-64 (v2.9.1) y como runtime Rust (v2.5) con ejemplos offline y CLI en vivo; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el controlador v2.5 promedia 203 ms por intento en SWE-bench (excluyendo arranque, espera del worker y ejecución física de herramientas); la referencia nativa promedia 0,055 ms. No se publica throughput.

## Comparativa con modelos similares

No se dispone de modelos comparables directos en la información proporcionada, ya que Wintermute no es un modelo de lenguaje generativo sino un controlador neural de agente. La comparación más cercana disponible es interna al proyecto:

| Sistema | Tipo | Resultado en Terminal-Bench 2.1 (DeepSeek) | Resultado en SWE-bench Verified (Astra) | Licencia |
|---|---|---:|---:|---|
| Controlador nativo | Software convencional | 15/25 | 17/25 | apache-2.0 (proyecto) |
| Wintermute neural | Controlador neural | 17/25 | 15/25 | apache-2.0 |

Otras alternativas de orquestación de agentes (frameworks de agente en software) no se detallan en la información disponible.

## Limitaciones y advertencias

- Los experimentos usan cinco tareas seleccionadas por panel y repiten intentos sobre las mismas tareas, lo que limita la generalización de los resultados.
- La calificación del grader y la finalización normal de sesión son medidas distintas; no deben confundirse.
- Las ediciones grandes de ficheros siguen siendo costosas (3,94 s para editar el último byte de un fichero de 64 KiB).
- El modelo solo soporta inglés (`en`).
- No se publican parámetros, contexto ni cuantizaciones, lo que dificulta estimar requisitos de despliegue.
- El repositorio principal no contiene pesos (0.0 GB); los pesos están en repositorios de versión separados, lo que añade complejidad de integración.
- Es un proyecto de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- La licencia apache-2.0 permite uso comercial, pero el carácter experimental y la ausencia de benchmarks estandarizados (MMLU, HumanEval, GSM8K) aconsejan prudencia antes de adoptarlo en producción.
- Riesgo de alucinación: no aplica directamente al controlador, pero depende del modelo worker externo que se conecte.

## Enlaces

- Repositorio principal: https://huggingface.co/Freddiex/wintermute
- Wintermute v1: https://huggingface.co/Freddiex/wintermute-v1
- Wintermute v2: https://huggingface.co/Freddiex/wintermute-v2
- Wintermute v3: https://huggingface.co/Freddiex/wintermute-v3
- Neuromancer: https://huggingface.co/Freddiex/neuromancer
- Release v2.9.1: https://huggingface.co/Freddiex/wintermute-v2/blob/main/releases/2.9.1/README.md
- Documentación de arquitectura: docs/architecture.md (referenciado en la model card)
- Modelo base: percepta-ai/spotlight-vm
