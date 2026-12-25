# mradermacher/Agent-Venus-35BA3B-GGUF

## Resumen

Agent-Venus-35BA3B-GGUF es la version cuantizada en formato GGUF del modelo Arun63/Agent-Venus-35BA3B, un modelo de tipo MoE orientado a casos de uso agenticos, razonamiento, tool calling, function calling y computer use sobre interfaces graficas (GUI), publicado bajo licencia Apache 2.0. La cuantizacion la firma mradermacher, un conocido generador de quants GGUF de la comunidad, y esta pensada para permitir la ejecucion del modelo en entornos con llama.cpp y derivados (Ollama, LM Studio, etc.), algo inviable con los pesos originales de 56.376.690.560 parametros.

El modelo se presenta como multimodal (incluye archivos mmproj para el proyector de vision en GGUF) y declara soporte para ingles y chino, ademas de etiquetas relacionadas con seguridad y agentes de navegacion por GUI. La relevancia actual radica en que combina un formato MoE con una oferta amplia de cuantizaciones estaticas (desde Q2_K hasta Q8_0) en un unico repositorio de 413 GB, lo que facilita desplegar un modelo de decenas de miles de millones de parametros en hardware modesto siempre que se acepte cierta perdida de calidad.

El repositorio se creo y actualizo el 25 de diciembre de 2026 y, en el momento de esta ficha, no presenta descargas ni apenas interacciones, lo que indica que es un lanzamiento muy reciente o poco difundido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) segun las etiquetas de la model card; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y mmproj en f16 y Q8_0 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (y safetensors en el modelo base Arun63/Agent-Venus-35BA3B) |

Tabla de artefactos GGUF disponibles:

| Fichero | Tipo | Tamano (GB) |
|---|---|---|
| Agent-Venus-35BA3B.mmproj-Q8_0.gguf | mmproj-Q8_0 | 0.7 |
| Agent-Venus-35BA3B.mmproj-f16.gguf | mmproj-f16 | 1.0 |
| Agent-Venus-35BA3B.Q2_K.gguf | Q2_K | 25.7 |
| Agent-Venus-35BA3B.Q3_K_S.gguf | Q3_K_S | 27.9 |
| Agent-Venus-35BA3B.Q3_K_M.gguf | Q3_K_M | 29.6 |
| Agent-Venus-35BA3B.Q3_K_L.gguf | Q3_K_L | 31.0 |
| Agent-Venus-35BA3B.Q4_K_S.gguf | Q4_K_S | 35.3 |
| Agent-Venus-35BA3B.Q4_K_M.gguf | Q4_K_M | 36.7 |
| Agent-Venus-35BA3B.Q5_K_S.gguf | Q5_K_S | 40.8 |
| Agent-Venus-35BA3B.Q5_K_M.gguf | Q5_K_M | 41.6 |
| Agent-Venus-35BA3B.Q6_K.gguf | Q6_K | 51.8 |
| Agent-Venus-35BA3B.Q8_0.gguf | Q8_0 | 60.4 |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como MoE y multimodal, e incluye ficheros mmproj en GGUF para el proyector visual, lo que confirma que el modelo base incorpora componentes de vision. No obstante, no se detallan el numero de expertos, el numero de expertos activos por token, la dimension oculta ni la ventana de contexto; toda esa informacion figura como no disponible en el repositorio de la cuantizacion.

Tampoco se publican en la informacion disponible datos sobre el corpus de entrenamiento, el numero de tokens, si se aplico RLHF, DPO u otras tecnicas de alineacion, ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). La cuantizacion de mradermacher es estatica, y el propio autor advierte que las cuantizaciones ponderadas o con imatrix no estan disponibles en el momento de publicar este repositorio.

## Capacidades

- Generacion de texto conversacional (etiqueta "conversational").
- Razonamiento y capacidades de agente segun las etiquetas de la model card.
- Tool calling y function calling declarados por el autor.
- Computer use y control de interfaz grafica (etiqueta "gui").
- Capacidades multimodales parciales: el repositorio incluye proyector mmproj para vision.
- Etiqueta "safety" que sugiere alineacion o evaluacion en materia de seguridad.
- Soporte multilingue limitado a ingles y chino.

## Casos de uso

