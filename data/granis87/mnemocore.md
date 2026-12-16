# Granis87/MnemoCore

## Resumen

MnemoCore no es un modelo de lenguaje, sino una librería Python y servidor MCP de memoria persistente para agentes de IA, desarrollada por Granis87 (repositorio GitHub de RobinALG87) y publicada en PyPI bajo la versión 7.0.2. Su objetivo es proporcionar memoria durable a agentes de código y asistentes (Claude Code, Cursor, Codex u otros frameworks propios) almacenándola en un único fichero SQLite, sin Docker, sin Redis y sin base de datos vectorial, y con cero dependencias pip en el núcleo (solo biblioteca estándar de Python 3.10 o superior).

La propuesta técnica se apoya en tres pilares: alcance exacto por `MemoryScope` (tenant, usuario, agente, proyecto y sesión) con fallo cerrado, historial bitemporal donde las actualizaciones sustituyen en lugar de sobrescribir, y recuperación híbrida sin LLM que combina SQLite FTS5 con BM25 y vectores binarios de 256 bits, con abstención cuando ningún resultado supera el umbral de relevancia. A ello se añade una capa de auditoría con journal encadenado por hashes, compromisos de contenido, borrado físico (`erase()`) y seguimiento de procedencia con cuarentena.

Es relevante ahora porque la memoria de agentes se ha convertido en un cuello de botella práctico para flujos multi-turno y multi-sesión, y la mayoría de soluciones exigen infraestructura externa (bases vectoriales gestionadas, Redis, contenedores). MnemoCore ofrece una alternativa local, inspeccionable y borrable, orientada a un único proceso y una única máquina, con tres interfaces de entrada: API Python, CLI `mnemocore-v3` y servidor MCP por stdio (`mnemocore-mcp`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: motor de memoria sobre SQLite con FTS5 BM25 y vectores binarios de 256 bits (no es una red neuronal) |
| Parametros totales | No disponible (no es un modelo de lenguaje) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la gestión de contexto se realiza mediante `compile_cache_stable_context` y bloques de memoria; no hay ventana de tokens definida) |
| Tipos de cuantizacion | No disponible (no procede) |
| Idiomas soportados | Ingles (`en`), segun metadatos del repositorio |
| Licencia | MIT |
| Formato de pesos | No disponible (no hay pesos; persistencia en fichero SQLite y bundles portables verificados por hash) |
| Version | 7.0.2 (PyPI) |
| Requisitos de runtime | Python 3.10 o superior, cero dependencias pip en el núcleo |
| Extras opcionales | `semantic` (embeddings ONNX locales), `server` (FastAPI y Uvicorn), `mcp` (SDK oficial de MCP), `all`, `dev` |
| Interfaces | API Python (`SyncAgentMemory`), CLI `mnemocore-v3`, servidor MCP stdio `mnemocore-mcp`, app FastAPI opcional |
| Tamano del repositorio en Hugging Face | 0.0 GB |
| Descargas / likes en Hugging Face | 13 / 1 |
| Fecha de creacion / actualizacion | 2026-02-18 / 2026-12-15 |

## Arquitectura y entrenamiento

MnemoCore no se entrena: es un componente de infraestructura de software. Su arquitectura se organiza en torno a SQLite como único almacén, con índice de texto completo FTS5 para búsqueda léxica (BM25) y vectores binarios de 256 bits para similitud semántica ligera, fusionados mediante un `HybridRetriever` configurable (por ejemplo, `fusion_mode="convex"`). Los embeddings locales con ONNX son un extra opcional, no un requisito del núcleo, lo que mantiene la instalación base sin dependencias externas.

El diseño de datos es bitemporal: cada actualización genera una nueva versión que sustituye lógicamente a la anterior, permitiendo consultar qué era cierto en un instante dado y qué se sabía en ese instante. El aislamiento se garantiza mediante `MemoryScope`, que agrupa tenant, usuario, agente, proyecto y sesión, y falla de forma cerrada ante consultas fuera de alcance. La procedencia se modela con `SourceTrust` y taint monotónico: un recuerdo derivado de una fuente externa no puede elevarse a `USER_DIRECT` aunque se solicite, y `trace_downstream` calcula el radio de impacto de una entrada contaminada antes de aplicar `quarantine` o `restore`. El journal de auditoría está encadenado por hashes y se complementa con compromisos de contenido y borrado físico.

