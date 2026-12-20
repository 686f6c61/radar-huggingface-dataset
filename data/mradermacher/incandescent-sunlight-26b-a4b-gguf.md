# mradermacher/Incandescent-Sunlight-26B-A4B-GGUF

## Resumen

Incandescent-Sunlight-26B-A4B-GGUF es la version cuantizada en formato GGUF del modelo Sorihon/Incandescent-Sunlight-26B-A4B, un modelo de lenguaje de tipo mezcla de expertos (MoE) con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones de parametros activos por token, segun indica su nombre. El modelo base fue creado mediante tecnicas de fusion de modelos (merge) con la herramienta mergekit, y esta version ha sido producida por mradermacher, conocido por publicar cuantizaciones GGUF de modelos abiertos para su uso en llama.cpp y entornos de inferencia local.

El modelo esta orientado a tareas conversacionales y solo declara soporte para el idioma ingles. Su relevancia practica reside en que, al ser un modelo MoE con solo unos 4.000 millones de parametros activos, ofrece un coste computacional por token propio de un modelo mucho mas pequeno, mientras que la cuantizacion GGUF permite ejecutarlo en hardware de consumo con distintos niveles de compresion, desde Q2_K (10,9 GB) hasta Q8_0 (27,7 GB).

La ficha se centra en la informacion disponible en el repositorio de Hugging Face: la model card del cuantizador, los metadatos del Hub y la lista de cuantizaciones publicadas. No se dispone de informacion detallada sobre el entrenamiento del modelo base ni sobre su licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun el sufijo A4B del nombre; detalles de la arquitectura no disponibles |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B (segun el sufijo A4B; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; tambien disponibles cuantizaciones ponderadas/imatrix en el repo i1-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base se distribuye en formato de transformers |
| Tamano del repo | 187,7 GB |
| Modelo base | Sorihon/Incandescent-Sunlight-26B-A4B |
| Herramienta de fusion | mergekit |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es una fusion (merge) realizada con mergekit, una libreria para combinar pesos de modelos de lenguaje. El nombre del modelo indica una arquitectura de mezcla de expertos con 26.000 millones de parametros totales y aproximadamente 4.000 millones de parametros activos por token, lo que sugiere un modelo de tipo sparse MoE con un subconjunto de expertos activado en cada paso. Los detalles concretos de la arquitectura (numero de capas, numero de expertos, dimension de las cabezas de atencion) no estan disponibles en la informacion proporcionada.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de tecnicas como RLHF o DPO. Al tratarse de una fusion de modelos, el entrenamiento original corresponde a los modelos fuente combinados, pero no se identifican en la informacion disponible. La cuantizacion GGUF ha sido generada por mradermacher con cuantizacion estatica de tensores (output_tensor_quantised: 1) y sin cuantizacion del proyector multimodal (skip_mmproj: 1), lo que sugiere que el modelo base podria no incluir componentes multimodales o que estos se omiten en la cuantizacion.

## Capacidades

- Generacion de texto en ingles con fines conversacionales (etiqueta "conversational").
- Razonamiento y generacion de codigo: no confirmado por la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo de razonamiento extendido (thinking mode): no disponible.
- Vision o audio: no disponible; la marca skip_mmproj sugiere que no se incluye proyector multimodal en la cuantizacion.
- Compatibilidad con endpoints de inferencia (etiqueta "endpoints_compatible").

## Casos de uso

- Chat conversacional local en ingles: el modelo puede desplegarse con llama.cpp u Ollama en una estacion de trabajo con GPU de consumo, usando cuantizaciones Q4_K_M (17,3 GB) o Q5_K_M (19,7 GB), para asistentes conversacionales en ingles sin depender de la nube.
- Prototipado de aplicaciones de IA en equipos con VRAM limitada: al ser un MoE con ~4B de parametros activos, la latencia por token es inferior a la de un modelo denso de 26B, lo que lo hace adecuado para iterar rapidamente en pruebas de concepto.
- Evaluacion de modelos fusionados: investigadores interesados en el efecto de las fusiones con mergekit pueden usar esta version GGUF para comparar el comportamiento del modelo fusionado frente a los modelos originales en tareas de generacion de texto.
- Inferencia en CPU: las cuantizaciones Q2_K (10,9 GB) y Q3_K_S (12,6 GB) permiten ejecutar el modelo en maquinas sin GPU dedicada con suficiente RAM, aunque con perdida de calidad.
- Servidores de bajo coste con endpoints compatibles: la etiqueta "endpoints_compatible" indica que el modelo puede servirse a traves de infraestructuras de inferencia compatibles con la API de transformers, util para desplegar un chatbot interno en ingles.
- Generacion de texto por lotes sin requisitos de baja latencia: el modelo puede procesar volumenes de texto en ingles en pipelines offline donde el coste por token es el criterio principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache): Q2_K ~10,9 GB; Q3_K_S ~12,6 GB; Q3_K_M ~13,7 GB; Q3_K_L ~14,2 GB; IQ4_XS ~14,6 GB; Q4_K_S ~16,0 GB; Q4_K_M ~17,3 GB; Q5_K_S ~18,6 GB; Q5_K_M ~19,7 GB; Q6_K ~23,3 GB; Q8_0 ~27,7 GB.
- GPU recomendadas: no disponibles de forma especifica; por tamano de pesos, las cuantizaciones Q4 y Q5 encajan en GPUs de 24 GB (por ejemplo, RTX 4090 o A5000) dejando margen para el contexto; Q8_0 requiere 32 GB o mas (A100 40 GB, H100, RTX 5090 o similar).
- Caben en GPU de consumo: si, las cuantizaciones Q2_K a Q5_K_M caben en GPUs de 16-24 GB (RTX 4080, RTX 4090); Q6_K y Q8_0 requieren GPUs de gama alta o profesionales.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers y endpoints de inferencia.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con ~4B de parametros activos, se espera un throughput superior al de un modelo denso de 26B con el mismo hardware, pero no hay mediciones publicadas en la informacion disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La siguiente tabla recoge unicamente los datos disponibles del modelo y deja como "no disponible" los campos de comparacion que no se pueden verificar:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Incandescent-Sunlight-26B-A4B-GGUF | ~26B | ~4B (segun nombre) | No disponible | No disponible | GGUF en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser una fusion de modelos en ingles, es probable que herede los sesgos de los modelos fuente, pero no se documentan.
- Riesgo de alucinacion: no cuantificado; no hay evaluaciones publicadas.
- Limitaciones de contexto o idioma: el modelo solo declara soporte para ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia para uso comercial: la licencia no esta disponible en la informacion proporcionada, por lo que debe verificarse en el repositorio del modelo base antes de cualquier uso comercial.
- Caveats para produccion: al ser una cuantizacion estatica de un modelo fusionado, la calidad puede degradarse respecto al modelo base, especialmente en cuantizaciones bajas (Q2_K, Q3_K_S); no hay evaluaciones de calidad publicadas para estas cuantizaciones. El repo ocupa 187,7 GB, lo que implica descargas grandes si se quieren varias cuantizaciones.
- El modelo base es una fusion con mergekit; la procedencia y el comportamiento de los modelos fuente no estan documentados en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Incandescent-Sunlight-26B-A4B-GGUF
- Modelo base: https://huggingface.co/Sorihon/Incandescent-Sunlight-26B-A4B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Incandescent-Sunlight-26B-A4B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Incandescent-Sunlight-26B-A4B-GGUF
- Solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
