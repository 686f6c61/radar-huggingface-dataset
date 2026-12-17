# DMoreQ/engram-judge-typescript

## Resumen

`engram-judge-typescript` (checkpoint `engram/typescript-6l-v3`) es un bi-encoder basado en ModernBERT de 6 capas y 26,9 millones de parametros, desarrollado por DMoreQ, especializado en deteccion de duplicados y generacion de embeddings semanticos para codigo TypeScript y JavaScript. Su proposito es resolver un problema muy concreto: detectar codigo reimplementado innecesariamente ("anti-reinvention") y habilitar busqueda vectorial local sobre repositorios, sin depender de servicios externos.

El modelo se distribuye en precision INT8 por fila (ficheros `.q8` y `.scale`) con un peso total en disco de 27,2 MB, y esta disenado para ejecutarse en local mediante la herramienta `engram-judge`, sin acceso a red, sin Python en tiempo de ejecucion y sin demonios en segundo plano. La ventana de servicio por defecto es de 1024 tokens con un umbral de decision calibrado de 0,65.

Su relevancia actual radica en la combinacion de tamano reducido, licencia Apache 2.0 y un flujo de inferencia completamente offline orientado a entornos de desarrollo y CI, donde la latencia y la privacidad del codigo son criticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT bi-encoder, 6 capas (seleccion BI de `[0, 1, 3, 6, 8, 9]`), 384 dimensiones ocultas, 6 cabezas, mean pooling |
| Parametros totales | 26.935.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`max_len` por defecto en servicio) |
| Tipos de cuantizacion | INT8 por fila (`.q8` + `.scale`), normas en F16, carga perezosa en dispositivo via `TokEmbeddings::Int8` |
| Idiomas soportados | codigo (TypeScript y JavaScript) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), configuracion en `encoder/config.json`, tokenizer byte-level BPE en `tokenizer/tokenizer.json` |
| Vocabulario | 50.368 tokens (byte-level BPE) |
| Tamano en disco | 27,2 MB |
| Umbral de decision | 0,65 (calibrado, en `recipe.json`) |

## Arquitectura y entrenamiento

El modelo es un bi-encoder ModernBERT recortado a 6 capas mediante una seleccion BI de las capas `[0, 1, 3, 6, 8, 9]` del modelo base. Emplea 384 dimensiones ocultas, 6 cabezas de atencion, vocabulario de 50.368 tokens con tokenizador byte-level BPE y pooling por media (mean pooling) para producir un unico vector por fragmento de codigo. La precision de los pesos es INT8 por fila, con escalas por fila y normas en F16, lo que permite cargar el modelo en dispositivo de forma perezosa mediante `TokEmbeddings::Int8`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de tecnicas de alineacion como RLHF o DPO. La model card tampoco documenta innovaciones de decodificacion especulativa ni atencion lineal; el foco tecnico esta en la compresion del checkpoint (de v1 a v3) y en un pipeline de inferencia offline sin Python en tiempo de ejecucion.

## Capacidades

- Generacion de embeddings semanticos de fragmentos de codigo TypeScript y JavaScript (operacion `embed`).
- Deteccion de duplicados y clonado de codigo mediante similitud coseno (operacion `similarity`).
- Puntuacion combinada `P1 = cosine * syntax_factor` con umbral calibrado de 0,65 para decision binaria de duplicado.
- Busqueda vectorial local sobre repositorios de codigo.
- Ejecucion offline sin acceso a red, sin Python en runtime y sin demonios en segundo plano.
- Integracion con la herramienta `engram-judge` mediante un manifiesto `lazy.json` (`checkpoint`, `weight_prefix`, `pooling: "mean"`).
- Soporte multilingue limitado al dominio de codigo: TypeScript y JavaScript; Python y Rust quedan fuera de alcance y requieren checkpoints especificos.

## Casos de uso