Otras innovaciones técnicas destacables son el decaimiento consciente del tipo de memoria (`DecayConfig`: las observaciones decaen con semivida de 14 días, mientras las preferencias se mantienen en 1.0) y la compilación de contexto estable para caché de prompt (`compile_cache_stable_context` y `measure_prefix_stability`), que separa un prefijo estable y solo añade contenido nuevo al final, condición verificable mediante `is_append_only`.

## Capacidades

- Almacenamiento persistente de memoria de agente en un único fichero SQLite, sin servicios externos.
- Alcance exacto por tenant, usuario, agente, proyecto y sesión, con fallo cerrado.
- Historial bitemporal: consultas sobre qué era verdad en un momento y qué se conocía en ese momento.
- Recuperación híbrida léxica y vectorial (FTS5 BM25 más vectores binarios de 256 bits) con abstención cuando no hay coincidencias suficientemente buenas.
- Soporte opcional de embeddings locales mediante ONNX (`mnemocore[semantic]`).
- Seguimiento de procedencia con taint monotónico, cuarentena y restauración, y trazado de impacto descendente (`trace_downstream`).
- Auditoría con journal encadenado por hashes, compromisos de contenido, borrado físico (`erase()`) y bundles portables verificados por hash.
- Bloques de memoria gestionados con propietario (`upsert_block`, `list_blocks`) y compilación de contexto estable para caché de prompt.
- Decaimiento configurable según el tipo de memoria (`MemoryKind`, `DecayConfig`).
- Servidor MCP por stdio con herramientas de solo lectura por defecto, pensado para integrarse en Claude Code, Cursor y Codex.
- CLI `mnemocore-v3` y app FastAPI opcional para exposición HTTP.
- No incluye generación de texto, razonamiento, código, visión ni tool calling por sí mismo: esas capacidades pertenecen al agente que consume la memoria.

## Casos de uso

- Agentes de programación con MCP: conectar `mnemocore-mcp` a Claude Code, Cursor o Codex para que el agente recuerde convenciones del proyecto, decisiones de arquitectura y errores ya diagnosticados entre sesiones, apuntando `--db` a una base existente si se necesita montaje de solo lectura.
- Asistentes multi-sesión con memoria de usuario: usar `MemoryScope(user_id=..., agent_id=...)` para aislar preferencias y hechos por usuario y conservar historial bitemporal que permita responder qué se sabía en una fecha concreta.
- Sistemas con requisitos de privacidad y borrado: emplear `erase()` y las commitments de contenido para eliminar físicamente datos personales y demostrar la eliminación, algo difícil de garantizar en bases vectoriales gestionadas.
- Pipelines de agentes con fuentes no confiables: marcar observaciones externas (por ejemplo, webhooks) como `external_untrusted`, derivar resúmenes con taint monotónico y usar `trace_downstream` y `quarantine` antes de propagar información a decisiones de producción.
- Optimización de costes de caché de prompt: usar `compile_cache_stable_context` y `measure_prefix_stability` para mantener un prefijo estable entre turnos y reducir el recálculo de caché en proveedores que la soportan.
- Agentes de operaciones y soporte técnico: almacenar reglas del equipo en bloques (`upsert_block`) y hechos operativos con decaimiento diferenciado, de modo que las observaciones caduquen a los 14 días mientras las preferencias permanecen.
- Portabilidad y auditoría entre máquinas: exportar bundles verificados por hash para trasladar la memoria de un entorno de desarrollo a otro y comprobar su integridad.
- Prototipado local sin infraestructura: instalar con `pip install mnemocore` y usar la API Python en un único proceso, sin Docker, Redis ni base vectorial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de latencia, throughput, precisión de recuperación ni comparaciones cuantitativas con otras soluciones de memoria.

## Requisitos de hardware

