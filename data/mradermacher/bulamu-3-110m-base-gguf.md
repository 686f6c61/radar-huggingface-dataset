# mradermacher/BULaMU-3-110M-Base-GGUF

## Resumen

BULaMU-3-110M-Base-GGUF es la distribucion en formato GGUF del modelo base BULaMU-3-110M-Base, un modelo de lenguaje de 109,5 millones de parametros publicado por el usuario mwebazarick y cuantizado por mradermacher. Se trata de un modelo transformer de tipo base (sin ajuste por instrucciones confirmado en la informacion disponible), orientado al idioma ingles y distribuido bajo licencia Apache 2.0.

El modelo es relevante por su tamano reducido, que permite ejecutarlo en hardware muy modesto, incluso en CPU, y por la disponibilidad de cuantizaciones que van desde Q2_K (0,2 GB) hasta f16 (0,3 GB). Es un candidato util para experimentacion, prototipado rapido, tareas de generacion de texto en entornos con recursos limitados y como punto de partida para fine-tuning.

La informacion publicada no incluye detalles sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks, por lo que esta ficha se limita a los datos verificables del repositorio y de los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo transformer, segun la libreria transformers) |
| Parametros totales | 109.529.856 (aproximadamente 110M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) y safetensors en el modelo base |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna, el numero de capas, la dimension de los estados ocultos, el mecanismo de atencion ni la composicion del dataset de entrenamiento. Los metadatos indican que el modelo se distribuye a traves de la libreria transformers y que el modelo base es mwebazarick/BULaMU-3-110M-Base, del cual esta es una conversion a GGUF con cuantizaciones estaticas.

No hay constancia de que se haya aplicado RLHF, DPO u otro tipo de ajuste por preferencias. El sufijo "Base" del nombre sugiere que se trata de un modelo preentrenado sin ajuste por instrucciones, aunque esta afirmacion no se confirma explicitamente en la model card. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles a partir de un prompt.
- Modelo base: no se confirma soporte de instrucciones, chat ni plantillas de conversacion.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun los metadatos.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Experimentacion academica y prototipado: el modelo, con 110M de parametros y cuantizaciones de 0,2 GB, permite probar pipelines de generacion de texto en portatiles o incluso en CPU sin GPU dedicada, lo que lo hace adecuado para docencia e investigacion inicial.
- Fine-tuning como punto de partida: al ser un modelo base pequeno bajo licencia Apache 2.0, puede servir como inicializacion para ajustar tareas especificas de dominio en ingles con recursos de computo reducidos.
- Generacion de texto en dispositivos embebidos o edge: las cuantizaciones Q2_K a Q4_K_M ocupan alrededor de 0,2 GB, lo que permite desplegarlo en dispositivos con memoria limitada mediante llama.cpp u Ollama.
- Pruebas de infraestructura de inferencia: util para validar pipelines de despliegue (vLLM, llama.cpp, TGI) antes de migrar a modelos mayores, gracias a su baja huella de memoria y rapida carga.
- Completado de texto offline: en aplicaciones donde no hay conectividad o se requiere privacidad total, el modelo puede ejecutarse localmente para tareas sencillas de completado en ingles.
- Benchmarking de cuantizaciones: la disponibilidad de doce variantes de cuantizacion permite comparar calidad y velocidad entre Q2_K, Q4_K_M, Q8_0 y f16 en un mismo modelo, algo util para calibrar estrategias de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB para cuantizaciones Q2_K a Q5_K_M; alrededor de 0,3 GB para f16. La memoria real necesaria es algo mayor por el contexto y los buffers de inferencia.
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, integradas con memoria compartida) e incluso en Raspberry Pi.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede cargarse con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una generacion muy rapida en GPU y aceptable en CPU.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| BULaMU-3-110M-Base-GGUF | 110M | No disponible | Apache 2.0 | GGUF |
| GPT-2 (124M) | 124M | 1024 tokens | MIT | safetensors, GGUF |
| SmolLM-135M | 135M | 2048 tokens (segun version) | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-0.5B | 494M | 32K tokens | Apache 2.0 | safetensors, GGUF |

La comparativa de rendimiento no esta disponible porque no se han publicado benchmarks de BULaMU-3-110M-Base.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones confirmado: es probable que no siga instrucciones de forma fiable y que requiera few-shot prompting o fine-tuning.
- Riesgo de alucinacion elevado por el tamano reducido (110M de parametros) y la ausencia de datos sobre el entrenamiento.
- Soporte limitado al ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- No se ha documentado la longitud de contexto, lo que dificulta planificar aplicaciones con ventanas largas.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base no incluye garantias ni soporte.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/BULaMU-3-110M-Base-GGUF
- Modelo base: https://huggingface.co/mwebazarick/BULaMU-3-110M-Base
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#BULaMU-3-110M-Base-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
