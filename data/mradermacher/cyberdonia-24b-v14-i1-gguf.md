# mradermacher/Cyberdonia-24B-v14-i1-GGUF

## Resumen

Cyberdonia-24B-v14-i1-GGUF es la coleccion de cuantizaciones GGUF con calibracion imatrix del modelo Cyberdonia-24B-v14, publicada por mradermacher el 24 de diciembre de 2026. El modelo original pertenece a 24B-Suite y cuenta con 23.572.403.200 parametros segun los metadatos del Hub, lo que lo situa en la categoria de modelos densos de aproximadamente 24B orientados a conversacion en ingles.

El aporte de esta publicacion no es el modelo base, sino el conjunto de 23 variantes GGUF con cuantizacion ponderada mediante fichero imatrix, que van desde IQ1_S (5,4 GB) hasta Q6_K (19,4 GB). Esto permite ejecutar un modelo de 24B en hardware de consumo con precisiones reducidas y, en el extremo superior, mantener una calidad cercana a la del modelo en punto flotante.

Es relevante porque cubre el hueco entre los modelos de 24B en precision completa, que exigen decenas de GB de VRAM, y las alternativas mas pequenas, ofreciendo opciones de despliegue local con llama.cpp y Ollama sin necesidad de GPU de datacenter. La licencia no esta especificada en la informacion disponible, por lo que su uso comercial debe verificarse en el repositorio del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer denso, inferido del numero de parametros y del formato GGUF) |
| Parametros totales | 23.572.403.200 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion i1 con imatrix); repo de 253,6 GB en total |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base 24B-Suite/Cyberdonia-24B-v14: la model card del repositorio cuantizado unicamente documenta el proceso de cuantizacion y los ficheros resultantes. Los metadatos del Hub indican 23.572.403.200 parametros, etiqueta `conversational` y una arquitectura compatible con `transformers`, lo que apunta a un modelo denso de tipo transformer, pero no se detallan capas, atencion, atencion deslizante ni mecanismos alternativos.

