# chakibmed/literary-speaker-attribution-ettin-150m

## Resumen

Whisperbook Ettin 150M speaker ranker es un modelo de clasificación de tokens (token-classification) especializado en la atribución de hablantes en diálogos literarios en inglés. Lo desarrolla chakibmed como componente del proyecto Whisperbook, una aplicación de lectura asistida que identifica qué personaje pronuncia cada línea de diálogo en una novela. El modelo parte del encoder Ettin 150M de JHU CLSP y se ha ajustado fino sobre escenas derivadas del Project Dialogism Novel Corpus (PDNC).

El problema que resuelve es concreto: en narrativa literaria, muchas acotaciones de diálogo ("dijo ella", "respondió el anciano") son ambiguas o inexistentes, y los sistemas basados en reglas no alcanzan a resolverlas. Este ranker recibe una escena preparada con una lista de personajes candidatos y puntúa cada nombre (más una opción "nadie") para cada span de diálogo no resuelto, dejando como desconocidas las atribuciones de baja confianza.

Es relevante por su enfoque de despliegue en dispositivo: se distribuye en formatos ONNX (CPU), QNN para Hexagon NPU (Snapdragon v73) y DLC para GPU Adreno, con artefactos verificables por SHA-256 y umbrales calibrados por perfil. Con 150M parámetros y contexto operativo de hasta 2.048 tokens, prioriza la precisión de las atribuciones emitidas sobre la cobertura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Ettin 150M), ajustado como ranker de clasificación de tokens |
| Parametros totales | 150M (modelo base Ettin 150M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 2.048 tokens (buckets de 1.024, 1.536 y 2.048 en los packs NPU/GPU) |
| Tipos de cuantizacion | FP32 (ONNX CPU), W8A16 (NPU Hexagon v73), FP16 (GPU Adreno) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (pesos); anotaciones de entrenamiento CC BY 4.0 |
| Formato de pesos | ONNX, DLC (QNN GPU), binarios de contexto QNN para HTP, ficheros emb.f32 y norms.f32 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del encoder Ettin 150M (jhu-clsp/ettin-encoder-150m) sobre escenas derivadas del PDNC. La tarea es un ranking: para cada span de diálogo no resuelto, el modelo puntúa los nombres del reparto de la escena junto con un candidato "nadie", y el sistema Cast aplica un umbral de corte para decidir si se emite una atribución o se deja como desconocida. El tokenizador es el de Ettin, sin modificar.

El conjunto de entrenamiento usó dieciséis novelas para entrenamiento, una para validación y selección de umbral, y tres para test. No se detalla en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO; el pipeline declarado es token-classification sobre el dataset chakibmed/literary-speaker-attribution-pdnc. La innovación principal no está en la arquitectura sino en el empaquetado para dispositivo: el pack NPU divide el encoder en 22 bloques de atención y 22 de MLP ejecutados en W8A16 en el Hexagon v73, con el flujo residual en FP32 en CPU y las cabezas en ONNX Runtime; el pack GPU ejecuta el encoder completo en FP16 en Adreno mediante QNN, con kernels compilados en el teléfono al primer arranque.

## Capacidades

- Atribución de hablante en diálogos literarios: puntúa nombres candidatos de un reparto contra spans de diálogo no resueltos.
- Opción de abstención: incluye un candidato "nadie" y umbrales por perfil para dejar líneas como desconocidas.
- Clasificación de tokens sobre texto de escena con contexto de hasta 2.048 tokens.
- Ejecución en dispositivo: variantes CPU (ONNX Runtime), NPU (Hexagon v73, QAIRT 2.44) y GPU (Adreno, QAIRT 2.52).
- Verificación de integridad: artefactos con digests SHA-256 fijados para Cast y Android.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido; es un modelo especializado de una sola tarea.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Lectura asistida en aplicaciones móviles: integrar el pack NPU en una app Android de lectura para etiquetar automáticamente quién habla en cada línea de diálogo, con un rendimiento 5,8 a 6,3 veces superior al pack CPU en un Nothing Phone (3) y menos de la mitad de memoria pico.
- Preparación de audiolibros y dramatizaciones: usar las atribuciones de hablante para asignar voces distintas a cada personaje antes de la síntesis de voz, dejando sin asignar las líneas de baja confianza.
- Análisis literario y humanidades digitales: procesar corpus de novela victoriana y comparar patrones de diálogo entre personajes, con la ventaja de que el modelo se abstiene en lugar de forzar atribuciones dudosas.
- Anotación asistida de corpus: generar propuestas de atribución sobre textos no anotados para que revisores humanos validen solo las líneas de alta confianza, reduciendo el coste de anotación manual.
- Investigación sobre el PDNC: reproducir y extender experimentos de atribución de citas usando el modelo como baseline entrenado sobre escenas derivadas del corpus.
- Despliegue offline en dispositivos de gama alta Snapdragon: distribuir la funcionalidad sin conexión ni servidores, con artefactos verificables por SHA-256 y umbrales específicos por backend.
- Integración en pipelines de preprocesado editorial: enriquecer manuscritos con metadatos de hablante antes de la publicación o de la conversión a formatos interactivos.

## Benchmarks y rendimiento

| Comprobacion | Resultado |
|---|---|
| Precisión de líneas nombradas en *Pride and Prejudice* | 0,986 |
| Precisión de líneas nombradas en *Hard Times* y *Oliver Twist* (nombres estrictos) | 0,909 |
| Mismo conjunto Dickens, juez de nombres revisado | 0,985 |
| Evaluación de integración cast-eval (97 spans limpios) | 50 correctos, 0 incorrectos, 47 desconocidos |

La precisión de líneas nombradas excluye las abstenciones. El juez de nombres revisado acepta ciertos apellidos sueltos y se desarrolló tras inspeccionar errores en *Hard Times*. Los umbrales son 0,977 para el perfil CPU (en-speaker-ranker-v1), 0,974 para NPU (en-speaker-ranker-v1-htp) y un perfil GPU (en-speaker-ranker-v1-gpu); las puntuaciones no están calibradas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento en CPU: el artefacto ONNX FP32 ocupa 603.161.133 bytes (unos 575 MiB); requiere ONNX Runtime y el tokenizador de Ettin.
- NPU: Hexagon v73 con QAIRT 2.44.0.260225; el pack incluye heads.onnx (6,6 MB), emb.f32 (154,7 MB), norms.f32 (138 KB) y seis binarios de contexto QNN de 425.529.344 bytes en total.
- GPU: Adreno con QAIRT 2.52.0.261104; encoder.dlc de 316.589.248 bytes (unos 302 MiB) en FP16, con kernels compilados en el dispositivo al primer arranque.
- Cabe en móviles consumer con Snapdragon de gama alta; medido en Nothing Phone (3) (SM8735). No se documentan requisitos para GPU de escritorio (A100, H100, RTX 4090).
- Opciones de despliegue: ONNX Runtime (CPU y cabezas), QNN HTP para NPU y QNN GPU para Adreno. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: en Cast, el pack NPU procesa un libro completo entre 5,8 y 6,3 veces más rápido que el pack CPU, con menos de la mitad de memoria pico. No se publican cifras de latencia por línea ni de throughput absoluto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisperbook Ettin 150M speaker ranker | 150M | 2.048 tokens | Atribución de hablante literaria | MIT | Hugging Face, packs CPU/NPU/GPU |
| Ettin encoder 150M (modelo base) | 150M | No disponible | Encoder general inglés | No disponible en la información | Hugging Face |
| Alternativas de atribución de citas | No disponible | No disponible | Atribución de citas | No disponible | No disponible |

No se dispone en la información proporcionada de otros modelos comparables de atribución de hablante con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas.
- Las puntuaciones no están calibradas; los umbrales son específicos de cada pack y deben aplicarse tal cual.
- Alta tasa de abstención: en la evaluación de integración, 47 de 97 spans quedaron como desconocidos, lo que limita la cobertura real.
- Riesgo de error en nombres poco frecuentes o apellidos sueltos; el juez de nombres revisado se ajustó tras observar errores en *Hard Times*, lo que sugiere sensibilidad al dominio.
- El pack NPU depende de QAIRT 2.44 y del HTP v73; el pack GPU de QAIRT 2.52 y Adreno, con compilación de kernels en el dispositivo. La portabilidad a otros SoC no está garantizada.
- Los binarios de contexto QNN del pack NPU se compilan por separado y se aprovisionan importando un pack completo; no se distribuyen en el repositorio.
- El pack GPU contiene el encoder sin cuantizar en FP16 y requiere las cabezas del directorio npu-htp-v73.
- Uso comercial permitido por la licencia MIT de los pesos, pero las anotaciones de entrenamiento son CC BY 4.0 y deben citarse (Vishnubhotla, Hammond y Hirst, *The Project Dialogism Novel Corpus*, LREC 2022).
- No es un modelo generativo: no produce texto, solo puntuaciones de ranking; no debe usarse para tareas fuera de la atribución de hablante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chakibmed/literary-speaker-attribution-ettin-150m
- Modelo base Ettin 150M: https://huggingface.co/jhu-clsp/ettin-encoder-150m
- Dataset de escenas PDNC: https://huggingface.co/datasets/chakibmed/literary-speaker-attribution-pdnc
- Repositorio Cast: https://github.com/whisperbook-app/whisperbook-cast
- Registro de evaluación: https://github.com/whisperbook-app/whisperbook-speaker-model/blob/main/docs/phase-1.md
- Referencia del corpus: Vishnubhotla, Hammond y Hirst, *The Project Dialogism Novel Corpus*, LREC 2022 (no se proporciona URL directa en la información disponible)
