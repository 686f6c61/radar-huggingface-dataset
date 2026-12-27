# cyphus309/NemoChonk-Nano-95B-A7B-Heretic-UD-Q4_K_XL-GGUF

## Resumen
NemoChonk Nano 95B A7B Heretic (UD-Q4_K_XL) es una cuantización GGUF de aproximadamente 4 bits creada por el usuario cyphus309 a partir del checkpoint base synthetic0x/NemoChonk-Nano-95B-A7B-Heretic, una variante con rechazos reducidos ("abliterated") del modelo NemoChonk Nano 95B A7B de Mistral. El resultado es un modelo multimodal de pipeline image-text-to-text con 95.192.439.439 parámetros totales y 7B activos, lo que indica una arquitectura de mezcla de expertos (MoE).

No es una cuantización desde cero: el autor construye el GGUF tomando como base el fichero UD-Q4_K_XL de unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF y sustituyendo 53 matrices modificadas por la variante Heretic (bloques 11 a 31: attn_output, ffn_down_shexp y ffn_latent_up) por sus versiones Q8_0 procedentes de synthetic0x/NemoChonk-Nano-95B-A7B-Heretic-GGUF (revisión 94088af). Como ambos ficheros almacenan esas matrices con el mismo tipo y forma, los bytes se copiaron sin recuantizar.

