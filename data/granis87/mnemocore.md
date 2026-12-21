# Granis87/MnemoCore

## Resumen

MnemoCore no es un modelo de lenguaje, sino un motor de memoria persistente para agentes de IA distribuido como paquete Python y servidor MCP. Lo desarrolla el usuario Granis87 (repositorio GitHub de RobinALG87) y se publica bajo licencia MIT. Su objetivo es dar a un agente memoria durable en un unico fichero SQLite, sin Docker, Redis ni base de datos vectorial, y sin dependencias pip en tiempo de ejecucion (solo biblioteca estandar de Python y SQLite FTS5).

La propuesta tecnica se apoya en tres pilares: alcance exacto de memoria (`MemoryScope` por tenant, usuario, agente, proyecto y sesion, con fallo cerrado), historial bitemporal (las actualizaciones sustituyen en lugar de sobrescribir, permitiendo consultar que era cierto y que se sabia en un momento dado) y recuperacion hibrida sin LLM (BM25 de SQLite FTS5 combinado con vectores binarios de 256 bits, fusionados localmente mediante RRF, con embeddings ONNX opcionales).

Es relevante ahora porque los agentes de codigo (Claude Code, Cursor, Codex) necesitan memoria local, inspeccionable y borrable, y porque el proyecto aborda explicitamente riesgos de seguridad de agentes (etiqueta OWASP ASI06): cadena de auditoria con hash, cuarentena de procedencia, defensa frente a inyeccion de prompts y herramientas MCP en modo solo lectura por defecto. El repositorio de Hugging Face ocupa 0,0 GB y no contiene pesos de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: motor de memoria sobre SQLite con FTS5 y vectores binarios de 256 bits (no es una red neuronal) |
| Parametros totales | No disponible (no es un modelo de parametros) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (la memoria persiste en disco; no hay ventana de contexto definida) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Ingles (`en`); el motor es agnostico al idioma del contenido, pero la documentacion y evaluaciones estan en ingles |
| Licencia | MIT |
| Formato de pesos | No aplica; el artefacto es un paquete Python (`pip install mnemocore`) y un fichero SQLite |

Datos adicionales del repositorio: ID `Granis87/MnemoCore`, libreria `mnemocore`, 12 descargas, 1 like, creado el 2026-02-18 y actualizado el 2026-12-20, tamano 0,0 GB, pipeline no disponible.

## Arquitectura y entrenamiento

MnemoCore no se entrena ni tiene pesos. Es una capa de almacenamiento y recuperacion para agentes: un motor SQLite con indexacion FTS5 (BM25) y vectores binarios de 256 bits, sobre el que se construyen operaciones de escritura, recuperacion y auditoria. La recuperacion hibrida combina coincidencia lexica y similitud vectorial mediante Reciprocal Rank Fusion (RRF); el agente en ejecucion puede aportar `queries` de busqueda y `keywords` en tiempo de escritura, y los embeddings ONNX locales son una opcion adicional, no un requisito.

El diseno bitemporal mantiene dos ejes temporales (validez del hecho y momento en que se supo), de modo que las revisiones no destruyen el estado anterior. La capa de seguridad incluye un diario de auditoria encadenado por hash, compromisos de contenido, borrado fisico (`erase()`), seguimiento de procedencia con cuarentena (`quarantine()`), marcas en tiempo de lectura sobre notas derivadas cuyas fuentes fueron revisadas, y paquetes portables verificados por hash. La confianza de fuente (`SourceTrust`) es monotona, lo que impide que una nota derivada "blanquee" una entrada no confiable.

Existen tres interfaces: API Python, CLI `mnemocore-v3` y servidor MCP por stdio (`mnemocore-mcp`, con herramientas de solo lectura por defecto y escritura opt-in mediante `--allow-write`). Hay ademas una aplicacion FastAPI opcional. El modo "solo lectura" restringe la superficie de herramientas, no el acceso al fichero: conviene apuntar `--db` a una base existente si se necesita un montaje realmente de solo lectura.

## Capacidades

