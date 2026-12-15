# mradermacher/Experiment26Yam_ShadowCalme-GGUF

## Resumen

Experiment26Yam_ShadowCalme-GGUF es la version cuantizada en formato GGUF del modelo de lenguaje Experiment26Yam_ShadowCalme, desarrollado por MaziyarPanahi y cuantizado por mradermacher. Se trata de un modelo de tipo merge (fusion de pesos) orientado a generacion de texto en ingles, con aproximadamente 7.240 millones de parametros, lo que lo situa en la categoria de modelos de ~7B ampliamente utilizables en hardware de consumo.

El modelo base es un merge experimental (la nomenclatura "Experiment26" sugiere una serie de experimentos de fusion de modelos), y esta version GGUF facilita su despliegue en entornos locales mediante llama.cpp, Ollama y otras herramientas compatibles con GGUF. La relevancia de esta ficha radica en que ofrece una alternativa cuantizada y ligera de un modelo de 7B con licencia Apache 2.0, permitiendo su uso comercial sin restricciones significativas.

La informacion disponible sobre el modelo es limitada: no se detallan la arquitectura interna, los datos de entrenamiento ni los benchmarks. La ficha se completa con los datos verificables de los metadatos del Hub y de la model card, indicando explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante; inferida por el formato y tamano) |
| Parametros totales | 7.241.732.096 (~7,24B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en Safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base. Por el numero de parametros (~7,24B) y el formato de despliegue (transformers, GGUF), se trata presumiblemente de un transformer decoder-only de la familia de modelos de ~7B, pero la model card no especifica capas, dimensiones de atencion, tipo de atencion (MHA/GQA/MQA) ni mecanismo de posicionamiento.

El modelo es un merge, es decir, una fusion de pesos de otros modelos, segun la etiqueta "merge" presente en los metadatos del Hub y en la model card. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o SFT. Tampoco se describen innovaciones tecnicas como decodificacion especulativa o atencion lineal. La cuantizacion GGUF fue realizada por mradermacher mediante conversion estatica (quantize_version: 2, output_tensor_quantised: 1), sin cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto en ingles, orientada a tareas generales de lenguaje natural.
- Razonamiento y respuesta a instrucciones (capacidad inferida por el formato de modelo de chat/merge, aunque no se documenta explicitamente).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun los metadatos (language: en).
- No se documentan capacidades especiales como modo thinking, vision o audio.

## Casos de uso

- Generacion de texto local en estaciones de trabajo: el modelo puede ejecutarse en formato GGUF con llama.cpp u Ollama para tareas de redaccion y resumen en ingles, aprovechando su tamano de ~7B que cabe en GPUs de consumo.
- Prototipado rapido de aplicaciones de chat: al ser un modelo de ~7B con licencia Apache 2.0, es adecuado para experimentar con pipelines de generacion de texto en entornos de desarrollo sin coste de licencia.
- Fine-tuning y experimentacion academica: el modelo base en Safetensors permite ajuste fino supervisado para investigacion en procesamiento de lenguaje natural, y las cuantizaciones GGUF facilitan la evaluacion rapida en distintos niveles de precision.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q2_K (2,8 GB) y Q3_K_S (3,3 GB) permiten ejecutar el modelo en GPUs con 4-6 GB de VRAM o incluso en CPU, util para demos y pruebas de concepto.
- Evaluacion comparativa de merges: al tratarse de un modelo experimental de fusion, puede usarse para estudiar el efecto de distintas tecnicas de merge en el rendimiento de modelos de ~7B.
- Generacion de texto en ingles para aplicaciones de bajo presupuesto: con licencia Apache 2.0 y cuantizaciones ligeras, es una opcion para integrar generacion de texto en productos comerciales sin restricciones de licencia, siempre que el caso de uso se limite al ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~2,8 GB; Q3_K_S ~3,3 GB; Q4_K_M ~4,5 GB; Q5_K_M ~5,2 GB; Q6_K ~6,0 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB (tamanos de archivo, que aproximan el uso de memoria).
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores, una GPU con 8 GB de VRAM (RTX 3060 Ti, RTX 4060) es suficiente; para f16 se recomienda una GPU con 16 GB o mas (RTX 4080, A100, H100).
- Cabe en GPU de consumo: si, en practicamente todas las GPUs modernas con 8 GB o mas usando cuantizaciones Q4/Q5; las cuantizaciones Q2/Q3 caben en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (compatible segun tags), y cualquier runtime compatible con GGUF. El modelo base en Safetensors puede desplegarse con transformers y vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales con alternativas genericas de ~7B en formato GGUF.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Experiment26Yam_ShadowCalme-GGUF | ~7,24B | No disponible | Apache 2.0 | GGUF | Merge experimental, solo ingles |
| Mistral-7B-Instruct (GGUF) | ~7,24B | 32K (segun variante) | Apache 2.0 | GGUF | Referencia de la categoria, multilingue parcial |
| Llama-3.1-8B-Instruct (GGUF) | ~8B | 128K | Llama 3.1 Community | GGUF | Mayor contexto, licencia con restricciones |
| Qwen2.5-7B-Instruct (GGUF) | ~7,6B | 128K | Apache 2.0 | GGUF | Multilingue, contexto amplio |

La comparativa se basa unicamente en datos publicos de los modelos de referencia; no se dispone de benchmarks del modelo evaluado para comparar rendimiento real.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un merge experimental sin model card detallada, no se conocen los sesgos del dataset de entrenamiento.
- Riesgo de alucinacion: no evaluado; al no haber benchmarks publicados, no se puede estimar su fiabilidad.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles segun los metadatos; la longitud de contexto no esta documentada, lo que impide planificar aplicaciones que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones significativas, pero el modelo base es un merge cuyos componentes originales podrian tener licencias distintas no documentadas; conviene verificar el modelo base antes de uso comercial.
- Caveats para produccion: no hay benchmarks, no se documenta soporte de tool calling ni agentes, y el modelo es experimental ("Experiment26"), por lo que no se recomienda su uso en produccion sin evaluacion previa. Las cuantizaciones Q3_K_M estan marcadas como "lower quality" por el cuantizador.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Experiment26Yam_ShadowCalme-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/Experiment26Yam_ShadowCalme
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Experiment26Yam_ShadowCalme-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
