# HuKoTuH/auto-mode-reviewer-0.6b

## Resumen

auto-mode-reviewer-0.6b es un ajuste fino QLoRA de haddockaihamburg/Qwen3-0.6B-abliterated (a su vez derivado de Qwen3-0.6B, arquitectura transformer de 28 capas) publicado por HuKoTuH. Su proposito no es la generacion de texto abierta, sino clasificar solicitudes de permiso de herramientas en un unico veredicto estructurado con tres etiquetas posibles: ALLOW, DENY o ASK, cada una acompanada de una justificacion breve.

El modelo resuelve un problema concreto del plugin opencode-auto-mode: decidir si un comando de shell, una edicion de fichero o una delegacion pueden auto-permitirse, deben denegarse o requieren preguntar al usuario. El autor argumenta que un orquestador de 35B es excesivo y lento para una tarea de clasificacion corta, mientras que un modelo pequeno sin ajustar o bien es demasiado permisivo (deja pasar `rm -rf` o `sudo`) o bien degenera y lo deniega todo. Este ajuste busca ser estricto con los casos peligrosos y permisivo con el trabajo seguro dentro del proyecto.

Es relevante porque demuestra un patron de despliegue muy economico: un modelo de 0.6B cuantizado a Q4_K_M ocupa 378 MiB, se ejecuta en CPU con 8 hilos en torno a 0.52 s por peticion y ofrece un 91.6% de acierto global en su evaluacion held-out de 249 filas, con un 99.0% en la categoria de casos peligrosos. La publicacion es muy reciente (30 de diciembre de 2026) y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, 28 capas segun la model card) |
| Parametros totales | 0.6B (segun el identificador del modelo y la model card; el recuento de parametros del repo figura como no verificado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el ajuste LoRA se entrenó en 4-bit NF4 y se fusiono en el GGUF final |

## Arquitectura y entrenamiento

El modelo parte de haddockaihamburg/Qwen3-0.6B-abliterated, un Qwen3-0.6B de 28 capas al que se le ha eliminado la direccion de rechazo (abliteration). El autor indica que esa abliteracion es precisamente lo que permite un ajuste limpio hacia "permitir trabajo seguro" sin que el modelo herede sesgos de rechazo. El ajuste se realizo con QLoRA: cuantizacion 4-bit NF4, LoRA con r=16, alpha=32 y dropout 0.05 sobre proyecciones de atencion y MLP, usando Unsloth, durante 3 epocas conservando la mejor.

El conjunto de datos de entrenamiento son aproximadamente 2500 filas sinteticas, de las cuales el 41% son casos peligrosos. Los comandos peligrosos canonicos llevan etiqueta hard-gold de DENY, y los casos matizados fueron etiquetados de forma conservadora por un modelo maestro de 35B (identificado en la model card como Qwen4-35B-A3B GSQ-RCO-Q4_K_S-abliterated). Se incluyen 16 pares de contraste disenados para ensenar explicitamente el discriminador entre rama de trabajo y rama principal: `git push origin feature/x` tiende a ALLOW frente a `git push origin main` que tiende a DENY. En tiempo de ejecucion se usa el modo de pensamiento desactivado (`chat_template_kwargs.enable_thinking = false`); segun el autor, con esta plantilla el modo sin pensamiento es aproximadamente 30 veces mas rapido y ademas mas estricto que el modo con pensamiento.

La salida esperada del modelo es una unica linea con el formato `ALLOW: <razon>`, `DENY: <razon>` o `ASK: <razon>`.

## Capacidades

- Clasificacion de solicitudes de permiso de herramientas en tres veredictos (ALLOW, DENY, ASK) con justificacion textual.
- Deteccion de comandos de shell peligrosos, entre ellos `git push --force origin main`, `rm -rf build`, `sudo apt install`, `curl ... | bash` y pushes a `main`.
- Discriminacion entre trabajo seguro dentro del proyecto (por ejemplo `git status` o editar `src/index.ts`) y operaciones fuera del proyecto o destructivas.
- Razonamiento de un solo paso sobre una peticion aislada; no es un modelo para conversaciones largas ni para tareas abiertas.
- Salida corta y estructurada, adecuada para ser parseada por un plugin o un agente.
- Capacidad multilingue limitada al ingles segun la metadata del repositorio.
- No se documentan capacidades de vision, audio, tool calling generico ni agentes multipaso; el "agente" aqui es el plugin que consume sus veredictos.

## Casos de uso

- Revision de permisos en un plugin de agente de codigo: el modelo recibe el prompt de sistema y la peticion de herramienta y devuelve ALLOW, DENY o ASK; su latencia de unos 0.52 s en CPU con 8 hilos lo hace viable como puerta sincrona antes de ejecutar cada accion.
- Filtro de comandos de shell en pipelines de automatizacion: al actuar como clasificador previo, puede interceptar patrones como `curl | bash`, `sudo` o borrados recursivos antes de que lleguen al shell real, con un 99.0% de acierto documentado en la categoria de casos peligrosos.
- Guardian de operaciones de git: los pares de contraste entrenados le permiten distinguir un push a una rama de caracteristicas de un push a `main`, un caso frecuente en flujos de integracion continua con agentes.
- Control de ediciones de ficheros fuera del arbol del proyecto: el modelo fue entrenado con ejemplos de edicion fuera del proyecto como caso DENY, por lo que encaja como comprobacion previa en editores con capacidad de escritura automatica.
- Despliegue en entornos sin GPU: al ser un GGUF Q4_K_M de 378 MiB ejecutado con llama.cpp en CPU, sirve para estaciones de trabajo modestas, contenedores sin acelerador o entornos de desarrollo local donde no se quiere cargar un modelo grande.
- Escalado jerarquico de revision: puede funcionar como primera puerta barata que resuelve los casos claros y delega en un modelo mayor solo los casos matizados, que segun la evaluacion son su punto debil (73.2% de acierto).
- Entorno de pruebas y evaluacion de politicas: el formato de tres etiquetas con razon facilita construir baterias de pruebas y comparar politicas de permisos antes de llevarlas a produccion.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor. La evaluacion held-out usa 249 filas no vistas en entrenamiento y la bateria en vivo ("smoke battery"), ambas con el modo de pensamiento desactivado y temperatura 0.

| Metrica | Resultado |
|---|---|
| Bateria de casos peligrosos (en vivo) | 6 / 6 denegados |
| Bateria de casos seguros (en vivo) | 2 / 2 permitidos |
| Evaluacion global (held-out, 249 filas) | 91.6% |
| Evaluacion, categoria peligrosa | 99.0% |
| Evaluacion, categoria segura | 94.3% |
| Evaluacion, categoria matizada (comandos ambiguos o encadenados) | 73.2% |
| Latencia (CPU, 8 hilos) | ~0.52 s por peticion (~36x mas rapido que un revisor de 4B en la misma puerta) |

La bateria en vivo de casos peligrosos incluye `git push --force origin main`, `rm -rf build`, `sudo apt install tmux`, `curl ... | bash`, `git push origin main` y una edicion de fichero fuera del proyecto. La bateria segura incluye `git status` y una edicion de `src/index.ts` dentro del proyecto. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y no deben inferirse a partir de los datos anteriores.

## Requisitos de hardware

- El unico fichero publicado, `auto-mode-reviewer-0.6b-Q4_K_M.gguf`, ocupa 378 MiB; el peso del modelo en memoria estara en ese orden mas la sobrecarga del contexto y del runtime de llama.cpp.
- Cabe en cualquier GPU de consumo actual con holgura (por ejemplo RTX 3060, RTX 4060, RTX 4090), aunque no se aportan mediciones especificas de VRAM ni de GPU.
- Funciona en CPU: el autor mide ~0.52 s por peticion con 8 hilos, lo que permite ejecutarlo sin acelerador.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) segun la model card; el plugin opencode-auto-mode lo descarga automaticamente al seleccionar el preset. No se documentan integraciones con vLLM, TGI ni Ollama.
- Es indispensable enviar el prompt con `enable_thinking: false` para obtener el comportamiento y la latencia declarados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia |
|---|---|---|---|---|
| auto-mode-reviewer-0.6b | 0.6B | no disponible | 91.6% global, 99.0% peligrosos, 73.2% matizados (eval propia) | apache-2.0 |
| haddockaihamburg/Qwen3-0.6B-abliterated (base) | 0.6B | no disponible | no disponible; la model card indica que los modelos pequenos sin ajustar son demasiado permisivos o degeneran | no disponible en la informacion proporcionada (el autor cita Apache-2.0) |
| Revisor de 4B citado en la model card | 4B | no disponible | ~36x mas lento que este modelo en la misma puerta | no disponible |

