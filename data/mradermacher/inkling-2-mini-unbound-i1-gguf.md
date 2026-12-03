# mradermacher/Inkling-2-Mini-Unbound-i1-GGUF

## Resumen

Inkling-2-Mini-Unbound-i1-GGUF es la colección de cuantizaciones GGUF, generadas con imatrix (importancia ponderada), del modelo LUCASLATRICU/Inkling-2-Mini-Unbound, un fine-tune de tipo "abliterated" (eliminación de rechazos) sobre una base de arquitectura MoE. El trabajo de cuantización lo firma mradermacher, un publicador habitual de versiones GGUF para llama.cpp, y se distribuye bajo licencia Apache 2.0. El modelo cuenta con 26.070 millones de parámetros totales según los pesos en safetensors, lo que lo sitúa en la gama de 26B, con un tamaño de repositorio de 311,6 GB que refleja la suma de todas las variantes de cuantización disponibles.

El propósito del modelo es ofrecer una variante conversacional sin mecanismos de rechazo, orientada a generación de texto y, según la model card, también a visión (se mencionan ficheros mmproj en el repositorio estático). Está pensado para desarrolladores que quieran desplegar localmente un modelo de tamaño medio con cuantizaciones que van desde 8,7 GB (IQ1_S) hasta 23,6 GB (Q6_K), cubriendo desde GPUs de consumo hasta estaciones de trabajo con varias GPUs.

La relevancia actual radica en la disponibilidad de cuantizaciones i1 (imatrix) que, según las notas del autor, suelen superar a las cuantizaciones estáticas de tamaño similar, permitiendo ejecutar un modelo de 26B en hardware asequible con llama.cpp u Ollama. No obstante, la información pública es limitada: no hay pipeline declarado, no se especifican datos de entrenamiento ni benchmarks, y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), según etiqueta "moe"; detalles de capas y atención no disponibles |
| Parametros totales | 26.070.385.152 (~26B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (formato i1/imatrix) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base es de arquitectura MoE (etiqueta "moe" en la model card) y que se trata de un fine-tune "abliterated" o "refusal-removed", es decir, un ajuste orientado a eliminar las respuestas de rechazo del modelo original. No se especifican el número de expertos, el número de parámetros activos por token, la longitud de contexto nativa ni la composición del dataset de entrenamiento. Tampoco se documenta si hubo RLHF, DPO u otra fase de alineamiento posterior.

En cuanto a la innovación técnica destacable, el valor añadido de este repositorio concreto es la cuantización con imatrix (importancia ponderada), que asigna precisión de forma no uniforme según la relevancia de cada tensor, mejorando la perplejidad frente a cuantizaciones estáticas del mismo tamaño. El autor incluye una tabla comparativa de tipos de cuantización y enlaces a análisis externos sobre la relación calidad/tamaño. No se dispone de información sobre decodificación especulativa, atención lineal ni otras optimizaciones internas del modelo.

## Capacidades

- Generación de texto conversacional en inglés, con modo multi-turno.
- Razonamiento y respuesta a instrucciones, al ser un fine-tune conversacional.
- Capacidades de visión: la model card indica que es un "vision model" y que los ficheros mmproj, si existen, están en el repositorio estático.
- Sin mecanismos de rechazo: el ajuste "abliterated" elimina las respuestas de negativa típicas, lo que permite generar contenido que el modelo base rechazaría.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en estación de trabajo: con la cuantización Q4_K_M (17,6 GB) el modelo cabe en una GPU de 24 GB (RTX 4090) o en dos GPUs de 12 GB, permitiendo inferencia offline sin depender de APIs externas.
- Generación creativa sin restricciones: el ajuste abliterated lo hace adecuado para escritura de ficción, guiones o role-play donde el modelo base aplicaría filtros de rechazo.
- Prototipado de asistentes conversacionales: al ser un fine-tune conversacional en inglés, sirve para construir chatbots de dominio general con llama.cpp u Ollama antes de pasar a producción.
- Investigación sobre alineamiento y seguridad: permite estudiar el comportamiento de un modelo sin rechazos y comparar sus respuestas con las del modelo base alineado.
- Procesamiento de imágenes en local: si se dispone de los ficheros mmproj del repositorio estático, se puede usar para tareas de descripción de imágenes o VQA en inglés.
- Evaluación de cuantizaciones: la disponibilidad de 23 variantes i1 permite a investigadores medir el impacto de la cuantización en la calidad (perplejidad, coherencia) sobre un mismo modelo.
- Experimentación con arquitecturas MoE: útil para estudiar el comportamiento de modelos de mezcla de expertos de ~26B en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~9 GB con IQ1_M (calidad muy degradada) hasta ~24 GB con Q6_K; la opción recomendada Q4_K_M ocupa 17,6 GB y Q5_K_M 20,0 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M/Q5_K_M; A100 40 GB o H100 para cuantizaciones altas y contexto largo; configuraciones multi-GPU para Q6_K si se quiere margen de contexto.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con Q4_K_M o Q5_K_M; en GPUs de 12-16 GB solo con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; los ficheros son multi-parte y requieren concatenación previa según las instrucciones de TheBloke referenciadas en la model card.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound (este) | 26B (MoE) | no disponible | Apache 2.0 | GGUF / safetensors | Fine-tune abliterated, solo inglés, con visión |
| Modelo base LUCASLATRICU/Inkling-2-Mini-Unbound | 26B (MoE) | no disponible | Apache 2.0 | safetensors | Versión sin cuantizar del mismo fine-tune |
| Alternativas de ~26B abliterated | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- El ajuste "abliterated" elimina los rechazos de seguridad, por lo que puede generar contenido dañino, ofensivo o ilegal sin filtros; no es apto para aplicaciones orientadas al público sin moderación adicional.
- Riesgo elevado de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks que permitan estimar su fiabilidad.
- Idioma limitado al inglés: no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Las cuantizaciones de baja precisión (IQ1, IQ2, Q2_K_S) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- No se especifican la longitud de contexto ni los parámetros activos, lo que dificulta planificar el uso en producción con contextos largos.
- Aunque la licencia es Apache 2.0, el modelo base podría arrastrar obligaciones adicionales no documentadas; conviene revisar la licencia del modelo original antes de uso comercial.
- El repositorio ocupa 311,6 GB en total; descargar todas las variantes no es práctico, hay que seleccionar una cuantización concreta.
- No hay información sobre tool calling ni soporte de agentes, por lo que no se recomienda para pipelines que dependan de function calling sin validación previa.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/Inkling-2-Mini-Unbound-i1-GGUF
- Modelo base: https://huggingface.co/LUCASLATRICU/Inkling-2-Mini-Unbound
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Inkling-2-Mini-Unbound-GGUF
- Página de descarga del autor: https://hf.tst.eu/model#Inkling-2-Mini-Unbound-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