- Automatizacion de agentes con tool calling: el modelo puede integrarse en frameworks tipo LangChain o LlamaIndex usando los ficheros GGUF con llama.cpp para ejecutar llamadas a funciones y encadenar razonamiento multi-paso.
- Asistentes de navegacion por GUI: gracias a la etiqueta "computer-use" y "gui" y al soporte mmproj, puede utilizarse como cerebro de un agente que interpreta capturas de pantalla y decide acciones sobre la interfaz.
- Chat conversacional bilingue en ingles y chino: util para atencion al cliente o soporte interno en escenarios con usuarios de ambos idiomas.
- Evaluacion de cuantizaciones en laboratorio: el rango de quants disponibles (desde Q2_K de 25.7 GB hasta Q8_0 de 60.4 GB) permite comparar calidad frente a huella de memoria en una misma infraestructura.
- Prototipado en estaciones de trabajo con una sola GPU: la version Q4_K_S (35.3 GB) es la recomendada por el autor y encaja en GPUs de 40-48 GB con cuantizacion de cache, ideal para pruebas de concepto.
- Pipelines de seguridad y moderacion: la etiqueta "safety" sugiere uso como componente de evaluacion o filtrado en flujos donde se requiere clasificar interacciones en funcion de politicas.
- Despliegue en entornos sin salida a internet: los GGUF pueden empaquetarse junto a llama.cpp u Ollama para ejecucion offline en infraestructura controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 26 GB para Q2_K, 30-32 GB para Q3, 35-37 GB para Q4, 41-42 GB para Q5, 52 GB para Q6 y 60-62 GB para Q8_0, sin contar la cache KV.
- GPU recomendadas: A100 80 GB y H100 para las cuantizaciones superiores (Q5-Q8_0); A100 40 GB, L40S 48 GB o RTX A6000 48 GB para Q4_K_M; RTX 4090 24 GB solo con Q2_K/Q3_K_S muy ajustado y offloading parcial.
- Cabe en consumer GPU: si, en GPUs con 24 GB o mas, aunque con cuantizaciones bajas (Q2_K o Q3_K_S) y contexto reducido; en 48 GB (RTX A6000) o 32 GB (RTX 5090) se puede usar Q4_K_S con comodidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y otros clientes compatibles con GGUF; no se recomienda vLLM ni TGI con este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Agent-Venus-35BA3B-GGUF | 56.376.690.560 totales, activos no disponibles | No disponible | Apache 2.0 | GGUF en HF, base en Arun63/Agent-Venus-35BA3B |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

En la informacion proporcionada no se mencionan modelos directamente comparables de la misma familia o categoria; para una comparativa rigurosa seria necesario consultar el repositorio del modelo base o benchmarks externos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor en la informacion disponible; al ser un modelo entrenado principalmente en ingles y chino, es previsible un sesgo hacia practicas culturales y linguoespecificas de esas comunidades.
- Riesgo de alucinacion: inherente a modelos de lenguaj e grandes; no se han publicado evaluaciones especificas de tasas de alucinacion.
- Limitaciones de idioma: soporte declarado solo para ingles y chino; el castellano no figura en la lista de idiomas soportados.
- Limitaciones de contexto: la longitud de contexto no se ha publicado, por lo que no puede garantizarse un uso fiable en ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin regalias, pero el autor del modelo base debe ser verificada por si hubiera requisitos adicionales en la model card original.
- Cuantizaciones: las cuantizaciones bajas (Q2_K, Q3_K_S) degradan notablemente la calidad; el autor recomienda Q4_K_S o Q4_K_M para un equilibrio razonable.
- No hay cuantizaciones ponderadas ni con imatrix en el momento de la publicacion.
- El repo tiene 413 GB totales y no incluye ficheros shardeados de manera trivial de consumir; es necesario seleccionar el quant concreto.
- La ficha se basa exclusivamente en la informacion disponible en el repositorio de la cuantizacion; muchos parametros tecnicos del modelo base no se han publicado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Agent-Venus-35BA3B-GGUF
- Modelo base: https://huggingface.co/Arun63/Agent-Venus-35BA3B
- Pagina de descarga rapida de mradermacher: https://hf.tst.eu/model#Agent-Venus-35BA3B-GGUF
- Guia de uso de ficheros GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ de peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Analisis sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa patrocinadora de mradermacher: https://www.nethype.de/
- Perfil de @nicoboss: https://huggingface.co/nicoboss
