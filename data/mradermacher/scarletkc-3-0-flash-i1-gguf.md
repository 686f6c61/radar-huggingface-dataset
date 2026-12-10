# mradermacher/ScarletKc-3.0-Flash-i1-GGUF

## Resumen

ScarletKc-3.0-Flash-i1-GGUF es una colección de cuantizaciones GGUF, generadas con imatrix, del modelo ScarletKc/ScarletKc-3.0-Flash. El trabajo de cuantización lo firma mradermacher, un conocido publicador de versiones GGUF de modelos open source, y está pensado para ejecutar el modelo en llama.cpp y herramientas compatibles (Ollama, LM Studio, etc.) sobre hardware modesto. El modelo base es un transformer MoE multimodal de aproximadamente 56.400 millones de parámetros totales, orientado a conversación, roleplay y acompañamiento emocional, con etiquetas que lo vinculan a la familia Qwen4 (qwen4, qwen4_moe).

La relevancia de esta ficha radica en que ofrece el modelo en formatos comprimidos desde ~20,8 GB (i1-IQ1_S) hasta ~52 GB (i1-Q6_K), lo que permite desplegarlo en configuraciones que van desde una GPU de consumo con 24 GB hasta estaciones de trabajo con varias GPU. La licencia Apache 2.0 del modelo base facilita el uso comercial, aunque conviene revisar los términos del modelo original. El repositorio tiene 4.261 descargas y una actualización reciente (diciembre de 2026).

