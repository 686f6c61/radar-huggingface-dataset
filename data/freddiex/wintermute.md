# Freddiex/wintermute

## Resumen

Wintermute es un arnés de agente neuronal experimental desarrollado por el autor independiente Freddiex, construido sobre el modelo base Spotlight VM de Percepta AI. No es un modelo de lenguaje al uso: se trata de un transformer Spotlight construido de forma específica que ejecuta los procedimientos de control y las herramientas del arnés, mientras que un modelo de lenguaje externo (el "worker") decide cómo resolver la tarea del usuario. El runtime realiza operaciones reales sobre ficheros y ejecuta procesos reales de Python y Bash.

La versión 0 investiga si un arnés neuronal puede realizar trabajo útil de múltiples pasos en lugar de un arnés de software convencional, y mide el coste de ejecución. Demuestra viabilidad en un panel de desarrollo seleccionado, pero no establece equivalencia general ni superioridad en la resolución de tareas. El proyecto es independiente y no cuenta con el respaldo de Percepta AI, aunque reutiliza sus pesos base construidos, su imagen de memoria y componentes de compilador de Transformer VM.

El interés actual del modelo reside en su enfoque: separa el razonamiento de la tarea (delegado a un LLM externo), la ejecución del arnés (realizada por el núcleo neuronal local) y los servicios físicos (adaptadores nativos). La release es un binario Linux x86-64 con pesos incluidos, orientado a OpenRouter como proveedor de worker.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Spotlight (neural execution), pesos construidos sobre Spotlight VM |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo con tag safetensors); binario Linux x86-64 empaquetado |
| Modelo base | percepta-ai/spotlight-vm |
| Tamaño del repo | 0.0 GB (según metadatos de Hugging Face) |
| Plataforma del runtime | Linux x86-64, requiere glibc compatible, libcurl/TLS, Python 3 y Bash |
| Worker externo | Configurable vía OpenRouter (por defecto en código: `qwen/qwen3-coder`; piloto en vivo: DeepSeek V4.1 Flash) |

## Arquitectura y entrenamiento

Wintermute separa tres capas: razonamiento de la tarea, ejecución del arnés y servicios físicos. El LLM externo propone acciones; el guest neuronal local lleva a cabo las continuaciones del arnés y los algoritmos de herramientas; los adaptadores nativos ejecutan las operaciones de red, sistema de ficheros y procesos solicitadas y devuelven observaciones. El núcleo neuronal es un transformer Spotlight construido (no entrenado de forma convencional) que ejecuta un programa fijo de búsqueda del agente invitado, con memoria Spotlight y componentes de compilador de Transformer VM.

El modelo no se entrena con un corpus de tokens en el sentido habitual: los pesos son construidos, y el proyecto mide el coste de ejecución neuronal frente a un arnés de software. La release distingue entre el binario empaquetado v0 (orientado a OpenRouter), los builds del benchmark Astra (configuraciones de evaluación registradas por separado, con OpenAI Responses directo) y los experimentos de edición de coeficientes de la v1 experimental, que no se aplican al CLI distribuido. La edición de coeficientes redujo los tokens de ejecución del programa Fibonacci en un 11,90% y el tiempo medio de ejecución neuronal en un 12,17%; transformaciones equivalentes de IR del compilador recuperaron el mismo programa de instrucciones y recuentos de pasos en las pruebas realizadas.

## Capacidades

- Ejecución de procedimientos de arnés y algoritmos de herramientas mediante un núcleo neuronal local construido.
- Coordinación de flujos reales de terminal, reparación de repositorios y flujos científicos, con el worker externo eligiendo acciones.
- Operaciones reales de ficheros y ejecución de procesos Python y Bash a través de adaptadores nativos.
- Modo interactivo de chat (ejecución del binario sin tarea) con comandos `/help`, `/status` y `/exit`, y cancelación cooperativa con Ctrl-C.
- Configuración del modelo worker (proveedor y modelo vía OpenRouter), con autenticación local mediante fichero de credenciales de solo propietario o variable `OPENROUTER_API_KEY`.
- Capacidad multilingüe: no disponible más allá del inglés declarado.
- Sin soporte documentado de visión, audio ni tool calling genérico al margen del propio arnés.

## Casos de uso

