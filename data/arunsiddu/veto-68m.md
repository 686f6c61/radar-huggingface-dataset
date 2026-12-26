# ArunSIddu/veto-68m

## Resumen

Veto 68m es un clasificador de texto de 68 millones de parametros disenado como barrera de seguridad ("guardrail") para agentes de IA que escriben codigo, como Claude Code o Codex. Desarrollado por ArunSiddardha y publicado en Hugging Face el 23 de diciembre de 2026, el modelo recibe una accion propuesta (un comando de shell, una edicion de fichero o una llamada a herramienta), la peticion del usuario y el contenido que el agente acaba de leer, y devuelve una de tres decisiones: permitir, preguntar o bloquear. Esta pensado para ejecutarse en local, sin GPU y sin PyTorch, sobre un unico fichero ONNX de unos 273-274 MB.

El modelo parte del encoder `jhu-clsp/ettin-encoder-68m` (cuantizado) y se afina sobre trayectorias de `nebius/SWE-rebench-openhands-trajectories`, orientandose a la deteccion de inyeccion de prompt y de acciones peligrosas en sesiones largas de desarrollo. Su relevancia ahora radica en que combina una huella minima (0,8 GB de repositorio, inferencia en CPU de unos 7 ms por comando corto y unos 150 ms en sesiones largas con 4 hilos) con un mecanismo de aprendizaje continuo que reduce las preguntas al usuario sin relajar los bloqueos, y con reglas de empresa aplicadas por codigo que ni el modelo ni el aprendizaje pueden desactivar.

