# KaerLabs/SeraPoint-Pro-280M-v1

## Resumen

SeraPoint Pro-280M v1.0 es un modelo de mapeo de bases de codigo desarrollado por KaerLabs, disenado especificamente para agentes de programacion. En lugar de trocear ficheros fuente en fragmentos arbitrarios de 512 tokens o de cargar ficheros completos de miles de lineas en la ventana de contexto de un LLM, SeraPoint transforma ventanas completas de fichero en puntos de codigo tipados y coherentes mediante una unica pasada no autorregresiva: spans exactos de simbolos, 12 tipos estructurales de punto, 32 etiquetas de capacidades semanticas y de seguridad, 12 tipos de aristas dirigidas de grafo de codigo y representaciones de recuperacion calibradas.

El modelo completo tiene 272,7 millones de parametros, pero el repositorio publica unicamente el codificador publico (156.037.120 parametros en BF16, 297,7 MiB), el tokenizador BPE de codigo de 32.768 entradas y adaptadores de inferencia para transformers, PyTorch y vLLM bajo licencia Apache-2.0. La logica propietaria de generacion de puntos se omite deliberadamente hasta la publicacion del articulo tecnico previsto para enero de 2027.

Su relevancia radica en resolver un compromiso costoso en agentes de codigo: la recuperacion de fichero completo consume entre 74.000 y 193.000 tokens de entrada en repositorios de produccion, mientras que el chunking fijo rompe la estructura del codigo y no ofrece abstencion calibrada cuando la funcionalidad consultada no existe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer no autorregresivo (codificador), detalles internos no disponibles |
| Parametros totales | 272,7 M (modelo completo); 156.037.120 (checkpoint publico del codificador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Ingles y codigo |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 72 tensores, 297,7 MiB) |

## Arquitectura y entrenamiento

SeraPoint Pro-280M v1.0 es un codificador transformer de pasada unica y no autorregresiva que procesa ventanas de fichero de hasta 4.096 tokens y produce simultaneamente cinco salidas estructuradas: spans de simbolos con offsets de byte, 12 tipos estructurales de punto (`file`, `module`, `type_def`, `function`, `const_env`, `import_export`, `route_rpc`, `sql_migration`, `test_bench`, `config_ci`, `security_boundary`, `build_container`), 32 capacidades semanticas y de seguridad multietiqueta, 12 tipos de aristas dirigidas de grafo de codigo (`contains`, `imports`, `calls`, `implements_extends`, `uses_type`, `routes_to`, `reads_writes_table`, `reads_config_env`, `tests`, `reexports_aliases`, `mutates_shared_state`, `cochanges_with`) y representaciones de recuperacion calibradas.

El checkpoint publico expone el codificador con dimension de embedding de 128 dimensiones L2-normalizadas en `pooler_output` mas los estados ocultos contextuales por token. La logica propietaria de generacion de puntos no se incluye en el repositorio. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; el articulo tecnico completo esta previsto para enero de 2027.

## Capacidades

- Localizacion exacta de spans de simbolos con offsets de byte (0,00% de limites invalidos; 0,747 de Span IoU90 F1 en datos fuera de distribucion).
- Clasificacion estructural en 12 tipos de punto de codigo (funciones, tipos, modulos, rutas, migraciones, tests, bloques de configuracion, fronteras de seguridad, contenedores de build).
- Auditoria de seguridad y capacidades semanticas con 32 etiquetas multietiqueta: fronteras de confianza (`auth_authz_gate`, `untrusted_input_source`, `sensitive_sink_exec_sql_html`, `secret_credential_handling`, `unsafe_or_ffi_boundary`, `sanitizer_validator_fence`), almacenamiento y E/S (`db_query_read`, `db_query_write`, `filesystem_io`, `network_outbound_client`, `crypto_sign_hash`), superficie de API y testing/infraestructura.
- Construccion de grafo de codigo dirigido con 12 tipos de arista para analisis de impacto (blast radius) y seleccion minima de tests.
- Recuperacion calibrada con desambiguacion entre funciones hermanas del mismo fichero y deteccion calibrada de codigo ausente (`0,847` AUROC, `0,098` ECE10), incluyendo abstencion explicita (`abstain: true`).
- Procesamiento de ventanas de hasta 4.096 tokens en una sola pasada no autorregresiva.
- Soporte de despliegue en transformers, PyTorch (CPU, CUDA, Apple Silicon MPS) y vLLM (>= 0.7).
- No es un modelo generativo de texto: no produce respuestas en lenguaje natural ni codigo.

## Casos de uso

