# mradermacher/Qwen3.5-9B-Muse-Distilled-i1-GGUF

## Resumen
Qwen3.5-9B-Muse-Distilled-i1-GGUF es un conjunto de cuantizaciones GGUF de tipo i1 (con cantidades ponderadas mediante fichero imatrix) del modelo nphearum/Qwen3.5-9B-Muse-Distilled, publicado por mradermacher. El modelo base es una destilación de la familia Qwen3.5 de 9B, con 8.953.803.264 parámetros según los metadatos del Hub, orientada a razonamiento, código, uso de herramientas y comportamiento de agente. El dataset declarado en la model card es nphearum/muse-coding-agent-traces.

El artefacto que se publica aquí no es un entrenamiento nuevo, sino un paquete de pesos cuantizados con 30 variantes que van de 3,0 GB (i1-IQ1_S) a 7,5 GB (i1-Q6_K), más un fichero imatrix de 0,1 GB. La etiqueta "i1" indica que las matrices de cuantización se generaron con importancias ponderadas, el método de imatrix, lo que mejora la fidelidad frente a cuantizaciones estáticas del mismo tamaño. El repo ocupa 112,0 GB en total por la suma de todas las variantes; cada descarga individual es mucho más pequeña.

Es relevante ahora porque permite ejecutar un modelo de 9B orientado a agentes y código en hardware de consumo con llama.cpp u Ollama, admitiendo decodificación compatible con endpoints el día del lanzamiento (2026-12-29). El modelo base es de tipo visión, pero los ficheros mmproj no se publican en este repositorio, sino en el repositorio hermano de cuantizaciones estáticas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 (8,95 B) segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IMATRIX, i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (ingle; declarado en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien hay cuantizaciones estaticas en repositorio hermano) |
| Tamano de cada cuantizacion | 3,0 GB a 7,5 GB segun variante |
| Modelo base | nphearum/Qwen3.5-9B-Muse-Distilled |
| Tipo de modelo | capable de vision en el modelo base (mmproj fuera de este repo) |
| Descargas / likes | 4.624 / 2 |
| Fecha de publicacion | 2026-12-29 |

## Arquitectura y entrenamiento
No se dispone de información detallada sobre la arquitectura interna del modelo base más allá de pertenecer a la familia Qwen3.5, con un recuento total de 8,95 B de parámetros y sin indicación de arquitectura MoE. La model card del modelo base no especifica número de capas, dimensionalidad del hidden state, tipo de atención (full, linear o híbrida) ni la ventana de contexto.

En cuanto al entrenamiento, la información disponible indica únicamente que se trata de un modelo destilado, con el dataset nphearum/muse-coding-agent-traces como conjunto de trazas de agente y código, y etiquetas que declaran capacidades de razonamiento, código, agente y uso de herramientas. No se documentan número de tokens de entrenamiento, composición del corpus, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. Tampoco hay especificación de procedimientos de destilación (profesor, método, filtrado de trazas). La innovación técnica concreta de este repositorio es externa al modelo: su cuantización mediante imatrix ponderado (carpeta i1) en lugar de cuantización estática.

## Capacidades
- Generación de texto conversacional de varios turnos (pipeline declarado como conversational en la información de tags).
- Razonamiento de múltiples pasos y trazas de agente, según las etiquetas de la model card.
- Generación y edición de código, con entrenamiento derivado de trazas de un agente de programación (nphearum/muse-coding-agent-traces).
- Uso de herramientas y llamadas a funciones (tool calling / function calling).
- Ejecución de flujos de agente, incluyendo razonamiento encadenado y reutilización de resultados intermedios.
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible), lo que facilita el despliegue como API.
- Posibilidad de visión en el modelo base (la model card indica "This is a vision model"), pero los ficheros mmproj correspondientes no están en este repositorio, sino en el repositorio de cuantizaciones estáticas.
- No se documenta capacidad multilingüe: el idioma declarado es únicamente inglés.

