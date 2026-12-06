# mradermacher/Experiment26Yamshadow_Strangemerges_32Yam-GGUF

## Resumen

Experiment26Yamshadow_Strangemerges_32Yam es un modelo de lenguaje de 7.241.732.096 parametros (~7.240 millones) publicado por MaziyarPanahi y cuantizado a formato GGUF por mradermacher. Se trata de un merge de modelos (tag `merge` en Hugging Face) orientado a generacion de texto en ingles, construido sobre arquitectura transformer con pesos en safetensors como formato original. La version aqui descrita es la distribucion GGUF estatica generada por mradermacher, pensada para inferencia local eficiente con llama.cpp y derivados.

El modelo resulta relevante por su disponibilidad en un rango amplio de cuantizaciones (desde Q2_K de 2,8 GB hasta f16 de 14,6 GB), lo que permite desplegarlo en hardware muy diverso, desde GPUs de consumo con 4-6 GB de VRAM hasta configuraciones de servidor. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales, y el tag `endpoints_compatible` indica compatibilidad con la infraestructura de inference endpoints de Hugging Face.

No obstante, la informacion publica es escasa: no se detallan datos de entrenamiento, composicion del dataset, longitud de contexto ni resultados de benchmarks. El modelo base es MaziyarPanahi/Experiment26Yamshadow_Strangemerges_32Yam, y esta distribucion se limita a la conversion y cuantizacion de dichos pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (merge de modelos; detalles no disponibles) |
| Parametros totales | 7.241.732.096 (~7,24 B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (distribucion); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna mas alla de tratarse de un transformer de aproximadamente 7.240 millones de parametros. El tag `merge` indica que el modelo base se construyo mediante la fusion de dos o mas modelos, una tecnica habitual para combinar capacidades sin reentrenamiento adicional. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado.

La contribucion de esta ficha (la version de mradermacher) es exclusivamente de cuantizacion: se generan cuantizaciones estaticas en formato GGUF a partir de los pesos originales en safetensors, sin cuantizaciones ponderadas ni imatrix (el propio autor indica que no estan disponibles en el momento de la publicacion). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles: el modelo esta etiquetado unicamente para el idioma `en`, por lo que su uso fiable se limita a ese idioma.
- Compatibilidad con text-generation-inference y con endpoints de Hugging Face (tag `endpoints_compatible`).
- Inferencia local mediante llama.cpp y ecosistema GGUF (Ollama, LM Studio, entre otros).
- Capacidad de razonamiento y codigo: no documentada explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de texto creativo en ingles: el modelo puede emplearse para redaccion de narrativa, articulos o copy en ingles, aprovechando su tamano de ~7 B para producir texto coherente en GPU de consumo con cuantizaciones Q4.
- Prototipado rapido en local: con la cuantizacion Q4_K_M (4,5 GB) cabe en GPUs de 8 GB, lo que permite iterar en cuadernos y scripts sin depender de APIs externas.
- Chatbot de proposito general en ingles: desplegado con llama.cpp u Ollama, sirve como asistente conversacional para entornos de prueba o demos internas donde no se requiere multilingue.
- Fine-tuning ligero o adaptacion: al estar disponible el modelo base en safetensors, se puede partir de el para LoRA/QLoRA en tareas especificas en ingles antes de cuantizar de nuevo.
- Evaluacion comparativa de merges: util para investigadores que quieran medir el comportamiento de merges de ~7 B frente a modelos base equivalentes en tareas de generacion.
- Despliegue en entornos con recursos limitados: la cuantizacion Q2_K (2,8 GB) permite ejecutar el modelo en CPU o GPUs con poca VRAM para tareas de baja exigencia, como clasificacion o generacion de borradores.
- Generacion por lotes en servidor: con Q8_0 (7,8 GB) o f16 (14,6 GB) en GPUs tipo A100 o RTX 4090 se puede procesar gran volumen de texto en ingles con buena fidelidad respecto al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~2,8 GB; Q3_K_S ~3,3 GB; Q4_K_M ~4,5 GB; Q5_K_M ~5,2 GB; Q6_K ~6,0 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090 (24 GB) para cuantizaciones altas o contexto largo; A100/H100 para despliegues concurrentes o f16.
- Cabe en GPU de consumo: si, desde una GTX 1660 6 GB con Q2_K/Q3_K hasta una RTX 4090 con Q8_0 o f16.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (con soporte GGUF), y servidores compatibles con la API de Hugging Face endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Experiment26Yamshadow_Strangemerges_32Yam (este) | ~7,24 B | no disponible | Apache 2.0 | GGUF / safetensors | Merge, solo ingles, sin benchmarks publicos |
| Mistral-7B (referencia de categoria) | ~7,24 B | 8k-32k (segun version) | Apache 2.0 | safetensors / GGUF | Base ampliamente evaluada, multilingue parcial |
| Llama 3.1 8B | ~8 B | 128k | Llama 3.1 Community License | safetensors / GGUF | Multilingue, benchmarks publicos, licencia con restricciones |
| Qwen2.5 7B | ~7,6 B | 32k-128k | Apache 2.0 | safetensors / GGUF | Multilingue, buen rendimiento en codigo y matematicas |

La comparacion se ofrece como referencia de categoria; no hay datos de rendimiento de este modelo que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un merge sin model card detallada, no se han publicado analisis de sesgo.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni evaluaciones de fidelidad publicadas.
- Limitacion de idioma: solo se declara soporte de ingles (`en`); el rendimiento en castellano u otros idiomas no esta garantizado.
- Limitacion de contexto: la longitud de contexto no esta documentada, lo que impide planificar casos de uso con ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero al ser un merge conviene verificar las licencias de los modelos originales fusionados, no detalladas en la informacion.
- Produccion: la ausencia de benchmarks, de datos de entrenamiento y de evaluaciones de seguridad hace recomendable una validacion propia antes de desplegarlo en entornos productivos.
- Cuantizaciones: las versiones Q2_K y Q3 pueden degradar notablemente la calidad; el autor no proporciona cuantizaciones imatrix o ponderadas para este modelo.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/Experiment26Yamshadow_Strangemerges_32Yam-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/Experiment26Yamshadow_Strangemerges_32Yam
- Pagina de overview del autor para este modelo: https://hf.tst.eu/model#Experiment26Yamshadow_Strangemerges_32Yam-GGUF
- Guia de uso de GGUF (README de TheBloke referenciado): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