- Revision de codigo anti-reinvencion en pull requests: el modelo compara el codigo nuevo con el existente en el repositorio usando `similarity` y el umbral 0,65 para marcar posibles reimplementaciones de utilidades ya disponibles, con una latencia p50 de 8,7 ms en Apple M3 Metal.
- Busqueda semantica de codigo en monorepos: indexando embeddings de modulos TypeScript con `embed` y consultando por similitud vectorial local, sin enviar codigo a servicios externos.
- Integracion en pipelines de CI/CD: como paso de validacion que detecta duplicados antes de fusionar, ejecutandose en local con 27,2 MB de peso y sin dependencias de red.
- Analisis de deuda tecnica: agrupacion de fragmentos duplicados en un codebase para priorizar refactorizaciones y consolidar utilidades compartidas.
- Herramientas de desarrollo offline: asistentes de IDE o CLI que sugieren funciones existentes equivalentes mientras el desarrollador escribe, aprovechando la ventana de 1024 tokens y la baja huella de memoria.
- Control de cumplimiento y auditoria de codigo propietario: al ejecutarse completamente en local sin red ni Python, el modelo es adecuado para entornos donde el codigo no puede salir de la maquina.
- Deteccion de copias entre repositorios o ramas: comparacion por pares de fragmentos para identificar codigo portado entre proyectos JavaScript/TypeScript.

## Benchmarks y rendimiento

Resultados declarados por el autor en el holdout `engram-typescript-holdout-200` (200 pares TypeScript, `P1 = cosine * syntax_factor`, `max_len = 1024`, `t = 0.65`, Apple M3 Metal):

| Checkpoint | Precision | Holdout F1 | Precision | Recall | p50 Metal | Peak RSS | Disco |
|---|---|---|---|---|---|---|---|
| `engram/typescript-6l-v3` | INT8 | 0,995 (TP=108, FP=0, TN=91, FN=1) | 1,000 | 0,991 | 8,7 ms | no medido | 27,2 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los valores de F1 no estan verificados (`verified: false` en el model-index).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint ocupa 27,2 MB en disco en INT8 por fila, por lo que la huella en memoria es muy reducida.
- GPU recomendadas: no se especifican; el benchmark del autor se midio en Apple M3 con backend Metal (p50 de 8,7 ms por par).
- Cabe en GPU consumer: si, dado el tamano de 26,9 millones de parametros y 27,2 MB de pesos; no se documentan modelos concretos de GPU consumer probados.
- Opciones de despliegue: la model card solo documenta la herramienta `engram-judge` (repositorio `github.com/dmoreq/engram-judge`), con manifiesto `lazy.json` y carga perezosa en dispositivo; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 8,7 ms por par en Apple M3 Metal segun el benchmark del autor; no se reporta throughput.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card unicamente menciona los checkpoints hermanos `engram/python-6l-v3` y `engram/rust-6l-v3` para otros lenguajes, sin ofrecer metricas comparativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `engram/typescript-6l-v3` | 26,9 M | 1024 | F1 0,995 en holdout propio (no verificado) | Apache 2.0 | Hugging Face |
| `engram/python-6l-v3` | no disponible | no disponible | no disponible | no disponible | mencionado en model card |
| `engram/rust-6l-v3` | no disponible | no disponible | no disponible | no disponible | mencionado en model card |

## Limitaciones y advertencias

- Alcance restringido a TypeScript y JavaScript: Python y Rust estan explicitamente fuera de alcance y requieren checkpoints distintos.
- El resultado F1 de 0,995 procede de un holdout propio de 200 pares y esta marcado como no verificado; no hay evaluacion independiente.
- No se documentan sesgos conocidos ni tasas de alucinacion (el modelo es un bi-encoder de similitud, no un generador de texto).
- La ventana de contexto de 1024 tokens limita la comparacion a fragmentos de codigo; archivos completos deben trocearse.
- No se dispone de informacion sobre el dataset de entrenamiento, lo que dificulta evaluar la cobertura de dominios y estilos de codigo.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan condiciones adicionales ni garantias del autor.
- La integracion documentada depende de `engram-judge`; no se describen otros formatos de despliegue ni compatibilidad con frameworks de inferencia estandar.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/DMoreQ/engram-judge-typescript
- Repositorio de la herramienta: https://github.com/dmoreq/engram-judge
