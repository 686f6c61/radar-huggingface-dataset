# mradermacher/llama-3-typhoon-v1.5-8b-instruct-GGUF

## Resumen

llama-3-typhoon-v1.5-8b-instruct-GGUF es la version cuantizada en formato GGUF del modelo Llama-3-Typhoon-v1.5-8B-Instruct, desarrollado originalmente por Typhoon AI (SCB 10X) a partir de Llama 3 8B de Meta. Esta publicacion concreta la realiza mradermacher, un conocido creador de cuantizaciones estaticas para llama.cpp, y ofrece el modelo en multiples niveles de compresion (de Q2_K a f16) para facilitar su ejecucion en hardware de consumo.

El modelo base es un ajuste fino de Llama 3 8B orientado a instrucciones y conversacion, con especial enfasis en tailandes e ingles. Typhoon AI entreno el modelo con datos adicionales en tailandes para mejorar el rendimiento en ese idioma respecto al Llama 3 original, manteniendo las capacidades generales del modelo de Meta. La arquitectura es un transformer decoder-only denso de 8.030 millones de parametros.

La relevancia de esta ficha radica en que permite ejecutar un modelo bilingue ingles-tailandes de 8B en GPUs de consumo o incluso en CPU mediante llama.cpp, con opciones de cuantizacion que van desde 3,3 GB hasta 16,2 GB. Es util para desarrolladores que necesitan un asistente conversacional ligero con soporte de tailandes sin depender de infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (basado en Llama 3) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3 usa 8192 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en), tailandes (th) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | GGUF (tambien disponible el modelo base en safetensors via typhoon-ai) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de 8.030 millones de parametros, derivado de Llama 3 8B de Meta. Typhoon AI realizo un ajuste fino supervisado (SFT) sobre el modelo base para mejorar el rendimiento en tailandes y en tareas de instruccion y chat, manteniendo el vocabulario y la arquitectura originales de Llama 3. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La publicacion de mradermacher es una cuantizacion estatica del modelo base mediante llama.cpp, sin modificaciones arquitectonicas. Se ofrecen tanto cuantizaciones estaticas (esta ficha) como cuantizaciones con imatrix (disponibles en el repositorio i1-GGUF del mismo autor), que suelen ofrecer mejor calidad por tamano. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y tailandes.
- Razonamiento general y respuesta a instrucciones (modelo instruct/chat).
- Generacion de codigo y matematicas basicas, heredadas de Llama 3 8B.
- Soporte de chat con plantilla de conversacion (formato Llama 3).
- Capacidades multilingues limitadas a ingles y tailandes segun la model card.
- No se documenta soporte explicito de tool calling o function calling en la informacion proporcionada.
- No se documenta modo thinking ni capacidades de vision o audio.
- Compatible con endpoints (tag endpoints_compatible), lo que sugiere uso via APIs compatibles con OpenAI.

## Casos de uso

- Asistente conversacional en tailandes: el modelo puede mantener conversaciones multi-turno en tailandes gracias al ajuste fino especifico de Typhoon AI, adecuado para atencion al cliente en ese idioma.
- Chatbot bilingue ingles-tailandes: util para aplicaciones que atienden a usuarios de ambos idiomas sin cambiar de modelo, con una sola instancia cuantizada en Q4_K_M (5,0 GB).
- Despliegue en hardware de consumo: al estar en GGUF, puede ejecutarse en GPUs consumer (por ejemplo, RTX 3060 con 12 GB en Q8_0 o f16, o RTX 4060 con 8 GB en Q5_K_M) mediante llama.cpp u Ollama.
- Prototipado rapido en local: investigadores pueden probar el modelo en CPU o GPU modesta usando la cuantizacion Q4_K_S (4,8 GB) para validar ideas antes de escalar.
- Generacion de texto y resumen en ingles: el modelo hereda las capacidades de Llama 3 8B para tareas de redaccion, resumen y extraccion de informacion.
- Educacion y tutoria en tailandes: respuestas a preguntas en tailandes con contexto conversacional, desplegable en entornos con recursos limitados.
- Integracion en pipelines via API compatible: el tag endpoints_compatible permite servirlo con herramientas tipo vLLM o TGI (si soportan GGUF) o llama.cpp server para aplicaciones web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~3,3 GB; Q3_K_M ~4,1 GB; Q4_K_M ~5,0 GB; Q5_K_M ~5,8 GB; Q6_K ~6,7 GB; Q8_0 ~8,6 GB; f16 ~16,2 GB. Anadir margen para el contexto KV cache (depende de la longitud de contexto usada).
- GPU recomendadas: para Q4_K_M o Q5_K_M basta una RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070; para Q8_0 se recomienda RTX 4080/4090 o superior; para f16 se necesita una GPU con 24 GB o mas (RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en la mayoria de cuantizaciones (Q2_K a Q6_K) en GPUs con 6-8 GB o mas; Q8_0 requiere 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, y servidores compatibles con GGUF. Tambien puede usarse con transformers si se convierte o se usa el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| llama-3-typhoon-v1.5-8b-instruct-GGUF (este) | 8,03B | no disponible | en, th | llama3 | GGUF |
| Llama 3 8B Instruct (Meta) | 8,03B | 8192 | multilingue (limitado) | llama3 | safetensors, GGUF |
| Typhoon 7B (version anterior) | 7B | no disponible | en, th | llama3 | safetensors, GGUF |
| Qwen2 7B Instruct | 7,6B | 32768 | multilingue | Apache 2.0 | safetensors, GGUF |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de Llama 3 8B y de los datos de ajuste fino de Typhoon AI; no se documentan evaluaciones de sesgo en la informacion disponible.
- Riesgo de alucinacion: como todo modelo generativo, puede producir informacion incorrecta, especialmente en tailandes si el ajuste fino no cubre dominios especializados.
- Limitaciones de contexto o idioma: solo se declaran ingles y tailandes; el rendimiento en otros idiomas puede degradarse. La longitud de contexto no se confirma en esta ficha (el modelo base Llama 3 usa 8192 tokens).
- Restricciones de licencia: la licencia llama3 (Llama 3 Community License) impone condiciones para uso comercial (por ejemplo, obligaciones de atribucion y restricciones si se superan los 700 millones de usuarios mensuales). Revisar los terminos antes de uso en produccion.
- Caveat para produccion: las cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente la coherencia; se recomienda Q4_K_M o superior para uso real. Las cuantizaciones imatrix (repositorio i1-GGUF) suelen ser preferibles a igual tamano.
- El repositorio tiene 71,8 GB e incluye todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/llama-3-typhoon-v1.5-8b-instruct-GGUF
- Modelo base (Typhoon AI): https://huggingface.co/typhoon-ai/llama-3-typhoon-v1.5-8b-instruct
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/llama-3-typhoon-v1.5-8b-instruct-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#llama-3-typhoon-v1.5-8b-instruct-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
