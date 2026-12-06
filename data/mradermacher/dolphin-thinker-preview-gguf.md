# mradermacher/Dolphin-Thinker-Preview-GGUF

## Resumen

Dolphin-Thinker-Preview-GGUF es la distribucion en formato GGUF del modelo Daemontatox/Dolphin-Thinker-Preview, publicada por mradermacher, un conocido cuantizador de la comunidad de Hugging Face. El modelo base es un transformer denso de aproximadamente 23.570 millones de parametros (23,57 B) orientado a generacion de texto con capacidades de razonamiento y un sesgo explicitamente "uncensored", construido sobre la familia Mistral segun las etiquetas de la model card. Esta publicacion concreta no aporta pesos nuevos: ofrece los mismos pesos del modelo base reempaquetados en 11 variantes de cuantizacion GGUF (de Q2_K a Q8_0) para su uso con llama.cpp y herramientas compatibles.

La relevancia de esta ficha es practica: permite ejecutar un modelo de 23,5 B en hardware de consumo mediante cuantizaciones de 4 bits (Q4_K_M ocupa 14,4 GB), algo imposible con los pesos completos en safetensors. El modelo declara licencia Apache 2.0, lo que facilita su uso comercial, y esta etiquetado como compatible con endpoints y text-generation-inference. El idioma declarado es unicamente ingles.

Conviene subrayar que se trata de una "preview": el autor del modelo base no publica en la informacion disponible detalles sobre datos de entrenamiento, longitud de contexto ni resultados de benchmarks. La cuantizacion la firma mradermacher con su pipeline habitual (quants estaticos; existe ademas una version con imatrix en el repo Dolphin-Thinker-Preview-i1-GGUF).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Mistral segun etiquetas de la model card) |
| Parametros totales | 23.572.423.680 (23,57 B, dato de safetensors) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); versiones imatrix en repo i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta "mistral" y el tamano de 23,57 B parametros, que encaja con un transformer denso de la familia Mistral (posiblemente una variante de Mistral Small o un fine-tune sobre ella). No se especifican numero de capas, dimensiones ocultas, mecanismo de atencion (estandar o sliding window), ni si emplea GQA. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o similar.

El aspecto diferencial declarado es el enfoque "reasoning" junto con "uncensored": el modelo esta pensado para producir cadenas de razonamiento (presumiblemente mediante etiquetas think, segun la convencion de los modelos "thinker") y para reducir los rechazos y filtros de seguridad tipicos de los modelos alineados de forma conservadora. No se aportan detalles tecnicos sobre como se ha implementado ese razonamiento ni sobre el proceso de desalineacion o fine-tuning empleado. La cuantizacion la realiza mradermacher con su pipeline estandar (convert_type hf, quantize_version 2, output_tensor_quantised 1), generando quants estaticos sin imatrix en este repo.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento explicito: el modelo esta etiquetado como "reasoning" y se presenta como "Thinker", por lo que se espera que emita cadenas de razonamiento antes de la respuesta final (etiquetas think).
- Modo "uncensored": menor probabilidad de rechazar peticiones por motivos de seguridad en comparacion con modelos alineados de forma estricta.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: plausible por su orientacion a reasoning, pero no documentado explicitamente.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Vision, audio u otras modalidades: no disponibles.
- Compatibilidad con text-generation-inference y endpoints, segun las etiquetas del repo.

## Casos de uso

