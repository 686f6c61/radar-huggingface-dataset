# Freddiex/wintermute-v1

## Resumen

Wintermute v1 es un arnés de agente neuronal experimental publicado por el usuario Freddiex, construido sobre el modelo base Spotlight VM de Percepta AI. A diferencia de un LLM convencional, Wintermute separa tres capas: un modelo de lenguaje externo (vía OpenRouter, por defecto DeepSeek V4.1 Flash o Qwen3-Coder como respaldo) que decide cómo resolver la tarea del usuario, un pequeño transformer Spotlight construido que ejecuta los procedimientos de control y las llamadas a herramientas del arnés, y servicios nativos del sistema operativo que realizan los efectos físicos reales (operaciones de ficheros, procesos Python y Bash).

El objetivo declarado es investigar si un arnés neuronal puede sustituir a un arnés de software convencional en trabajo multi-paso y medir su coste de ejecución. El repositorio distribuye la versión v0 congelada, orientada a OpenRouter, junto con informes de investigación posteriores sobre experimentos de edición de coeficientes (v1). Es un proyecto de investigación independiente, no un producto de Percepta AI ni respaldado por ella.

La relevancia actual es metodológica: propone una arquitectura híbrida en la que el razonamiento de alto nivel permanece en un LLM externo mientras el control del arnés se ejecuta en una red neuronal construida, con resultados medidos de viabilidad y coste, pero sin demostrar equivalencia general ni superioridad frente a arneses de software.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arnés de agente neuronal híbrido: transformer Spotlight construido (guest neuronal) para control y herramientas, más LLM externo para razonamiento de tarea |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (según etiquetas del repositorio); el release incluye además binario Linux x86-64, código fuente y pesos |
| Modelo base | percepta-ai/spotlight-vm |
| Plataforma | Linux x86-64 (glibc compatible, libcurl/TLS, Python 3 y Bash para herramientas de host) |
| Worker externo | Configurable vía OpenRouter; DeepSeek V4.1 Flash en el piloto en vivo, Qwen3-Coder como respaldo por defecto en el código |
| Tamaño del repositorio | 0.0 GB (según metadatos de Hugging Face) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

Wintermute separa explícitamente tres responsabilidades: razonamiento de tarea (LLM externo que propone acciones), ejecución del arnés (guest neuronal local que lleva a cabo las continuaciones del arnés y las llamadas a herramientas) y servicios físicos (terminal, sistema de ficheros, procesos Python y Bash reales). El componente neuronal es un transformer Spotlight construido, basado en los pesos base construidos y la imagen de memoria de Percepta AI, junto con componentes de compilador de Transformer VM.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO; el modelo base es un modelo construido, no entrenado de forma convencional según la información disponible. La contribución propia de Wintermute incluye el programa guest del agente, su tabla de búsqueda de programa fijo construida, la integración con el host, la política de ciclo de vida, la CLI y la evaluación comparativa. Los experimentos de la versión v1 documentan ediciones de coeficientes posteriores a la construcción que redujeron los tokens de ejecución del programa Fibonacci un 11,90 % y el tiempo medio de ejecución neuronal un 12,17 %; transformaciones equivalentes de IR de compilador recuperaron el mismo programa de instrucciones y los mismos recuentos de pasos.

## Capacidades

- Control de arnés multi-paso: coordinación de flujos reales de terminal, reparación de repositorios y flujos científicos mediante el guest neuronal.
- Ejecución real de efectos físicos: el runtime realiza operaciones de ficheros y lanza procesos Python y Bash nativos.
- Selección de acciones delegada: el LLM externo decide cómo resolver la tarea; el guest neuronal ejecuta las continuaciones del arnés.
- Integración con herramientas de host: comandos de host ejecutados con los permisos del usuario del proceso.
- CLI interactiva: chat interactivo sin tarea, comandos `/help`, `/status` y `/exit`, cancelación cooperativa con Ctrl-C.
- Gestión de credenciales: `auth set` lee la clave sin eco y la guarda en un fichero de credenciales solo para el propietario; `OPENROUTER_API_KEY` sobrescribe la credencial guardada.
- Configuración de transporte en `$XDG_CONFIG_HOME/wintermute/` o `~/.config/wintermute/`.
- Edición de coeficientes (experimental, v1): reescrituras posteriores a la construcción con controles de compilador, no aplicadas a la CLI distribuida.
- Capacidades multilingües: solo inglés.
- No se documentan capacidades de visión, audio, tool calling genérico ni modo de razonamiento extendido más allá del descrito.

## Casos de uso

