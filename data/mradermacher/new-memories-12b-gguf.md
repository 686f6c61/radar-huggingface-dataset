# mradermacher/New-Memories-12B-GGUF

## Resumen

New-Memories-12B-GGUF es la version cuantizada en formato GGUF del modelo New-Memories-12B, un modelo de lenguaje de 12.247.813.120 parametros (~12,2 B) publicado por el usuario Sorihon y convertido a GGUF por mradermacher. El modelo base se ha creado mediante mergekit, es decir, es el resultado de fusionar varios modelos existentes (un "merge") en lugar de entrenarse desde cero, y esta orientado a uso conversacional en ingles.

La ficha corresponde al repositorio de cuantizaciones estaticas de mradermacher, que ofrece 11 variantes GGUF desde Q2_K (4,9 GB) hasta Q8_0 (13,1 GB), lo que permite ejecutar el modelo en hardware muy diverso, desde GPUs de consumo hasta servidores. El repositorio acumula 1.607 descargas y no registra likes, lo que sugiere un modelo de nicho o experimental dentro de la comunidad de merges.

Su relevancia practica radica en que permite desplegar un modelo de 12 B en local con llama.cpp, Ollama o cualquier runtime compatible con GGUF, sin necesidad de GPUs de gran VRAM. No obstante, la informacion disponible sobre el modelo base (arquitectura exacta, datos de entrenamiento, licencia, benchmarks) es muy limitada, por lo que debe tratarse como un modelo a evaluar con cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base creado con mergekit; arquitectura del modelo subyacente no especificada) |
| Parametros totales | 12.247.813.120 (~12,2 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); versiones ponderadas/imatrix en el repo i1-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base esta en formato transformers/Hugging Face |
| Tamano del repositorio | 84,7 GB (todas las cuantizaciones) |
| Modelo base | Sorihon/New-Memories-12B |
| Libreria | transformers |
| Pipeline | No disponible |
| Etiquetas | transformers, gguf, mergekit, merge, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo base, Sorihon/New-Memories-12B, se ha generado con mergekit, una herramienta de fusion de modelos que combina los pesos de dos o mas modelos preentrenados mediante tecnicas como SLERP, TIES, DARE o passthrough. Esto implica que el modelo no se ha entrenado desde cero con un dataset propio documentado, sino que hereda las capacidades de los modelos fusionados. La model card del repositorio GGUF no detalla que modelos se fusionaron, con que metodo ni con que hiperparametros, por lo que no es posible determinar la composicion del entrenamiento original ni si hubo fases de RLHF o DPO.

La arquitectura subyacente es la de un transformer decoder-only de ~12,2 B de parametros, coherente con la familia de modelos de ese tamano (tipicamente 12 B con 40-48 capas y dimensiones de 4.000-5.000), aunque no se confirma en la informacion disponible. No se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. La unica informacion tecnica adicional es la propia del proceso de cuantizacion: mradermacher ha generado cuantizaciones estaticas con quantize_version 2 y output_tensor_quantised 1, y ofrece ademas cuantizaciones ponderadas/imatrix en el repositorio New-Memories-12B-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Razonamiento general y respuesta a instrucciones, heredado de los modelos fusionados (no documentado especificamente).
- Capacidad de codigo y matematicas: no disponible (no se documenta en la model card).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos; no se documentan otros idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponibles; el modelo es exclusivamente de texto.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que puede servirse mediante APIs compatibles con el formato de Hugging Face.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede ejecutarse en un portatil o estacion de trabajo con GPU de consumo usando las cuantizaciones Q4_K_S (7,2 GB) o Q4_K_M (7,6 GB), lo que permite mantener conversaciones multi-turno sin conexion a internet ni costes de API.
- Prototipado rapido de aplicaciones de chat: gracias a su formato GGUF y a la compatibilidad con llama.cpp y Ollama, se puede integrar en un backend de chat en minutos para validar flujos de producto antes de invertir en modelos mayores.
- Evaluacion de merges en investigacion: al ser un modelo fusionado con mergekit, es util como caso de estudio para analizar como las tecnicas de fusion afectan al comportamiento conversacional y a la calidad de las respuestas.
- Generacion de texto creativo y redaccion en ingles: el modelo puede emplearse para borradores, resumenes y reescritura de textos en ingles en entornos donde la privacidad de los datos impide usar servicios en la nube.
- Despliegue en entornos con VRAM limitada: las variantes Q3_K_S (5,6 GB) y Q2_K (4,9 GB) permiten ejecutar el modelo en GPUs de 6-8 GB, algo inviable con el modelo en precision completa (~24 GB en fp16).
- Base para fine-tuning o experimentacion con LoRA: el modelo base en formato transformers (Sorihon/New-Memories-12B) puede adaptarse con tecnicas de ajuste eficiente de parametros para dominios especificos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun el tamano de cada cuantizacion GGUF y con overhead de contexto):
  - Q2_K (4,9 GB): ~6 GB de VRAM.
  - Q3_K_S (5,6 GB): ~7 GB de VRAM.
  - Q3_K_M (6,2 GB) y Q3_K_L (6,7 GB): ~7-8 GB de VRAM.
  - IQ4_XS (6,9 GB): ~8 GB de VRAM.
  - Q4_K_S (7,2 GB) y Q4_K_M (7,6 GB): ~8-9 GB de VRAM (recomendadas por el autor como "fast, recommended").
  - Q5_K_S (8,6 GB) y Q5_K_M (8,8 GB): ~10 GB de VRAM.
  - Q6_K (10,2 GB): ~11-12 GB de VRAM.
  - Q8_0 (13,1 GB): ~14-15 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080 16 GB o RTX 4090 24 GB para las cuantizaciones Q4-Q8; A100 40/80 GB y H100 para despliegues de mayor concurrencia o con contexto largo.
