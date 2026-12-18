# bankyresearch/dxCode-7B

## Resumen

dxCode 7B es un modelo de agente de programacion desarrollado por iChancellor's AI (publicado en el Hub bajo la cuenta `bankyresearch`) y afinado a partir de Qwen2.5-Coder-7B-Instruct. Su proposito concreto es la reparacion automatica de fallos en repositorios Python reales: el modelo opera en bucle, ejecutando comandos, leyendo ficheros, editando codigo y volviendo a lanzar la suite de tests hasta que esta pasa.

El entrenamiento combina imitacion de un profesor mayor (Qwen2.5-Coder-32B-Instruct) sobre intentos exitosos en sandbox y aprendizaje por refuerzo con recompensa binaria basada en el resultado de los tests. El checkpoint publicado es la iteracion 120 de 200, con un adaptador LoRA de rango 16 fusionado en los pesos base.

Con 7.615.616.512 parametros, licencia Apache-2.0 y pesos disponibles en bfloat16 y en GGUF de 8 y 4 bits, el modelo es relevante para equipos que quieran integrar un agente de reparacion de codigo ejecutable en local o en contenedores aislados, sin depender de APIs comerciales. Sus propios resultados muestran que resuelve una minoria de tareas (en torno al 20-23 % en su benchmark interno), por lo que debe entenderse como una herramienta de asistencia con revision humana, no como un sustituto de un desarrollador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; se recomienda al menos 8.192 tokens por peticion en uso como agente |
| Tipos de cuantizacion | bfloat16 (pesos completos), GGUF Q8_0 (8 bits), GGUF Q4_K_M (4 bits) |
| Idiomas soportados | ingles y codigo (segun etiquetas del Hub y model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16), GGUF |

Datos adicionales del Hub: tamano del repositorio 28,0 GB, 379 descargas, 1 like, creado el 2026-12-14 y actualizado el 2026-12-18. El modelo base declarado es Qwen/Qwen2.5-Coder-7B-Instruct.

## Arquitectura y entrenamiento

La arquitectura corresponde a la de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7,6 mil millones de parametros, sobre el que se aplico un adaptador LoRA de rango 16 en las proyecciones de atencion, fusionado posteriormente en los pesos base para su publicacion. El modelo se entrena con un formato de agente estricto: una llamada a herramienta por turno, serializada como objeto JSON, con cuatro herramientas disponibles: `shell`, `edit` (reemplazo de un fragmento de texto que aparece exactamente una vez), `write_file` y `done`. El prompt de sistema y el formato de herramientas usados en entrenamiento se incluyen en el repositorio como `agent_prompt.md`.

El proceso de entrenamiento tuvo tres fases. Primero se reunieron 2.449 tareas de reparacion de bugs en repositorios, procedentes de 64 proyectos Python con licencias permisivas, cada una verificada por la suite de tests del propio proyecto; tres proyectos adicionales se reservaron para evaluacion. En la fase de bootstrap, un profesor de mayor tamano (Qwen2.5-Coder-32B-Instruct) intentaba resolver las tareas en un sandbox y solo se conservaban los intentos que pasaban los tests, de modo que el modelo imitaba esas trazas exitosas; en rondas posteriores se anadian los intentos correctos del propio modelo. En la fase de refuerzo, el modelo intentaba las tareas en contenedores aislados de red, con recompensa 1 si la suite de tests pasaba con los tests originales restaurados y 0 en caso contrario, mas un pequeno coste por paso en episodios exitosos. Las actualizaciones usan policy gradient con una linea base por tarea sobre 4 intentos muestreados. El checkpoint liberado es la iteracion 120 de 200, seleccionada sobre el split de evaluacion. No se usaron salidas de modelos comerciales cerrados ni codigo privado en ninguna fase.

## Capacidades

