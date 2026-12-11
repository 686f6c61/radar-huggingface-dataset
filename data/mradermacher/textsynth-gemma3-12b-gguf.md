# mradermacher/TextSynth-Gemma3-12B-GGUF

## Resumen

TextSynth-Gemma3-12B-GGUF es la version cuantizada en formato GGUF del modelo theprint/TextSynth-Gemma3-12B, un fine-tuning de Gemma 3 12B desarrollado por el usuario theprint sobre el dataset Hemispheres-v0.3-Combo-GPT. Las cuantizaciones han sido generadas por mradermacher, un conocido publicador de versiones GGUF de la comunidad, con el objetivo de facilitar la inferencia local en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo base parte de la arquitectura Gemma 3 de Google DeepMind, un transformer decoder-only de aproximadamente 11.770 millones de parametros. El fine-tuning se ha orientado a tareas conversacionales y de generacion de texto en ingles, segun los tags de la model card (conversational, hemispheres, theprint). La licencia declarada es Apache 2.0, lo que permite uso comercial sin las restricciones adicionales de la licencia original de Gemma.

La relevancia de esta ficha radica en que ofrece un punto de entrada practico para desplegar un modelo de 12B en GPUs de consumo: la cuantizacion Q4_K_M ocupa 7,4 GB y la Q8_0 alcanza 12,6 GB, lo que permite ejecutarlo en tarjetas con 8-16 GB de VRAM. No obstante, la informacion publicada por el autor es muy escasa en cuanto a datos de entrenamiento, benchmarks y capacidades especificas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 3) |
| Parametros totales | 11.766.034.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base theprint/TextSynth-Gemma3-12B es un fine-tuning de Gemma 3 12B, un transformer decoder-only con atencion multi-cabeza estandar y las innovaciones propias de la familia Gemma 3 (atencion con ventana deslizante local y global, normalizacion RMSNorm, activacion GeGLU). El fine-tuning se ha realizado sobre el dataset theprint/Hemispheres-v0.3-Combo-GPT, segun los metadatos de la model card, y el proceso de cuantizacion ha sido llevado a cabo con herramientas de la comunidad (unsloth, llama.cpp) por mradermacher.

No se dispone de informacion publicada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset Hemispheres-v0.3-Combo-GPT, ni si se aplicaron tecnicas de RLHF, DPO o SFT. Tampoco se detalla si el fine-tuning preservo todas las capacidades del Gemma 3 original (vision, contexto largo, tool calling) o si estas se vieron afectadas. La model card del repositorio GGUF es puramente tecnica sobre las cuantizaciones y no aporta detalles del entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles, segun los tags del modelo (conversational, text-generation-inference).
- Razonamiento y respuesta a instrucciones heredadas del modelo base Gemma 3 12B, aunque no se documenta el alcance del fine-tuning.
- Capacidades multilingues limitadas: el modelo declara unicamente ingles, a diferencia de Gemma 3 original que soporta mas de 140 idiomas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision: no disponible en la informacion proporcionada (Gemma 3 original es multimodal, pero el fine-tuning podria haber eliminado esta capacidad).
- Modo thinking o razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede desplegarse con llama.cpp u Ollama en una estacion de trabajo con GPU de consumo, gestionando dialogos multi-turno gracias a su tamano de 12B y su cuantizacion Q4_K_M de 7,4 GB.
- Prototipado rapido de aplicaciones de chat: al estar disponible en GGUF y con licencia Apache 2.0, permite integrarse en prototipos sin coste de licencia ni dependencia de APIs externas.
- Generacion de texto en entornos con requisitos de privacidad: al ejecutarse en local, los datos no salen del dispositivo, lo que resulta adecuado para documentos sensibles en ingles.
- Evaluacion comparativa de fine-tunings de Gemma 3: sirve como referencia para investigadores que quieran medir el efecto del dataset Hemispheres sobre el modelo base.
- Despliegue en hardware modesto: las cuantizaciones Q2_K (4,9 GB) y Q3_K_S (5,6 GB) permiten ejecutar el modelo en GPUs con 6-8 GB de VRAM, aunque con perdida de calidad.
- Fine-tuning posterior o adaptacion con LoRA: al partir de un modelo de 12B con licencia permisiva, puede servir como base para adaptaciones especificas en ingles.
- Inferencia por lotes en CPU: las cuantizaciones pequenas permiten ejecucion en CPU con llama.cpp para tareas de generacion no interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~4,9 GB
  - Q3_K_S: ~5,6 GB
  - Q4_K_M: ~7,4 GB
  - Q5_K_M: ~8,5 GB
  - Q6_K: ~9,8 GB
  - Q8_0: ~12,6 GB
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 para cuantizaciones altas; A100 o H100 para FP16 o despliegue con vLLM/TGI.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB con Q4_K_M o Q5_K_M; en GPUs de 8 GB con Q3_K_M o IQ4_XS; en GPUs de 6 GB solo con Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (TGI) con el modelo base en safetensors, y servidores compatibles con la API de OpenAI (endpoints_compatible segun los tags).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TextSynth-Gemma3-12B-GGUF | 11,77B | no disponible | Apache 2.0 | GGUF | Fine-tuning de Gemma 3 12B, solo ingles |
| Gemma 3 12B (Google) | 12B | 128K (segun documentacion de Google) | Gemma License | safetensors, GGUF | Modelo base multimodal, multilingue |
| Mistral Nemo 12B | 12B | 128K | Apache 2.0 | safetensors, GGUF | Alternativa de 12B con licencia permisiva |
| Qwen2.5 14B | 14,7B | 32K (128K en variantes) | Apache 2.0 | safetensors, GGUF | Alternativa con buen rendimiento en codigo y multilingue |

La comparativa se limita a caracteristicas estructurales, ya que no se han publicado benchmarks del modelo TextSynth que permitan una comparacion de rendimiento objetiva.

## Limitaciones y advertencias

- El modelo declara unicamente soporte de ingles, por lo que su uso en castellano u otros idiomas no esta garantizado y probablemente degrade la calidad.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad del fine-tuning.
- Riesgo de alucinacion inherente a los modelos de 12B, agravado por la falta de benchmarks publicados.
- La longitud de contexto no esta documentada; no se debe asumir el contexto largo de Gemma 3 original sin verificacion.
- Aunque la licencia es Apache 2.0, el modelo base Gemma 3 tiene su propia licencia de uso; conviene revisar la compatibilidad para uso comercial.
- El fine-tuning podria haber degradado capacidades del modelo original (vision, tool calling, multilingue); no hay documentacion al respecto.
- Las cuantizaciones Q2_K y Q3_K_S tienen perdida de calidad significativa; para produccion se recomienda Q4_K_M o superior.
- El repositorio tiene muy pocas descargas y likes (258 y 1 respectivamente), lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/TextSynth-Gemma3-12B-GGUF
- Modelo base: https://huggingface.co/theprint/TextSynth-Gemma3-12B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/TextSynth-Gemma3-12B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#TextSynth-Gemma3-12B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/theprint/Hemispheres-v0.3-Combo-GPT
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
