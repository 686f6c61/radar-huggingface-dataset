# mradermacher/sabi-noema-1.5-i1-GGUF

## Resumen

`sabi-noema-1.5-i1-GGUF` es una colección de cuantizaciones GGUF, generadas con calibración imatrix, del modelo base `sabicap/sabi-noema-1.5`, un modelo de lenguaje de aproximadamente 26.900 millones de parámetros (26,9 B) orientado a uso conversacional, agentes, programación y uso de herramientas. La cuantización la realiza el usuario mradermacher, un conocido empaquetador de pesos GGUF para el ecosistema llama.cpp, y se publica bajo licencia Apache 2.0.

El modelo base emplea una arquitectura de atención híbrida (etiqueta `hybrid-attention`) y una técnica denominada `loopres` (loop residual), según las etiquetas de la model card. El repositorio incluye cuantizaciones de 2 a 4 bits (Q2_K, IQ3_XXS, IQ3_M, Q3_K_M y Q4_K_S), lo que permite desplegar un modelo de 26,9 B en GPUs de consumo con 16-24 GB de VRAM, algo inviable con los pesos en precisión completa.

Su relevancia radica en que ofrece una vía práctica de ejecución local de un modelo de tamaño medio-grande con capacidades de agente y tool calling, empaquetado en un formato compatible con llama.cpp, Ollama y servidores GGUF, y con el archivo imatrix incluido para que otros usuarios puedan generar sus propias cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (hybrid-attention) y loopres (loop residual); detalles exactos no disponibles |
| Parametros totales | 26.895.998.464 (≈26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K (11,2 GB), i1-IQ3_XXS (11,6 GB), i1-IQ3_M (12,9 GB), i1-Q3_K_M (13,6 GB), i1-Q4_K_S (15,7 GB); archivo imatrix (0,1 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones imatrix); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no describe la arquitectura en detalle: únicamente incluye las etiquetas `hybrid-attention` y `loopres`, que apuntan a un transformer con mecanismos de atención híbridos (combinación de atención completa y atención lineal o local, presumiblemente) y a una variante de conexiones residuales en bucle. No se dispone de información sobre el número de capas, dimensiones de los estados ocultos, cabezas de atención ni vocabulario.

Tampoco se proporcionan datos sobre el entrenamiento: número de tokens, composición del dataset, uso de RLHF, DPO u otras etapas de alineación. Los metadatos de la model card indican únicamente que el modelo está orientado a tareas agénticas, programación, uso de herramientas y conversación, lo que sugiere un ajuste específico para esos dominios, pero sin cifras verificables. Las cuantizaciones de este repositorio se han generado con calibración imatrix (weighted/imatrix quants), lo que mejora la calidad respecto a cuantizaciones estáticas a igualdad de tamaño.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y resolución de tareas de programación (etiqueta `coding`).
- Uso de herramientas y function calling (etiquetas `tool-use` y `agentic`).
- Ejecución de flujos agénticos y razonamiento multi-paso, según las etiquetas del modelo.
- Capacidades de visión: la model card del cuantizador indica que el modelo base es un modelo de visión y que los archivos mmproj, si existen, están en el repositorio estático `mradermacher/sabi-noema-1.5-GGUF`. No se detallan las capacidades visuales concretas.
- Multilingüismo: limitado al inglés según el campo `language`.

## Casos de uso

- Asistentes de programación en local: el modelo puede integrarse en IDEs o CLIs mediante llama.cpp para autocompletado, explicación de código y generación de parches, aprovechando sus etiquetas de `coding` y `tool-use` sin enviar código a servicios externos.
- Agentes autónomos con llamadas a herramientas: su soporte de function calling permite construir agentes que consulten APIs, ejecuten comandos o consulten bases de datos en flujos multi-paso.
- Atención al cliente automatizada en inglés: con 26,9 B de parámetros y cuantización Q4_K_S (15,7 GB), puede gestionar conversaciones multi-turno en una única GPU de 24 GB, manteniendo calidad superior a modelos de 7-8 B.
- Análisis de documentos e imágenes en local: si se acompaña del archivo mmproj del repositorio estático, puede procesar entradas visuales junto con texto para tareas de extracción o descripción, sin depender de la nube.
- Automatización de pipelines de CI/CD: el modelo puede revisar diffs, sugerir correcciones o generar tests mediante integración con servidores GGUF compatibles con la API de OpenAI.
- Prototipado de investigación en entornos sin conexión: el archivo imatrix permite generar cuantizaciones a medida (por ejemplo, IQ2_M o Q5_K_M) para ajustar el equilibrio calidad/memoria según el hardware disponible.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantización i1-Q3_K_M (13,6 GB) cabe en GPUs de 16 GB, permitiendo ejecutar un modelo de 26,9 B en equipos de gama alta de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto): aproximadamente 12-14 GB para i1-Q2_K e i1-IQ3_XXS, 14-15 GB para i1-IQ3_M, 15-16 GB para i1-Q3_K_M y 17-18 GB para i1-Q4_K_S, asumiendo ventanas de contexto moderadas.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q4_K_S con contexto amplio; GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) para Q3_K_M o inferiores; A100/H100 solo si se necesita contexto muy largo o mayor throughput.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB o más con cuantizaciones de 2-3 bits, y en GPUs de 24 GB con Q4_K_S.
- Opciones de despliegue: llama.cpp, Ollama, servidores GGUF compatibles con la API de OpenAI (el tag `endpoints_compatible` sugiere compatibilidad con endpoints estándar), y transformers para el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base que permitan una comparación rigurosa con alternativas de la misma categoría. Como referencia estructural, el modelo se sitúa en la franja de 26-27 B de parámetros, comparable en tamaño a modelos como Gemma 2 27B o Qwen2.5 32B, pero no hay información verificable sobre contexto, rendimiento o calidad para establecer una comparativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad GGUF |
|---|---|---|---|---|
| sabi-noema-1.5 (este) | ≈26,9 B | no disponible | Apache 2.0 | sí (este repo) |
| Alternativas de ~27-32 B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés; su rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos: no se documentan sesgos conocidos, pero al no haber información sobre el dataset de entrenamiento no es posible evaluarlos.
- Alucinación: riesgo no cuantificado; al tratarse de un modelo de 26,9 B sin benchmarks publicados, conviene validar sus salidas en tareas críticas.
- Licencia: Apache 2.0 permite uso comercial, pero deben cumplirse las obligaciones de atribución y aviso de cambios.
- Cuantizaciones de baja precisión: las variantes Q2_K e IQ3_XXS (11,2-11,6 GB) degradan la calidad; la propia model card recomienda IQ3_XXS sobre Q2_K y IQ3_S sobre Q3_K_M.
- Visión: los archivos mmproj no están en este repositorio; para uso multimodal hay que descargarlos del repositorio estático `mradermacher/sabi-noema-1.5-GGUF`.
- Contexto: se desconoce la longitud máxima de contexto, lo que impide planificar cargas de trabajo con documentos largos sin pruebas previas.
- Madurez: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia comunitaria de su robustez en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/sabi-noema-1.5-i1-GGUF
- Modelo base: https://huggingface.co/sabicap/sabi-noema-1.5
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/sabi-noema-1.5-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#sabi-noema-1.5-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