- VRAM: no aplica; MnemoCore no ejecuta modelos de lenguaje. El consumo de memoria es el de Python más la caché de SQLite.
- GPU: no requiere GPU. Los embeddings ONNX opcionales pueden ejecutarse en CPU.
- Cabe en cualquier máquina con Python 3.10 o superior; el límite práctico lo marca el tamaño del fichero SQLite y el volumen de memoria almacenada.
- Despliegue: instalación vía `pip install mnemocore`; ejecución como librería Python, como CLI `mnemocore-v3`, como servidor MCP stdio (`mnemocore-mcp`) o como app FastAPI con Uvicorn mediante el extra `server`.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser SQLite local y FTS5, el coste dominante será la consulta BM25 y, si se activa, el cálculo de embeddings ONNX.
- Almacenamiento: un único fichero SQLite; el repositorio en Hugging Face ocupa 0.0 GB, lo que indica que no distribuye pesos ni artefactos pesados.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. MnemoCore pertenece a la categoría de motores de memoria para agentes (junto con enfoques basados en bases vectoriales como Chroma o Qdrant, o almacenes clave-valor como Redis), pero la model card no incluye métricas ni comparaciones con esas alternativas. Cualquier comparación cuantitativa requeriría medir latencia de recuperación, precisión de recall y coste operativo en el caso de uso concreto.

| Aspecto | MnemoCore | Alternativas de la categoría |
|---|---|---|
| Dependencias del núcleo | Cero (stdlib de Python) | No disponible en la información proporcionada |
| Almacén | SQLite único con FTS5 y vectores binarios | No disponible en la información proporcionada |
| Bitemporalidad | Sí, nativa | No disponible en la información proporcionada |
| Licencia | MIT | No disponible en la información proporcionada |
| Benchmarks publicados | No disponibles | No disponibles |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no ejecuta tool calling ni procesa visión. Su valor depende del agente que lo integra.
- Diseñado para un único proceso y una única máquina; no es un servicio gestionado ni un almacén multinodo.
- No es una base de datos vectorial generalista: la recuperación vectorial se limita a vectores binarios de 256 bits y la búsqueda léxica a FTS5 BM25.
- Idiomas: los metadatos declaran únicamente inglés (`en`); el comportamiento con contenido en otros idiomas, incluido el castellano, no está documentado.
- El modo "solo lectura" del servidor MCP restringe la superficie de herramientas, pero el fichero SQLite se sigue abriendo en lectura; para un montaje realmente de solo lectura debe apuntarse `--db` a una base existente.
- Riesgo de recuperación irrelevante mitigado parcialmente por la abstención cuando nada coincide bien, pero no se documentan umbrales ni métricas de precisión.
- Los embeddings semánticos requieren el extra `semantic`; sin él, la calidad de recuperación depende solo de BM25 y de los vectores binarios.
- Licencia MIT: permisiva para uso comercial, con la obligación habitual de conservar el aviso de copyright y la licencia.
- El proyecto tiene muy poca tracción en Hugging Face (13 descargas, 1 like) y el repositorio aparece con tamaño 0.0 GB; conviene verificar el estado real del código y de las versiones publicadas antes de adoptarlo en producción.
- La documentación de la model card está truncada en la información disponible, por lo que pueden existir capacidades o restricciones adicionales no recogidas aquí.

## Enlaces

- Hugging Face: https://huggingface.co/Granis87/MnemoCore
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Granis87/MnemoCore-Demo
- Repositorio GitHub: https://github.com/RobinALG87/MnemoCore-Persistent-Cognitive-Ai-Memory/
- CI/CD (GitHub Actions): https://github.com/RobinALG87/MnemoCore-Persistent-Cognitive-Ai-Memory/actions/workflows/ci.yml
- PyPI: https://pypi.org/project/mnemocore/
- Ficha en Glama MCP: https://glama.ai/mcp/servers/RobinALG87/MnemoCore-Persistent-Cognitive-Ai-Memory
- Documentación de características (referenciada en la model card): docs/FEATURES.md dentro del repositorio de GitHub
