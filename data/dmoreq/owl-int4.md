# DMoreQ/owl-int4

## Resumen

owl-int4 es un bi-encoder ModernBERT-base cuantizado a INT4 en formato group-64, publicado por DMoreQ, para deteccion de clones y duplicados de codigo. Deriva del checkpoint `Shuu12121/CodeCloneDetection-ModernBERT-Owl`, afinado sobre BigCloneBench, y el repositorio solo aplica cuantizacion: no se realizo entrenamiento adicional. Su objetivo es ofrecer inferencia offline de similitud entre fragmentos de codigo con un fichero de pesos de unos 85,4 MB, sin red, sin Python y sin demonio, a traves de la herramienta `engram-judge`.

El modelo tiene una arquitectura de 12 capas, 768 dimensiones ocultas y pooling CLS, con 78.213.360 parametros en el checkpoint de pesos completos segun los metadatos del Hub. La cuantizacion INT4 pk-codifica dos nibbles con signo por byte y guarda escalas por grupo de 64, reduciendo el tamano en disco, aunque el runtime desquantiza al cargar y ejecuta la aritmetica en F16.

Es relevante porque combina un coste de almacenamiento muy bajo con un F1 declarado de 0,9592 en BigCloneBench, solo 0,0026 por debajo del baseline F32. La model card indica que el checkpoint ha sido sustituido el 2026-12-12 por `DMoreQ/engram-judge-python`, un modelo de 6 capas solo para Python; el repositorio se mantiene para fijaciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-base bi-encoder, 12 capas, 768 dimensiones ocultas, pooling CLS |
| Parametros totales | 78.213.360 (metadatos Hub, checkpoint de pesos completos) |
| Parametros activos | No aplica, no es MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 group-64, dos nibbles con signo por byte, escalas por grupo; el runtime desquantiza a F16 |
| Idiomas soportados | Codigo (etiqueta `language: code`); entrenamiento sobre BigCloneBench, que es Java |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors` con tensores `*.q4` y `*.scale`), mas `encoder/config.json`, `tokenizer/tokenizer.json` y `lazy.json` |

## Arquitectura y entrenamiento

El modelo es un bi-encoder basado en ModernBERT-base con 12 capas, 768 dimensiones de hidden y pooling CLS. Genera un vector de embedding L2-normalizado por fragmento de codigo, de modo que la similitud entre dos fragmentos se obtiene con un producto escalar. La cuantizacion usa INT4 group-64: los pesos se empaquetan en dos nibbles con signo por byte y llevan una escala por grupo de 64. El cargador desquantiza en carga, por lo que el ahorro es de almacenamiento, no de anchura aritmetica: la inferencia se ejecuta en F16. El repo pesa 0,1 GB y el fichero de pesos ocupa 85,4 MB.

El linaje de entrenamiento es el siguiente: el autor afinó el checkpoint `Shuu12121/CodeCloneDetection-ModernBERT-Owl` sobre BigCloneBench (dataset `google/code_x_glue_cc_clone_detection_big_clone_bench`) y este repositorio solo cuantizo ese resultado, sin entrenamiento adicional. No se indica en la informacion disponible el numero de tokens, la composicion del dataset, ni si hubo RLHF o DPO; al tratarse de un bi-encoder de similitud, no hay fase de alineamiento conversacional documentada. La licencia Apache-2.0 del checkpoint original se mantiene en el derivado, con la atribucion BibTeX de `Shuu12121`.

## Capacidades

- Deteccion de clones y duplicados de codigo mediante similitud de embeddings (`eg-judge similarity`).
- Generacion de embeddings L2-normalizados por fragmento (`eg-judge embed`) para indexar y comparar con producto escalar.
- Clasificacion binaria duplicado/no duplicado con umbral configurable (salida JSON con `decision`, `similarity`, `threshold`, `latency_ms` y `device`).
- Funcionamiento completamente offline: sin Python, sin red y sin demonio.
- Aceleracion en Metal (Apple) con latencia medida en p50; la model card no documenta soporte CUDA.
- Soporte de tool calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible; el modelo solo produce embeddings.
- Capacidades multilingues: solo etiqueta `code`; el dataset de referencia es Java y no hay mediciones en otros lenguajes.

## Casos de uso

- Deduplicacion de un corpus de codigo en CI: se indexan vectores con `eg-judge embed` y se detectan nuevos ficheros con producto escalar a un umbral de 0,5, reduciendo costes de artefactos repetidos antes de fusionar una pull request.
- Auditoria de licencias y plagio interno: comparar cada fichero entrante contra un indice de codigo propietario para flagar clones con F1 alto (0,9592 en BigCloneBench) en parejas de similitud alta.
- Monitorizacion de repositorios en entornos aislados: al ejecutarse sin red ni Python y con 85,4 MB de pesos, encaja en entornos air-gapped con Apple Silicon o equipos de capacidad limitada.
- Filtrado previo a revision humana: usar la salida `similarity` como puntuacion para priorizar revisiones de duplicados y reservar el diff de tokens o AST para las parejas cercanas (la banda de F1 0,7139).
- Refactorizacion y deteccion de copias entre modulos: crear un indice de embeddings de clases o funciones de un monorepo y buscar copias entre modulos con `eg-judge similarity` en lotes.
- Screening de pull requests en un pipeline de calidad: ejecutar el modelo como paso de CI para bloquear codigo marcado como duplicado cuando la similitud supera el umbral.
- Creacion de un buscador de codigo por similitud semantica: almacenar vectores CLS y consultar con un fragmento nuevo para localizar implementaciones parecidas.

## Benchmarks y rendimiento

| Modelo | Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|---|
| owl-int4 | text-classification | BigCloneBench | F1 | 0,9592 | No |

La model card indica ademas un baseline F32 de 0,9618 (delta -0,0026) para la misma tarea y un coseno de embedding frente al F32 de 0,9569. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica directamente en el entorno medido, que es Metal unificado; el pico de RSS es de aproximadamente 1,6 GB porque los pesos se desquantizan al cargar. En disco, el checkpoint ocupa 85,4 MB.
- GPU recomendadas: Apple Metal es el dispositivo documentado (latencia p50 de 40 ms en pareja corta y 133 ms a longitud de BigCloneBench). GPU NVIDIA o AMD: no disponible.
- GPU de consumo: cabe en Apple Silicon con memoria unificada; no hay datos para consumer GPU con CUDA.
- Despliegue: la via documentada es `engram-judge` (`eg-judge similarity` y `eg-judge embed`, con `EG_JUDGE_MODEL` o `--model`). vLLM, llama.cpp, Ollama y TGI: no disponibles.
- Latencia y throughput: p50 de 40 ms en pareja corta y 133 ms a longitud de BigCloneBench en Apple Metal; en la salida de ejemplo, 72,3 ms en `metal`. El throughput no esta indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BigCloneBench F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| owl-int4 (este) | 78,2 M | no disponible | 0,9592 (declarado, no verificado) | Apache-2.0 | Hugging Face, offline via engram-judge |
| CodeCloneDetection-ModernBERT-Owl (origen) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face / sentence-transformers |
| engram-judge-python (sustituto) | no disponible (6 capas, Python-only) | no disponible | no disponible | no disponible | Hugging Face |
| Baseline F32 de owl-int4 | no disponible | no disponible | 0,9618 | Apache-2.0 | no disponible |

Los datos de los modelos comparables son escasos en la informacion proporcionada; no hay un tercer modelo de la misma categoria con mediciones atribuibles a esta fuente.

## Limitaciones y advertencias

- Parejas cercanas (near-miss) que difieren en un operador bajan a F1 0,7139: el vector de pooling pierde esa diferencia y conviene usar un diff de tokens o AST para esa banda.
- BigCloneBench es Java; el rendimiento en Python, Rust y TypeScript no esta medido.
- INT4 reduce el fichero, no la aritmetica: la inferencia corre a anchura F16 tras desquantizar y el pico de RSS es de aproximadamente 1,6 GB.
- Riesgo de falsos positivos y negativos con el umbral por defecto de 0,5 en codigo de otros lenguajes o estilos.
- El checkpoint esta marcado como sustituido (2026-12-12) por `DMoreQ/engram-judge-python`; los ficheros se mantienen solo para fijaciones existentes, por lo que no les caben correcciones futuras.
- Licencia Apache-2.0 permitida para uso comercial, con la atribucion del checkpoint original; el modelo no realiza razonamiento ni generacion de texto.
- No hay datos de benchmarks verificados (el model-index marca el F1 como no verificado) ni documentacion de soporte CUDA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DMoreQ/owl-int4
- Checkpoint de origen: `Shuu12121/CodeCloneDetection-ModernBERT-Owl` (referenciado en la model card)
- Sustituto del repositorio: https://huggingface.co/DMoreQ/engram-judge-python
- Runtime `engram-judge`: https://github.com/dmoreq/engram-judge
- Dataset BigCloneBench: https://huggingface.co/datasets/google/code_x_glue_cc_clone_detection_big_clone_bench