- Reparacion de fallos en repositorios Python mediante un bucle de agente: ejecutar comandos de shell, leer ficheros, editar codigo y relanzar los tests.
- Uso de herramientas en formato JSON con una llamada por turno y cuatro herramientas predefinidas (`shell`, `edit`, `write_file`, `done`).
- Razonamiento multi-paso orientado a tareas de ingenieria: el modelo planifica y ejecuta secuencias de acciones hasta alcanzar el criterio de exito definido por el comando de tests.
- Generacion y edicion de codigo Python en el contexto de un repositorio existente, con ediciones quirurgicas de fragmentos unicos.
- Capacidad conversacional basica heredada del modelo base, aunque el autor advierte explicitamente de que no es un modelo de chat general.
- Soporte multilingue limitado: ingles y codigo, segun la model card y las etiquetas del Hub.
- No se declaran capacidades de vision, audio, modo de razonamiento extendido ni function calling generico fuera del formato de agente entrenado.

## Casos de uso

- Reparacion automatica de tests fallidos en CI: el modelo puede recibir el repositorio y el comando de tests, ejecutar el bucle de diagnostico y proponer un parche que se valida en el propio pipeline antes de abrir una pull request. Es adecuado porque su recompensa de entrenamiento es exactamente el resultado de la suite de tests.
- Triage de regresiones en proyectos Python: ante un fallo detectado en produccion, el agente reproduce el error en un contenedor, localiza el fichero afectado y aplica una edicion minima; el parche se revisa por un humano antes de fusionar.
- Mantenimiento de dependencias y refactors pequenos: tareas de un solo sitio (cambios de firma, renombrados, correcciones de imports) encajan con el entrenamiento en fallos de sitio unico y con la herramienta `edit` de reemplazo de fragmento unico.
- Asistente de desarrollo integrado en el IDE o en un bot interno: el modelo puede ejecutarse en local con llama.cpp u Ollama y atender peticiones de reparacion sobre el arbol de trabajo, sin enviar codigo a servicios externos.
- Generacion de parches para revision humana en equipos con requisitos de confidencialidad: al ser Apache-2.0 y ejecutable en infraestructura propia, permite procesar repositorios privados en contenedores sin red ni credenciales.
- Evaluacion e investigacion en agentes de codigo: el benchmark dxcode-mend y el formato de agente incluido sirven como banco de pruebas reproducible para comparar estrategias de RL, prompts o cuantizaciones en tareas de reparacion verificadas por tests.
- Educacion y formacion en depuracion: el modelo puede mostrar la traza de comandos y ediciones que llevan a un parche, util como ejemplo de flujo de diagnostico en entornos controlados.

## Benchmarks y rendimiento

Resultados en el split de test de 120 tareas de dxcode-mend (3 proyectos no vistos en entrenamiento), decodificacion greedy, como maximo 10 pasos de agente, todos servidos con llama.cpp:

| Modelo | Resueltas (de 120) | Tasa de exito |
|---|---|---|
| dxCode 7B antes del RL final (solo bootstrap) | 24 | 20,0 % |
| dxCode 7B, precision completa (este repositorio) | 25 | 20,8 % |
| dxCode 7B, GGUF 8 bits (`dxCode-7B-Q8_0.gguf`) | 24 | 20,0 % |
| dxCode 7B, GGUF 4 bits (`dxCode-7B-Q4_K_M.gguf`) | 28 | 23,3 % |

El autor indica que la ronda final de RL no produjo una mejora medible frente al modelo de bootstrap en este tamano de muestra y que las diferencias estan dentro del ruido entre ejecuciones (aproximadamente 2 a 3 tareas). La cuantizacion a 8 o 4 bits no supone una perdida medible de precision.

Progreso durante el entrenamiento sobre una muestra fija de 90 tareas del mismo split, evaluado en Transformers:

| Etapa | Resueltas (de 90) | Tasa de exito |
|---|---|---|
| Qwen2.5-Coder-7B-Instruct (base) | 5 | 5,6 % |
| + bootstrap, 400 tareas | 10 | 11,1 % |
| + RL, 400 tareas | 15 | 16,7 % |
| + bootstrap, 2.449 tareas | 20 | 22,2 % |
| + RL, 2.449 tareas (checkpoint liberado) | 27* | 30,0 %* |

*El checkpoint liberado se eligio como el mejor de 11 checkpoints sobre esta misma muestra, por lo que la puntuacion es optimista. Evaluado de forma independiente con llama.cpp (tabla anterior), queda en linea con el modelo de bootstrap.

