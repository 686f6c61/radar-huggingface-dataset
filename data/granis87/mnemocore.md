# Granis87/MnemoCore

## Resumen

MnemoCore es un motor de memoria persistente para agentes de IA desarrollado por Granis87 (repositorio GitHub de RobinALG87), distribuido con licencia MIT y publicado en Hugging Face. No es un modelo de lenguaje: es una librería y servidor MCP (*Model Context Protocol*) que proporciona memoria duradera a agentes de IA en un unico fichero SQLite, sin Docker, Redis ni base de datos vectorial, y con cero dependencias pip en tiempo de ejecucion.

El sistema resuelve el problema de la memoria de largo plazo en agentes: almacena recuerdos con ambito exacto (*MemoryScope* por inquilino, usuario, agente, proyecto y sesion), mantiene historial bitemporal (las actualizaciones sustituyen en lugar de sobrescribir) y ofrece recuperacion hibrida sin LLM mediante FTS5 BM25 de SQLite combinado con huellas binarias de palabras de 256 bits (*BinaryHDV*, no embeddings neuronales), fusionadas localmente con RRF. La version 8.0.0 anade respuestas de busqueda compactas con presupuesto de 6.000 caracteres.

Es relevante ahora porque aborda la seguridad de memoria de agentes (etiqueta OWASP ASI06), con journal de auditoria encadenado por hashes, compromisos de contenido, borrado fisico (*erase()*), cuarentena de procedencia y bundles portables verificados por hash. En el benchmark independiente MemROI v9-season1 ocupa el puesto 2 de 17 brazos con un indice de 40,27.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de memoria en SQLite con FTS5 BM25 + huellas binarias de 256 bits (BinaryHDV) y fusion RRF; no es una red neuronal |
| Parametros totales | no disponible (no es un modelo de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (presupuesto de respuesta de busqueda de 6.000 caracteres en v8.0.0) |
| Tipos de cuantizacion | no disponible (no aplica; opcionalmente admite embeddings ONNX locales) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | no disponible (persistencia en fichero SQLite; bundles portables verificados por hash) |

## Arquitectura y entrenamiento

MnemoCore no se entrena: es un motor de almacenamiento y recuperacion escrito en Python (requiere Python 3.10+) sobre SQLite. La recuperacion hibrida combina busqueda de texto completo FTS5 con puntuacion BM25 y huellas binarias de palabras de 256 bits (*BinaryHDV*), que no son embeddings neuronales; opcionalmente el agente en ejecucion puede aportar `queries` de busqueda y `keywords` en escritura, que se fusionan localmente mediante Reciprocal Rank Fusion (RRF). Los embeddings ONNX locales son un extra opcional.

El diseno es bitemporal: cada actualizacion crea una nueva version que sustituye a la anterior sin borrarla, permitiendo consultar que era cierto en un momento dado y que se sabia en ese momento. La seguridad se apoya en un journal de auditoria encadenado por hashes, compromisos de contenido, cuarentena de procedencia y flags en tiempo de lectura sobre notas derivadas cuyas fuentes fueron revisadas. El acceso se ofrece por tres vias: API de Python, CLI `mnemocore-v3` y servidor MCP por stdio (`mnemocore-mcp`, con herramientas de solo lectura por defecto), ademas de una aplicacion FastAPI opcional.

## Capacidades

- Memoria persistente por ambito exacto (*MemoryScope*: inquilino, usuario, agente, proyecto, sesion) con fallo cerrado (*fail-closed*).
- Historial bitemporal con versionado por sustitucion.
- Recuperacion hibrida sin LLM: FTS5 BM25 + BinaryHDV + RRF, con `queries` y `keywords` opcionales aportados por el agente.
- Respuestas de busqueda compactas en v8.0.0 con presupuesto de 6.000 caracteres y campo `omitted_tail` fail-closed.
- Auditoria: journal encadenado por hashes, compromisos de contenido y trazabilidad de procedencia.
- Borrado fisico (`erase()`) y bundles portables verificados por hash.
- Servidor MCP por stdio con herramientas de solo lectura por defecto y aplicacion FastAPI opcional.
- Cero dependencias pip en el nucleo (solo biblioteca estandar de Python).
- Funcionamiento local-first sin Docker, Redis ni base de datos vectorial.

## Casos de uso

- Memoria de largo plazo para agentes conversacionales: el agente guarda y recupera hechos del usuario entre sesiones en un unico fichero SQLite, sin infraestructura adicional.
- Aislamiento multi-tenant en plataformas SaaS: cada recuerdo se asocia a un `MemoryScope` que falla cerrado, evitando fugas entre inquilinos, usuarios o proyectos.
- Auditoria y cumplimiento normativo: el journal encadenado por hashes y los compromisos de contenido permiten reconstruir que sabia el agente en cada momento y verificar integridad.
- Agentes MCP en entornos de desarrollo: el servidor `mnemocore-mcp` expone la memoria como herramientas MCP de solo lectura por defecto, integrable en clientes compatibles con el protocolo.
- Gestion de conocimiento con correcciones: el modelo bitemporal conserva versiones anteriores cuando se corrige un dato, permitiendo consultas "que era cierto el dia X".
- Despliegues locales y air-gapped: al no requerir Docker, Redis ni base vectorial y tener cero dependencias pip en el nucleo, se puede ejecutar en una maquina aislada con Python 3.10+.
- Proteccion frente a riesgos OWASP ASI06: cuarentena de procedencia y flags en tiempo de lectura detectan notas derivadas de fuentes revisadas o comprometidas.

## Benchmarks y rendimiento

Datos publicados por el autor en el benchmark independiente MemROI `v9-season1` (2026-12-25, `semantic-judge-v2`, `mnemocore==8.0.0`):

| Metrica | MnemoCore v8.0.0 | Posicion |
|---|---|---|
| MemROI Index (λ=10, k=1) | 40,27 (rango 36,83–42,94; Q=0,782) | #2/17 brazos (v7.5.0: 23,56) |
| MemROI Index (λ=10, k=10) | 40,27 | #5/17 brazos |
| Precision (semantic-judge-v2) | 107,6 / 110 (97,8%) | W=2,4; U=0,0; stale=0,2 |
| Campos literales (sin juez) | 100,8 / 110 (91,6%) | #1/15 brazos de memoria |
| Coste de agente / construccion | agent×=3,77 ($0,0387) / build×=0,00 ($0,0000) | v7.5.0: agent×=10,01 |

Contexto del benchmark: 17 brazos (15 de memoria), 24 sondas, 110 campos, 5 repeticiones por brazo, cero llamadas a LLM o embeddings durante la evaluacion. No se han publicado resultados de benchmarks adicionales tipo MMLU, HumanEval o GSM8K, que no aplican a un motor de memoria.

## Requisitos de hardware

- CPU y RAM: funciona en CPU; el requisito real es espacio en disco para el fichero SQLite y memoria para las operaciones FTS5 y las huellas binarias de 256 bits.
- VRAM: no aplica en el nucleo; los embeddings ONNX locales opcionales se ejecutan en CPU o GPU segun configuracion, sin datos concretos publicados.
- GPU: no requerida.
- Entorno: Python 3.10+; sin dependencias pip en el nucleo; Docker y Redis innecesarios.
- Opciones de despliegue: API de Python, CLI `mnemocore-v3`, servidor MCP por stdio (`mnemocore-mcp`) y aplicacion FastAPI opcional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativa con alternativas del mismo tipo en la informacion proporcionada. El autor referencia el leaderboard MemROI v9-season1, donde MnemoCore ocupa el puesto 2 de 17 brazos, pero no se detallan los nombres ni las cifras de los competidores.

## Limitaciones y advertencias

- Es un motor de memoria, no un modelo de lenguaje: no genera texto ni razona por si mismo; depende de un agente que lo use.
- El texto de la model card esta en ingles; los idiomas soportados se declaran como `en`, aunque la recuperacion por huellas de palabras deberia ser sensible al idioma, no hay pruebas publicadas de comportamiento multilingue.
- En modo MCP "read-only" solo se restringe la superficie de herramientas: el fichero de almacen esta abierto para lectura, por lo que conviene apuntar `--db` a una base existente si se necesita un montaje de solo lectura real.
- El presupuesto de respuesta de 6.000 caracteres en `memory_search` puede omitir resultados de cola; el contador `omitted_tail` (fail-closed) lo refleja, y hay que usar `response_format="full"` o `--max-total-chars 0` para obtener los textos completos.
- Los resultados de benchmarks son del propio autor/publicaciones vinculadas y del leaderboard MemROI; no hay evaluaciones independientes adicionales en la informacion disponible.
- El numero de descargas (20) y likes (1) indica una adopcion muy limitada; el proyecto es reciente (creado en febrero de 2026) y puede tener cambios de API entre versiones.
- La licencia MIT permite uso comercial y modificaciones sin restricciones significativas, pero sin garantias; el usuario asume el riesgo de integridad y seguridad de datos.
- El repositorio ocupa 0.0 GB, lo que sugiere que los artefactos de peso reales no estan en Hugging Face; hay que consultar PyPI y GitHub para el codigo.

## Enlaces

- Hugging Face: https://huggingface.co/Granis87/MnemoCore
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Granis87/MnemoCore-Demo
- GitHub: https://github.com/RobinALG87/MnemoCore-Persistent-Cognitive-Ai-Memory
- CI/CD: https://github.com/RobinALG87/MnemoCore-Persistent-Cognitive-Ai-Memory/actions/workflows/ci.yml
- PyPI: https://pypi.org/project/mnemocore/
- Registro MCP: https://registry.modelcontextprotocol.io/v0/servers?search=mnemocore
- Glama MCP: https://glama.ai/mcp/servers/RobinALG87/MnemoCore-Persistent-Cognitive-Ai-Memory
- Leaderboard MemROI: https://huggingface.co/spaces/memroi/memroi-leaderboard
- Dataset del benchmark: https://huggingface.co/datasets/memroi/memroi-benchmark/tree/v9-season1
- PR MemROI #33: https://github.com/sl4m3/memroi/pull/33
- Dataset de evaluacion de seguridad: dataset `Granis87/agent-memory-security-eval` (referenciado en la model card)
