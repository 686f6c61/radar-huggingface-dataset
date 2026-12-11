# mradermacher/oh-dcft-v1.3_no-curation_gpt-4o-mini_scale_4x-GGUF

## Resumen

oh-dcft-v1.3_no-curation_gpt-4o-mini_scale_4x es un modelo de lenguaje de 8.030 millones de parametros derivado de la familia Llama 3.1 y ajustado mediante la herramienta Llama Factory. El modelo original fue desarrollado por mlfoundations-dev y esta version concreta ha sido cuantizada a formato GGUF por mradermacher, un conocido publicador de cuantizaciones en Hugging Face. El nombre del modelo sugiere un proceso de entrenamiento con datos generados o destilados a partir de GPT-4o-mini con un factor de escala de 4x, aunque la model card no detalla la metodologia exacta.

La relevancia de esta publicacion radica en que ofrece el modelo en multiples niveles de cuantizacion GGUF, desde Q2_K (3,3 GB) hasta f16 (16,2 GB), lo que permite desplegarlo en hardware de consumo. Al estar basado en Llama 3.1, hereda su licencia y sus capacidades generales de generacion de texto conversacional en ingles.

Es importante senalar que se trata de una cuantizacion estatica (sin imatrix), orientada a facilitar la inferencia local con llama.cpp y herramientas compatibles, no a un modelo nuevo con arquitectura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.1) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Llama 3.1 de 8.000 millones de parametros, realizado con Llama Factory y etiquetado como "full" (ajuste completo de pesos, no LoRA). La nomenclatura del repositorio indica un proceso de destilacion o generacion de datos a partir de GPT-4o-mini con un factor de escala de 4x, y la etiqueta "no-curation" sugiere que no se aplico un filtrado selectivo a los datos de entrenamiento. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La arquitectura subyacente es la de Llama 3.1: transformer decoder-only con atencion por grupos (GQA) y tokenizador BPE. Esta version GGUF es una conversion estatica de los pesos, sin cuantizacion ponderada ni imatrix, lo que implica una calidad ligeramente inferior en los niveles bajos frente a alternativas con imatrix.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento general y respuesta a instrucciones (fine-tuning supervisado).
- Generacion de codigo basica, heredada de las capacidades de Llama 3.1.
- Soporte de conversaciones multi-turno mediante plantilla de chat (etiqueta "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking.

## Casos de uso

- Prototipado local de asistentes conversacionales: con la cuantizacion Q4_K_M (5,0 GB) puede ejecutarse en una GPU de consumo y servir como base para experimentar con fine-tunings derivados de Llama 3.1.
- Evaluacion de tecnicas de destilacion: util para investigadores que quieran estudiar el efecto de datos generados por GPT-4o-mini con escala 4x sin curacion sobre un modelo de 8B.
- Despliegue en entornos con recursos limitados: la version Q2_K (3,3 GB) permite inferencia en CPU o GPUs con poca VRAM, adecuada para demos y pruebas de concepto.
- Generacion de texto en ingles para tareas de resumen o redaccion asistida en pipelines offline, usando llama.cpp u Ollama.
- Base para experimentos de cuantizacion comparativa: al ofrecer 12 niveles distintos, permite medir el impacto de la cuantizacion en la perplejidad y calidad de salida.
- Fine-tuning posterior sobre dominio especifico: al ser un ajuste completo de Llama 3.1, puede servir como punto de partida para especializacion adicional en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~3,3 GB; Q4_K_M ~5,0 GB; Q5_K_M ~5,8 GB; Q6_K ~6,7 GB; Q8_0 ~8,6 GB; f16 ~16,2 GB (mas overhead de contexto).
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M y Q5_K_M; RTX 4090 o A100 para Q8_0 y f16 con contexto amplio.
- Cabe en GPU de consumo: si, desde Q2_K hasta Q8_0 en tarjetas de 8-12 GB segun contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. No es compatible directamente con vLLM o TGI en formato GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| oh-dcft-v1.3 (este) | 8,03B | no disponible | llama3.1 | GGUF | Fine-tuning con datos GPT-4o-mini, sin curacion |
| Llama 3.1 8B Instruct | 8,03B | 128K | llama3.1 | safetensors, GGUF | Modelo oficial de Meta, ampliamente evaluado |
| Mistral 7B Instruct | 7,24B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa con licencia permisiva |
| Qwen2.5 7B Instruct | 7,62B | 128K | Apache 2.0 | safetensors, GGUF | Multilingue, con benchmarks publicados |

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta garantizado.
- Proceso de entrenamiento "no-curation": los datos no fueron filtrados, lo que puede aumentar el riesgo de sesgos, toxicidad o artefactos en las respuestas.
- Riesgo de alucinacion inherente a los modelos de 8B, sin benchmarks publicados que lo cuantifiquen.
- La cuantizacion es estatica (sin imatrix), por lo que los niveles bajos (Q2_K, Q3_K_S) pueden degradar notablemente la calidad.
- Licencia llama3.1: restricciones de uso comercial segun los terminos de Meta; requiere revision legal antes de produccion.
- No se documenta soporte de tool calling ni agentes, lo que limita su uso en pipelines automatizados complejos.
- El repositorio ocupa 71,8 GB por incluir todas las cuantizaciones; conviene descargar solo el archivo necesario.
- Sin pipeline declarado ni evaluaciones independientes, la calidad real del fine-tuning es incierta.

## Enlaces

- Modelo GGUF: https://huggingface.co/mradermacher/oh-dcft-v1.3_no-curation_gpt-4o-mini_scale_4x-GGUF
- Modelo base: https://huggingface.co/mlfoundations-dev/oh-dcft-v1.3_no-curation_gpt-4o-mini_scale_4x
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#oh-dcft-v1.3_no-curation_gpt-4o-mini_scale_4x-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
