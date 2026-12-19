# mradermacher/gemma-2b-datascience-instruct-v3.5-GGUF

## Resumen

`mradermacher/gemma-2b-datascience-instruct-v3.5-GGUF` es la version cuantizada en formato GGUF del modelo `hanzla/gemma-2b-datascience-instruct-v3.5`, un ajuste fino (SFT) de Gemma 2B orientado a tareas de ciencia de datos e instrucciones en ingles. El modelo original parte de la familia Gemma de Google (arquitectura transformer decoder-only de 2.500 millones de parametros) y ha sido entrenado mediante TRL y Unsloth sobre el modelo base para especializarlo en asistencia tecnica de analisis de datos.

La relevancia de esta ficha reside en la distribucion GGUF: el autor, mradermacher, publica una bateria de cuantizaciones estaticas (desde Q2_K de 1,3 GB hasta f16 de 5,1 GB) que permiten ejecutar el modelo en CPU o en GPUs de consumo mediante llama.cpp, Ollama o servidores compatibles con GGUF. El repositorio ocupa 23,4 GB en total por incluir todas las variantes, pero cada archivo individual es ligero.

Se trata de un modelo pequeno, solo en ingles, con licencia Apache 2.0 y 138 descargas en el momento de la consulta, pensado para prototipado local de asistentes de ciencia de datos mas que para cargas de produccion de alta exigencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma) |
| Parametros totales | 2.506.172.416 (~2,5 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors via transformers |
| Tamano del repo | 23,4 GB (todas las variantes) |
| Modelo base | hanzla/gemma-2b-datascience-instruct-v3.5 |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 2B de Google: un transformer decoder-only denso con atencion multi-cabeza y normalizacion RMSNorm, disenado para eficiencia en inferencia. Sobre esa base, el autor original (`hanzla`) aplico un ajuste fino supervisado (SFT) con las librerias TRL y Unsloth, segun las etiquetas del repositorio, para especializar el modelo en instrucciones de ciencia de datos.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). El trabajo de mradermacher se limita a la cuantizacion estatica a GGUF sin imatrix ni quants ponderados, que el propio autor indica que no estan disponibles por ahora.

## Capacidades

- Generacion de texto en ingles con estilo de instrucciones.
- Asistencia en tareas de ciencia de datos: explicacion de conceptos, generacion de codigo de analisis (Python/pandas, visualizacion, estadistica basica) segun la especializacion declarada por el nombre del modelo.
- Razonamiento basico y respuesta a preguntas tecnicas.
- Ejecucion local en CPU/GPU mediante llama.cpp, Ollama y servidores GGUF compatibles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Prototipado local de asistente de ciencia de datos: con la cuantizacion Q4_K_M (1,7 GB) el modelo cabe en cualquier portatil y permite consultar conceptos estadisticos o generar snippets de pandas sin conexion a internet.
- Generacion de codigo de analisis exploratorio: el ajuste SFT sobre instrucciones de ciencia de datos lo hace adecuado para producir scripts de carga, limpieza y visualizacion de datos en entornos de desarrollo con recursos limitados.
- Educacion y documentacion tecnica: puede redactar explicaciones de metodos estadisticos o de uso de librerias de Python para articulos o notebooks de formacion.
- Integracion en pipelines de CI para revisiones ligeras: al ser un modelo de 2,5B con cuantizacion Q8_0 (2,8 GB), puede desplegarse en runners sin GPU para tareas de resumen o comprobacion de texto tecnico.
- Chatbot de soporte interno en ingles: con la variante f16 o Q6_K puede servir respuestas sobre herramientas de datos en intranets sin salida a la nube.
- Experimentacion academica con cuantizaciones: el catalogo de 12 variantes permite estudiar el impacto de la cuantizacion en la calidad de un modelo SFT pequeno, comparando Q2_K frente a Q8_0.
- Despliegue en dispositivos edge: la variante Q2_K (1,3 GB) permite ejecutar el modelo en Raspberry Pi o mini-PC con RAM limitada para tareas de generacion de texto corto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,5 GB (Q2_K) y 3 GB (Q8_0) aproximadamente, segun el tamano del archivo; f16 requiere unos 5,5 GB incluyendo overhead.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas; las variantes Q4_K_M y Q5_K_M son las recomendadas por el autor para velocidad y calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF (por ejemplo, text-generation-webui); el modelo base puede servirse con transformers o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-2b-datascience-instruct-v3.5 (este, GGUF) | 2,5B | No disponible | Apache 2.0 | GGUF | SFT en ciencia de datos, solo ingles |
| Gemma 2B original (Google) | 2,5B | No disponible | Gemma Terms | safetensors/GGUF | Base generalista, multilingue |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (segun documentacion publica) | Apache 2.0 | safetensors/GGUF | Multilingue, mejor soporte de tool calling |
| Phi-3-mini (3,8B) | 3,8B | 4K/128K segun variante | MIT | safetensors/GGUF | Mayor calidad general, mas pesado |

La comparativa se ofrece a titulo orientativo; los datos de contexto y rendimiento de los modelos alternativos no provienen de la informacion proporcionada en esta busqueda y deben verificarse en sus fichas oficiales.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Modelo de 2,5B con ajuste SFT ligero: riesgo alto de alucinacion en preguntas tecnicas especializadas y en codigo de ciencia de datos complejo.
- No se documentan datos de entrenamiento ni evaluaciones, por lo que la calidad real del ajuste frente al Gemma 2B base no esta verificada.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; el autor recomienda Q4_K_M o superiores.
- No hay quants imatrix ni ponderados disponibles en el momento de la consulta.
- Licencia Apache 2.0 en el repositorio GGUF, pero conviene revisar los terminos del modelo base de Google (Gemma) antes de uso comercial, ya que la cadena de licencias puede imponer condiciones adicionales.
- Ausencia de soporte documentado de tool calling, agentes o modo de razonamiento, lo que limita su uso en flujos automatizados complejos.
- El repositorio ocupa 23,4 GB por incluir todas las variantes; descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-2b-datascience-instruct-v3.5-GGUF
- Modelo base: https://huggingface.co/hanzla/gemma-2b-datascience-instruct-v3.5
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#gemma-2b-datascience-instruct-v3.5-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de quants de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
