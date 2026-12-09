# mradermacher/llama-2-7b-chat-hf-phr_mental_therapy-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF estáticas del modelo `vibhorag101/llama-2-7b-chat-hf-phr_mental_therapy`, un ajuste fino de Llama 2 7B Chat orientado a conversaciones de apoyo en salud mental. El trabajo de cuantización lo firma mradermacher, que publica versiones de 2,6 GB (Q2_K) hasta 13,6 GB (f16) para facilitar la ejecución en hardware modesto mediante llama.cpp y derivados. El modelo base fue entrenado por vibhorag101 sobre el dataset `phr_mental_therapy_dataset` y el corpus sintético `nart-100k-synthetic`, ambos en inglés.

La relevancia práctica de esta ficha es doble: por un lado, documenta una familia de cuantizaciones listas para desplegar en local con requisitos de VRAM muy bajos; por otro, advierte de que se trata de un ajuste fino de nicho construido sobre Llama 2, una arquitectura de julio de 2023 con 4.096 tokens de contexto y licencia Llama 2 original que el autor del ajuste ha reetiquetado como MIT, una discrepancia legal que conviene revisar antes de uso comercial.

Los pesos originales suman 6.738.415.616 parámetros (≈6,74 B) según los safetensors del modelo base. El repositorio GGUF ocupa 59,6 GB en total por acumular todas las variantes de cuantización, aunque cada archivo individual pesa entre 2,6 y 13,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), ajuste fino supervisado del chat |
| Parametros totales | 6.738.415.616 (≈6,74 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (heredado de Llama 2) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT (declarada en el repo GGUF; el modelo base Llama 2 está sujeto a Llama 2 Community License) |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |
| Tamano del repositorio | 59,6 GB (todas las variantes) |
| Cuantizaciones ponderadas (imatrix) | Disponibles en el repo hermano `-i1-GGUF` |
| Descargas | 142 |
| Fecha de creacion | 2024-12-22 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B Chat: un transformer decoder-only denso con atención multi-cabeza estándar (no GQA en el tamaño 7B), normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El ajuste fino parte del checkpoint oficial `meta-llama/Llama-2-7b-chat-hf` y se especializa mediante entrenamiento supervisado sobre dos conjuntos de datos en inglés: `vibhorag101/phr_mental_therapy_dataset`, orientado a diálogo terapéutico, y `jerryjalapeno/nart-100k-synthetic`, un corpus sintético de 100.000 ejemplos. No se documenta en la información disponible si hubo RLHF, DPO o una fase de preferencias posterior; tampoco se especifica el número de tokens de entrenamiento ni la composición exacta del dataset.

La contribución de este repositorio no es arquitectónica sino de empaquetado: mradermacher aplica cuantización estática con la herramienta de llama.cpp sobre los pesos en formato Hugging Face, generando la matriz completa de cuantizaciones K-quants e IQ. Las variantes `i1` (imatrix) se publican en un repositorio separado y suelen ofrecer mejor perplejidad a igual tamaño. No hay innovaciones como decodificación especulativa, atención lineal ni mezcla de expertos.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, con un tono ajustado hacia el acompañamiento emocional y la escucha activa.
- Respuestas de apoyo en contextos de salud mental: reformulación empática, preguntas abiertas y técnicas básicas de counselling.
- Razonamiento general y conocimiento del mundo heredados de Llama 2 7B Chat, con la merma esperable por el ajuste fino de nicho.
- Generación de código y matemáticas básicas a nivel de Llama 2 7B, aunque no es el propósito del ajuste.
- Capacidad multilingüe limitada: el modelo declara únicamente inglés; el rendimiento en castellano será deficiente.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.
- No dispone de modo thinking, visión, audio ni otras modalidades.
- No se documenta un formato de prompt específico más allá de la plantilla de chat de Llama 2.

## Casos de uso

- Prototipado de chatbots de apoyo emocional en inglés: el ajuste sobre `phr_mental_therapy_dataset` produce respuestas con estructura terapéutica, útil para validar flujos conversacionales antes de invertir en un modelo mayor o en datos propios.
- Investigación académica sobre ajuste fino en dominios sensibles: sirve como línea base reproducible para comparar técnicas de alineación en salud mental sin depender de APIs externas.
- Despliegue en local con hardware de consumo: la variante Q4_K_M (4,2 GB) cabe en GPUs de 6-8 GB de VRAM, lo que permite experimentar en portátiles con RTX 3060 o superiores.
- Generación de datos sintéticos de diálogo terapéutico: el modelo puede producir borradores de conversaciones que luego se filtran y anotan manualmente, acelerando la construcción de corpus propios.
- Evaluación de riesgos en producción: útil para estudiar cómo responde un modelo pequeño ante crisis emocionales y diseñar capas de seguridad y derivación a profesionales.
- Educación y formación de terapeutas: simulaciones de role-play en inglés para practicar entrevistas clínicas, siempre con supervisión humana.
- Experimentación con cuantizaciones: comparar la calidad de Q2_K frente a Q8_0 en una tarea concreta permite calibrar el compromiso tamaño/calidad antes de elegir una variante para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q2_K ≈ 2,6 GB; Q4_K_M ≈ 4,2 GB; Q5_K_M ≈ 4,9 GB; Q6_K ≈ 5,6 GB; Q8_0 ≈ 7,3 GB; f16 ≈ 13,6 GB (más overhead de contexto y KV cache, aproximadamente 0,5-1 GB adicionales con 4.096 tokens).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para las variantes Q4-Q8; A100 o H100 solo si se necesita servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: sí, desde una GTX 1660 6 GB con Q4_K_S hasta una RTX 4090 con f16.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, text-generation-webui, KoboldCpp. vLLM y TGI no consumen GGUF de forma nativa (requieren el modelo base en safetensors).
- Latencia y throughput: no disponibles en la información proporcionada; en una RTX 4090 con Q4_K_M se puede esperar decenas de tokens por segundo, pero es una estimación orientativa, no un dato publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (llama-2-7b-chat-hf-phr_mental_therapy-GGUF) | 6,74 B | 4.096 | MIT declarada (base Llama 2) | GGUF | Ajuste fino en salud mental, solo inglés |
| Llama 2 7B Chat (original) | 6,74 B | 4.096 | Llama 2 Community License | safetensors, GGUF | Base del ajuste; más generalista, sin especialización terapéutica |
| Mistral 7B Instruct | 7,24 B | 32.768 | Apache 2.0 | safetensors, GGUF | Más contexto, mejor rendimiento general, sin ajuste en salud mental |
| Zephyr 7B Beta | 7,24 B | 32.768 | MIT | safetensors, GGUF | DPO sobre Mistral, alternativa moderna con licencia permisiva real |

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de Llama 2, hereda sesgos de género, culturales y de representación del corpus original, amplificados por un ajuste fino sobre datos en inglés de origen no auditado.
- Riesgo de alucinación: alto en un modelo de 7 B; en contextos de salud mental puede inventar recursos, técnicas o afirmaciones clínicas sin base.
- Limitación de contexto: 4.096 tokens es insuficiente para sesiones terapéuticas largas o para adjuntar historiales extensos.
- Limitación de idioma: solo inglés; no debe usarse en castellano ni en otros idiomas sin un ajuste adicional.
- Restricción de licencia: el repo GGUF declara MIT, pero el modelo base Llama 2 está sujeto a la Llama 2 Community License. Existe una discrepancia legal que conviene resolver con asesoría jurídica antes de uso comercial.
- No apto para uso clínico: no es un dispositivo médico, no sustituye a profesionales y no se ha validado con protocolos clínicos.
- Riesgo de daño en crisis: sin capas de seguridad externas, puede responder de forma inadecuada ante ideación suicida o autolesiones.
- Dataset sintético: parte del entrenamiento usa `nart-100k-synthetic`, lo que puede introducir artefactos y patrones repetitivos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Repositorio con pocas descargas (142) y sin likes: poca validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/llama-2-7b-chat-hf-phr_mental_therapy-GGUF
- Modelo base: https://huggingface.co/vibhorag101/llama-2-7b-chat-hf-phr_mental_therapy
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/llama-2-7b-chat-hf-phr_mental_therapy-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#llama-2-7b-chat-hf-phr_mental_therapy-GGUF
- Dataset de terapia: https://huggingface.co/datasets/vibhorag101/phr_mental_therapy_dataset
- Dataset sintético: https://huggingface.co/datasets/jerryjalapeno/nart-100k-synthetic
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
