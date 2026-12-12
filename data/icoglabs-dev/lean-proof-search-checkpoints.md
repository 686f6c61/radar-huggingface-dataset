# iCogLabs-Dev/Lean-Proof-Search-Checkpoints

## Resumen

Lean Proof Search es un conjunto de checkpoints y artefactos de despliegue para demostración automática de teoremas en Lean, desarrollado por iCogLabs-Dev. No se trata de un modelo de lenguaje generativo al uso, sino de una política basada en una red neuronal de grafos (GNN) que opera sobre estados de prueba normalizados de Lean, combinada con un crítico entrenado mediante aprendizaje por refuerzo actor-crítico. El sistema se integra en una aplicación propia de búsqueda que soporta PUCT Monte Carlo tree search y best-first search, con guiado opcional mediante redes lógicas probabilísticas (PLN).

El modelo resuelve el problema de seleccionar tácticas y argumentos (términos locales o lemas de Mathlib) para avanzar en la demostración de teoremas formales. La política incorpora un codificador de grafos, una cabeza de predicción de tácticas, una cabeza de recuento de argumentos, un decodificador GRU de argumentos y una cabeza de selección de fuente que distingue entre contexto local y librería externa. Los candidatos generados deben superar la verificación del kernel de Lean antes de considerarse éxitos certificados.

Es relevante porque ejemplifica un enfoque híbrido de razonamiento formal: recuperación de premisas externas mediante índice FAISS, política neuronal sobre grafos y búsqueda guiada con verificación formal. Sin embargo, no es un modelo autónomo: requiere el runtime específico de la aplicación, el entorno Lean/Mathlib compilado y un REPL personalizado, y no funciona como un modelo de Transformers estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos (GNN) con cabeza de política de tácticas, cabeza de recuento de argumentos, decodificador GRU de argumentos, cabeza de selección de fuente y crítico de valor |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre estados de prueba de Lean, no sobre ventana de tokens) |
| Tipos de cuantización | no disponible (checkpoint en formato PyTorch `.pt`) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | checkpoint PyTorch (`checkpoint.pt`), artefactos auxiliares (vocabularios, índice FAISS, JSONL, JSON) |

## Arquitectura y entrenamiento

La arquitectura combina un codificador de grafos para expresiones normalizadas de estados de prueba de Lean con varias cabezas especializadas: predicción de táctica, recuento explícito de argumentos, decodificación de argumentos mediante GRU y selección de fuente (contexto local frente a librería externa). Un crítico estima el valor del estado de prueba para el bucle de aprendizaje por refuerzo. Las premisas externas se recuperan mediante un codificador de texto emparejado y un índice de lemas (FAISS), y la selección de declaraciones locales y la puntuación de candidatos recuperados forman parte del pipeline de inferencia.

El entrenamiento parte de una inicialización supervisada con política conjunta source-aware, seguida de un refinamiento de selección local, y después un bucle actor-crítico de RL. Los artefactos de recuperación emparejados provienen del retriever e índice de la época 5. Las distintas releases publicadas pueden diferir en checkpoint inicial y final, algoritmo de búsqueda (PUCT o best-first), uso de guiado PLN, rondas de entrenamiento, presupuestos de búsqueda y criterio de selección del checkpoint (mejor por evaluación periódica o último guardado). El algoritmo de búsqueda es configuración de runtime, no una arquitectura distinta: un checkpoint entrenado con PUCT puede buscarse con best-first si las interfaces son compatibles.

## Capacidades

- Predicción de tácticas de Lean para avanzar en estados de prueba formales.
- Predicción del número de argumentos de cada táctica y decodificación de los mismos mediante GRU.
- Selección de fuente de argumentos: declaraciones locales del contexto frente a lemas recuperados de Mathlib.
- Recuperación de premisas externas mediante índice FAISS y corpus de lemas emparejado.
- Estimación de valor de estado de prueba (crítico) para guiar la búsqueda.
- Búsqueda con PUCT Monte Carlo tree search y best-first search.
- Guiado opcional de búsqueda mediante redes lógicas probabilísticas (PLN) con runtime PeTTa/SWI-Prolog.
- Generación de propuestas en modo greedy o muestreado, según configuración.
- Verificación formal de candidatos mediante replay y certificación del kernel de Lean.
- Servicio FastAPI con prueba de un solo objetivo, evaluación por lotes y comprobaciones de salud y disponibilidad.

## Casos de uso