- Automatización de tareas en terminal: el arnés coordina comandos reales de shell y operaciones de ficheros mediante el guest neuronal, con el LLM externo proponiendo la secuencia de acciones. Adecuado para flujos de desarrollo reproducibles en Linux x86-64.
- Reparación de repositorios: el modelo puede orquestar la inspección y modificación de un repositorio mediante herramientas de fichero y procesos Python/Bash, útil en entornos de integración continua controlados.
- Flujos científicos reproducibles: ejecución de scripts y procesos de análisis con efectos físicos reales, apropiado cuando se necesita trazabilidad de las acciones ejecutadas.
- Investigación sobre arneses neuronales: banco de pruebas para medir el coste de ejecución neuronal frente a arneses de software convencionales, con reproducción documentada de los experimentos.
- Experimentos de edición de coeficientes: evaluación de reescrituras posteriores a la construcción y controles de compilador sobre el programa de instrucciones, con métricas de reducción de tokens y tiempo.
- Evaluación comparativa de workers externos: al ser el worker configurable vía OpenRouter, permite comparar distintos LLM de razonamiento manteniendo fijo el arnés neuronal.
- Prototipado de agentes en entorno aislado: uso en contenedor desechable para tareas no confiables, dado que el arnés ejecuta comandos de host con los permisos del usuario.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros). Los únicos datos cuantitativos disponibles son de los experimentos de edición de coeficientes:

| Metrica | Resultado |
|---|---|
| Reducción de tokens de ejecución (programa Fibonacci) | 11,90 % |
| Reducción de tiempo medio de ejecución neuronal | 12,17 % |
| Recuperación del programa de instrucciones y recuentos de pasos | Equivalente mediante transformaciones de IR de compilador |

La evaluación de viabilidad se realizó sobre un panel de desarrollo seleccionado y no establece equivalencia general ni superioridad en resolución de tareas. El coste medido mediante replay controlado muestra una sobrecarga neuronal sustancial; los tiempos transcurridos en vivo similares no aíslan esa sobrecarga porque las trayectorias de los workers difieren.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del modelo no se publica).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Plataforma de ejecución: binario Linux x86-64 con glibc compatible, libcurl/TLS, Python 3 y Bash; no es un ejecutable estáticamente enlazado ni multiplataforma.
- Opciones de despliegue: CLI empaquetada (`wintermute-linux-x86_64`), descarga vía Hugging Face CLI (`hf download Freddiex/wintermute-v1 --local-dir wintermute-v1`), extracción del tarball `binaries/wintermute-linux-x86_64.tar.gz`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; solo se reporta la reducción porcentual de tiempo de ejecución neuronal en los experimentos de edición de coeficientes.
- Dependencia externa: requiere acceso a OpenRouter para el worker LLM, cuyos pesos no están incluidos en el repositorio.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la información proporcionada. Como referencia estructural, el propio proyecto cita su modelo base percepta-ai/spotlight-vm y las versiones posteriores del mismo proyecto (wintermute-v2, wintermute-v2.5, wintermute-v3 y neuromancer), pero no se ofrecen datos comparativos de parámetros, contexto, rendimiento ni licencia de esas alternativas en la información disponible.

| Modelo | Relación | Datos comparativos |
|---|---|---|
| percepta-ai/spotlight-vm | Modelo base | no disponible |
| Freddiex/wintermute-v2 / v2.5 / v3 | Versiones posteriores del mismo proyecto | no disponible |
| Freddiex/neuromancer | Proyecto relacionado del mismo autor | no disponible |

## Limitaciones y advertencias

- Es un proyecto de investigación: la viabilidad se demuestra en un panel de desarrollo seleccionado, no en equivalencia general ni superioridad frente a arneses de software.
- La versión distribuida es la v0 congelada orientada a OpenRouter; el adaptador de benchmark Astra y las optimizaciones experimentales v1 no son mejoras del ejecutable incluido.
- `WINTERMUTE_API=openai` no es una instrucción soportada en la CLI empaquetada, aunque la rama local de desarrollo sí soporte OpenAI directo.
- Los pesos del worker externo no se incluyen en el repositorio; la disponibilidad de modelos y proveedores depende de OpenRouter.
- Los comandos de host se ejecutan con los permisos del usuario del proceso; las restricciones de workspace en las herramientas de fichero no son un sandbox para Python o Bash. Para tareas no confiables debe usarse un contenedor desechable u otro entorno aislado.
- Solo soporta inglés.
- El binario no es estáticamente enlazado ni multiplataforma; requiere Linux x86-64 con glibc compatible, libcurl/TLS, Python 3 y Bash.
- Los resultados históricos de benchmarks deben interpretarse con sus propias configuraciones fijadas, ya que los ejecutables y entornos de benchmark no se incluyen en el paquete.
- Las interfaces de aprendizaje y latentes compartidas son investigación futura y no capacidades demostradas en el release.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial según los términos de dicha licencia, sin restricciones adicionales documentadas en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Freddiex/wintermute-v1
- Hub de investigación: https://huggingface.co/Freddiex/wintermute
- Wintermute v2: https://huggingface.co/Freddiex/wintermute-v2
- Wintermute v2.5 (implementación Rust optimizada): https://huggingface.co/Freddiex/wintermute-v2#quick-start
- Wintermute v3: https://huggingface.co/Freddiex/wintermute-v3
- Neuromancer: https://huggingface.co/Freddiex/neuromancer
- Modelo base Spotlight VM: https://huggingface.co/percepta-ai/spotlight-vm
- Blog de Percepta AI, Spotlight Memory: https://percepta.ai/blog/spotlight-memory
- Blog de Percepta AI, Can LLMs grow their own capabilities?: https://percepta.ai/blog/can-llms-grow-their-own-capabilities