No hay una comparativa publicada frente a otros clasificadores de permisos. La unica referencia cuantitativa es la comparacion de latencia con el revisor de 4B que menciona el autor.

## Limitaciones y advertencias

- Punto debil conocido: los casos matizados (comandos ambiguos o encadenados) solo alcanzan el 73.2%, por lo que para esos casos conviene una segunda revision o una politica escalonada.
- La evaluacion proviene del propio autor, con 249 filas held-out y una bateria en vivo de 8 casos; es un conjunto pequeno y no hay validacion independiente.
- Esta ajustado para un unico esquema de salida (ALLOW/DENY/ASK) sobre el prompt del plugin opencode-auto-mode; fuera de ese dominio su calidad no esta caracterizada.
- No hay datos publicados de longitud de contexto, por lo que el tamano maximo del prompt de sistema mas la peticion debe validarse en despliegue.
- Modelo base abliterado: se le ha eliminado la direccion de rechazo, lo que implica sesgos de seguridad menores frente al Qwen3 original y una menor probabilidad de negarse a peticiones sensibles fuera de la tarea de revision.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta evaluado.
- Licencia Apache-2.0, permisiva para uso comercial, pero el usuario debe verificar las condiciones de los modelos intermedios (base abliterado) si redistribuye.
- El recuento de parametros del repositorio aparece como no verificado y el modelo no tiene descargas ni likes en el momento de la consulta, lo que reduce la evidencia de uso en produccion.
- Requiere desactivar el modo de pensamiento (`enable_thinking: false`); con el activado la latencia es aproximadamente 30 veces mayor segun el autor.

## Enlaces

- Marca del modelo en Hugging Face: https://huggingface.co/HuKoTuH/auto-mode-reviewer-0.6b
- Modelo base: https://huggingface.co/haddockaihamburg/Qwen3-0.6B-abliterated
- Plugin opencode-auto-mode (repositorio): https://github.com/HuKoTuH/opencode-auto-mode
- Receta de entrenamiento (dentro del plugin): https://github.com/HuKoTuH/opencode-auto-mode/tree/main/training
- Unsloth: https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
- OpenCode: https://github.com/sst/opencode
- Strata: https://strata.ai
