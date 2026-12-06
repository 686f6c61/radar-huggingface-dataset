# mradermacher/lightning-pro-v1.0-GGUF

## Resumen

Lightning Pro v1.0 es un modelo de lenguaje de 23.572.403.200 parámetros (aproximadamente 23,6 mil millones) desarrollado originalmente por el usuario hihellofine y distribuido en formato GGUF por mradermacher, un conocido cuantizador de la comunidad de Hugging Face. El repositorio que nos ocupa contiene únicamente las versiones cuantizadas del modelo original, pensadas para su uso con llama.cpp y herramientas compatibles, no los pesos en precisión completa.

El modelo está etiquetado como conversacional y multimodal (incluye ficheros mmproj para el proyector de visión), está orientado al idioma inglés y se distribuye bajo una licencia no especificada en la información disponible. La relevancia de esta ficha radica en que permite evaluar rápidamente si el modelo encaja en un despliegue local con hardware de consumo, dado que sus cuantizaciones van desde los 9 GB (Q2_K) hasta los 25,2 GB (Q8_0).

No se dispone de información sobre arquitectura interna, datos de entrenamiento, longitud de contexto ni resultados de benchmarks en la documentación proporcionada; la model card del cuantizador se limita a listar los ficheros generados y a remitir al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformers; detalles internos no publicados en la informacion disponible) |
| Parametros totales | 23.572.403.200 (23,6 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; proyector multimodal en mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base se distribuye presumiblemente en safetensors via transformers |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base hihellofine/lightning-pro-v1.0 en la documentacion disponible. El repositorio GGUF indica que la conversion se realizo con convert_type hf y quantize_version 2, lo que sugiere un transformer estandar exportado desde transformers, pero no se confirma el tipo de atencion, el esquema de normalizacion ni si emplea tecnicas como atencion lineal o decodificacion especulativa.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones. La presencia de ficheros mmproj (multi-modal supplement) indica que el modelo incorpora un proyector visual, por lo que fue entrenado o adaptado para tareas de vision-lenguaje, aunque no se detalla el codificador visual empleado. El cuantizador senala que no hay cuantizaciones ponderadas con imatrix disponibles en el momento de la publicacion, solo cuantizaciones estaticas.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta conversational del repositorio.
- Procesamiento multimodal: los ficheros mmproj permiten alimentar imagenes junto con texto en pipelines compatibles con llama.cpp.
- Razonamiento y respuesta multi-turno: el formato conversacional sugiere soporte para dialogos, aunque no se documentan modos de pensamiento explicitos ni etiquetas think.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta language: en.
- Capacidades especiales (vision, audio, thinking mode): vision confirmada por los ficheros mmproj; audio y thinking mode no disponibles.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede desplegarse con llama.cpp u Ollama en una estacion de trabajo con GPU de 24 GB usando Q4_K_M (14,4 GB), gestionando dialogos multi-turno sin depender de la nube.
- Descripcion de imagenes y VQA offline: gracias a los ficheros mmproj, se puede integrar en un pipeline de vision-lenguaje para etiquetar o describir imagenes en entornos con requisitos de privacidad, siempre que se valide la calidad del proyector.
- Prototipado rapido de chatbots: la disponibilidad de cuantizaciones desde 9 GB permite probar el modelo en portatiles con GPU consumer (por ejemplo, RTX 4070 con 12 GB usando Q3_K_M o IQ4_XS) antes de escalar a produccion.
- Generacion de texto asistida en herramientas de escritorio: integracion en editores o asistentes locales mediante la API compatible con OpenAI que exponen llama.cpp y servidores derivados.
- Experimentacion academica con modelos multimodal de ~23 B: util para comparar el comportamiento de un modelo conversacional con vision frente a alternativas de tamano similar en tareas controladas.
- Filtrado y resumen de documentacion en ingles: el modelo puede emplearse para resumir articulos o informes en un pipeline batch, eligiendo Q8_0 (25,2 GB) si se dispone de una A100 o H100 y se prioriza calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~9 GB; Q3_K_S ~10,5 GB; Q3_K_M ~11,6 GB; Q3_K_L ~12,5 GB; IQ4_XS ~13 GB; Q4_K_S ~13,6 GB; Q4_K_M ~14,4 GB; Q5_K_S ~16,4 GB; Q5_K_M ~16,9 GB; Q6_K ~19,4 GB; Q8_0 ~25,2 GB. Anadir 0,6-1 GB si se usa el proyector multimodal y varios GB adicionales para la cache KV segun contexto.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M/Q5_K_M con contexto moderado; A100 40 GB o H100 para Q8_0 con contexto largo; RTX 3090/4080 (16-24 GB) para cuantizaciones Q3-Q5.
- Cabe en GPU consumer: si, en RTX 3060 12 GB con Q3_K_M o IQ4_XS (ajustando contexto), y en RTX 4070/4080/4090 con Q4_K_M o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de OpenAI basados en llama.cpp; vLLM y TGI requeririan los pesos en safetensors del modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa con alternativas de tamano similar.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar el repositorio del modelo base antes de desplegarlo en produccion.
- Solo ingles: el modelo no esta entrenado ni evaluado para castellano ni otros idiomas, por lo que su uso en espanol producira resultados de calidad incierta.
- Ausencia de benchmarks: no hay evidencia publica de rendimiento en MMLU, HumanEval, GSM8K ni tareas multimodales, lo que impide estimar su calidad frente a alternativas.
- Riesgo de alucinacion: inherente a los modelos generativos; sin evaluaciones publicadas no se puede acotar su tasa de error.
- Sesgos desconocidos: al no documentarse la composicion del dataset de entrenamiento, no es posible evaluar sesgos de genero, raza o ideologicos.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M pueden degradar notablemente la coherencia; el propio cuantizador marca Q3_K_M como lower quality.
- Sin cuantizaciones imatrix: la calidad de las cuantizaciones estaticas puede ser inferior a la de variantes ponderadas, especialmente en Q4 y Q5.
- Contexto desconocido: no se puede planificar el uso en tareas de contexto largo sin conocer la ventana real del modelo base.
- Modelo de nicho con pocas descargas (54) y sin likes: escasa validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/lightning-pro-v1.0-GGUF
- Modelo base: https://huggingface.co/hihellofine/lightning-pro-v1.0
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#lightning-pro-v1.0-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