- Localizacion quirurgica de simbolos en ficheros grandes: en una ventana de 4.096 tokens el modelo identifica el span exacto de una funcion en 18,3 ms dentro de un fichero de 1.033 lineas con una reduccion del 89,1% de tokens, lo que permite a un agente de codigo leer solo el fragmento relevante en lugar del fichero completo.
- Auditoria de seguridad automatizada: las 32 etiquetas de capacidad permiten marcar fronteras de confianza, sinks peligrosos (`sensitive_sink_exec_sql_html`) y manejo de secretos en 12,6 ms por ventana, integr捷andose en pipelines de revision de codigo.
- Analisis de impacto de cambios (blast radius): las aristas dirigidas del grafo (`calls`, `imports`, `reads_writes_table`, `cochanges_with`) permiten trazar que componentes se ven afectados por una modificacion y seleccionar el conjunto minimo de tests a ejecutar.
- Recuperacion de codigo para agentes de programacion: las representaciones calibradas de 128 dimensiones sirven como indice de recuperacion que evita el chunking fijo de 512 tokens y preserva la estructura de funciones y docstrings.
- Deteccion de funcionalidad ausente: la abstencion calibrada (confianza 0,023 en el ejemplo de la model card) permite al agente concluir que una caracteristica consultada no existe en el repositorio en lugar de alucinar una referencia.
- Mapeo de repositorios para indexacion: la clasificacion en 12 tipos estructurales permite construir un mapa tipado de un codebase (rutas, migraciones SQL, configuracion de CI, tests) para herramientas de navegacion y documentacion automatica.
- Integracion en servidores de inferencia: el soporte de vLLM (>= 0.7) permite desplegar el codificador como servicio de extraccion de caracteristicas con baja latencia para agentes multi-consulta.

## Benchmarks y rendimiento

La model card incluye resultados comparativos del modelo completo (272,7 M) frente a `ripgrep` exacto, BM25 sobre fichero completo, BM25 sobre chunks de 512 tokens, AST+BM25+Graph y dos modelos neuronales de RAG vectorial (`BAAI/bge-small-en-v1.5` y `microsoft/unixcoder-base`, en modo denso y hibrido con BM25 RRF). Los datos disponibles en la informacion proporcionada son parciales:

| Metrica | Valor |
|---|---|
| Span IoU90 F1 (fuera de distribucion) | 0,747 |
| Limites de span invalidos | 0,00% |
| AUROC de abstencion de codigo ausente | 0,847 |
| ECE10 de calibracion | 0,098 |
| Latencia de localizacion de span (fichero de 1.033 lineas) | 18,3 ms |
| Latencia de abstencion | 15,4 ms (confianza 0,023) |
| Latencia de auditoria de seguridad | 12,6 ms |
| Reduccion de tokens en localizacion | -89,1% |

No se han publicado en la informacion disponible las tablas completas de comparacion frente a los baselines mencionados.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint publico de 156 M de parametros en BF16 ocupa 297,7 MiB de pesos, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o mas de VRAM; el modelo completo de 272,7 M requeriria aproximadamente 0,55 GB en BF16.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA (RTX 3060 en adelante) es suficiente; para despliegues de alta concurrencia se puede usar A100 o H100, aunque el tamano del modelo no las exige.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, asi como en CPU y Apple Silicon MPS.
- Opciones de despliegue: Hugging Face transformers, PyTorch (CPU, CUDA, MPS) y vLLM (>= 0.7).
- Latencia y throughput estimados: la model card reporta 18,3 ms para localizacion de span, 15,4 ms para abstencion y 12,6 ms para auditoria de seguridad; no se especifica el hardware empleado en esas mediciones ni el throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SeraPoint Pro-280M v1.0 | 272,7 M (156 M publicos) | 4.096 tokens | Mapeo de codigo, recuperacion, auditoria | Apache-2.0 | Hugging Face (codificador publico) |
| BAAI/bge-small-en-v1.5 | ~33 M | 512 tokens | Embeddings de texto general | MIT | Hugging Face |
| microsoft/unixcoder-base | ~125 M | 512 tokens | Embeddings de codigo | MIT | Hugging Face |

SeraPoint se diferencia de los modelos de embedding de codigo convencionales en que no se limita a producir un vector por fragmento: genera spans, tipos estructurales, etiquetas de seguridad y aristas de grafo en una sola pasada. Frente a `bge-small-en-v1.5` y `unixcoder-base`, su ventana de 4.096 tokens es ocho veces mayor que el chunking tipico de 512 tokens y evita la perdida de estructura que introduce el troceado fijo. No se dispone de comparativas publicadas con modelos de mapeo de codigo especializados de tamano similar.

## Limitaciones y advertencias

- El repositorio publica solo el codificador publico (156 M de parametros); la logica propietaria de generacion de puntos no esta incluida, por lo que las capacidades de mapeo estructurado descritas en la model card no son reproducibles con el checkpoint liberado.
- El modelo esta entrenado para ingles y codigo; no se declara soporte de otros idiomas naturales.
- La ventana de contexto esta limitada a 4.096 tokens, lo que obliga a trocear ficheros muy grandes en ventanas.
- No es un modelo generativo: no puede usarse para completar codigo ni para responder preguntas en lenguaje natural.
- Riesgo de alucinacion en la recuperacion: aunque dispone de abstencion calibrada (AUROC 0,847, ECE10 0,098), la calibracion no es perfecta y pueden producirse falsos positivos en la deteccion de codigo ausente.
- Los benchmarks publicados corresponden al modelo completo de 272,7 M, no al codificador de 156 M liberado; los resultados no son directamente transferibles al checkpoint publico.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las notas del autor sobre componentes propietarios omitidos.
- No hay informacion sobre sesgos del modelo ni sobre el dataset de entrenamiento, lo que dificulta evaluar su comportamiento en dominios especificos.

## Enlaces

- Hugging Face: https://huggingface.co/KaerLabs/SeraPoint-Pro-280M-v1
- Repositorio de ejemplo usado en la demo: https://github.com/Keats/jsonwebtoken
- Articulo tecnico completo: previsto para enero de 2027 (no disponible todavia)
- Video de demostracion: assets/serapoint_showcase.mp4 (incluido en el repositorio de Hugging Face)