Tampoco hay datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Lo unico documentado en la card es el proceso de cuantizacion: cuantizacion con `quantize_version: 2`, `output_tensor_quantised: 1`, conversion de tipo `hf`, y uso de pesos ponderados con fichero imatrix generado a partir de calibracion. El autor indica que las cuantizaciones IQ suelen ser preferibles a cuantizaciones no IQ de tamano similar, y remite a la comparativa de perplejidad de ikawrakow y al analisis de Artefact2 sobre tipos de cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` del modelo base.
- No hay informacion disponible sobre razonamiento avanzado, matematicas o generacion de codigo especifica.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues: no disponibles; la model card solo declara ingles (`en`).
- No se documenta vision, audio ni modo de pensamiento (thinking) en la informacion disponible.
- Compatibilidad de endpoints (`endpoints_compatible`) declarada en las etiquetas del Hub.

## Casos de uso

- Chat conversacional local en ingles: el modelo puede utilizarse para dialogos multi-turno en estaciones de trabajo con GPU de consumo, usando cuantizaciones Q4_K_M (14,4 GB) o IQ4_XS (12,9 GB) para equilibrio entre calidad y requisitos de VRAM.
- Prototipado de asistentes en entornos sin GPU de datacenter: las variantes IQ3_S o Q3_K_M (en torno a 10,5-11,6 GB) permiten ejecutar un modelo de 24B en tarjetas de 12-16 GB de VRAM o mediante descarga parcial a CPU.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 23 niveles de cuantizacion, lo que lo convierte en un banco de pruebas para medir el impacto de la precision sobre perplejidad y calidad percibida en un modelo concreto de 24B.
- Integracion en pipelines de inferencia con llama.cpp o Ollama: el formato GGUF y la disponibilidad de ficheros con cuantizacion i1 permiten desplegar el modelo en servidores de inferencia sin requerir pesos en safetensors.
- Generacion de texto en aplicaciones de escritorio: los ficheros mas pequenos (IQ2_M, 8,2 GB; Q2_K, 9,0 GB) viabilizan el uso en equipos con 8-12 GB de VRAM, aceptando la perdida de calidad asociada a las cuantizaciones de 2 bits.
- Creacion de cuantizaciones propias: el fichero imatrix incluido (0,1 GB) permite al usuario generar sus propias cuantizaciones ponderadas con la calibracion del autor.
- Escenarios de investigacion sobre cuantizacion: el rango completo de variantes facilita estudios sobre degradacion de calidad en funcion de los bits por peso para modelos de 24B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun la variante elegida: aproximadamente 5,4 GB (IQ1_S) hasta 19,4 GB (Q6_K), mas el overhead de contexto y de la capa KV cache.
- Cuantizaciones recomendadas por el autor: Q4_K_M (14,4 GB) como opcion rapida y recomendada, y Q4_K_S (13,6 GB) como optimo en relacion tamano/velocidad/calidad. El autor califica Q4_0 (13,6 GB) como rapida pero de baja calidad.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, las cuantizaciones de alrededor de 14 GB encajan en tarjetas de 16-24 GB y las superiores a 19 GB requieren 24 GB o reparto entre GPU y CPU.
- Compatibilidad con GPU de consumo: si, en la mayoria de las cuantizaciones; las variantes de 2 y 3 bits caben en tarjetas de 8-12 GB, y las de 4 bits en tarjetas de 16-24 GB.
- Opciones de despliegue: llama.cpp y Ollama son las rutas naturales por el formato GGUF; el repositorio declara `endpoints_compatible` en el Hub. No se documenta soporte de vLLM ni de TGI para este formato en la informacion disponible.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni parametros, ni contexto, ni resultados de benchmarks de alternativas en la misma categoria de 24B). La unica referencia interna es la version con cuantizaciones estaticas del mismo modelo base, publicada por el mismo autor en `mradermacher/Cyberdonia-24B-v14-GGUF`, frente a la cual esta ficha corresponde a la variante con cuantizacion ponderada por imatrix.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Cyberdonia-24B-v14-i1-GGUF | 23.572.403.200 | no disponible | no disponible | GGUF i1 (imatrix) | Repositorio publico en Hugging Face, 3.955 descargas |
| Cyberdonia-24B-v14-GGUF (cuantizacion estatica) | no disponible | no disponible | no disponible | GGUF estatico | Repositorio publico en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero un modelo entrenado solo en ingles hereda los sesgos de su corpus de entrenamiento, no descrito en la card.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible; es un riesgo inherente a modelos de lenguaje sin documentacion de mitigaciones.
- Idiomas: la model card solo declara ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Contexto: la longitud de contexto no esta especificada, lo que impide planificar aplicaciones con ventanas largas sin verificar el modelo base.
- Licencia: no disponible. No se puede confirmar que el uso comercial este permitido; debe consultarse la licencia de 24B-Suite/Cyberdonia-24B-v14 antes de un despliegue en produccion.
- Perdida de calidad en cuantizaciones bajas: el propio autor etiqueta Q2_K_S como "very low quality", Q2_K como inferior a IQ3_XXS, IQ1_S como "for the desperate" e IQ1_M como "mostly desperate". No se recomiendan estas variantes para producción.
- Q4_0 aparece marcada como "fast, low quality"; para calidad conviene Q4_K_S o Q4_K_M.
- El repositorio ocupa 253,6 GB por contener todas las variantes; la descarga debe hacerse fichero a fichero.
- Los pesos cuantizados son una transformacion del modelo base; cualquier cambio de licencia o retirada del modelo original afecta a este repositorio.
- Los datos de esta ficha provienen exclusivamente de los metadatos del Hub y de la model card del cuantizador; no hay informacion tecnica del modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Cyberdonia-24B-v14-i1-GGUF
- Modelo base: https://huggingface.co/24B-Suite/Cyberdonia-24B-v14
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/Cyberdonia-24B-v14-GGUF
- Pagina de descarga y vision general del cuantizador: https://hf.tst.eu/model#Cyberdonia-24B-v14-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones y FAQ del cuantizador: https://huggingface.co/mradermacher/model_requests
- Comparativa de tipos de cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Perfil del colaborador nicoboss: https://huggingface.co/nicoboss
- Sitio de nethype GmbH: https://www.nethype.de/