- Memoria persistente por alcance exacto (`MemoryScope`: tenant, usuario, agente, proyecto, sesion) con fallo cerrado ante alcances no reconocidos.
- Historial bitemporal: consultas sobre que era cierto en un instante y que se sabia en un instante.
- Recuperacion hibrida sin LLM: BM25 (FTS5) mas vectores binarios de 256 bits, fusionados con RRF; soporte de `queries` y `keywords` aportados por el agente.
- Auditoria: diario encadenado por hash, compromisos de contenido, trazabilidad de procedencia y borrado fisico.
- Seguridad frente a inyeccion y contaminacion: `SourceTrust` monotono, cuarentena, veredictos de obsolescencia y marcas de lectura en notas derivadas.
- Paquetes portables verificados por hash para exportar e importar memoria.
- Integracion mediante MCP (Model Context Protocol) con herramientas de solo lectura por defecto.
- Interfaz CLI (`mnemocore-v3`), API Python y aplicacion FastAPI opcional.
- Cero dependencias pip en el nucleo; funciona en local sin servicios externos.
- No incluye generacion de texto, vision, audio ni razonamiento: esas capacidades las aporta el LLM que consume la memoria.

## Casos de uso

- Agentes de programacion con memoria entre sesiones: un agente tipo Claude Code, Cursor o Codex conectado por MCP guarda decisiones de arquitectura, convenciones del proyecto y errores ya resueltos, y los recupera en la siguiente sesion sin infraestructura adicional.
- Asistentes multi-turno con historial auditable: el historial bitemporal permite responder que se le dijo al usuario en una fecha concreta y que informacion estaba disponible entonces, util en soporte y cumplimiento.
- Sistemas con requisitos de borrado (RGPD): `erase()` elimina fisicamente registros y el diario encadenado por hash deja constancia de la operacion, lo que facilita demostrar que el borrado se produjo.
- Defensa frente a inyeccion de prompts en agentes: la cuarentena de procedencia y la confianza monotona evitan que contenido no confiable se convierta en instrucciones persistentes; encaja con controles OWASP ASI06.
- Memoria compartida por proyecto entre varios agentes: el alcance por proyecto y agente permite que distintos asistentes consulten el mismo almacen sin mezclar datos de usuario o tenant.
- Entornos air-gapped o de un solo equipo: al no requerir Docker, Redis ni base vectorial, el motor se despliega en una maquina con Python 3.10+ y un fichero SQLite.
- Migracion y respaldo de memoria entre maquinas: los paquetes portables verificados por hash permiten exportar el estado de un agente e importarlo en otro entorno con comprobacion de integridad.
- Evaluacion de seguridad de memoria de agentes: el dataset asociado `Granis87/agent-memory-security-eval` sirve para medir resistencia a contaminacion y fuga de contexto.

## Benchmarks y rendimiento

Resultados publicados por el autor en modo recuperacion pura (`v7.1.0`, `mode=hybrid_fts5`, `embedder=None`). El propio autor advierte de que son metricas de recuperacion, no de precision de respuesta:

| Benchmark | Configuracion | Resultado (solo recuperacion) |
|---|---|---|
| LongMemEval-S (`n=500`) | `granularity=session`, sin embedder | 88,6 % R@1 / 97,6 % R@5 (p50 en caliente de 10,3 ms) |
| LongMemEval-S (`n=500`) | `granularity=turn`, linea base / cacheado `+MQ` | 75,8 % answer-turn@5; 90,4 % R@1 / 99,4 % R@5 con `+MQ` |
| Parafrasis sin solapamiento (`n=48` / 247 turnos) | `granularity=turn/fact`, keywords + multi-query | 0,0 % a 95,8 % R@5 |

Coste de escritura declarado: aproximadamente 10 ms por escritura local en SQLite, sin llamadas de API.

## Requisitos de hardware

