# mradermacher/Gemma2-Eclipse-9B-GGUF

## Resumen

Gemma2-Eclipse-9B-GGUF es la version cuantizada en formato GGUF del modelo Gemma2-Eclipse-9B, un merge de modelos de la familia Gemma 2 de Google realizado por el usuario mpasila mediante mergekit y redistribuido en cuantizaciones por mradermacher. El modelo base tiene 9.241.705.984 parametros, lo que lo situa en la categoria de modelos de ~9B orientados a conversacion en ingles.

La relevancia de esta ficha reside en que ofrece cuantizaciones GGUF listas para usar con llama.cpp, Ollama y otros motores de inferencia local, cubriendo desde Q2_K (3,9 GB) hasta f16 (18,6 GB). Esto permite desplegar un modelo de 9B en GPUs de consumo con cuantizaciones Q4_K_M o Q5_K_M, algo inviable con los pesos en precision completa.

No obstante, la informacion disponible es limitada: no se publican detalles sobre la arquitectura interna del merge, los datos de entrenamiento, la licencia ni resultados de benchmarks, por lo que varias secciones de esta ficha indican explicitamente "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de la familia Gemma 2; detalles del merge no disponibles) |
| Parametros totales | 9.241.705.984 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (tambien disponibles variantes i1/imatrix en el repositorio Gemma2-Eclipse-9B-i1-GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (transformers, gguf) |

## Arquitectura y entrenamiento

El modelo es un merge generado con mergekit a partir de modelos de la familia Gemma 2, segun las etiquetas del repositorio (mergekit, merge). El autor del merge es mpasila y el repositorio original es mpasila/Gemma2-Eclipse-9B. mradermacher se limita a generar las cuantizaciones estaticas en GGUF a partir de los pesos originales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la receta exacta del merge (por ejemplo, si es SLERP, TIES, DARE o linear), ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del merge. La cuantizacion se realizo con el flujo habitual de mradermacher (convert_type: hf, output_tensor_quantised), y existe una variante adicional con cuantizaciones ponderadas/imatrix en el repositorio Gemma2-Eclipse-9B-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles (tag: conversational).
- Razonamiento y respuesta a instrucciones, heredado del modelo base Gemma 2.
- Soporte de cuantizacion para inferencia local en CPU y GPU via GGUF.
- Compatibilidad con endpoints (tag: endpoints_compatible).
- Capacidades multilingues: limitadas al ingles segun los metadatos (language: en).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede ejecutarse con llama.cpp u Ollama en una GPU de consumo usando la cuantizacion Q4_K_M (5,9 GB), adecuado para prototipos de chatbots personales sin depender de la nube.
- Generacion de texto en entornos con recursos limitados: la cuantizacion Q2_K (3,9 GB) permite ejecutar el modelo en equipos con poca VRAM o incluso en CPU, sacrificando calidad por viabilidad.
- Evaluacion de merges de modelos: investigadores que quieran comparar el comportamiento de un merge de Gemma 2 frente al modelo original pueden usar estas cuantizaciones para pruebas rapidas sin descargar los pesos completos en f16.
- Integracion en pipelines de inferencia con endpoints compatibles: la etiqueta endpoints_compatible sugiere que puede servirse a traves de APIs compatibles con OpenAI, util para entornos de desarrollo que requieren un endpoint local.
- Experimentacion con tecnicas de cuantizacion: la disponibilidad de 12 variantes (desde Q2_K hasta f16) permite medir el impacto de la cuantizacion en perplejidad y calidad de respuesta, usando la grafica de comparacion referenciada en la model card.
- Despliegue en estaciones de trabajo sin GPU dedicada: con Q3_K_S (4,4 GB) o Q4_K_S (5,6 GB) el modelo puede correr en CPU con llama.cpp para tareas de generacion de texto no criticas en latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de cuantizacion): Q2_K ~3,9 GB; Q3_K_S ~4,4 GB; Q3_K_M ~4,9 GB; Q3_K_L ~5,2 GB; IQ4_XS ~5,3 GB; Q4_K_S ~5,6 GB; Q4_K_M ~5,9 GB; Q5_K_S ~6,6 GB; Q5_K_M ~6,7 GB; Q6_K ~7,7 GB; Q8_0 ~9,9 GB; f16 ~18,6 GB. A estas cifras hay que sumar el overhead de contexto y del motor de inferencia.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, las cuantizaciones Q4_K_M y Q5_K_M encajan en GPUs de consumo con 8-12 GB de VRAM; Q8_0 requiere ~10 GB y f16 ~19 GB, lo que exige GPUs de gama alta o profesionales.
- Cabe en consumer GPU: si, en cuantizaciones Q2_K a Q5_K_M en GPUs de 6-8 GB o superiores; Q6_K y Q8_0 en GPUs de 10-12 GB; f16 no cabe en GPUs de consumo tipicas.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; el repositorio tambien declara library_name: transformers y endpoints_compatible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma2-Eclipse-9B-GGUF (este) | 9.241.705.984 | no disponible | no disponible | GGUF | Merge cuantizado, solo ingles |
| mpasila/Gemma2-Eclipse-9B | 9.241.705.984 | no disponible | no disponible | safetensors (modelo base) | Modelo original del merge |
| Gemma 2 9B (Google) | ~9.000.000.000 | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | safetensors, GGUF | Modelo base de la familia; comparativa no verificada con datos de esta ficha |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa fiable con alternativas; los datos de la fila de Gemma 2 9B son orientativos y no provienen de la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al ser un merge de Gemma 2, hereda los sesgos del modelo base, pero no se documentan.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; no hay evaluaciones publicadas para este merge.
- Limitaciones de contexto o idioma: el modelo declara unicamente ingles (language: en); no se especifica la longitud de contexto.
- Restricciones de licencia para uso comercial: la licencia no esta disponible en los metadatos, por lo que no se puede confirmar si el uso comercial esta permitido. Es imprescindible verificar la licencia del modelo base mpasila/Gemma2-Eclipse-9B y de Gemma 2 antes de usarlo en produccion.
- Caveats para produccion: al tratarse de un merge no oficial y con documentacion escasa, no hay garantias de calidad ni de soporte; las cuantizaciones de baja precision (Q2_K, Q3_K_M marcada como "lower quality") degradan notablemente la calidad. La model card advierte que Q3_K_M es de calidad inferior y que f16 es "overkill".
- El repositorio ocupa 83,5 GB en total, lo que refleja la suma de todas las variantes; descargar solo la cuantizacion necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma2-Eclipse-9B-GGUF
- Modelo base: https://huggingface.co/mpasila/Gemma2-Eclipse-9B
- Cuantizaciones i1/imatrix: https://huggingface.co/mradermacher/Gemma2-Eclipse-9B-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Gemma2-Eclipse-9B-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
