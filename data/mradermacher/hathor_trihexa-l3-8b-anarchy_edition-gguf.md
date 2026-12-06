# mradermacher/Hathor_Trihexa-L3-8B-Anarchy_Edition-GGUF

## Resumen

Hathor_Trihexa-L3-8B-Anarchy_Edition-GGUF es una recopilación de cuantizaciones estáticas en formato GGUF del modelo Nitral-Archive/Hathor_Trihexa-L3-8B-Anarchy_Edition, un fine-tune de 8.030.261.248 parámetros construido sobre la familia Llama 3 (la nomenclatura "L3" en el nombre así lo indica). El trabajo de cuantización lo firma mradermacher, un publicador habitual de quants GGUF para la comunidad de inferencia local, que ofrece el modelo en múltiples niveles de precisión desde Q2_K hasta f16.

El modelo base es un fine-tune de carácter conversacional orientado al inglés, presumiblemente con ajustes de alineación o estilo que el autor original etiqueta como "Anarchy Edition". La ficha del repositorio no incluye información sobre el dataset de entrenamiento, el proceso de alineación ni los benchmarks obtenidos, por lo que la evaluación técnica debe apoyarse en las características heredadas de la arquitectura Llama 3 subyacente.

La relevancia de esta publicación es práctica: permite ejecutar un modelo de 8B en hardware de consumo mediante llama.cpp u otros runners compatibles con GGUF, con opciones de cuantización que van de 3,3 GB (Q2_K) a 16,2 GB (f16). El repositorio acumula 208 descargas y no tiene likes, lo que sugiere un uso minoritario dentro del ecosistema de modelos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3, inferida del nombre "L3") |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de lo que se deduce del nombre del modelo base: se trata de un transformer decoder-only de la familia Llama 3 con aproximadamente 8.000 millones de parámetros, el tamaño estándar de la variante 8B de dicha familia. No se especifican el número de capas, la dimensión del modelo, el número de cabezas de atención ni la longitud de contexto nativa.

Tampoco se documentan los datos de entrenamiento del fine-tune: no hay información sobre el número de tokens utilizados, la composición del dataset, si hubo RLHF, DPO u otra técnica de alineación, ni qué diferencia concretamente a esta "Anarchy Edition" respecto al modelo base Llama 3 original. El repositorio de mradermacher es exclusivamente una colección de cuantizaciones estáticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) del modelo de Nitral-Archive, sin aportar detalles adicionales sobre el proceso de entrenamiento. Existe una versión con cuantizaciones ponderadas/imatrix en un repositorio separado del mismo autor.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta "conversational" del repositorio.
- Compatible con endpoints de inferencia (tag endpoints_compatible), lo que facilita su despliegue en servicios tipo TGI o similares.
- Ejecutable en llama.cpp y runners compatibles con GGUF, incluyendo Ollama y LM Studio.
- Capacidades de razonamiento, código o matemáticas: no disponibles de forma documentada; se heredan las del modelo base Llama 3 8B, pero no hay confirmación específica en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación.
- Capacidades multilingües: únicamente inglés declarado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Inferencia local en equipos de consumo: con la cuantización Q4_K_M (5,0 GB) el modelo cabe en GPUs con 8 GB de VRAM o en CPU con 8-16 GB de RAM, lo que permite desplegar un asistente conversacional en un portátil sin conexión a internet.
- Prototipado rápido de aplicaciones de chat: al estar en formato GGUF y ser compatible con llama.cpp y Ollama, se puede levantar un servidor de chat en minutos para validar flujos de conversación antes de invertir en infraestructura mayor.
- Evaluación comparativa de fine-tunes: al existir la versión imatrix y la estática, un investigador puede comparar la calidad de ambas cuantizaciones sobre el mismo modelo base y medir el impacto en perplejidad.
- Despliegue en entornos con recursos limitados: la variante Q2_K (3,3 GB) permite ejecutar el modelo en dispositivos con poca memoria, útil para pruebas de concepto en hardware embebido o contenedores con límites estrictos de RAM.
- Generación de texto en pipelines offline: para tareas de resumen, reescritura o generación de borradores en inglés donde no se requiere conexión a APIs externas y se prioriza la privacidad de los datos.
- Servicio de inferencia autoalojado: gracias a la etiqueta endpoints_compatible, se puede integrar en un endpoint HTTP propio y consumirlo desde aplicaciones internas sin depender de proveedores cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~3,3 GB; Q4_K_M ~5,0 GB; Q5_K_M ~5,8 GB; Q6_K ~6,7 GB; Q8_0 ~8,6 GB; f16 ~16,2 GB (más overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB para cuantizaciones altas; A100 o H100 solo si se busca throughput elevado con f16 y lotes grandes.
- Cabe en GPU de consumo: sí, desde una GTX 1660 6 GB con Q2_K/Q3_K hasta una RTX 4090 con Q8_0 o f16.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base (safetensors) es compatible con transformers, vLLM y TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hathor_Trihexa-L3-8B-Anarchy_Edition (este) | 8,03B | no disponible | no disponible | GGUF | Fine-tune conversacional en inglés |
| Llama 3 8B (Meta) | 8,03B | 8.192 tokens (estándar de la familia) | Llama 3 Community License | safetensors, GGUF | Modelo base de referencia |
| Mistral 7B | 7,24B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Alternativa open source con licencia permisiva |
| Qwen2.5 7B | 7,62B | 32.768 tokens (128K en variantes) | Apache 2.0 (mayoría de variantes) | safetensors, GGUF | Multilingüe, buen rendimiento en código |

La comparación con Llama 3 8B es la más directa porque este modelo deriva de ella; Mistral 7B y Qwen2.5 7B se incluyen como alternativas de tamaño similar con licencias más explícitas. No se dispone de datos de rendimiento del fine-tune para comparar calidad.

## Limitaciones y advertencias

- La licencia no está declarada en el repositorio, lo que impide confirmar si se permite uso comercial; hay que remitirse al modelo base Nitral-Archive/Hathor_Trihexa-L3-8B-Anarchy_Edition y, en última instancia, a la licencia de Llama 3 de Meta.
- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- No hay información sobre sesgos, datos de entrenamiento ni procesos de alineación, por lo que el riesgo de sesgos heredados del corpus original es desconocido.
- Riesgo de alucinación inherente a los modelos de 8B, especialmente en tareas de conocimiento factual y razonamiento largo.
- La longitud de contexto no está documentada; asumir la de Llama 3 8B (8.192 tokens) es una suposición razonable pero no confirmada.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan la calidad de forma notable; para producción se recomienda Q4_K_M o superior.
- El repositorio tiene 0 likes y 208 descargas, lo que indica poca validación por parte de la comunidad; conviene evaluar el modelo en el caso de uso concreto antes de adoptarlo.
- No se han publicado benchmarks que respalden las capacidades del fine-tune.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Hathor_Trihexa-L3-8B-Anarchy_Edition-GGUF
- Modelo base: https://huggingface.co/Nitral-Archive/Hathor_Trihexa-L3-8B-Anarchy_Edition
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Hathor_Trihexa-L3-8B-Anarchy_Edition-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Hathor_Trihexa-L3-8B-Anarchy_Edition-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
