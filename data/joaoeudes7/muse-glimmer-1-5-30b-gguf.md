# joaoeudes7/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es la conversión a formato GGUF del modelo base meta-models/Muse-Glimmer-1.5-30B, realizada por el usuario joaoeudes7 mediante la herramienta BYOGGUF y llama.cpp (build 12366, commit 31953bcf7). Se trata de un repositorio de cuantizaciones, no de un modelo entrenado desde cero: el autor no aporta información sobre arquitectura, datos de entrenamiento ni capacidades más allá de los metadatos heredados del modelo original.

El paquete ofrece tres niveles de cuantización (Q4_K_M, IQ3_M y Q2_K) pensados para ejecutar un modelo de aproximadamente 27.850 millones de parámetros en hardware con memoria limitada usando llama.cpp y servidores compatibles con la API de OpenAI. Su relevancia práctica es la reducción del peso en disco de unos 55,7 GB en F16 (implícito en los 27.854.794.240 parámetros) a entre 9,95 GB y 15,77 GB, lo que permite desplegarlo en GPU de consumo o en servidores modestos.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del repositorio; los detalles del modelo original deben consultarse en la model card de meta-models/Muse-Glimmer-1.5-30B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base meta-models/Muse-Glimmer-1.5-30B) |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (15,77 GB), IQ3_M (11,94 GB), Q2_K (9,95 GB); conversión previa a F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp 1.0.0-dev, build 12366, commit 31953bcf7) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo original en la información disponible. Los metadatos indican únicamente que el modelo base es meta-models/Muse-Glimmer-1.5-30B y que la relación es "quantized". El repositorio no documenta si se trata de un transformer denso, un MoE u otra variante, ni el número de capas, cabezas de atención o dimensión del estado oculto.

Respecto al proceso de cuantización, la model card indica que los pesos originales en safetensors se convirtieron a F16 y después se cuantizaron con llama.cpp en el Space BYOGGUF (juiceb0xc0de/BYOGGUF). No hay información sobre datos de entrenamiento, número de tokens, composición del dataset, RLHF, DPO ni innovaciones técnicas del modelo base. Tampoco se documenta si el modelo usa etiquetas think o modos de razonamiento extendido.

## Capacidades

- Generación de texto conversacional: el tag "conversational" del Hub indica que el modelo está orientado a diálogo, aunque no se detallan capacidades concretas.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que puede servirse mediante APIs compatibles con el formato de OpenAI.
- Ejecución en llama.cpp: los ficheros GGUF están pensados para llama-server y otros clientes de llama.cpp.
- Razonamiento, código, matemáticas, visión, tool calling, agentes y capacidades multilingües: no disponible; no se documentan en la información proporcionada.

## Casos de uso

- Despliegue local en estación de trabajo: usar la cuantización Q4_K_M (15,77 GB) con llama-server para disponer de un modelo de ~27,9B parámetros en una GPU de 24 GB (por ejemplo, RTX 4090) sin depender de servicios en la nube.
- Servidor de chat interno con API compatible con OpenAI: lanzar `llama-server -hf joaoeudes7/Muse-Glimmer-1.5-30B-GGUF:Q4_K_M` y conectar aplicaciones cliente mediante el endpoint HTTP, aprovechando el tag endpoints_compatible.
- Prototipado en equipos con poca VRAM: emplear IQ3_M (11,94 GB) o Q2_K (9,95 GB) para validar flujos conversacionales en GPU de 12-16 GB antes de decidir una cuantización mayor.
- Evaluación comparativa de cuantizaciones: cargar las tres variantes y medir perplejidad, latencia y calidad de respuesta para elegir el equilibrio entre tamaño y fidelidad al modelo original.
- Integración en pipelines de CI para pruebas de regresión de prompts: usar Q2_K en runners con memoria limitada y reservar Q4_K_M para las pruebas de aceptación.
- Experimentación en el Space BYOGGUF: pegar el identificador del repositorio en el Space para chatear con el modelo en un entorno alojado (la model card menciona hardware Blackwell).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero más el espacio de contexto y KV cache. Q4_K_M ~15,8 GB, IQ3_M ~11,9 GB, Q2_K ~10,0 GB como mínimo; con contexto largo la VRAM necesaria aumenta.
- GPU recomendadas: no documentadas por el autor. Por tamaño de pesos, Q4_K_M encaja en GPU de 24 GB (RTX 4090, A10G, L4 de 24 GB); IQ3_M y Q2_K encajan en GPU de 12-16 GB.
- GPU de consumo: sí, cabe en RTX 4090 (Q4_K_M) y en RTX 4080/4070 Ti Super de 16 GB con IQ3_M o Q2_K, siempre que se deje margen para el contexto.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), clientes compatibles con GGUF y el Space BYOGGUF. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables ni datos de rendimiento del modelo base.

## Limitaciones y advertencias

- La cuantización Q2_K e IQ3_M degrada la calidad respecto a los pesos originales; Q2_K en particular es agresiva para un modelo de ~27,9B parámetros.
- No hay información sobre sesgos, riesgo de alucinación ni idiomas soportados; deben consultarse en la model card del modelo base.
- La licencia Apache 2.0 figura en los metadatos del repositorio, pero la model card remite a la licencia del modelo original; conviene verificar que ambas coinciden antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (19 de diciembre de 2026): es una conversión reciente y sin validación comunitaria.
- No se documenta la longitud de contexto soportada; configurar contextos largos puede fallar o degradar la calidad si el modelo base no los admite.
- Al ser una conversión de terceros, no hay garantía de que los pesos cuantizados sean fieles al modelo original; se recomienda validar con prompts de referencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/joaoeudes7/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Space BYOGGUF: https://huggingface.co/spaces/juiceb0xc0de/BYOGGUF
- Fichero Q4_K_M: https://huggingface.co/joaoeudes7/Muse-Glimmer-1.5-30B-GGUF/blob/main/Muse-Glimmer-1.5-30B-Q4_K_M.gguf
- Fichero IQ3_M: https://huggingface.co/joaoeudes7/Muse-Glimmer-1.5-30B-GGUF/blob/main/Muse-Glimmer-1.5-30B-IQ3_M.gguf
- Fichero Q2_K: https://huggingface.co/joaoeudes7/Muse-Glimmer-1.5-30B-GGUF/blob/main/Muse-Glimmer-1.5-30B-Q2_K.gguf