- Razonamiento asistido en local: ejecutar la variante Q4_K_M (14,4 GB) en una GPU de 24 GB o en una workstation con llama.cpp para tareas de analisis paso a paso sin depender de API externa.
- Prototipado de asistentes conversacionales en ingles: el modelo mantiene dialogos multi-turno y su licencia Apache 2.0 permite integrarlo en productos comerciales sin friccion legal.
- Investigacion sobre modelos "uncensored": util para estudiar el comportamiento de modelos con filtros de seguridad reducidos, comparando respuestas frente a versiones alineadas.
- Generacion de contenido creativo sin restricciones excesivas: redaccion de ficcion, guiones o material divulgativo donde los filtros estrictos resultan limitantes, siempre con revision humana.
- Despliegue en entornos con hardware limitado: las variantes Q2_K (9,0 GB) y Q3_K_S (10,5 GB) permiten correr el modelo en GPUs de 12 GB o incluso en CPU con RAM suficiente, algo inviable con los 23,57 B en fp16.
- Evaluacion comparativa de cuantizaciones: el repo ofrece 11 variantes del mismo modelo, lo que facilita medir la degradacion de calidad (perplejidad) segun el nivel de cuantizacion en un pipeline de investigacion.
- Fine-tuning ligero o destilacion sobre el modelo base: al estar disponible en safetensors en el repo original, puede servir como punto de partida para adaptaciones con Unsloth o LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~9,0 GB; Q3_K_S ~10,5 GB; Q4_K_S ~13,6 GB; Q4_K_M ~14,4 GB; Q5_K_M ~16,9 GB; Q6_K ~19,4 GB; Q8_0 ~25,2 GB.
- Con overhead de contexto y cache KV, anadir aproximadamente 1-3 GB adicionales segun longitud de contexto y batch.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M/Q5_K_M con holgura; RTX 3090 (24 GB) equivalente; A100 40/80 GB o H100 para Q8_0 y cargas concurrentes; RTX 4060 Ti 16 GB para Q3_K_L o Q4_K_S con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M y en GPUs de 12 GB con Q2_K/Q3_K_S; las variantes mayores requieren 24 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (segun etiquetas), y servidores compatibles con GGUF. Para el modelo base en safetensors: transformers, vLLM y Unsloth.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Dolphin-Thinker-Preview (este) | 23,57 B | no disponible | Apache 2.0 | GGUF / safetensors | Razonamiento + uncensored, solo ingles |
| Mistral Small 3 (referencia de familia) | ~24 B | no disponible en esta ficha | Apache 2.0 | safetensors / GGUF | Base probable; alineado de forma estandar |
| Dolphin 2.9 (familia Dolphin) | variable (8B-70B) | variable | Apache 2.0 | safetensors / GGUF | Misma filosofia uncensored, sin foco explicito en reasoning |
| Qwen2.5 32B Instruct | 32 B | 128K (segun su model card) | Apache 2.0 | safetensors / GGUF | Alternativa multilingue con contexto largo |

Los datos de Mistral Small 3, Dolphin 2.9 y Qwen2.5 32B se incluyen como referencia de categoria; no se dispone de comparaciones de rendimiento directas con este modelo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "preview": sin benchmarks publicados, sin documentacion de entrenamiento y sin garantias de estabilidad; no recomendable como dependencia critica en produccion sin evaluacion propia.
- Solo ingles: no se declara soporte de castellano ni de otros idiomas.
- Modo "uncensored": mayor riesgo de generar contenido inapropiado, ofensivo o factualmente incorrecto; requiere moderacion externa si se expone a usuarios finales.
- Riesgo de alucinacion: inherente a modelos de este tamano y agravado por la falta de datos de evaluacion; verificar siempre salidas factuales.
- Longitud de contexto desconocida: no se puede planificar el uso con documentos largos sin medirla empiricamente.
- Cuantizaciones agresivas (Q2_K, Q3_K_M) degradan la calidad; la propia model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M como equilibrio rapido y Q6_K/Q8_0 para maxima calidad.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado y sobre el cumplimiento normativo (por ejemplo, en la UE, el AI Act).
- El repo pesa 161,4 GB por incluir todas las variantes; conviene descargar solo el archivo GGUF necesario.

## Enlaces

- Repo GGUF: https://huggingface.co/mradermacher/Dolphin-Thinker-Preview-GGUF
- Modelo base: https://huggingface.co/Daemontatox/Dolphin-Thinker-Preview
- Quants con imatrix: https://huggingface.co/mradermacher/Dolphin-Thinker-Preview-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Dolphin-Thinker-Preview-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico de perplejidad por tipo de quant (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
