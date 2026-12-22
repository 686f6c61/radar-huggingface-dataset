# mradermacher/Llama-3.2-3B-Malayalam-Cultural-SFT-GGUF

## Resumen

Llama-3.2-3B-Malayalam-Cultural-SFT-GGUF es la version cuantizada en formato GGUF del modelo Navneeth017/Llama-3.2-3B-Malayalam-Cultural-SFT, un ajuste fino supervisado (SFT) sobre Llama 3.2 3B orientado al idioma malayalam y a contenidos culturales de Kerala. La cuantizacion la realiza mradermacher, un autor conocido en el ecosistema por publicar versiones GGUF listas para usar con llama.cpp, Ollama y otros motores de inferencia local.

El modelo parte de la arquitectura transformer de Llama 3.2 3B, con 3.212.749.888 parametros totales, y anade un ajuste de instrucciones especifico para malayalam y contexto cultural regional. Su relevancia actual reside en que ofrece una alternativa ligera y ejecutable en hardware de consumo para tareas de generacion de texto y asistencia en malayalam, un idioma con cobertura limitada en los modelos generalistas.

El repositorio incluye 12 cuantizaciones estaticas que van desde Q2_K (1,5 GB) hasta f16 (6,5 GB), lo que permite desplegar el modelo en desde portatiles hasta GPUs de gama alta sin necesidad de infraestructura especializada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.2 3B) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Malayalam (ml) |
| Licencia | llama3.2 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer de Llama 3.2 3B, con 3.212.749.888 parametros. El ajuste fino supervisado (SFT) se realizo sobre el modelo base Navneeth017/Llama-3.2-3B-Malayalam-Cultural-SFT, orientado a instrucciones en malayalam y a contenidos culturales de Kerala. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion realizada por mradermacher es estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf). No estaban disponibles cuantizaciones ponderadas o imatrix en el momento de la publicacion. El autor indica que las cuantizaciones IQ suelen ser preferibles frente a cuantizaciones no-IQ de tamano similar.

## Capacidades

- Generacion de texto e instrucciones en malayalam, con enfasis en contexto cultural de Kerala.
- Ajuste de instrucciones (instruction tuning) mediante SFT.
- Capacidades multilingues limitadas al malayalam como idioma principal; el modelo base Llama 3.2 3B soporta otros idiomas, pero el ajuste fino se centra en malayalam.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se dispone de informacion sobre modo de razonamiento (etiquetas think), vision, audio u otras capacidades especiales.

## Casos de uso

- Asistencia conversacional en malayalam: el modelo puede gestionar conversaciones multi-turno en malayalam gracias a su ajuste SFT, adecuado para chatbots de atencion al cliente en Kerala.
- Generacion de contenido cultural regional: redaccion de textos sobre tradiciones, festividades y patrimonio de Kerala, aprovechando el enfasis cultural del ajuste.
- Traduccion y adaptacion de contenidos: apoyo en la localizacion de textos al malayalam en entornos con recursos limitados.
- Educacion y tutoria: respuestas a preguntas en malayalam para estudiantes, ejecutables en hardware de consumo.
- Prototipado de aplicaciones NLP en malayalam: experimentacion con modelos ligeros en entornos de desarrollo sin GPU dedicada, usando cuantizaciones Q4_K_S o Q4_K_M (2,0-2,1 GB).
- Despliegue en dispositivos de borde: inferencia local en portatiles o mini-PCs mediante llama.cpp u Ollama con cuantizaciones Q3 o Q4.
- Investigacion sobre ajuste cultural en modelos pequenos: punto de partida para estudiar el efecto del SFT cultural en modelos de 3B parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB (Q2_K), 2,0-2,1 GB (Q4_K_S/Q4_K_M), 2,7 GB (Q6_K), 3,5 GB (Q8_0) y 6,5 GB (f16), segun los tamanos de archivo publicados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para cuantizaciones superiores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM usando Q4_K_M; incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier motor compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Malayalam-Cultural-SFT-GGUF | 3.212.749.888 | No disponible | No disponible | llama3.2 | GGUF en Hugging Face |
| Llama 3.2 3B (base) | 3.212.749.888 | No disponible | No disponible | llama3.2 | safetensors y GGUF |
| Navneeth017/Llama-3.2-3B-Malayalam-Cultural-SFT | 3.212.749.888 | No disponible | No disponible | llama3.2 | safetensors en Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de un ajuste cultural regional, puede reflejar sesgos del dataset de SFT.
- Riesgo de alucinacion: inherente a los modelos de 3B parametros; no se han publicado evaluaciones especificas.
- Limitaciones de contexto o idioma: el ajuste se centra en malayalam; el rendimiento en otros idiomas puede degradarse respecto al modelo base. La longitud de contexto no esta documentada.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso comercial y atribucion; es necesario revisar los terminos de la Llama 3.2 Community License antes de uso en produccion.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun el propio autor; se recomienda Q4_K_M o superior para produccion. No hay cuantizaciones ponderadas/imatrix disponibles. El modelo no ha sido evaluado con benchmarks publicados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama-3.2-3B-Malayalam-Cultural-SFT-GGUF
- Modelo base: https://huggingface.co/Navneeth017/Llama-3.2-3B-Malayalam-Cultural-SFT
- Pagina de resumen del modelo: https://hf.tst.eu/model#Llama-3.2-3B-Malayalam-Cultural-SFT-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
