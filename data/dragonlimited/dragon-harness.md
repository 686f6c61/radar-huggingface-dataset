# dragonlimited/dragon-harness

## Resumen

dragon-harness es una capa de herramientas (tool layer) de código abierto publicada por el usuario dragonlimited en Hugging Face. No es un modelo de lenguaje: es un paquete Python que proporciona recuperación aumentada (RAG) y consulta determinista sobre datos financieros de la SEC (XBRL y corpus de filings), pensado para convertir un modelo local pequeño (el autor menciona uno de 7B parámetros) en un agente financiero competente sin necesidad de API keys ni red en tiempo de inferencia.

El proyecto se apoya en dos sustratos diferenciados: un índice vectorial y de texto completo sobre un corpus de documentos (LanceDB) para información narrativa, y una base de datos DuckDB con hechos XBRL de la SEC para cifras reportadas. Sobre ellos expone cinco funciones publicadas como servidor MCP, además de una CLI (`dragon`) y una API Python.

Su relevancia radica en el enfoque: el autor sostiene que un modelo de 7B tiene capacidad memorística limitada, mientras que un índice de recuperación no, y presenta mediciones propias sobre un conjunto de evaluación de 6.802 ítems (`Dragon-Finance-Eval`) en el que el harness, sin ningún modelo en el bucle, alcanza un 99,8% de acierto frente al 1,7% de una elección arbitraria de candidato. La licencia es Apache 2.0 y el idioma declarado es inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; es un paquete Python de herramientas (RAG sobre LanceDB + hechos XBRL en DuckDB) que envuelve a un LLM externo |
| Parámetros totales | No disponible (no aplica; el autor menciona un modelo local de 7B como consumidor, sin especificar cuál) |
| Parámetros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo consumidor y de la configuración de recuperación `-k`) |
| Tipos de cuantización | No disponible (no aplica al harness; depende del modelo consumidor) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica; se distribuye como paquete Python instalable (`pip install`), sin pesos publicados |

## Arquitectura y entrenamiento

El harness no entrena ningún modelo. Su arquitectura es una capa de orquestación con dos herramientas principales no intercambiables: `search_knowledge`, que opera sobre un corpus troceado en chunks con búsqueda vectorial más texto completo (índice LanceDB), orientada a contenido narrativo como factores de riesgo, MD&A, notas a pie de página y políticas; y `query_financials`, que opera sobre hechos XBRL de la SEC (etiquetas `num`/`sub`) para cualquier cifra reportada concreta.

Un detalle de diseño destacable es que `query_financials` devuelve el conjunto de candidatos en lugar de exigir al modelo que nombre una etiqueta: un filing y periodo exponen una mediana de 43 etiquetas candidatas (máximo 132), y la elección la realiza `resolve()` de forma determinista mediante prioridades de etiquetas ordenadas (por ejemplo, `Revenues` antes que `RevenueFromContractWithCustomerExcludingAssessedTax`) y fórmulas explícitas como `formula:gross_profit`. El sistema usa por defecto el modelo de embeddings `BAAI/bge-small-en-v1.5` y permite ejecución en CPU o CUDA mediante la variable `DRAGON_DEVICE`. Otra decisión técnica documentada es abrir una conexión DuckDB por llamada y cerrarla siempre, porque mantener una conexión abierta a través de un timeout provoca un bloqueo del proceso.

## Capacidades

- Recuperación de conocimiento narrativo sobre corpus financieros mediante búsqueda híbrida (vectorial y texto completo).
- Consulta de cifras financieras reportadas en XBRL de la SEC, devolviendo el conjunto de etiquetas candidatas para un filing y periodo.
- Resolución determinista de preguntas numéricas mediante prioridades de etiquetas y fórmulas (por ejemplo, cálculo de beneficio bruto a partir de ingresos y coste de ingresos).
- Resolución de identificadores de compañía a CIK (por ejemplo, `dragon filer "3M CO"` devuelve CIK 66740).
- Publicación de cinco herramientas vía Model Context Protocol: `search_knowledge_tool`, `query_financials_tool`, `resolve_filer_tool`, `candidate_tags_tool` y `resolve_question_tool`.
- Interfaz de línea de comandos con subcomandos `filer`, `candidates`, `resolve`, `facts` y `search`.
- API Python importable (`search_knowledge`, `query_financials`, `candidate_tags`, `resolve`).
- Funcionamiento completamente local, sin API key ni red en tiempo de inferencia, y sin GPU requerida para las herramientas.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas avanzadas, visión ni audio propias, ya que dependen del modelo consumidor.

## Casos de uso

- Análisis de estados financieros por periodo: un analista pregunta por el beneficio bruto de un periodo concreto y el harness resuelve la cifra desde XBRL con una fórmula determinista, evitando que el modelo tenga que memorizar o adivinar la etiqueta contable correcta.
- Agente financiero local con modelo pequeño: se conecta el servidor MCP a un harness cliente (OpenCode, Claude Desktop u otro compatible con MCP) y un modelo de 7B en local puede responder preguntas numéricas apoyándose en las herramientas en lugar de en su memoria paramétrica.
- Auditoría y verificación de cifras: al devolver el conjunto de candidatos y el método de resolución (`formula:gross_profit`, por ejemplo), permite trazar cómo se obtuvo cada número y contrastarlo con el filing original.
- Búsqueda de revelaciones narrativas: consultas como "interest rate risk disclosure" recuperan fragmentos relevantes de factores de riesgo, MD&A o notas, útiles para revisión de due diligence.
- Extracción de hechos por formulario y fecha: el subcomando `dragon facts` filtra por nombre de compañía, formulario (10-Q, 10-K) y fecha de periodo, lo que sirve para construir series temporales de métricas reportadas.
- Evaluación reproducible de pipelines financieros: el conjunto `Dragon-Finance-Eval` y la separación entre harness y modelo permiten medir por separado la contribución de la recuperación y la del LLM en el resultado final.
- Integración en pipelines de datos internos: la API Python permite incorporar la resolución de etiquetas y la búsqueda sobre corpus a procesos batch de extracción y normalización de datos SEC.