- Demostración automática de teoremas en Lean: el sistema recibe un objetivo (goal) y ejecuta búsqueda PUCT o best-first guiada por la política para construir una prueba que el kernel certifica. Adecuado porque cada candidato se valida formalmente antes de reportarse como éxito.
- Evaluación comparativa de estrategias de búsqueda: permite lanzar trabajos de evaluación por lotes sobre un cohorte de teoremas con perfiles de búsqueda distintos (PUCT frente a best-first, con o sin PLN) para medir tasas de prueba de forma reproducible.
- Investigación en aprendizaje por refuerzo para razonamiento formal: los checkpoints actor-crítico y los manifiestos de release permiten reproducir experimentos y comparar rondas de entrenamiento con presupuestos de búsqueda controlados.
- Integración en pipelines de verificación continua: el servicio FastAPI expone comprobaciones de salud y disponibilidad, lo que facilita desplegarlo como microservicio en un contenedor Docker con los directorios `artifacts/` y `config/` montados.
- Asistencia a desarrolladores de Mathlib: la recuperación de lemas y la selección de declaraciones locales pueden ayudar a identificar premisas relevantes al formalizar demostraciones nuevas.
- Estudio de recuperación de premisas: el bundle incluye índice FAISS, vectores de lemas y corpus emparejado, lo que permite analizar la calidad del retriever de forma aislada respecto a la política.
- Despliegue reproducible en infraestructura propia: el downloader verifica hashes SHA-256 y bindings entre modelo y recuperación, y la aplicación comprueba la compatibilidad del entorno Lean al arrancar, lo que es útil en entornos con requisitos de auditoría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se afirma ninguna mejora agregada en la tasa de prueba y que las comparaciones significativas deben reportar el dataset de evaluación, el cohorte exacto de teoremas y la configuración base y de RL.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,6 GB, pero el consumo real depende del checkpoint, del índice FAISS y del runtime de búsqueda.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; no se especifica.
- Opciones de despliegue: contenedor Docker propio de la aplicación, con `artifacts/` montado en `/artifacts` y `config/` en `/config`; servicio FastAPI integrado. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de Transformers.
- Dependencias adicionales: entorno Lean/Mathlib compilado, REPL personalizado, dependencias Python y, para perfiles con PLN, runtime PeTTa/SWI-Prolog.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Lean Proof Search (iCogLabs-Dev) | GNN + actor-crítico + MCTS | no aplica (estados de prueba) | no disponible | Hugging Face, requiere runtime propio | Verificación formal con kernel de Lean |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de otros sistemas en la información disponible |

No se dispone de información sobre modelos comparables en la documentación facilitada.

## Limitaciones y advertencias

- No es un modelo de generación de texto estándar: requiere el código de inferencia y búsqueda del proyecto, además del runtime Lean/Mathlib compilado y el REPL personalizado.
- Los checkpoints, vocabularios de grafo, codificador de consultas, vectores de lemas e inventario de declaraciones deben usarse como un conjunto de despliegue compatible; mezclar artefactos de releases distintas puede romper el sistema.
- El algoritmo de búsqueda y el uso de PLN son configuración de runtime, no propiedades del checkpoint; comparar releases sin fijar estos parámetros no es válido.
- La licencia no está disponible, lo que impide confirmar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier despliegue en producción.
- Idioma soportado únicamente inglés (`en`), aunque el dominio real son expresiones formales de Lean.
- Riesgo de alucinación mitigado parcialmente por la verificación del kernel: un candidato no certificado no debe reportarse como prueba válida, pero el sistema puede consumir presupuesto de búsqueda sin éxito.
- El guiado PLN requiere un runtime PeTTa/SWI-Prolog provisionado aparte y no sustituye la comprobación formal de Lean.
- La descarga genera un symlink a un directorio de respaldo persistente; eliminar ese directorio rompe el despliegue.
- El repositorio es privado en algunos casos y requiere autenticación de Hugging Face con permiso de lectura.
- No se han publicado métricas de rendimiento ni comparativas agregadas, por lo que no es posible evaluar su calidad relativa sin ejecutar evaluaciones propias.

## Enlaces

- Hugging Face: https://huggingface.co/iCogLabs-Dev/Lean-Proof-Search-Checkpoints
- Código fuente de la aplicación: https://github.com/iCog-Labs-Dev/Mathematics-ai-atp/tree/MCTS-AC-branch
- Guía de despliegue en Hugging Face (Docker): https://github.com/iCog-Labs-Dev/Mathematics-ai-atp/blob/MCTS-AC-branch/docker/HUGGING_FACE_DEPLOYMENT.md
- Documentación de despliegue MCTS en Hugging Face: https://github.com/iCog-Labs-Dev/Mathematics-ai-atp/blob/MCTS-AC-branch/maths_ai/gnn_inference/docs/mcts_hugging_face_deployment.md
