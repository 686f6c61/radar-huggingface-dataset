# harness-hub/Inkling-2-Mini-omp-adapted

## Resumen

Inkling-2-Mini-omp-adapted es un adaptador LoRA (PEFT) sobre el modelo multimodal thinkingmachines/Inkling-2-Mini, desarrollado por harness-hub. Su proposito no es mejorar la capacidad bruta del modelo base, sino convertirlo en un agente de codificacion mas eficiente bajo el arnes Oh My Pi (omp), reduciendo el numero de llamadas a herramientas, los tokens de salida y el tiempo hasta resolver una tarea. Se entrena con aprendizaje por refuerzo (GRPO y async-GRPO) mediante TRL, partiendo del modelo base sin modificar sus pesos originales.

El adaptador es relevante porque demuestra una via practica de especializacion de agentes: en lugar de reentrenar un modelo completo, un LoRA de aproximadamente 0,1 GB ajusta el comportamiento del modelo para un arnes concreto y un conjunto de herramientas concreto (read, bash, edit, write, grep, glob). Los resultados publicados muestran mejoras de eficiencia notables (hasta un 45% menos de tokens de salida y un 34% menos de tiempo en tareas de SWE-bench Pro) con una precision igual o ligeramente superior, aunque las diferencias de exactitud no son estadisticamente significativas.

La ficha describe un adaptador, no un modelo autonomo: para usarlo hay que cargar el modelo base thinkingmachines/Inkling-2-Mini y aplicar el LoRA encima, o bien descargar la version GGUF publicada por el autor. La licencia declarada es Apache 2.0, lo que facilita su uso comercial, si bien conviene verificar la licencia del modelo base por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal (modelo base thinkingmachines/Inkling-2-Mini); arquitectura exacta del base no disponible |
| Parametros totales | No disponible (adaptador LoRA; el repositorio pesa 0,1 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | 131 000 tokens en la evaluacion publicada (contexto del modelo base no disponible) |
| Tipos de cuantizacion | No disponible para el adaptador; existe version GGUF publicada por el autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se construye sobre thinkingmachines/Inkling-2-Mini, un modelo multimodal con pipeline image-text-to-text. El ajuste se realiza como LoRA mediante PEFT y se entrena con aprendizaje por refuerzo usando TRL, concretamente con las variantes GRPO y async-GRPO. El objetivo del entrenamiento es que el modelo opere como el motor detras de Oh My Pi (omp) con el esfuerzo de razonamiento por defecto (high), es decir, que aprenda a resolver tareas de ingenieria de software y de terminal con el minimo de interacciones posible.

La innovacion principal no esta en la arquitectura del adaptador, sino en el enfoque de entrenamiento orientado a la eficiencia del agente: se penaliza implicitamente el exceso de llamadas a herramientas y de tokens generados, manteniendo o mejorando la tasa de exito. La evaluacion se realiza con omp 19.3.0 sobre Bun 1.4.4, a traves de un proveedor compatible con OpenAI, con temperatura 1.0, contexto de 131k tokens y hasta 32k tokens de salida por turno. El adaptador se sirve como LoRA en tiempo de ejecucion sobre vLLM nightly. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de alineacion mas alla del RL.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) heredados del modelo base.
- Ejecucion de tareas de codificacion agente: lectura, escritura y edicion de ficheros, ejecucion de comandos de shell, busqueda con grep y glob.
- Uso de herramientas (tool calling) con el conjunto read, bash, edit, write, grep y glob bajo el arnes omp.
- Razonamiento multi-paso y planificacion de trayectorias largas de agente, con esfuerzo de razonamiento configurable (por defecto high).
- Resolucion de tareas de ingenieria de software sobre repositorios reales (SWE-bench Pro) y tareas de terminal (Terminal-Bench 2.1).
- Modo de razonamiento con etiquetas think gestionado por la plantilla de chat del modelo base; el adaptador se evalua con el esfuerzo por defecto.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de codificacion autonomo en CI/CD: el adaptador puede integrarse en pipelines que ejecuten omp para leer el repositorio, aplicar parches y validar con bash, reduciendo un 31% las llamadas a herramientas y un 45% los tokens de salida en tareas de SWE-bench Pro, lo que abarata cada ejecucion.
- Resolucion de incidencias sobre repositorios reales: con 131k tokens de contexto puede cargar fragmentos amplios de codigo y trazas, localizar el fallo con grep/glob y proponer una edicion verificable, adecuado para tareas de mantenimiento de proyectos medianos.
- Automatizacion de tareas de terminal: ejecucion de comandos, diagnostico de errores de instalacion y ajuste de entornos, aprovechando su rendimiento en Terminal-Bench 2.1 (71,8% pass@3) y su menor consumo de tokens.
- Asistente de desarrollo en IDE o CLI: al estar entrenado para el arnes omp, encaja como motor de un agente de linea de comandos con herramientas de fichero y shell, manteniendo conversaciones multi-turno con contexto largo.
- Evaluacion y experimentacion con RL para agentes: sirve como referencia reproducible de un flujo GRPO/async-GRPO con TRL y LoRA, util para investigadores que quieran replicar el entrenamiento o adaptarlo a otro arnes.
- Despliegue economico en produccion: al ser un LoRA de 0,1 GB aplicable en tiempo de ejecucion sobre vLLM, permite servir el modelo base y cambiar de adaptador sin duplicar pesos, lo que simplifica el escalado horizontal.
- Procesamiento de capturas o diagramas junto a codigo: al heredar el pipeline image-text-to-text del base, puede recibir imagenes (capturas de error, diagramas) junto con instrucciones de codigo, aunque esta capacidad no se evalua en la model card.