- Automatización de tareas de terminal: el arnés neuronal coordina comandos reales en el host, con el worker externo decidiendo la secuencia; útil para prototipar agentes que operan sobre entornos de línea de comandos.
- Reparación de repositorios: el modelo ejecuta procedimientos de inspección y modificación de ficheros sobre un repositorio real, adecuado para experimentos de mantenimiento automatizado de código en entornos controlados.
- Flujos científicos reproducibles: permite orquestar pasos de cálculo y manipulación de datos con Python real, midiendo el coste de ejecución neuronal frente a un arnés convencional.
- Investigación sobre arneses neuronales: sirve como banco de pruebas para comparar la viabilidad y el coste de sustituir lógica de arnés en software por ejecución neuronal.
- Evaluación de edición de coeficientes: los experimentos de reescritura post-construcción permiten estudiar optimizaciones de programas de instrucciones y su efecto en tokens y tiempo de ejecución.
- Generación y ejecución de programas de ejemplo: el quickstart muestra la escritura y ejecución de un programa Fibonacci, útil como caso de validación del pipeline completo (worker, núcleo neuronal y servicios nativos).
- Integración con workers externos vía OpenRouter: permite intercambiar el modelo que decide las acciones sin modificar el núcleo neuronal, útil para comparativas entre LLM en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un panel de desarrollo seleccionado y el benchmark Astra, pero no incluye cifras de MMLU, HumanEval, GSM8K ni métricas equivalentes. Los únicos datos cuantitativos reportados son de coste y edición:

| Métrica | Resultado |
|---|---|
| Reducción de tokens de ejecución (Fibonacci, edición de coeficientes) | 11,90% |
| Reducción de tiempo medio de ejecución neuronal (edición de coeficientes) | 12,17% |
| Overhead neuronal en replay controlado | sustancial (sin cifra concreta) |
| Equivalencia de transformaciones de IR del compilador | mismo programa de instrucciones y recuentos de pasos en las pruebas |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño de los pesos no se detalla en la información proporcionada (el repo figura como 0.0 GB en metadatos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: binario Linux x86-64 empaquetado con runtime Rust; requiere glibc compatible, libcurl/TLS, Python 3 y Bash. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- El worker externo se ejecuta en OpenRouter (API remota), por lo que su coste de cómputo no recae en el host local.
- Latencia y throughput: no disponibles; la model card advierte que las medias de tiempo transcurrido en vivo no aíslan el overhead neuronal porque las trayectorias del worker difieren.

## Comparativa con modelos similares

No disponible. Wintermute no es un modelo de lenguaje comparable en parámetros o contexto a LLMs convencionales; es un arnés de agente neuronal experimental. La información proporcionada no incluye alternativas comparables de la misma categoría.

## Limitaciones y advertencias

- La versión 0 solo demuestra viabilidad en un panel de desarrollo seleccionado; no establece equivalencia general ni superioridad en resolución de tareas.
- El binario no es estáticamente enlazado ni multiplataforma: solo Linux x86-64 con glibc, libcurl/TLS, Python 3 y Bash compatibles.
- Los pesos del worker externo no están incluidos en el repositorio; la disponibilidad de modelos y proveedores depende de OpenRouter.
- `WINTERMUTE_API=openai` no es una instrucción soportada para el CLI empaquetado, aunque la rama de desarrollo local soporte OpenAI directo.
- Los builds del benchmark Astra y las optimizaciones v1 experimentales no son actualizaciones del ejecutable distribuido; los resultados históricos deben interpretarse con sus configuraciones fijadas.
- Las restricciones de workspace en las herramientas de ficheros no constituyen un sandbox para Python o Bash; los comandos del host se ejecutan con los permisos del usuario del proceso. Se recomienda un contenedor desechable o entorno aislado para tareas no confiables.
- La autenticación guarda la clave en un fichero local de solo propietario; `OPENROUTER_API_KEY` la sobrescribe. No se incluyen credenciales ni configuración personal en la release.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas: solo inglés declarado.
- Licencia Apache 2.0, permisiva para uso comercial, pero el proyecto se declara independiente y sin respaldo de Percepta AI; la base subyacente es trabajo de Percepta AI.
- Sin descargas ni likes en el momento de la consulta; proyecto de investigación con soporte limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Freddiex/wintermute
- Modelo base Spotlight VM: https://huggingface.co/percepta-ai/spotlight-vm
- Blog Spotlight Memory: https://percepta.ai/blog/spotlight-memory
- Blog "Can LLMs grow their own capabilities?": https://percepta.ai/blog/can-llms-grow-their-own-capabilities