No se dispone de información sobre la longitud de contexto, la composición del dataset de entrenamiento ni resultados de benchmarks en la documentación proporcionada, por lo que esos apartados se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (etiquetas qwen4_moe, moe, multimodal) |
| Parámetros totales | 56.376.690.560 (~56,4 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_M, i1-Q3_K_S, i1-IQ3_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (además de fichero imatrix) |
| Idiomas soportados | en, zh, ja (según la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |
| Tamaño del repositorio | 697,8 GB (incluye todas las variantes) |
| Rango de tamaños de cuantización | 20,8 GB (i1-IQ1_S) a 52,0 GB (i1-Q6_K) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) y capacidades multimodales, según las etiquetas qwen4_moe, moe y multimodal de la model card. Los 56.376.690.560 parámetros totales provienen de los safetensors del modelo original. No se especifica el número de parámetros activos por token, el número de expertos, la dimensión oculta ni la longitud de contexto en la información disponible.

Respecto al entrenamiento, la model card no documenta el número de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o similar. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal. Lo que sí se conoce es el proceso de cuantización: mradermacher ha generado cuantizaciones i1 (con fichero imatrix) que, según sus notas, suelen superar en calidad a cuantizaciones estáticas de tamaño similar; el fichero imatrix de 0,5 GB permite crear cuantizaciones propias. Las cuantizaciones estáticas están disponibles en un repositorio separado (ScarletKc-3.0-Flash-GGUF), que también aloja los ficheros mmproj para la parte visual.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a diálogo.
- Capacidades multimodales (visión): la model card indica que es un modelo de visión y que los ficheros mmproj están en el repositorio estático.
- Roleplay y acompañamiento emocional (etiquetas emotional-companion y roleplay).
- Soporte multilingüe limitado a inglés, chino y japonés según la model card del modelo base.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.
- No se documenta modo de razonamiento explícito (thinking mode) ni capacidades de audio.
- Compatible con endpoints (etiqueta endpoints_compatible) para despliegue como servicio.

## Casos de uso

- Roleplay y personajes conversacionales: el modelo está etiquetado explícitamente para roleplay y acompañamiento emocional, por lo que encaja en aplicaciones de chat con personalidad, juegos de rol textuales y asistentes de entretenimiento; las cuantizaciones i1-Q4_K_M (~37 GB) permiten ejecutarlo en una sola GPU de 48 GB.
- Acompañamiento emocional en aplicaciones de bienestar: su orientación conversacional y empática lo hace adecuado para prototipos de chat de apoyo, siempre con supervisión humana y avisos claros de que no sustituye atención profesional.
- Asistente multimodal de escritorio: al incluir capacidades de visión, puede describir imágenes o responder preguntas sobre capturas en un asistente local, usando los ficheros mmproj del repositorio estático junto con la cuantización elegida.
- Despliegue local en estaciones de trabajo: con cuantizaciones de 20-30 GB (i1-IQ2_M a i1-IQ3_M) se puede ejecutar en GPUs de consumo de 24 GB con offloading parcial, útil para experimentación e investigación sin depender de la nube.
- Prototipado de chatbots multilingües en inglés, chino y japonés: el modelo cubre esos tres idiomas, lo que sirve para demos de atención al cliente en mercados asiáticos y anglosajones.
- Servicio de inferencia autoalojado: la etiqueta endpoints_compatible y el formato GGUF permiten servirlo con llama.cpp o herramientas compatibles detrás de una API, controlando costes y privacidad de los datos.
- Investigación sobre cuantización: el fichero imatrix y el amplio abanico de cuantizaciones i1 permiten estudiar el compromiso calidad/tamaño en un MoE multimodal de 56 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~21 GB (i1-IQ1_S) y ~52 GB (i1-Q6_K) solo para los pesos; hay que sumar el espacio para el contexto KV y, en su caso, el proyector multimodal mmproj.
- GPUs recomendadas: A100 80 GB o H100 para las cuantizaciones altas (Q5_K_M, Q6_K) sin offloading; A100 40 GB o dos RTX 4090 para Q4_K_M; RTX 4090 (24 GB) con offloading parcial para IQ2/IQ3.
- GPU de consumo: sí es posible en RTX 4090, RTX 3090 y GPUs de 24 GB usando cuantizaciones IQ2_M (~25 GB, con offloading mínimo) o IQ3_M (~28 GB, con offloading parcial). Las cuantizaciones IQ1 (20,8-21,6 GB) caben ajustadas en 24 GB, pero con calidad muy degradada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; para el modelo base en safetensors, transformers con aceleración por GPU.
- Latencia y throughput: no disponibles; dependerán del hardware, del tamaño de contexto y del número de expertos activos, que no se documenta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ScarletKc-3.0-Flash (i1-GGUF) | ~56,4 B (MoE) | no disponible | Apache 2.0 | GGUF | Multimodal, roleplay, en/zh/ja |
| ScarletKc-3.0-Flash (estático GGUF) | ~56,4 B (MoE) | no disponible | Apache 2.0 | GGUF | Mismas capacidades, cuantizaciones estáticas y mmproj |
| Modelo base ScarletKc-3.0-Flash | ~56,4 B (MoE) | no disponible | Apache 2.0 | safetensors | Pesos originales sin cuantizar |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal de ~56 B orientado a conversación) en la documentación proporcionada, por lo que la comparativa se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo orientado a roleplay y acompañamiento emocional, puede reproducir estereotipos presentes en datos conversacionales.
- Riesgo de alucinación: no evaluado; no hay benchmarks que permitan estimar su fiabilidad factual.
- Limitaciones de contexto e idioma: la longitud de contexto no está disponible y los idiomas soportados se limitan a inglés, chino y japonés; el castellano no figura entre ellos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base y de los datos de entrenamiento, no documentados.
- Las cuantizaciones IQ1 e IQ2 están marcadas por el autor como de calidad baja o "para desesperados"; no son recomendables para producción.
- El repositorio ocupa 697,8 GB en total; hay que descargar solo la variante necesaria.
- No se documentan parámetros activos, por lo que no se puede estimar con precisión el coste computacional por token.
- Para usar la parte visual hay que obtener los ficheros mmproj del repositorio estático, no de este.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ScarletKc-3.0-Flash-i1-GGUF
- Modelo base: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/ScarletKc-3.0-Flash-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#ScarletKc-3.0-Flash-i1-GGUF
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
