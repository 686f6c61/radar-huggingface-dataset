# mradermacher/roleplay-aegis-xlmr-base-pro-GGUF

## Resumen

`mradermacher/roleplay-aegis-xlmr-base-pro-GGUF` es el conjunto de cuantizaciones GGUF publicadas por mradermacher sobre el modelo base `joyfox/roleplay-aegis-xlmr-base-pro`, orientado a moderacion de contenido y evaluacion de seguridad en conversaciones de roleplay en multiples idiomas. En lugar de ser un modelo generativo al uso, la tarjeta del repositorio lo etiqueta como `feature-extraction` y lo vincula a etiquetas de `content-moderation`, `conversational-safety` y `nsfw-classification`, lo que situa su uso principal en tareas de clasificacion o puntuacion de seguridad de turnos conversacionales.

Deriva de una arquitectura XLM-RoBERTa base, con 278.043.650 parametros segun los metadatos del Hub y soporte declarado para 12 idiomas (chino, ingles, espanol, portugues, frances, aleman, ruso, japones, coreano, vietnamita, arabe e indonesio). El repositorio cuantizado pesa 3,0 GB e incluye 12 ficheros GGUF estaticos que van desde 0,3 GB en Q2_K/Q3_K_S hasta 0,7 GB en f16, lo que permite ejecutar inferencia en CPU o en GPU de consumo y desplegarlo en entornos modestos.

Su relevancia ahora mismo es practica: la despublicacion de datos de roleplay y la moderacion multilingue se han convertido en requisitos operativos para plataformas conversacionales, y disponer de un clasificador compacto de 278 M de parametros en formato GGUF permite filtros de seguridad de baja latencia junto a un LLM generativo, sin inflar los requisitos de VRAM del sistema completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder; libreria `transformers`) |
| Parametros totales | 278.043.650 |
| Parametros activos | No procede (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | zh, en, es, pt, fr, de, ru, ja, ko, vi, ar, id |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas; el modelo base se distribuye en el formato propio de `transformers`) |

## Arquitectura y entrenamiento

El modelo se basa en XLM-RoBERTa, un encoder transformer multi-capa con tokenizacion SentencePiece multilingue entrenada sobre corpus masivos. Se trata de un encoder de 278 M de parametros, no de un modelo autoregresivo: su salida natural es una representacion vectorial o logits de clasificacion, y la tarjeta lo marca como `feature-extraction` además de las etiquetas de moderacion y clasificacion NSFW. El sufijo "base-pro" sugiere un ajuste fino relativamente amplio del backbone XLM-R base, si bien la tarjeta no detalla con que datos ni con que metodo.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO (no aplicaria en un encoder) ni detalles de la funcion de perdida o de las cabezas de clasificacion. Las cuantizaciones GGUF de mradermacher se han generado con conversion tipo `hf` y `quantize_version: 2`, con `output_tensor_quantised: 1`, sin cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion segun la propia tarjeta.

## Capacidades

- Clasificacion y deteccion de contenido NSFW y de seguridad conversacional, segun las etiquetas de la tarjeta (`nsfw-classification`, `content-moderation`, `conversational-safety`).
- Evaluacion de turnos de roleplay multilingue en 12 idiomas declarados.
- Extraccion de caracteristicas y representaciones de texto (`feature-extraction`), útil para embedding o para alimentar cabezas de clasificacion propias.
- Capacidades multilingues amplias gracias al backbone XLM-R.
- No soporta generacion de texto autoregresiva, tool calling, uso como agente ni modo "thinking"; no hay menciones a vision ni audio.
- Endpoint compatible segun los tags (`endpoints_compatible`), aunque la tarjeta no describe un pipeline de inferencia especifico.

## Casos de uso

