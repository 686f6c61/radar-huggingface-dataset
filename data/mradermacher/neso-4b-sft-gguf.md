# mradermacher/Neso-4B-SFT-GGUF

## Resumen

Neso-4B-SFT-GGUF es la version cuantizada en formato GGUF del modelo MarshCurrant/Neso-4B-SFT, un modelo de vision-lenguaje orientado a robotica y entrenado mediante fine-tuning supervisado. La cuantizacion la ha realizado mradermacher, un conocido publicador de cuantizaciones GGUF para la comunidad de inferencia local. El modelo base cuenta con 4.205.751.296 parametros de pesos completos (aproximadamente 4,2 mil millones) y esta etiquetado para la libreria transformers con soporte conversacional.

El modelo resuelve tareas de percepcion visual combinada con generacion de lenguaje en el ambito de la robotica, lo que lo hace relevante para quienes necesitan desplegar modelos multimodal en hardware de consumo mediante llama.cpp u otros runtimes compatibles con GGUF. El repo incluye tanto los pesos del lenguaje cuantizados en multiples niveles (de Q2_K a f16) como ficheros mmproj para el codificador multimodal, lo que permite una inferencia multimodal completa en local.

La informacion disponible sobre el modelo base es escasa: no se publican detalles sobre arquitectura interna, longitud de contexto, datos de entrenamiento mas alla del dataset molinx-ai/Neso-18K, ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo vision-lenguaje, etiquetado como robotics/vision-language) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base MarshCurrant/Neso-4B-SFT) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base. Las etiquetas de la model card indican que se trata de un modelo vision-lenguaje (vision-language) con pipeline de robotica, entrenado mediante supervised fine-tuning (SFT) sobre el dataset molinx-ai/Neso-18K. El modelo base es MarshCurrant/Neso-4B-SFT, del cual esta publicacion es una cuantizacion estatica.

La cuantizacion se ha realizado con quantize_version 2 y output_tensor_quantised 1, con conversion de tipo hf. No se han publicado cuantizaciones ponderadas ni imatrix para este modelo en el momento de la ficha. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta conversational).
- Procesamiento de vision-lenguaje: el repo incluye ficheros mmproj (Q8_0 y f16) que actuan como suplemento multimodal, lo que indica soporte de entrada de imagenes junto con texto.
- Orientado a tareas de robotica, segun el pipeline declarado.
- Fine-tuning supervisado sobre el dataset Neso-18K.
- No se documentan capacidades de tool calling, function calling, agentes, modo thinking, audio ni razonamiento multi-paso.

## Casos de uso

- Robotica de laboratorio con vision: el modelo puede recibir imagenes de camaras y generar descripciones o instrucciones en lenguaje natural, aprovechando los ficheros mmproj para la parte visual y los quants Q4_K_M o Q5_K_M para el modelo de lenguaje en un equipo con GPU de consumo.
- Asistente visual embebido en estaciones de trabajo: al ser un modelo de 4,2B parametros cuantizado a Q4 (2,8 GB), puede ejecutarse en portatiles con GPU de 8 GB o incluso en CPU via llama.cpp, sirviendo como asistente de descripcion de escenas o interpretacion de imagenes tecnicas.
- Prototipado rapido de pipelines de robotica: investigadores que necesiten validar una idea de vision-lenguaje antes de invertir en modelos mayores pueden desplegar la version Q4_K_S (2,7 GB) en una RTX 3060 o similar y medir latencia real.
- Clasificacion y anotacion de imagenes en ingles: el modelo puede usarse para generar etiquetas o descripciones de imagenes en un pipeline de curacion de datos, dado su soporte de vision y su tamano reducido.
- Despliegue en entornos con restricciones de memoria: la disponibilidad de quants Q2_K (2,1 GB) y Q3_K_S (2,2 GB) permite ejecutar el modelo en dispositivos con menos de 4 GB de VRAM, aunque con perdida de calidad.
- Integracion en aplicaciones conversacionales multimodal: la etiqueta conversational y el formato GGUF facilitan su uso con runtimes como llama.cpp u Ollama para chats que aceptan imagenes como entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del lenguaje): Q2_K ~2,1 GB; Q3_K_S ~2,2 GB; Q4_K_S e IQ4_XS ~2,7 GB; Q4_K_M ~2,8 GB; Q5_K_M ~3,2 GB; Q6_K ~3,6 GB; Q8_0 ~4,6 GB; f16 ~8,5 GB. A esto hay que sumar el mmproj (0,5 GB en Q8_0 o 0,8 GB en f16) y el espacio de contexto KV cache.
- GPU recomendadas: para Q4_K_M con mmproj Q8_0, una GPU con 6-8 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 2070). Para Q8_0 o f16 se recomienda RTX 4090 o GPUs de datacenter (A100, H100) si se busca mayor velocidad.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas para cuantizaciones Q4/Q5; en 4 GB solo con Q2_K/Q3_K y contexto reducido.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF y mmproj para vision (llama.cpp con soporte multimodal). No se indica compatibilidad con vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Neso-4B-SFT-GGUF | 4,2B | no disponible | no disponible | GGUF | Vision-lenguaje, robotica, solo ingles |
| Modelo base MarshCurrant/Neso-4B-SFT | 4,2B | no disponible | no disponible | safetensors | Version sin cuantizar |
| Alternativas de ~4B vision-lenguaje | no disponible | no disponible | no disponible | no disponible | No se identifican comparables concretos en la informacion proporcionada |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base MarshCurrant/Neso-4B-SFT antes de usarlo en produccion.
- Solo ingles: el modelo esta etiquetado unicamente para el idioma ingles, por lo que no se recomienda su uso en castellano u otros idiomas sin evaluacion previa.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, por lo que el rendimiento real en tareas de robotica o vision es desconocido.
- Riesgo de alucinacion: al ser un modelo SFT de 4,2B sin datos de evaluacion, la fiabilidad factual no esta garantizada.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M estan marcadas en la model card como de menor calidad; para produccion se recomienda Q4_K_M o superior.
- Sin cuantizaciones ponderadas/imatrix: el autor indica que no estan disponibles, lo que puede afectar la calidad relativa de los quants pequenos.
- Contexto desconocido: no se puede planificar el uso en conversaciones largas sin conocer la ventana real del modelo base.
- Repo de 40,3 GB: incluye todos los quants y mmproj, por lo que la descarga completa es pesada; conviene descargar solo el quant deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Neso-4B-SFT-GGUF
- Modelo base: https://huggingface.co/MarshCurrant/Neso-4B-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/molinx-ai/Neso-18K
- Pagina de descarga del autor: https://hf.tst.eu/model#Neso-4B-SFT-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