## Benchmarks y rendimiento

El autor publica resultados sobre `Dragon-Finance-Eval` (6.802 ítems verificados) medidos sin ningún modelo en el bucle:

| Estrategia | Precisión |
|---|---:|
| Elección de candidato arbitraria | 1,7% |
| Reducción léxica | 11,7% |
| Este harness | 99,8% |
| Oráculo (claves de verdad) | 100,0% |

Desglose por familia reportado por el autor: `fact_lookup` 99,8%, `arithmetic` 100%, `period_trap` 100%, `unit_trap` 100%. El subconjunto de gran capitalización alcanza el 100% (1.303/1.303). El autor afirma que un LLM respondiendo a libro cerrado obtiene aproximadamente un 0% en estos ítems. No se han publicado resultados de benchmarks estándar de LLM (MMLU, HumanEval, GSM8K) en la información disponible, ya que el harness no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM para el harness: no requiere GPU; las herramientas se ejecutan en CPU por defecto (`DRAGON_DEVICE=cpu`).
- VRAM adicional si se activa `DRAGON_DEVICE=cuda`: la correspondiente al modelo de embeddings `BAAI/bge-small-en-v1.5`, que es pequeño (no se especifica cifra exacta en la información disponible).
- El modelo consumidor (el 7B mencionado por el autor) sí requiere GPU según su cuantización; el harness no impone requisitos sobre él.
- Almacenamiento: se necesita el índice LanceDB (`DRAGON_RAG_DIR`, por defecto `/home/marimo/dragon_rag`) y la base de datos de hechos DuckDB (`DRAGON_FACTS_DB`, por defecto `/home/marimo/dragon_fsds/facts.duckdb`); no se publican tamaños en disco.
- Despliegue: instalación como paquete Python (`pip install "./dragon-harness[mcp]"`) y ejecución del servidor MCP con `python -m dragon_harness.mcp_server` (transporte stdio).
- Latencia y throughput: no disponibles.
- Advertencia de instalación documentada por el autor: `pip install` directamente desde la URL del Hub falla por un clon parcial (`--filter=blob:none`) que el servidor git no resuelve; es necesario clonar primero y luego instalar en local.

## Comparativa con modelos similares

No disponible. dragon-harness no es un modelo de lenguaje, sino una capa de herramientas y recuperación específica para datos financieros de la SEC; la información proporcionada no incluye alternativas comparables de la misma categoría (por ejemplo, otros harnesses MCP financieros o frameworks RAG sobre XBRL) con parámetros, contexto, rendimiento y licencia verificables.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto por sí mismo; toda la capacidad lingüística proviene del LLM consumidor.
- Cobertura limitada al dominio financiero estadounidense: los hechos proceden de XBRL de la SEC y el corpus es en inglés; no se documenta soporte multilingüe ni de otros mercados reguladores.
- Dependencia de rutas por defecto absolutas (`/home/marimo/...`) que deben reconfigurarse mediante variables de entorno en cualquier despliegue distinto del original.
- Los resultados del 99,8% son automedidos por el autor sobre su propio conjunto de evaluación (`Dragon-Finance-Eval`); no se han publicado verificaciones independientes en la información disponible.
- Riesgo de alucinación del modelo consumidor si este ignora las herramientas y responde de memoria; el diseño del harness mitiga el problema numérico, pero no lo elimina en la capa de lenguaje.
- La instalación directa desde el Hub está rota según el propio autor; requiere clonado previo, lo que complica pipelines automatizados.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, sin ecosistema de usuarios ni validación comunitaria documentada.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantías, soporte ni compromisos de mantenimiento.
- La documentación remite a un repositorio separado (`dragon-state`) con correcciones que el autor indica leer antes de confiar en cualquier otro documento, incluida la propia model card.

## Enlaces

- Hugging Face del harness: https://huggingface.co/dragonlimited/dragon-harness
- Índice de estado del proyecto: https://huggingface.co/dragonlimited/dragon-state/blob/main/docs/00-START-HERE.md
- Inventario de repositorios: https://huggingface.co/dragonlimited/dragon-state/blob/main/docs/01-WHAT-EXISTS.md
- Historial de sesiones y resultados: https://huggingface.co/dragonlimited/dragon-state/blob/main/docs/02-WHAT-HAS-BEEN-DONE.md
- Registro de checkpoints y hashes: https://huggingface.co/dragonlimited/dragon-state/blob/main/docs/03-CHECKPOINTS.md
- Guía de verificación: https://huggingface.co/dragonlimited/dragon-state/blob/main/docs/04-HOW-TO-VERIFY.md
- Trabajo pendiente: https://huggingface.co/dragonlimited/dragon-state/blob/main/docs/05-OPEN-WORK.md
- Runbook de relanzamiento: https://huggingface.co/dragonlimited/dragon-state/blob/main/docs/06-RUNBOOK-RELAUNCH.md
- Correcciones: https://huggingface.co/dragonlimited/dragon-state/blob/main/docs/07-CORRECTIONS.md