## Benchmarks y rendimiento

Resultados publicados por el autor bajo omp 19.3.0, temperatura 1.0, contexto de 131k tokens y hasta 32k tokens de salida por turno:

| Benchmark | Presupuesto | Inkling-2-Mini | Inkling-2-Mini-omp-adapted | Diferencia (puntos) |
|---|---|---|---|---|
| SWE-bench Pro (hard 51), pass@3 | 2 h | 78,0% | 84,0% | +6,0 ± 13,0 |
| SWE-bench Pro (hard 51), avg@3 | 2 h | 63,4% | 68,0% | +4,6 ± 9,9 |
| Terminal-Bench 2.1, pass@3 | 1 h | 69,0% | 71,8% | +2,8 ± 7,8 |
| Terminal-Bench 2.1, avg@3 | 1 h | 53,7% | 53,9% | +0,2 ± 5,7 |

El autor indica que ninguna de las diferencias de exactitud es estadisticamente significativa; la ganancia principal es de eficiencia. Sobre las tareas que ambos modelos resuelven en todos los intentos evaluados:

| Benchmark | Tareas | Llamadas a herramientas | Tokens de salida | Minutos |
|---|---|---|---|---|
| Terminal-Bench 2.1 | 27 | 20,8 → 18,0 (−13%) | 11,0k → 6,5k (−41%) | 5,8 → 5,6 (−3%) |
| SWE-bench Pro (hard 51) | 19 | 71 → 49 (−31%) | 33,7k → 18,6k (−45%) | 29,5 → 19,5 (−34%) |

Desglose adicional: en SWE-bench Pro, 7 tareas se resuelven solo con el adaptador y 4 solo con el base; en Terminal-Bench 2.1, 5 y 3 respectivamente. Por repositorio, mejoran openlibrary (50% → 75%), qutebrowser (50% → 75%), webclients (80% → 100%) y tutanota; empeoran ansible (75% → 62,5%) y navidrome (100% → 67%). En Terminal-Bench 2.1 por dificultad: 100% en faciles para ambos, 81% → 89% en medias y 38% → 29% en dificiles.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Depende del modelo base Inkling-2-Mini, cuyos parametros no se detallan; el adaptador en si ocupa 0,1 GB.
- GPU recomendadas: no disponibles. La evaluacion se realizo con vLLM nightly en HF Sandboxes, sin especificar el hardware.
- Compatibilidad con GPU de consumo: no disponible; condicionada por el tamano del modelo base.
- Opciones de despliegue: vLLM (LoRA en tiempo de ejecucion), llama.cpp (existe version GGUF publicada por el autor) y fusion del adaptador con PEFT para generar un modelo completo.
- Latencia y throughput: el autor reporta que, en las tareas de SWE-bench Pro que ambos modelos resuelven, el tiempo medio baja de 29,5 a 19,5 minutos (−34%) y los tokens de salida un 45%; no se publican metricas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-omp-adapted | No disponible (LoRA de 0,1 GB) | 131k en evaluacion | SWE-bench Pro pass@3 84,0%; Terminal-Bench 2.1 pass@3 71,8% | Apache 2.0 | Hugging Face (adaptador y GGUF) |
| thinkingmachines/Inkling-2-Mini (base) | No disponible | 131k en evaluacion | SWE-bench Pro pass@3 78,0%; Terminal-Bench 2.1 pass@3 69,0% | No disponible | Hugging Face |
| Otros adaptadores de agente para codigo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; la unica comparacion fiable es contra el modelo base, que es el mismo modelo sin el ajuste RL.

## Limitaciones y advertencias

- Las mejoras de exactitud no son estadisticamente significativas segun el propio autor (±13,0 y ±7,8 puntos en los intervalos del 95%); el beneficio demostrado es de eficiencia, no de capacidad.
- El adaptador esta entrenado especificamente para el arnes omp con las herramientas read, bash, edit, write, grep y glob; su comportamiento fuera de ese entorno no esta evaluado.
- El rendimiento empeora en algunos repositorios concretos (ansible, navidrome) y en tareas dificiles de Terminal-Bench 2.1 (38% → 29%), por lo que no es una mejora uniforme.
- Riesgo de alucinacion y sesgos: no se documentan en la model card; al heredarse del modelo base, deben evaluarse por separado.
- Idiomas soportados no disponibles; no se garantiza un rendimiento adecuado en castellano.
- La licencia Apache 2.0 se declara para el adaptador, pero debe verificarse la licencia del modelo base thinkingmachines/Inkling-2-Mini antes de un uso comercial.
- Requiere cargar el modelo base ademas del adaptador (o fusionarlos); el adaptador por si solo no es un modelo desplegable.
- Los resultados se obtuvieron con versiones concretas (omp 19.3.0, vLLM nightly b976fff, Bun 1.4.4); cambios de version pueden alterar el rendimiento.
- Dos tareas de Terminal-Bench 2.1 fallan la instalacion de paquetes de su imagen en todos los intentos y nunca se evaluan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harness-hub/Inkling-2-Mini-omp-adapted
- Version GGUF: https://huggingface.co/harness-hub/Inkling-2-Mini-omp-adapted-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de Oh My Pi: https://github.com/can1357/oh-my-pi
- Dataset Terminal-Bench 2.1: https://huggingface.co/datasets/harborframework/terminal-bench-2.1
- Dataset SWE-bench Pro (hard 51): https://huggingface.co/datasets/harness-hub/swebench-pro-v2-hard51-harbor
