# byjameson/atom-zero-49m

## Resumen

Atom Zero 49.2M es un modelo de lenguaje de codigo abierto entrenado desde cero por el desarrollador independiente byjameson. Se trata de un transformer decoder-only de 49.213.440 parametros, con 6 capas, dimension 768, 12 cabezas de atencion y un tokenizador BPE de 8.192 tokens. Su ventana de contexto es de solo 128 tokens, lo que lo situa fuera de la categoria de los modelos conversacionales actuales y lo orienta a un papel muy concreto: motor de comportamiento dentro de un asistente local de un solo usuario.

El modelo no es un modelo fundacional ni un asistente generalista. La propia model card lo define como un "narrow chat/behavior model" cuyo conocimiento factual se delega en un sistema RAG (SQLite FTS5, embeddings MiniLM o hasheados, reranking hibrido) y cuyas habilidades se amplian mediante adaptadores LoRA revisados. Se distribuye bajo licencia Apache-2.0 y se usa a traves del paquete Python `atomzero`.

Su relevancia actual es limitada pero clara: demuestra una arquitectura de asistente personal completamente local, sin telemetria, con recuperacion de documentos con citas, herramientas deterministas y controles de privacidad, ejecutable en CPU o en una GPU de gama baja como una RTX 3050 de 6 GB. Ademas, este checkpoint de 49M funciona como respaldo del modelo por defecto de 63M, que obtiene mejores resultados en las pruebas propias del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 49.213.440 (49,2M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | No disponible (weights PyTorch en el repo; el autor no documenta cuantizaciones GGUF/INT8) |
| Idiomas soportados | Ingles (ingles primero) |
| Licencia | Apache-2.0 (codigo y weights; atribucion de datos en `NOTICE`) |
| Formato de pesos | PyTorch (safetensors no confirmado; libreria declarada: pytorch) |

Datos adicionales de arquitectura: 6 capas, dimension 768, 12 cabezas, capa feed-forward de 3072, tokenizador BPE de 8.192 tokens. Checkpoint en el paso 40.000. Tamano del repo: 0,2 GB. Entorno de ejecucion probado: PyTorch, CPU o CUDA; RTX 3050 de 6 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estandar de 49,2 millones de parametros entrenado desde cero, sin destilacion ni inicializacion desde otro modelo. La configuracion es compacta: 6 capas, 768 dimensiones de modelo, 12 cabezas de atencion y 3072 en la capa feed-forward, con un vocabulario BPE de 8.192 tokens que reduce el coste del embedding. La limitacion mas llamativa es la ventana de contexto de 128 tokens, insuficiente para conversaciones largas si el historial se pasa al modelo; el proyecto compensa esto con sesiones que restauran transcritos y con un sistema RAG externo.

El entrenamiento se realizo con 175,37 millones de tokens limpios y una mezcla de repeticion que eleva el total a 214,8 millones de tokens, hasta un checkpoint de producto en el paso 40.000. La model card no detalla la composicion del dataset ni menciona fases de RLHF o DPO. El proposito del ajuste es puramente conductual y de chat corto, no la adquisicion de conocimiento factual: el autor indica explicitamente que los hechos deben vivir en el RAG y que las habilidades pueden vivir en adaptadores LoRA revisados.

No se documentan innovaciones tecnicas de inferencia destacables como decodificacion especulativa o atencion lineal. La capa de sistema del proyecto incluye, si bien no es parte del modelo: sesiones con exportacion e importacion JSON, gestion de documentos con citas por pagina y seccion, herramientas permitidas (hora, aritmetica segura, tareas, memoria de nombre y gustos), un proveedor opcional de chat libre, y una cabeza lineal de seguridad desactivada por defecto.

## Capacidades

- Chat corto en ingles con respuestas de comportamiento predefinidas.
- Recuperacion aumentada (RAG) con citas: el sistema adjunta fragmentos de documentos (texto, Markdown, HTML, PDF, DOCX) con cita de pagina o seccion, evidencia y hash sha256 de la fuente.
- Indice vectorial con `doc_vectors` en cache, matriz numpy precalentada e indice ANN IVF por encima de 256 fragmentos, con recuperacion exacta como respaldo.
- Herramientas deterministas: hora actual, aritmetica segura, gestion de tareas (alta, listado, completado), memoria de nombre y preferencias.
- Planificacion en tres pasos con API permitida y confirmacion explicita del usuario.
- Sesiones persistentes: restauracion de transcritos, exportacion e importacion JSON, borrado exacto y borrado de sesion.
- Datos de investigacion: cola de aprobacion, descarga de Wikipedia, bloqueo y registro del worker, sintesis mediante un modelo maestro.
- Curiosidad y autoaprendizaje acotado: deteccion de huecos, temas pendientes, aprobacion, notas de maestro y LoRA revisado.
- Proveedor opcional de chat libre con un modelo local del usuario (Ollama o compatible con OpenAI), activado con `--allow-general-chat`.
- Seguridad opcional mediante reglas y cabeza lineal ML local, desactivada por defecto.
- Capacidades multilingues: no, solo ingles.
- Razonamiento, codigo y matematicas avanzadas: fuera de alcance segun la model card.

## Casos de uso

- Asistente personal local de un solo usuario: el paquete `atomzero` expone una interfaz de chat con tareas, notas, aritmetica y hora; la ventana de 128 tokens obliga a delegar el historial en el gestor de sesiones, pero el sistema lo resuelve con restauracion de transcritos. Adecuado porque todo el procesamiento es localhost, sin telemetria.
- Consulta de documentos con trazabilidad: el pipeline de ingesta admite PDF, DOCX, HTML y Markdown, fragmenta por pagina o seccion y adjunta la cita en la respuesta. Util en estudio, soporte interno o analisis de contratos, donde la exactitud de la fuente es el criterio principal.
- Base de conocimiento personal ("segundo cerebro"): el grafo por fuente y el borrado por documento permiten mantener un corpus propio y consultarlo con reranking hibrido (lexico y coseno), con resumenes extractivos por fuente y por coleccion.
- Automatizacion de tareas cotidianas: las herramientas de tareas y la API de planificacion de tres pasos permiten que el asistente cree tareas solo tras confirmacion explicita del usuario, evitando acciones no supervisadas.
- Extraccion de respuestas sobre corpus cerrado: el benchmark propio sobre SQuAD v2 reporta 0,975 de top-1 y 1,000 de top-5 con 50 contextos en modo hibrido, lo que lo hace util como capa de recuperacion en aplicaciones de preguntas y respuestas sobre dominio acotado.
- Desarrollo y prueba de sistemas de agentes locales: el proyecto separa runtime, RAG, herramientas, memoria, investigacion, seguridad, privacidad y benchmarks, con 1727 pruebas y un banco de 20/20; sirve como base de experimentacion reproducible para arquitecturas de asistente sin dependencia de la nube.
- Flujo de trabajo diario con citas: el "brief" diario y el plan de objetivos con citas permiten generar resumenes matinales enlazados a las fuentes del corpus local.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks generales (MMLU, GSM8K, HumanEval) y afirma explicitamente que no debe reclamarse paridad con modelos frontera. Los datos disponibles son evaluaciones propias del sistema, que mezclan modelo de producto, adaptadores y runtime.

| Prueba | Resultado | Contexto |
|---|---|---|
| Recuperacion SQuAD v2, top-1 | 0,975 | 50 contextos, modo hibrido con RAG |
| Recuperacion SQuAD v2, top-5 | 1,000 | 50 contextos, modo hibrido con RAG |
| Respuesta en snippet visible SQuAD v2, top-1 | 0,884 | 50 contextos, modo hibrido |
| Banco de documentos propio | 80/80 con respuesta, 20/20 sin respuesta | 100 preguntas de autoria propia |
| Banco de producto | 21/21 | Checkpoint de producto |
| Banco de comportamiento | 16/16 | Checkpoint de producto |
| Recuperacion (evaluacion interna) | 1,000 | Evaluacion interna del proyecto |
| Pruebas del repositorio | 1727 superadas en 64,83 s | Maquina virtual del autor |
| Banco del sistema | 20/20 | Version 1.8.0 documentada |

Para el modelo por defecto de 63M (no este de 49M), la model card cita: recall de historial 65,0 %, copia de 4 claves 63,0 %, "fresh" 75,0 %, multi-turno 83,3 / 58,3, seguridad 40/40 y autolesion 16/16. Estas cifras corresponden a los pesos de 63M, no al checkpoint de 49M que describe esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 49,2M de parametros en FP32 se necesitan aproximadamente 200 MB de pesos; en BF16/FP16, unos 100 MB, mas el overhead de activaciones y contexto, que es minimo por la ventana de 128 tokens.
- GPU recomendadas: no se requieren. El autor ha probado PyTorch CUDA y CPU, con una RTX 3050 de 6 GB como referencia. Cualquier GPU consumer de los ultimos anos es sobrada; tambien funciona en CPU sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier modelo, incluida la propia RTX 3050 y GPUs integradas con memoria compartida.
- Opciones de despliegue: PyTorch nativo mediante el paquete `atomzero` (`atomzero-quickstart`), con backend opcional de Ollama o API compatible con OpenAI para chat libre. No se documentan integraciones con vLLM, llama.cpp, Ollama como motor de este modelo, TGI u otros.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La unica referencia temporal es la ejecucion de 1727 pruebas en 64,83 s en una maquina virtual, que no mide latencia de inferencia.

## Comparativa con modelos similares

No hay modelos comparables documentados en la informacion proporcionada. La unica referencia interna es el modelo por defecto del mismo proyecto, con las cifras de la model card. A modo de contexto, no verificado:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Atom Zero 49.2M | 49,2M | 128 tokens | Apache-2.0 | Checkpoint de respaldo; este modelo |
| Atom Zero 63M (por defecto, 2.0.0) | ~63M | no disponible | Apache-2.0 | Mejor perfil en pruebas propias; pesos 2.0.0 |
| Modelos de menos de 100M comparables | no disponible | no disponible | no disponible | No hay referencias en la busqueda web |

## Limitaciones y advertencias

- No es un modelo fundacional: la model card lo declara expresamente como "narrow chat/behavior model". Cualquier uso de conocimiento general dependera del RAG y de los adaptadores, no de los pesos.
- Ventana de contexto de solo 128 tokens: insuficiente para conversaciones multi-turno o documentos largos sin el sistema de sesiones y RAG. Los usos que requieran contexto amplio deben asumir la arquitectura externa del proyecto.
- Solo ingles: los idiomas soportados son exclusivamente en. No hay evaluacion en castellano ni en otras lenguas.
- Fuera de alcance: razonamiento general, programacion, matematicas mas alla de aritmetica simple, y cualquier consejo medico, legal, financiero o de seguridad critica.
- Riesgo de alucinacion: el modelo no es una fuente de hechos; el autor sitúa los hechos en el RAG. Las respuestas sin recuperacion deberian considerarse no fiables.
- El checkpoint de 49M es un respaldo y no el modelo por defecto. El proyecto usa los pesos de 63M por defecto; las cifras de calidad citadas en la model card corresponden mayormente a ese modelo. Las pruebas propias no representan un equivalente a MMLU, GSM8K o HumanEval.
- La cabeza de seguridad es opcional y esta desactivada por defecto; sin ella, no hay garantia de filtrado de contenido.
- No se permite el uso autonomo de herramientas ni la mutacion de pesos sin controles; el proyecto exige confirmacion explicita para crear tareas y restringe la API de planificacion a tres pasos permitidos.
- No apto para operacion multi-inquilino o alojada sin controles adicionales.
- Licencia Apache-2.0 para codigo y pesos, con atribucion de datos en `NOTICE`; conviene revisar dicho fichero antes de redistribuir.
- El modelo se actualiza con frecuencia (ultima actualizacion del repo: 2026-12-24); la version de pesos documentada es 0.8.0 con paquete `atomzero` 1.8.0/2.0.0, por lo que puede haber desalineacion entre versiones del paquete y del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/byjameson/atom-zero-49m
- Demo en ModelScope Studio (CPU, corpus sintetico, solo investigacion): https://modelscope.cn/studios/byjameson/atomzerodemo
- Mapa del proyecto: https://github.com/byjameson/atom-zero/blob/main/docs/PROJECT_OVERVIEW.md
- Repositorio del proyecto: https://github.com/byjameson/atom-zero
- Paper: no disponible
- Blog o notas de version: no disponible
