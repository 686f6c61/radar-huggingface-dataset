# Khaledo1/GrandNexus

## Resumen

GrandNexus (etiquetado como v7.2.3-rc) es un proyecto de investigacion open source publicado por el usuario Khaledo1 en Hugging Face bajo licencia Apache 2.0. No se trata de un modelo de lenguaje con pesos entrenados, sino de un marco de arquitectura cognitiva neuro-simbolica: un traductor anclado (basado en Claude mediante API) que convierte texto y preguntas a un lenguaje logico propio, y un motor de referencia llamado `nexus_logic` que emite veredictos (si / no / desconocido / contradictorio) acompanados de una prueba imprimible verificada contra el solver ASP clingo.

El nucleo del sistema resuelve el problema de la fidelidad en el razonamiento: cada afirmacion logica generada cita el fragmento de texto del que procede (anclaje), y la decision final la toma un motor simbolico determinista, no el LLM. El LLM actua solo como traductor; el veredicto estricto se devuelve como texto plano y el veredicto basado en conocimiento de fondo se reporta por separado. Alrededor de ese nucleo hay un andamiaje experimental de 2025 (memorias, grafo, orquestador, capa 15/05) que el autor describe explicitamente como "ejecutable pero no demostrado".

El repositorio se distribuye como un snapshot autocontenido en un ZIP con paquete Python, herramientas de benchmark (FOLIO, deliberacion, diff de motores), tests offline y un LOGBOOK.md con 49 entradas de hipotesis-resultado-decision. No se publican pesos, no hay pipeline declarado y el contador de descargas y likes es cero en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Neuro-simbolica hibrida: traductor LLM (Claude via API) + motor logico de referencia (`nexus_logic`) con exportacion a clingo (ASP) |
| Parametros totales | no disponible (no es un modelo de pesos; el LLM subyacente es Claude, accedido por API) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no aplica: no hay pesos publicados) |
| Idiomas soportados | ingles (codigo, herramientas, tests, logbook y README); modulos legacy de 2025 conservan comentarios en frances |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (distribucion como codigo Python en ZIP; sin safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de dos etapas. En la primera, un LLM (Claude, con prompt v5.4 del `translator_v5.py`) actua como traductor anclado: convierte el texto y la pregunta en un programa del lenguaje `nexus_logic`, donde cada sentencia cita el span exacto del que se extrae. En la segunda, el motor de referencia `nexus_logic` (parser, motor con disyunciones, formulas y reduccion al absurdo, exportacion a clingo y puente) decide el veredicto y emite una prueba verificable. Existe tambien un traductor JSON anterior (prompts v1-v4) conservado para comparacion, y una via alternativa solo-gramatica cuando no hay `ANTHROPIC_API_KEY`.

No hay entrenamiento propio documentado: no se especifican tokens, composicion de dataset ni fases de RLHF/DPO, porque el proyecto no entrena pesos. La innovacion tecnica declarada es el anclaje obligatorio de cada sentencia logica al texto fuente y la verificacion diferencial del motor propio contra clingo (`tools/diff_engines.py`). El sistema opera en dos modos: laboratorio (por defecto, determinista, sin procesos en segundo plano) y live (`boot(start_core=True)`). El experimento de deliberacion (varias lecturas y relectura dirigida) se describe como hipotesis rechazada en la entrada 44 del logbook.

## Capacidades

- Razonamiento simbolico con veredicto explicito: si, no, desconocido o contradictorio, con prueba imprimible.
- Traduccion anclada de texto a logica: cada afirmacion generada queda vinculada al span del que procede.
- Verificacion formal de las decisiones contra el solver ASP clingo.
- Razonamiento con disyunciones, formulas y reduccion al absurdo en el motor de referencia.
- Memoria de agente, grafo de conocimiento y orquestador como andamiaje experimental (no demostrado).
- Aprendizaje continuo y representacion de conocimiento como lineas de investigacion declaradas en las etiquetas.
- Capacidades de IA explicable y seguridad de IA por diseno (decision trazable y separacion entre veredicto estricto y conocimiento de fondo).
- No se documentan tool calling generico, agentes multi-paso operativos, vision, audio ni modo thinking.

## Casos de uso

- Verificacion de inferencias en documentacion tecnica o legal: dado un texto y una pregunta, el sistema produce un veredicto con la cita del span que lo sustenta, lo que permite auditar cada conclusion sin confiar en la salida del LLM.
- Deteccion de contradicciones en bases de conocimiento: el motor devuelve explicitamente "contradictorio" cuando el conjunto de premisas es inconsistente, util para validar ontologias o registros normativos.
- Investigacion en IA neuro-simbolica: el repositorio incluye benchmarks FOLIO, de deliberacion y de diff de motores, lo que permite reproducir y comparar variantes del traductor y del motor.
- Evaluacion de fidelidad de LLMs: la comparacion entre la via "Claude solo" (control) y la via "Claude + nexus_logic" sirve para medir cuanto alucina el modelo frente a un decisor simbolico.
- Docencia de logica y representacion del conocimiento: el modo laboratorio determinista y los tests offline permiten ejecutar ejemplos (por ejemplo, el silogismo de Socrates) sin claves de API ni dependencias externas.
- Prototipado de asistentes con memoria y grafo: el andamiaje de memorias, grafo y orquestador, aunque no demostrado, ofrece un punto de partida ejecutable para experimentar con arquitecturas cognitivas.
- Auditoria de pipelines de decision: la exportacion a clingo y la prueba imprimible permiten integrar el veredicto en sistemas que exigen trazabilidad formal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye herramientas para ejecutarlos (`tools/bench_folio.py` sobre el split train de FOLIO congelado por content-sha, `tools/bench_deliberation.py`, `tools/diff_engines.py` y `tools/test_bench.py`), pero las salidas generadas se excluyen intencionadamente del control de versiones y no se aportan cifras.

## Requisitos de hardware

- VRAM para inferencia local: no aplica, ya que no se publican pesos. El razonamiento simbolico (`nexus_logic`) es CPU-only.
- La via con LLM requiere una clave `ANTHROPIC_API_KEY` y consume la API de Claude; sin clave, el sistema funciona solo con la via gramatical.
- GPU recomendadas: no disponibles; no se requiere GPU para el nucleo simbolico.
- Cabe en cualquier maquina capaz de ejecutar Python 3.10+ y, opcionalmente, clingo (`pip install clingo`).
- Opciones de despliegue: ejecucion directa como paquete Python (`from grandnexus.boot import boot`), en Colab o en cualquier entorno Python 3.10+; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no hay pesos.
- Latencia y throughput: no disponibles; dependen de la API externa de Claude en la via nx y del solver en la via simbolica.

## Comparativa con modelos similares

| Proyecto | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GrandNexus v7.2.3-rc | Marco neuro-simbolico (traductor LLM + motor logico) | no disponible (sin pesos) | no disponible | Apache 2.0 | Hugging Face, codigo en ZIP |
| Alternativas de razonamiento neuro-simbolico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada; la comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no hay pesos, no hay pipeline declarado y no puede usarse como LLM autonomo.
- El autor califica explicitamente el andamiaje de 2025 (memorias, grafo, orquestador, capa 15/05) como "ejecutable pero no demostrado"; no debe asumirse su funcionamiento en produccion.
- La via principal depende de la API de Claude (coste, latencia y disponibilidad externos); sin clave solo opera la via gramatical.
- El experimento de deliberacion se documenta como hipotesis rechazada (logbook 44), lo que limita las expectativas sobre esa funcionalidad.
- Los modulos legacy conservan comentarios y mensajes en frances, lo que puede dificultar el mantenimiento.
- No se han publicado benchmarks ni resultados de evaluacion; el rendimiento real es desconocido.
- Riesgo de sesgo y alucinacion del traductor LLM: el anclaje y la verificacion contra clingo mitigan, pero no eliminan, errores de traduccion que el motor podria validar formalmente sobre premisas mal extraidas.
- Idioma: documentacion y codigo en ingles; no se declaran capacidades multilingues del sistema.
- Licencia Apache 2.0 permite uso comercial del codigo, pero la dependencia de la API de Claude queda sujeta a los terminos de Anthropic.
- Proyecto con cero descargas y cero likes en el momento de la consulta: madurez y soporte comunitario muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Khaledo1/GrandNexus
- Repositorio incluido en el ZIP `GrandNexus_v7.2.3-rc_complete.zip` (paquete `grandnexus/`, herramientas en `tools/`, tests en `tests_lab/`, `LOGBOOK.md`)
- Solver clingo (dependencia opcional para verificacion): https://potassco.org/clingo/
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos fuera del espacio de Hugging Face del autor.
