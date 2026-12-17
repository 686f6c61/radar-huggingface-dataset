# mradermacher/Favorite-Picks-26B-A4B-GGUF

## Resumen

Favorite-Picks-26B-A4B-GGUF es la version cuantizada en formato GGUF del modelo Sorihon/Favorite-Picks-26B-A4B, un merge de modelos publicado por el usuario Sorihon y convertido a GGUF por mradermacher. El sufijo A4B indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones de parametros activos por token, segun la convencion habitual de este tipo de nomenclatura.

El modelo esta orientado a conversacion en ingles (etiquetas `conversational`, `en`) y se distribuye en multiples niveles de cuantizacion, desde Q2_K (10,9 GB) hasta Q8_0 (27,7 GB), lo que permite desplegarlo en hardware muy diverso. Al tratarse de un merge comunitario sin model card tecnica detallada del autor original, la informacion sobre entrenamiento, contexto y licencia es limitada.

Su relevancia practica radica en que ofrece una alternativa cuantizada y ejecutable localmente con llama.cpp u Ollama de un modelo MoE de ~26B, con un coste de inferencia reducido gracias a sus ~4B parametros activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun nomenclatura A4B; detalles no disponibles |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B (inferido de la nomenclatura A4B; no confirmado en model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q6_K, Q8_0 (listado en model card; tambien se menciona IQ4_XS en comentarios internos) |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas) |
| Modelo base | Sorihon/Favorite-Picks-26B-A4B |
| Tamano del repositorio | 187,7 GB |
| Libreria | transformers (metadatos Hub) |

## Arquitectura y entrenamiento

El modelo es un merge generado con mergekit a partir de otros modelos, segun las etiquetas `mergekit` y `merge` de la model card. La nomenclatura A4B sugiere una arquitectura MoE con ~4B parametros activos sobre ~26B totales, pero no se dispone de informacion sobre el numero de expertos, la estrategia de enrutamiento ni la arquitectura interna concreta.

No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del modelo original. La model card de esta ficha corresponde unicamente al proceso de cuantizacion a GGUF realizado por mradermacher, que indica que las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles (etiqueta `conversational`).
- Compatible con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Capacidad de razonamiento y codigo: no documentada explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede ejecutarse en equipos de consumo mediante llama.cpp u Ollama con cuantizaciones Q4_K_M (17,3 GB), ofreciendo respuestas conversacionales sin depender de la nube.
- Prototipado de chatbots en estaciones de trabajo: con Q4_K_S (16,0 GB) o Q5_K_S (18,6 GB) cabe en GPUs de 24 GB como la RTX 4090, permitiendo iterar sobre prompts y flujos conversacionales.
- Evaluacion de modelos MoE en entornos de investigacion: al tener ~4B parametros activos, permite estudiar el comportamiento de arquitecturas MoE con coste de inferencia reducido frente a modelos densos de 26B.
- Despliegue en servidores con VRAM limitada: las cuantizaciones Q2_K (10,9 GB) y Q3_K_S (12,6 GB) permiten servir el modelo en GPUs de 12-16 GB, aunque con perdida de calidad.
- Generacion de texto en pipelines offline: integrable en flujos batch donde no se requiere conectividad externa ni licencias de API.
- Comparativas de cuantizacion: el repositorio ofrece nueve niveles de cuantizacion, util para medir el impacto de la compresion en calidad y velocidad en tareas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano del fichero GGUF mas overhead):
  - Q2_K: ~11-12 GB
  - Q3_K_S: ~13-14 GB
  - Q3_K_M: ~14-15 GB
  - Q3_K_L: ~15 GB
  - Q4_K_S: ~16-17 GB
  - Q4_K_M: ~17-18 GB
  - Q5_K_S: ~19-20 GB
  - Q6_K: ~23-24 GB
  - Q8_0: ~28-29 GB
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M/Q5_K_S/Q6_K; A100 40GB o H100 para Q8_0 y margen de contexto amplio; GPUs de 12-16 GB para Q2_K/Q3_K_S.
- Cabe en GPU de consumo: si, en RTX 4090 (hasta Q6_K) y en GPUs de 16 GB con cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles. Al ser MoE con ~4B parametros activos, se espera un throughput superior al de un modelo denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Favorite-Picks-26B-A4B-GGUF | ~26B totales / ~4B activos | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| Modelo base Sorihon/Favorite-Picks-26B-A4B | ~26B totales / ~4B activos | no disponible | no disponible | safetensors (presumible) | Hugging Face |
| Alternativas MoE de ~26B (p. ej. familia Mixtral-style) | ~26B totales / ~4B activos | no disponible en esta ficha | no disponible | GGUF y safetensors | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; las comparaciones de rendimiento, contexto y licencia no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un merge comunitario sin model card tecnica, no hay analisis de sesgos publicado.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni estudios de fiabilidad.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no esta disponible.
- Restricciones de licencia: la licencia no esta disponible, lo que impide confirmar si se permite uso comercial. Verificar con el autor del modelo base antes de usarlo en produccion.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria; las cuantizaciones ponderadas/imatrix no estaban disponibles; el repositorio ocupa 187,7 GB por incluir todos los niveles de cuantizacion.
- Al ser un merge, la calidad puede ser irregular y depende de los modelos de origen, que no se detallan en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Favorite-Picks-26B-A4B-GGUF
- Modelo base: https://huggingface.co/Sorihon/Favorite-Picks-26B-A4B
- Pagina de descargas del autor: https://hf.tst.eu/model#Favorite-Picks-26B-A4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