Su relevancia actual es acotada y experimental: el repositorio tiene 0 descargas y 0 likes, solo se ha probado con gufo 0.45 y el autor documenta una evaluación autoejecutada de 45/51 tareas resueltas (88,2%) en el subconjunto HARD de SWE-bench Pro V2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) multimodal image-text-to-text, inferida de los 95B totales y A7B activos; detalles internos no disponibles |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 7B (A7B, segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (matriz principal, ~4 bits); Q8_0 en 53 matrices sustituidas; MXFP4_MOE como origen del checkpoint Heretic; Q8_0 en el modelo borrador MTP; BF16 en el codificador de visión |
| Idiomas soportados | no disponible |
| Licencia | other (mistral-5-ecosystem-open-weight-license) |
| Formato de pesos | GGUF (dos shards de 53,4 GB en total; repo de 60,3 GB) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura de mezcla de expertos de tipo transformer con 95.192.439.439 parámetros totales y 7B activos, segun el sufijo A7B y los metadatos del Hub. La model card menciona módulos concretos del bloque: attn_output en la atención y ffn_down_shexp y ffn_latent_up en el bloque feed-forward, 53 de ellos modificados en los bloques 11 a 31 por la variante Heretic. El pipeline declarado es image-text-to-text, lo que confirma soporte multimodal mediante el fichero mmproj-BF16.gguf del codificador de visión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de alineamiento del modelo original. Lo que sí documenta el autor es el proceso de ajuste de rechazos ("abliterated"): la variante Heretic altera 53 matrices para reducir comportamientos de rechazo, y este repositorio trasplanta esas matrices, ya cuantizadas en Q8_0, sobre la cuantía base UD-Q4_K_XL de Unsloth. El modelo incluye además un modelo borrador MTP (multi-token prediction) en Q8_0 para decodificación especulativa, no modificado respecto al original de Unsloth. El autor advierte que los metadatos internos del GGUF siguen apuntando al modelo original y no reflejan el trasplante.

## Capacidades
- Generación de texto conversacional multi-turno (etiqueta conversational).
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al fichero mmproj-BF16.gguf.
- Resolución de tareas de ingeniería de software: el autor reporta 45 de 51 tareas resueltas en el subconjunto HARD de SWE-bench Pro V2 usando mini-swe-agent v3.1.0.
- Soporte de tool calling: la evaluación se ejecutó con los prompts mini_toolcall.yaml del benchmark.
- Razonamiento en modo de esfuerzo "high", con hasta 16.384 tokens de salida por respuesta.
- Decodificación especulativa mediante el modelo borrador MTP en Q8_0.
- Comportamiento con rechazos reducidos: el modelo puede responder solicitudes que el original declinaría.
- Capacidades multilingües: no disponibles.

## Casos de uso
- Agentes de resolución de incidencias en repositorios: el modelo puede recibir un issue y un entorno de código y generar un parche, como demuestra la evaluación con mini-swe-agent v3.1.0 y 88,2% de tareas resueltas en SWE-bench Pro V2 HARD.
- Integración en pipelines de agentes con tool calling: su soporte de llamadas a herramientas y el modo de razonamiento de hasta 16.384 tokens lo hacen utilizable en flujos multi-paso con ejecución de comandos y edición de ficheros.
- Asistencia sobre capturas de pantalla y documentación técnica: al ser un modelo image-text-to-text con codificador de visión, puede analizar imágenes junto con texto para depurar errores o interpretar diagramas de arquitectura.
- Despliegue local con llama.cpp/gufo en estaciones de trabajo con GPU de gama alta: el formato GGUF UD-Q4_K_XL de 53,4 GB permite ejecutar un modelo de 95B totales en hardware donde un BF16 no cabría.
- Experimentación con decodificación especulativa: el borrador MTP en Q8_0 incluido permite medir aceleraciones de generación en entornos de evaluación controlados.
- Investigación sobre alineamiento y seguridad: la variante Heretic con rechazos reducidos sirve como caso de estudio de los efectos de la abliteración y del trasplante de pesos entre cuantizaciones.
- Prototipos de asistentes con revisión humana obligatoria: únicamente en escenarios donde el equipo pueda añadir salvaguardas propias, dado el aviso explícito del autor.

## Benchmarks y rendimiento

| Benchmark | Resultado | Configuracion |
|---|---|---|
| SWE-bench Pro V2, subconjunto HARD | 45 de 51 tareas resueltas (88,2%) | mini-swe-agent v3.1.0, prompts mini_toolcall.yaml, esfuerzo de razonamiento high, máximo 16.384 tokens de salida, decodificación especulativa activada, Docker local, 49 minutos por tarea, reevaluación en contenedor limpio |

Las tareas no resueltas fueron ansible-40ade1f8, ansible-de5858f4, element-web-772df302, flipt-c1728053, openlibrary-b67138b3 y teleport-7744f72c. El autor indica que se trata de una evaluación autoejecutada y no verificada, que cada tarea vale unos 2 puntos y que una repetición podría variar en algunas tareas. No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: el fichero principal de pesos ocupa 53,4 GB, por lo que se necesita aproximadamente esa cifra más la caché KV y el margen de contexto; como orden de magnitud, se requieren en torno a 60 GB de VRAM para cargar solo el modelo y el codificador de visión.
- Al ser MoE con 7B activos, el cuello de botella en inferencia es la memoria para cargar los 95B totales, no el cómputo por token.
- GPU recomendadas: H100 80 GB, A100 80 GB, o configuraciones multi-GPU de 48 GB o menos; no está confirmado por el autor.
- GPU de consumo: una RTX 4090 de 24 GB o similar no puede cargar el fichero completo en VRAM; sería necesario offload a RAM o cuantizaciones más agresivas no documentadas.
- Opciones de despliegue: la model card solo menciona que se ha probado con gufo 0.45; llama.cpp y servidores basados en GGUF son los formatos esperables, pero no hay confirmación para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. La decodificación especulativa con el borrador MTP Q8_0 puede reducir la latencia, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk Nano 95B A7B Heretic UD-Q4_K_XL (este repo) | 95B totales / 7B activos | no disponible | Mistral 5 Ecosystem Open-Weight License | GGUF, 0 descargas |
| unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95B / 7B activos | no disponible | licencia del modelo base | GGUF oficial de cuantizaciones UD |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | 95B / 7B activos | no disponible | licencia del modelo base | checkpoint con rechazos reducidos, origen de las 53 matrices Q8_0 |

No estan disponibles datos comparativos de contexto ni de rendimiento de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias
- Los rechazos están reducidos deliberadamente: el modelo puede responder solicitudes que el original declinaría; el autor recomienda añadir salvaguardas propias.
- Los metadatos internos del GGUF no se actualizaron y siguen nombrando al modelo original, lo que puede causar confusión en herramientas que los lean.
- Es un trasplante de pesos entre dos ficheros GGUF, no una cuantización estándar; cualquier desajuste en la procedencia es responsabilidad del usuario verificarla.
- Evaluación única, autoejecutada y no verificada: el 88,2% en SWE-bench Pro V2 HARD no ha sido replicado y el propio autor estima variaciones de algunas tareas en repeticiones.
- Licencia Mistral 5 Ecosystem Open-Weight License: incluye condiciones específicas para negocios de Model-as-a-Service y para empresas con más de 1.000 millones de dólares de ingresos anuales; su uso comercial en esos casos está restringido.
- Solo probado con gufo 0.45; no hay garantía de funcionamiento en otras herramientas GGUF.
- Idiomas soportados y longitud de contexto no documentados, por lo que el comportamiento multilingüe y en contextos largos es incierto.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos para esta variante; el proceso de abliteración puede degradar la coherencia o la seguridad del modelo base.
- Con 0 descargas y creado el mismo día de la consulta, no existe comunidad ni soporte que valide su uso en producción.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/cyphus309/NemoChonk-Nano-95B-A7B-Heretic-UD-Q4_K_XL-GGUF
- Modelo base: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Cuantización UD-Q4_K_XL de Unsloth: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- GGUF de la variante Heretic: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic-GGUF
- Licencia: LICENSE.md en el repositorio
- Benchmark referenciado: SWE-bench Pro V2 (subconjunto HARD), con el agente mini-swe-agent v3.1.0