- Cabe en GPU de consumo: si, desde GPUs de 8 GB con Q2_K/Q3_K_S hasta GPUs de 16-24 GB con Q6_K/Q8_0. En GPUs de 6 GB solo caben las cuantizaciones mas agresivas con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF experimental) y cualquier runtime compatible con GGUF; el modelo base en transformers puede servirse con TGI o vLLM en formato safetensors.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| New-Memories-12B-GGUF (este) | ~12,2 B | No disponible | No disponible | GGUF | Hugging Face (mradermacher) |
| Modelos de ~12-14 B de la familia Qwen (p. ej. Qwen2.5-14B) | ~14 B | 32K-128K segun version | Apache 2.0 (segun version) | safetensors, GGUF | Hugging Face, ampliamente soportado |
| Modelos de ~12-13 B de la familia Mistral (p. ej. Mistral-Nemo-12B) | ~12 B | 128K | Apache 2.0 | safetensors, GGUF | Hugging Face, ampliamente soportado |
| Gemma 2 9B | ~9 B | 8K | Gemma Terms of Use | safetensors, GGUF | Hugging Face |

La comparativa es aproximada: no se dispone de datos de rendimiento del modelo New-Memories-12B que permitan una comparacion cuantitativa con estas alternativas. La principal diferencia es que New-Memories-12B es un merge experimental sin licencia ni benchmarks publicados, mientras que las alternativas citadas cuentan con documentacion, licencias claras y evaluaciones publicas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor del modelo base (Sorihon) antes de usarlo en produccion.
- Modelo creado por merge: al no existir un entrenamiento documentado, el comportamiento puede ser menos predecible que el de un modelo entrenado de forma convencional, y las capacidades heredadas dependen de los modelos fusionados, que no se detallan.
- Sesgos conocidos: no disponibles; al ser un merge de modelos en ingles, es probable que herede sesgos de sus componentes, pero no hay documentacion al respecto.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks ni evaluaciones de fidelidad publicadas.
- Limitaciones de idioma: solo ingles segun los metadatos; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas que requieran ventanas largas sin verificarlo experimentalmente.
- Cuantizaciones de baja precision: Q2_K y Q3_K_S degradan la calidad de forma notable; el propio autor marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M para uso general.
- Sin soporte documentado de tool calling ni agentes: no debe asumirse su uso en pipelines que dependan de function calling sin validacion previa.
- Repositorio con 0 likes y 1.607 descargas: senal de adopcion limitada y poca validacion comunitaria; conviene hacer pruebas propias antes de confiar en el modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/New-Memories-12B-GGUF
- Modelo base: https://huggingface.co/Sorihon/New-Memories-12B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/New-Memories-12B-i1-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#New-Memories-12B-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Web del proveedor de infraestructura: https://www.nethype.de/