## Casos de uso
- Asistentes de programación integrados en el IDE o en la terminal: la destilación proviene de trazas de un agente de código, de modo que el modelo está alineado con tareas de edición de ficheros, parcheo y consulta de repositorios; la cuantización i1-Q4_K_M de 5,8 GB permite ejecutarlo localmente en un portátil con GPU discreta.
- Pipelines de CI/CD con agents: la combinación de tool calling y comportamiento de agente permite al modelo invocar compiladores, lanzadores de tests o utilitarios de formato dentro de un flujo automatizado, reduciendo la necesidad de un servicio externo.
- Atención al cliente automatizada con contexto conversacional: aunque la ventana de contexto no está documentada, el tag de pipeline conversational y la licencia Apache-2.0 permiten usar el modelo en producción en una API propia; la modalidad Q4_K_M o Q5_K_M da un equilibrio razonable entre fidelidad y latencia.
- Análisis de imágenes delante de código (por ejemplo, capturas de errores de compilación) si se añade el fichero mmproj del repo hermano de cuantizaciones estáticas, manteniendo el resto del pipeline en GGUF.
- Automatización de tareas repetitivas de refactorización en un monorepo: el modelo puede encadenar lecturas de ficheros, propuestas de parche y ejecuciones de tool, con el coste reducido al no depender de un LLM remoto.
- Despliegue en entornos con requisitos de privacidad o sin salida a internet: el GGUF permite inferencia completamente local con llama.cpp u Ollama, incluidos equipos sin GPU mediante ejecución en CPU con las variantes IQ3 y Q4.
- Prototipado rápido de agentes en investigación: la variedad de cuantizaciones (desde 3,0 GB hasta 7,5 GB) permite estudiar el impacto de la precisión de cuantización en tareas de razonamiento y código sin cambiar de arquitectura base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente el tamaño del fichero GGUF más la caché KV. La variante i1-IQ1_S (3,0 GB) puede caber en procesador con 4 GB de RAM; la i1-Q4_K_M (5,8 GB) requiere unos 6-7 GB de memoria si se despliega con ventana de contexto moderada; la i1-Q6_K (7,5 GB) requiere del orden de 8-9 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más para Q4_K_M (RTX 3060 8 GB, RTX 4060 8 GB, RTX 4070); 6 GB es limitado para Q4_K_S de 5,5 GB (RTX 2060 6 GB, GTX 1660 Ti). Con 12-16 GB (RTX 3080, RTX 4080, RTX 4090) se pueden usar Q5_K_M o Q6_K con contextos más largos. Para despliegues en servidor con concurrencia, A100 40 GB, H100 80 GB o L40S ofrecen margen de sobra, aunque un modelo de 9B está muy sobredimensionado para esos aceleradores en una sola instancia.
- Cabe en GPU de consumo: sí, con las variantes desde i1-IQ1 hasta i1-Q5_K_M en tarjetas de 6-8 GB; las variantes Q6_K e IQ6 no caben en GPUs de 8 GB.
- Opciones de despliegue: llama.cpp (soporte nativo de GGUF i1), Ollama (con modelo importado), text-generation-webui, LM Studio, y servidores GenAI compatibles con GGUF. No se documenta compatibilidad con vLLM, TGI o TensorRT-LLM en este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

| Aspecto | Qwen3.5-9B-Muse-Distilled-i1-GGUF | Cuantizaciones estáticas (Qwen3.5-9B-Muse-Distilled-GGUF) | Otros modelos de la misma categoria |
|---|---|---|---|
| Parametros | ~8,95 B | ~8,95 B | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Licencia | Apache-2.0 | Apache-2.0 (heredada del base) | no disponible |
| Formato | GGUF i1 con imatrix | GGUF estaticas | no disponible |
| Capacidades | Razonamiento, codigo, agente, tool calling | Las mismas | no disponible |
| Vision | mmproj no incluido en este repo | mmproj incluido | no disponible |
| Rendimiento | Sin datos publicados | Sin datos publicados | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la model card; al tratarse de un modelo destilado de trazas de código, cabe esperar sesgos hacia dominios de programación y terminología técnica.
- Riesgo de alucinación: es un modelo de 9 B cuantizado; las cuantizaciones IQ1, IQ2 y Q2_K pueden degradar notablemente la coherencia y aumentar la tasa de alucinación, como advierte el propio autor ("for the desperate", "very low quality"). Para producción, utilizar IQ4_XS, Q4_K_M o superiores.
- Limitaciones de idioma: el único idioma declarado es el inglés; no hay evidencia de calidad multilingüe y el comportamiento en castellano puede ser deficiente.
- Limitaciones de contexto: el tamaño de la ventana de contexto no está especificado; conviene verificar con el repositorio del modelo base antes de asumir ventanas largas.
- Cuantización: las etiquetas i1 implican que las métricas de calidad pueden diferir ligeramente de las cuantizaciones estándar; el autor recomienda preferentemente IQ4_XS sobre IQ4_NL y IQ3_S sobre Q3_K.
- Licencia: Apache-2.0 permite uso comercial, aunque conviene revisar la licencia del modelo base y del dataset de entrenamiento (nphearum/muse-coding-agent-traces) para descartar restricciones adicionales.
- Visión: si se necesita usar el modelo con imágenes, hay que descargar los ficheros mmproj del repositorio hermano de cuantizaciones estáticas; el repositorio actual no los incluye.
- Compatibilidad: no se ha verificado el soporte en vLLM, TGI ni TensorRT-LLM; el uso recomendado es con llama.cpp o derivados como Ollama y LM Studio.
- Repositorio: el tamaño total de 112,0 GB corresponde al conjunto de todas las cuantizaciones; descargar únicamente la variante deseada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.5-9B-Muse-Distilled-i1-GGUF
- Modelo base: https://huggingface.co/nphearum/Qwen3.5-9B-Muse-Distilled
- Dataset de entrenamiento: https://huggingface.co/datasets/nphearum/muse-coding-agent-traces
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Qwen3.5-9B-Muse-Distilled-GGUF
- Pagina de resumen con tabla de descargas: https://hf.tst.eu/model#Qwen3.5-9B-Muse-Distilled-i1-GGUF
- README de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