- VRAM: no aplica; no hay modelo neuronal que cargar en GPU. El consumo es de CPU, disco y memoria RAM del proceso Python.
- GPU recomendadas: ninguna. Los embeddings ONNX locales, si se activan, pueden ejecutarse en CPU.
- Cabe en cualquier equipo con GPU de consumo o sin ella: el requisito real es Python 3.10+ y SQLite con FTS5.
- Despliegue: `pip install mnemocore`; servidor MCP con `uvx --from mnemocore mnemocore-mcp` (solo lectura por defecto, escritura con `--allow-write`); CLI `mnemocore-v3`; aplicacion FastAPI opcional.
- Latencia y throughput: p50 en caliente de 10,3 ms en la consulta de LongMemEval-S con granularidad de sesion; escritura local de unos 10 ms. No se publican cifras de throughput sostenido.
- Almacenamiento: un unico fichero SQLite; el tamano depende del volumen de memoria, no del modelo.

## Comparativa con modelos similares

| Dimension | MnemoCore (un fichero SQLite) | Pila tipica de base vectorial / memoria alojada |
|---|---|---|
| Dependencias en ejecucion | Cero (stdlib de Python + SQLite FTS5) | Docker, demonio de servidor, indice vectorial y embedder externo |
| Coste de escritura | Unos 10 ms locales; cero llamadas de API | Embedding mas salto de red por escritura |
| Historial y borrado | Supersesion bitemporal, `erase()` fisico y cadena de hash | Upsert/delete in situ; notas derivadas obsoletas permanecen |
| Defensa frente a contaminacion e inyeccion | `SourceTrust` monotono, `quarantine()`, veredictos de obsolescencia | Confianza plana; las notas derivadas pueden blanquear entradas no confiables |
| Postura MCP por defecto | Herramientas stdio de solo lectura (`--allow-write` opt-in) | Lectura/escritura amplia o puerto de demonio expuesto |
| Alcance del producto | Un proceso y una maquina; no es servicio alojado ni almacen multinodo | Servicio alojado y escalado horizontal |

Alternativas de la misma categoria (motores de memoria para agentes basados en SQLite o ficheros locales) no se detallan en la informacion disponible; la comparativa publicada por el autor se limita a la pila vectorial generica de la tabla anterior.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona; requiere un LLM externo que consuma la memoria.
- No es un servicio alojado, ni un almacen multinodo, ni una base de datos vectorial general; el diseno asume un proceso y una maquina.
- El modo solo lectura de MCP restringe las herramientas, no el acceso al fichero: el almacen se abre en lectura y hay que apuntar `--db` a una base existente para un montaje realmente de solo lectura.
- Los benchmarks publicados son de recuperacion (`R@1`, `R@5`, `answer-turn@5`), no de precision de respuesta; no deben presentarse como calidad de QA.
- El soporte de idiomas declarado es solo ingles; el comportamiento con contenido en castellano no esta evaluado en la informacion disponible.
- Proyecto con adopcion muy baja (12 descargas, 1 like en Hugging Face), lo que implica poco rodaje en produccion y soporte comunitario limitado.
- Los embeddings ONNX locales son opcionales; sin ellos, las parafrasis sin solapamiento lexico dependen de keywords y multi-query aportados por el agente.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; conviene revisar el aviso de licencia del repositorio antes de integrarlo en un producto.
- Riesgo de alucinacion: no aplica al motor, pero la calidad de la memoria depende de que el agente escriba entradas correctas y de que las notas derivadas se revisen cuando cambian sus fuentes.

## Enlaces

- Hugging Face: https://huggingface.co/Granis87/MnemoCore
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Granis87/MnemoCore-Demo
- Repositorio GitHub: https://github.com/RobinALG87/MnemoCore-Persistent-Cognitive-Ai-Memory
- CI/CD: https://github.com/RobinALG87/MnemoCore-Persistent-Cognitive-Ai-Memory/actions/workflows/ci.yml
- PyPI: https://pypi.org/project/mnemocore/
- Registro MCP: https://registry.modelcontextprotocol.io/v0/servers?search=mnemocore
- Ficha en Glama MCP: https://glama.ai/mcp/servers/RobinALG87/MnemoCore-Persistent-Cognitive-Ai-Memory
- Dataset de evaluacion de seguridad: https://huggingface.co/datasets/Granis87/agent-memory-security-eval
- Documentacion de rendimiento: docs/PERFORMANCE.md (en el repositorio)
- Inventario de funcionalidades: docs/FEATURES.md (en el repositorio)