- Moderacion previa de prompts de roleplay: el clasificador puede puntuar cada mensaje del usuario antes de pasarlo al LLM generativo, bloqueando contenido prohibido con un coste computacional de 278 M de parametros en lugar de invocar el modelo grande.
- Filtrado posterior de respuestas del asistente: al ser un encoder pequeno, se puede ejecutar en paralelo con el LLM principal y descartar salidas inseguras antes de enviarlas al cliente.
- Sistemas de seguridad en plataformas conversacionales multilingues: la cobertura declarada de 12 idiomas permite desplegar un unico componente en lugar de un clasificador por idioma.
- Clasificacion NSFW en pipelines de datos: puede etiquetar grandes conjuntos de conversaciones de roleplay durante la curacion de datasets antes de usarlos para entrenamiento.
- Ejecucion en entornos con recursos limitados: las cuantizaciones de 0,3 GB permiten inferencia en CPU, útil para filtros de seguridad en edges o en servicios con presupuesto de memoria reducido.
- Investigacion en seguridad de LLM: permite analizar sistematicamente sesgos y patrones de contenido marcado en corpus conversacionales en varios idiomas.
- Deteccion de contenido sensible en productos como foros o chats: integrable como llamada a modelo mediante librerias GGUF (llama.cpp/Ollama) o servidor HTTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~0,3 GB para cuantizaciones Q2_K a Q5_K; ~0,4 GB en Q8_0; ~0,7 GB en f16.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060 12 GB o superior funcionando con gran margen); tarjetas de gama baja como GTX 1650 o RTX 2060 tambien bastan. Uso profesional en A100, H100 o L4 no aporta ventaja con este tamano salvo por paralelismo masivo.
- Cabe en GPU de consumo sin problemas, incluso en iGPU modernas y en CPU (x86 o ARM).
- Opciones de despliegue: llama.cpp, Ollama, `llama-cpp-python`, servidores GGUF compatibles con la API de OpenAI; el modelo base en `transformers` puede servirse con `optimum`/`text-embeddings-inference` para extraccion de caracteristicas.
- Latencia y throughput: no se han publicado mediciones; por el tamano (278 M) se espera una latencia de milisegundos en GPU y de decenas de milisegundos en CPU para secuencias cortas, pero es una estimacion no verificada.

## Comparativa con modelos similares

No se ha proporcionado informacion sobre modelos comparables en el mismo catalogo ni resultados numericos que permitan una comparativa fiable; los modelos de moderacion multilingue de referencia (por ejemplo, las series de la familia `xlm-roberta-base` ajustadas para clasificacion de seguridad) no cuentan aqui con datos especificos del autor.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `mradermacher/roleplay-aegis-xlmr-base-pro-GGUF` | 278 M | No disponible | No disponible | Cuantizaciones GGUF del encoder de moderacion |
| Alternativas de moderacion multilingue | No disponible | No disponible | No disponible | No se dispone de datos en esta ficha |

## Limitaciones y advertencias

- El autor no publica datos de sesgos, cobertura de idiomas por tarea ni tasas de falsos positivos/negativos.
- Riesgo de alucinacion no aplica en sentido generativo, pero si el de errores de clasificacion si el modelo se emplea fuera del dominio de roleplay.
- La licencia del modelo base no esta disponible; antes de usarlo en produccion comercial conviene verificar la licencia de `joyfox/roleplay-aegis-xlmr-base-pro` y la del backbone XLM-R.
- La tarjeta no indica longitud de contexto; con arquitecturas XLM-RoBERTa base es habitual un limite de 512 tokens, pero no esta confirmado en esta informacion.
- No se han creado cuantizaciones ponderadas/imatrix; la calidad especifica de las cuantizaciones bajas (Q2_K, Q3_K_S) no esta medida.
- El repositorio es una cuantizacion de terceros y no incluye el codigo de conversion ni las cabezas especificas de clasificacion, por lo que su uso como pipeline requiere revisar el modelo base original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/roleplay-aegis-xlmr-base-pro-GGUF
- Modelo base: https://huggingface.co/joyfox/roleplay-aegis-xlmr-base-pro
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#roleplay-aegis-xlmr-base-pro-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Ejemplo de uso de GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