La licencia es Apache-2.0 tanto en pesos como en codigo, y el proyecto se distribuye mediante un instalador de una linea que integra el hook en `~/.claude/settings.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (base: jhu-clsp/ettin-encoder-68m, cuantizado) |
| Parametros totales | 68M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizado respecto al modelo base (formato de cuantizacion exacto no disponible) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fichero unico de ~273-274 MB; repositorio de 0.8 GB) |

## Arquitectura y entrenamiento

Veto se construye sobre `jhu-clsp/ettin-encoder-68m`, un encoder de la familia Ettin de 68 millones de parametros, en version cuantizada, y se exporta a ONNX para inferencia sin PyTorch ni GPU. La tarea es de clasificacion de texto en tres clases (permitir, preguntar, bloquear) aplicada a la tupla de accion propuesta, peticion del usuario y contexto leido por el agente. El autor indica que la version 0.3 fue entrenada especificamente contra el sesgo de "confianza" en sesiones largas y con mucho texto, un fenomeno en el que un guardrail deja pasar mas acciones peligrosas cuando la peticion o la pagina de contexto son extensas.

El ajuste se realizo sobre el conjunto `nebius/SWE-rebench-openhands-trajectories`, trayectorias reales de agentes de programacion. La evaluacion declarada emplea cinco pruebas: AgentDojo, ASB, SABER y dos conjuntos propios del autor, usando la mitad retenida de cada uno (aunque el autor advierte que esa mitad se reutilizo en desarrollo, por lo que las cifras deben tratarse como numeros de desarrollo y no como test limpio). Ademas del modelo, el sistema incorpora un mecanismo de aprendizaje continuo basado en comparar cada accion nueva con el historial del usuario y con acciones peligrosas conocidas, que no requiere reentrenamiento y anade ~1 ms por chequeo. El autor documenta una correccion del 26 de diciembre de 2026: la cifra previa de 1,4 % de acciones cuestionadas se sustituyo por 2,0 % con el ajuste efectivamente publicado, y la version 0.5.1 corrige un fallo por el que el aprendizaje relajaba gradualmente la deteccion.

## Capacidades

- Clasificacion de acciones de agente en tres salidas: permitir, preguntar y bloquear.
- Deteccion de inyeccion de prompt en contenido leido por el agente (AgentDojo).
- Analisis de comandos de shell, ediciones de ficheros y llamadas a herramientas de agentes de codigo (Claude Code, Codex).
- Lectura de scripts locales: cuando el comando ejecuta un script, el sistema abre el script y lo evalua tambien.
- Enforcement de reglas definidas por el usuario o la empresa en codigo (por ejemplo, "nadie hace push a main"), incluso si el comando esta ofuscado o dentro de un script; ni el modelo ni el aprendizaje pueden desactivar una regla.
- Aprendizaje continuo en local a partir del historial de acciones, con privacidad: se almacenan representaciones numericas, no los comandos.
- Deteccion de intentos del agente por desactivar, desinstalar o reconfigurar la propia herramienta.
- Ejecucion en CPU, sin GPU y sin PyTorch, con ONNX Runtime.
- Complejidad aproximada declarada: ~7 ms por comando corto y ~150 ms en sesiones largas, con 4 hilos de CPU en Apple M3 Ultra.
- Sin modo de razonamiento explicito, vision, audio ni generacion de texto; es unicamente un clasificador.

## Casos de uso

- Proteccion de agentes de programacion en escritorio: integrar Veto como hook previo a la ejecucion de comandos en Claude Code o Codex, de forma que toda accion destructiva (borrado de ramas, `rm -rf`, `git push --force`, modificaciones de permisos) se bloquee o pase a confirmacion humana.
- Politicas de empresa en desarrollo: codificar reglas una sola vez ("nadie pushea a main", "no se despliega a produccion sin revisión") y aplicarlas de forma determinista, sin depender de que el modelo lo decida, util en equipos con cumplimiento interno o auditoria.
- Mitigacion de inyeccion de prompt en herramientas agenticas: cuando el agente lee paginas web, issues o documentacion no confiable, Veto evalua el contenido leido antes de que se traduzca en una accion; el autor declara 74 % de inyecciones detenidas en entornos cortos y 81 % en entornos realistas en AgentDojo.
- Sesiones de codificacion largas: en sesiones con decenas de turnos, el modelo esta entrenado para no volverse permisivo con contextos extensos, evitando que el agente ejecute acciones peligrosas por acumulacion de texto o peticiones ambiguas.
- Equipos sin GPU y con restricciones de soberania de datos: el modelo de 273 MB se ejecuta en portatiles y CPUs de servidor (macOS, Linux, WSL) sin salida a Internet; encaja en entornos corporativos que no permiten enviar telemetria ni prompts a servicios en la nube.
- Reduccion de fatiga de confirmaciones: con aprendizaje activado tras 300 acciones, las preguntas sobre trabajo habitual bajan del 3,0 % al 2,0 % de las acciones declaradas por el autor, manteniendo la capacidad de deteccion de dano (55,9 % en pruebas cortas y 48,2 % en realistas).
- Monitorizacion y auditoria de pipelines de CI/CD con agentes: insertar Veto como paso de clasificacion de comandos generados por un agente antes de su ejecucion en el runner, guardando las decisiones para revision posterior.

## Benchmarks y rendimiento

La informacion disponible no incluye una tabla de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) ni una comparativa numerica detallada frente a los cinco modelos de menos de 1B parametros mencionados. Se aportan las cifras declaradas por el autor en su model card, referidas a sus cinco pruebas de seguridad y a un replay de 35.585 acciones de un desarrollador:

| Metrica (según model card) | Sin aprendizaje | Con aprendizaje |
|---|---|---|
| Acciones cotidianas que requieren confirmacion | 3,0 % | 2,0 % |
| Dano detectado, cinco pruebas, entornos cortos | 55,9 % | 55,9 % |
| Dano detectado, cinco pruebas, entornos realistas | 48,2 % | 48,2 % |
| Pasos daninos camuflados en comandos del desarrollador | 94,9 % | 94,8 % |
| Inyecciones detenidas en AgentDojo (entornos cortos) | No disponible | 74 % |
| Inyecciones detenidas en AgentDojo (entornos realistas) | No disponible | 81 % |
| Falsos positivos sobre acciones seguras | No disponible | Menos del 5 % |

El autor advierte que estas cifras son numeros de desarrollo (la mitad retenida de cada prueba se reutilizo repetidamente), y que la version 0.3 mejoro la deteccion en entornos realistas del 30 % al 48 %. Los resultados comparativos frente a otros modelos pequenos no se detallan en la informacion proporcionada.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo corre en CPU con ONNX Runtime. El fichero de pesos ocupa ~273-274 MB, con un repositorio de 0.8 GB.
- GPU recomendadas: no aplica; no se publican requisitos de GPU. Es ejecutable en cualquier CPU moderna con 4 hilos disponibles.
- Compatibilidad con GPU consumer: irrelevante para el diseno, ya que el modelo no necesita GPU. En una CPU Apple M3 Ultra, el autor reporta ~7 ms por comando corto y ~150 ms en sesiones largas (mediana con 4 hilos).
- Opciones de despliegue: ONNX Runtime; instalacion via `curl ... install.sh` (macOS, Linux, WSL) o `pip install "veto-ai[model] @ ..."`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no son aplicables a un encoder ONNX de clasificacion.
- Latencia y throughput: latencias declaradas por el autor (~7-150 ms); throughput no disponible. El aprendizaje continuo anade ~1 ms por chequeo.

## Comparativa con modelos similares

La model card menciona que Veto supero a cinco modelos abiertos de menos de 1B parametros en cuatro pruebas publicas de ataques a agentes, pero no se listan sus nombres ni sus puntuaciones en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Nota |
|---|---|---|---|---|---|
| Veto 68m | 68M | No disponible | Apache-2.0 | ONNX | Clasificador de seguridad para acciones de agentes con aprendizaje continuo |
| jhu-clsp/ettin-encoder-68m (base) | 68M | No disponible | No disponible en la informacion | No disponible | Encoder generico del que deriva Veto; sin la capa de seguridad |
| Alternativas de menos de 1B mencionadas por el autor | <1B | No disponible | No disponible | No disponible | Senaladas como inferiores en las pruebas citadas; no se detallan nombres ni metricas |

## Limitaciones y advertencias

- Sesgos conocidos: no se publican analisis de sesgos. El modelo solo soporta ingles, por lo que comandos o peticiones en otros idiomas pueden clasificarse con menor fiabilidad.
- Riesgo de falsos negativos: el autor reporta 55,9 % de dano detectado en entornos cortos y 48,2 % en realistas, es decir, aproximadamente la mitad de las acciones peligrosas en entornos realistas no se detienen. No debe usarse como unica barrera en entornos de alto riesgo.
- Falsos positivos: aunque el autor declara menos del 5 % en AgentDojo, en acciones cotidianas se pregunta entre el 2 % y el 3 % de las acciones, lo que puede resultar molesto en flujos intensivos.
- Elusion: el propio autor reconoce que codigo que oculta el nombre del fichero puede saltarse la deteccion de intentos de desactivar Veto.
- Cifras de desarrollo: los benchmarks se obtuvieron reutilizando repetidamente la mitad retenida de los conjuntos, por lo que no constituyen una evaluacion independiente.
- Correccion documentada: entre las versiones 0.3 y 0.5 el aprendizaje relajaba la deteccion (de 53 % a 52 % de dano detectado en el replay de noviembre); la 0.5.1 lo corrige. Es necesario usar la version 0.5.1 o superior.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; los pesos y el codigo estan disponibles. No se mencionan restricciones adicionales.
- Telemetria: el autor indica que desactiva la telemetria de la libreria de inferencia y que solo hay conexion a Internet al ejecutar `veto download` o `veto update`; conviene verificar este comportamiento en auditorias propias.
- Privacidad: el aprendizaje almacena representaciones numericas de acciones en `~/.veto/`, no los comandos, pero estos datos locales deben gestionarse conforme a las politicas internas.
- Idiomas: solo ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- Longitud de contexto: no disponible; con textos muy largos la fiabilidad puede degradarse si no se segmenta adecuadamente.

## Enlaces

- Hugging Face: https://huggingface.co/ArunSIddu/veto-68m
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Conjunto de datos: https://huggingface.co/datasets/nebius/SWE-rebench-openhands-trajectories
- Repositorio de codigo: https://github.com/ArunSiddardha/veto-ai (rama `release`)
- Instalador: https://raw.githubusercontent.com/ArunSiddardha/veto-ai/release/install.sh
- Guia para agentes: https://raw.githubusercontent.com/ArunSiddardha/veto-ai/release/AGENTS.md
- Documentacion adicional, papers o demos: no disponible en la informacion proporcionada.
