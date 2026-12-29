# mradermacher/lexi-1.6B-GGUF

## Resumen

Lexi 1.6B-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo base Reallexi-llc/lexi-1.6B, publicada por el usuario mradermacher. Se trata de un modelo conversacional en ingles de aproximadamente 1.637 millones de parametros (1,64 B), orientado a generacion de texto y dialogos, que se distribuye en la biblioteca transformers y es compatible con endpoints.

La relevancia de esta publicacion radica en que facilita el despliegue local del modelo base en hardware de consumo mediante llama.cpp y derivados, ya que ofrece versiones cuantizadas desde Q2_K (0,8 GB) hasta f16 (3,4 GB). Al tratarse de una cuantizacion estatica del modelo original, no anade capacidades nuevas, pero reduce drasticamente los requisitos de memoria y permite ejecutar inferencia en CPU o GPU modestas.

La informacion disponible sobre arquitectura, datos de entrenamiento, contexto y licencia del modelo base es muy limitada: la model card solo identifica el modelo base, el idioma (ingles) y el origen de las cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer conversacional; detalles no publicados) |
| Parametros totales | 1.637.309.952 (aprox. 1,64 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna del modelo base Reallexi-llc/lexi-1.6B en la informacion disponible. Los metadatos del Hub indican que es un modelo de 1.637.309.952 parametros, etiquetado como conversacional (conversational) y compatible con endpoints, lo que sugiere un transformer decoder-only ajustado para dialogo, pero no se confirma el tipo de atencion, la longitud de contexto ni si emplea tecnicas como GQA o atencion lineal.

Tampoco hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT. La model card de esta publicacion se limita a documentar el proceso de cuantizacion: cuantizaciones estaticas generadas con un script de mradermacher a partir del modelo base en formato transformers, sin cuantizaciones ponderadas por imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles (etiqueta conversational).
- Uso como modelo base para ajuste fino o inferencia local tras cuantizacion.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue gestionado.
- Soporte de tool calling: no disponible en la informacion.
- Capacidades de agente o razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Vision, audio o modo thinking: no disponible en la informacion.

## Casos de uso

- Chatbot local en ingles para prototipos: con cuantizaciones Q4_K_M de 1,1 GB, el modelo puede ejecutarse en un portatil sin GPU dedicada mediante llama.cpp u Ollama, adecuado para pruebas de concepto de asistentes conversacionales.
- Generacion de texto offline en entornos sin conexion: al caber en menos de 2 GB en Q8_0, permite desplegar generacion de texto en dispositivos con recursos limitados donde no es viable un modelo mayor.
- Filtrado y clasificacion de texto en ingles: su tamano reducido permite procesar lotes de documentos en CPU con latencia controlada para tareas de etiquetado simple.
- Base para experimentos de ajuste fino (LoRA) en investigacion: el modelo base en transformers sirve como punto de partida economico para estudiar tecnicas de entrenamiento en modelos de menos de 2 B de parametros.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de 12 variantes GGUF permite medir el impacto de la cuantizacion en perplejidad y calidad de respuesta, util en pipelines de seleccion de cuantizacion para produccion.
- Integracion en aplicaciones de escritorio con llama.cpp: el formato GGUF y el soporte de multiples tamanos permiten elegir el equilibrio entre memoria (0,8 GB en Q2_K) y calidad (1,8 GB en Q8_0) segun el hardware del usuario final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,8 GB (Q2_K) y 3,4 GB (f16) solo para los pesos; anadir margen para la cache KV segun el contexto efectivo (longitud de contexto no disponible).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar las cuantizaciones Q4_K_M o Q5_K_M con margen; modelos como RTX 3050, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobrados para las variantes de menor tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas (Q4_K_M ocupa 1,1 GB); tambien es viable en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y otros runtimes compatibles con GGUF; el modelo base puede servirse con transformers, vLLM o TGI si se dispone del formato original.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Lexi 1.6B-GGUF (esta ficha) | 1,64 B | no disponible | no disponible | GGUF (12 cuantizaciones) | Hugging Face, 0 descargas, 1 like |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | ampliamente disponible |
| SmolLM2-1.7B-Instruct | 1,7 B | 8.192 tokens | Apache 2.0 | safetensors, GGUF | ampliamente disponible |

Los datos de Qwen2.5-1.5B-Instruct y SmolLM2-1.7B-Instruct se incluyen como referencia de categoria; no se dispone de resultados comparativos de rendimiento del modelo Lexi en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo ajustado para conversacion en ingles, cabe esperar sesgos propios de los datos de entrenamiento, no documentados.
- Riesgo de alucinacion: no cuantificado; los modelos de 1,6 B presentan habitualmente mayor tendencia a generar contenido incorrecto que modelos de mayor tamano, aunque no hay evaluaciones publicadas.
- Limitaciones de idioma: solo ingles segun los metadatos; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: la licencia no aparece en la informacion disponible, por lo que no puede confirmarse el uso comercial; debe consultarse la model card del modelo base Reallexi-llc/lexi-1.6B antes de desplegarlo en produccion.
- Caveats de produccion: el repositorio tiene 0 descargas y 1 like, lo que indica un modelo poco validado por la comunidad; no hay benchmarks publicados. Las cuantizaciones inferiores a Q4 (Q2_K, Q3_K_*) degradan la calidad de forma notable segun la documentacion de referencia incluida en la model card. No hay cuantizaciones ponderadas por imatrix disponibles.

## Enlaces

- Hugging Face (cuantizaciones GGUF): https://huggingface.co/mradermacher/lexi-1.6B-GGUF
- Modelo base: https://huggingface.co/Reallexi-llc/lexi-1.6B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#lexi-1.6B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
