# mradermacher/turnstone-lambda-671.2-bf16-GGUF

## Resumen

Turnstone-lambda-671.2-bf16 es un modelo de lenguaje de tipo transformer con 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) desarrollado por eousphoros y publicado bajo licencia Apache 2.0. La versión aquí documentada es una cuantización GGUF realizada por mradermacher a partir de los pesos originales en bf16, lo que permite su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles. El modelo se distribuye con las etiquetas "experimental" y "preview", lo que indica que se trata de una versión de investigación no necesariamente estabilizada para producción.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de ~27B en hardware de consumo: las cuantizaciones Q4_K_M (17,1 GB) y Q5_K_M (19,7 GB) caben en GPUs con 24 GB de VRAM, mientras que las variantes Q2_K y Q3_K reducen el peso hasta 11-15 GB. El repositorio incluye además suplementos multimodales (mmproj en Q8_0 y f16), lo que sugiere capacidades de visión, aunque la model card original no detalla la arquitectura interna ni los datos de entrenamiento.

El modelo está orientado a conversación (tag "conversational") y solo declara soporte para inglés. No se han publicado detalles sobre la longitud de contexto, la composición del dataset de entrenamiento ni resultados de benchmarks en la información disponible, por lo que muchas especificaciones deben tratarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles internos no disponibles) |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (original en bf16 vía transformers) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base eousphoros/turnstone-lambda-671.2-bf16. Se sabe que es un transformer de aproximadamente 27,3 mil millones de parámetros, según el recuento real de safetensors, y que la versión original se distribuye en bf16 bajo la librería transformers. No se especifica si emplea atención lineal, mezcla de expertos (MoE), decodificación especulativa u otras innovaciones. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO.

La model card del repositorio GGUF es una plantilla estándar de mradermacher que describe el proceso de cuantización (quantize_version 2, output_tensor_quantised 1, convert_type hf) y enumera los ficheros generados. No aporta información sobre el entrenamiento del modelo subyacente. La presencia de ficheros mmproj indica que el modelo base incorpora un codificador multimodal (probablemente visión), pero no se detalla su arquitectura ni el proceso de alineación multimodal.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta "conversational" del repositorio.
- Capacidades multimodales inferidas de la presencia de ficheros mmproj (Q8_0 y f16), que actúan como suplemento para entrada de imágenes en llama.cpp; no se detalla el alcance exacto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según el campo language.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en inglés: el modelo puede gestionar diálogos multi-turno en un entorno de investigación, con la ventaja de que las cuantizaciones Q4_K_M y Q5_K_M (17-20 GB) se ejecutan en una única GPU de 24 GB mediante llama.cpp.
- Evaluación de modelos experimentales en pipelines de investigación: al estar etiquetado como "experimental" y "preview", es adecuado para comparar comportamientos frente a modelos estables antes de comprometerse con un despliegue en producción.
- Despliegue en estaciones de trabajo con GPU de consumo: las variantes Q2_K (11,3 GB) y Q3_K_S (12,4 GB) permiten ejecutar el modelo en GPUs de 12-16 GB, útil para pruebas locales sin infraestructura de datacenter.
- Experimentación multimodal ligera: cargando el modelo junto con el fichero mmproj correspondiente en llama.cpp, se pueden probar entradas de imagen en tareas de descripción o respuesta a preguntas visuales, siempre con carácter exploratorio.
- Generación de texto asistida en entornos sin conectividad: al ser un GGUF ejecutable localmente con llama.cpp u Ollama, sirve para tareas de redacción o resumen en inglés en máquinas aisladas.
- Base para ajuste fino o destilación: al estar bajo Apache 2.0 y disponible en bf16 original, puede servir como punto de partida para experimentos de fine-tuning en inglés, aunque el tamaño de 27B exige hardware de entrenamiento considerable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~11,3 GB; Q3_K_S ~12,4 GB; Q3_K_M ~13,8 GB; Q3_K_L ~15,0 GB; IQ4_XS ~15,8 GB; Q4_K_S ~15,9 GB; Q4_K_M ~17,1 GB; Q5_K_S ~19,1 GB; Q5_K_M ~19,7 GB; Q6_K ~22,5 GB; Q8_0 ~29,1 GB. Añadir ~0,7-1,0 GB si se carga el mmproj multimodal.
- GPU recomendadas: para Q8_0, una A100 40 GB o H100; para Q5_K_M y Q6_K, una RTX 4090 (24 GB) o A6000; para Q4_K_M, una RTX 4090 o RTX 3090 (24 GB); para Q3_K_S, una RTX 4080 (16 GB) o RTX 4060 Ti 16 GB.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantizaciones Q4-Q6, y en GPUs de 12-16 GB con Q2_K y Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), y servidores compatibles con GGUF; el modelo original en bf16 requiere transformers con suficiente VRAM (~55 GB en bf16).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base que permitan una comparación rigurosa con alternativas de la misma categoría. A continuación se indica únicamente lo que puede afirmarse con la información disponible:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| turnstone-lambda-671.2-bf16 (GGUF) | ~27,3 B | no disponible | Apache 2.0 | GGUF, bf16 | Experimental, solo inglés, con mmproj multimodal |
| Alternativas de ~27-30B | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables en la información proporcionada |

## Limitaciones y advertencias

- Modelo etiquetado como "experimental" y "preview": no debe asumirse estabilidad ni calidad de producción.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo sin validación previa.
- Riesgo de alucinación: no cuantificado en la información disponible; todo modelo generativo de este tamaño presenta este riesgo y debe mitigarse con verificación externa.
- Sesgos conocidos: no documentados en la model card; se recomienda auditoría propia antes de uso en aplicaciones sensibles.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo experimental conviene revisar los términos del modelo base original y validar el comportamiento antes de integrarlo en productos.
- Capacidades multimodales: la presencia de mmproj sugiere visión, pero no se especifica el alcance ni la calidad; tratar como no validado.
- Sin benchmarks publicados: la ausencia de métricas impide comparar su rendimiento con alternativas y dificulta la selección informada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/turnstone-lambda-671.2-bf16-GGUF
- Modelo base: https://huggingface.co/eousphoros/turnstone-lambda-671.2-bf16
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/turnstone-lambda-671.2-bf16-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#turnstone-lambda-671.2-bf16-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfica comparativa de perplejidad por cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