El autor advierte de que estas cifras proceden de su propio benchmark con fallos sinteticos de sitio unico y no son comparables con SWE-bench ni con otras clasificaciones publicas. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 15 GB de pesos, por lo que se necesitan aproximadamente 16-18 GB de VRAM considerando cache KV y overhead; el repositorio ocupa 28,0 GB en total por incluir tambien los GGUF.
- GGUF Q8_0: aproximadamente 8 GB de pesos; cabe en GPUs consumer de 12 GB o superiores (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) y en Apple Silicon con memoria unificada de 16 GB o mas.
- GGUF Q4_K_M: aproximadamente 4,7 GB de pesos; cabe en GPUs consumer de 8 GB (RTX 3060 Ti, RTX 4060, RTX 3070) y permite ejecucion en CPU con memoria suficiente, aunque con mayor latencia.
- GPUs de datacenter recomendadas para el formato bfloat16 con vLLM o TGI: A100 40/80 GB, H100, L40S o A10G con al menos 24 GB.
- Opciones de despliegue: Transformers (bfloat16), vLLM y TGI para pesos completos; llama.cpp, Ollama y LM Studio para los GGUF. El repositorio incluye la etiqueta `text-generation-inference` y `endpoints_compatible`.
- Contexto en uso como agente: el autor recomienda al menos 8.192 tokens por peticion; en llama.cpp esto equivale al valor de `-c` dividido entre el numero de slots paralelos `-np`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en reparacion de codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dxCode 7B | 7,6 B | no disponible (recomendado >= 8.192 tokens en modo agente) | 20,8 % en dxcode-mend (120 tareas, llama.cpp) | Apache-2.0 | Hugging Face, pesos bfloat16 y GGUF |
| Qwen2.5-Coder-7B-Instruct (base) | 7,6 B | no disponible en la informacion proporcionada | 5,6 % en la muestra de 90 tareas de dxcode-mend (Transformers) | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-32B-Instruct (profesor usado en bootstrap) | 32 B | no disponible en la informacion proporcionada | no disponible como cifra directa; se uso como profesor en el bootstrap | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos mencionados en la model card. No se dispone de datos de otros agentes de reparacion de codigo en la informacion proporcionada.

## Limitaciones y advertencias

- Disenado exclusivamente para reparar fallos en repositorios Python donde un comando de tests define el exito; no es un modelo de chat general.
- Entrenado y evaluado solo en Python y en fallos pequenos de sitio unico; su comportamiento en otros lenguajes o en cambios multi-sitio no esta documentado.
- Resuelve una minoria de tareas (en torno al 20-23 % en su benchmark interno); los cambios propuestos requieren revision humana y ejecucion en sandbox.
- Riesgo de alucinacion en la generacion de codigo y en la interpretacion de errores; el bucle de tests mitiga parcialmente este riesgo, pero no lo elimina.
- Los comandos de shell emitidos por el agente pueden ser destructivos; el autor recomienda ejecutarlo en un contenedor aislado sin acceso a red ni credenciales.
- Los resultados publicados proceden de un benchmark propio con fallos sinteticos y no son comparables con SWE-bench ni con otras clasificaciones publicas; no hay resultados en benchmarks estandar.
- El checkpoint liberado se selecciono como el mejor de 11 sobre el split de evaluacion, por lo que las cifras de la tabla de progreso son optimistas.
- Cobertura linguistica limitada a ingles y codigo; no se declara soporte para castellano ni para otros idiomas naturales.
- La licencia Apache-2.0 permite uso comercial, pero el modelo es una obra derivada de Qwen2.5-Coder-7B-Instruct (Alibaba Cloud), por lo que se deben respetar las condiciones de la licencia base.
- La model card indica que el mantenimiento oficial del modelo se ha trasladado a la cuenta `iChancellorAI/dxCode-7B`; el repositorio de `bankyresearch` puede quedar desactualizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bankyresearch/dxCode-7B
- Repositorio oficial indicado por el autor: https://huggingface.co/iChancellorAI/dxCode-7B
- Pagina de producto: https://www.ichancellors.com/dxcode
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/bankyresearch/dxcode-mend
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
