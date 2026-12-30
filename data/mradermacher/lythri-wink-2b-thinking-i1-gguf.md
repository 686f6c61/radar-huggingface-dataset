# mradermacher/Lythri-Wink-2B-Thinking-i1-GGUF

## Resumen

Lythri-Wink-2B-Thinking-i1-GGUF es una coleccion de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo base Lythri/Wink-2B-Thinking, un modelo de 2B parametros orientado a razonamiento explicito mediante etiquetas think. El repositorio pertenece a la familia de conversiones i1 (imatrix) de mradermacher, que publica variantes cuantizadas de modelos abiertos para ejecucion local en CPU y GPU de gama consumer.

La publicacion es muy reciente (30 de diciembre de 2026) y cuenta con escasas senales de traccion en el Hub: 0 descargas, 0 likes y un tamano de repositorio registrado de 0.0 GB, lo que sugiere que el repositorio puede estar todavia en proceso de subida o sin ficheros completos. Los metadatos del Hub indican 983.473 parametros de pesos completos, dato que no cuadra con la denominacion "2B" del nombre del modelo y que conviene tratar con cautela.

Su relevancia practica reside en que ofrece cuantizaciones desde Q2 hasta Q6 en formatos legacy (Q4_0, Q4_1) y K-quants/IQ, pensadas para desplegar un modelo de razonamiento de 2B en hardware modesto, incluyendo portatiles sin GPU dedicada. La informacion disponible sobre el modelo base es muy limitada: no se han publicado licencia, idiomas ni detalles de entrenamiento en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Lythri/Wink-2B-Thinking) |
| Parametros totales | ~2B segun el nombre del modelo; metadatos del Hub indican 983.473 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q2_S, IQ2_XXS, IQ2_XS, IQ2_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, small-IQ4_NL, IQ4_XS, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion de tipo imatrix/weighted, convert_type: hf, quantize_version: 2) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Lythri/Wink-2B-Thinking en los datos proporcionados: ni el tipo de transformer (denso o MoE), ni el numero de capas, dimensiones de atencion o mecanismo de atencion. El sufijo "Thinking" y la referencia a etiquetas think en el nombre sugieren un modelo afinado para generar cadenas de razonamiento antes de la respuesta final, pero no hay detalle sobre el procedimiento de entrenamiento (SFT, RLHF, DPO) ni sobre el corpus utilizado.

En cuanto al proceso de cuantizacion, los comentarios de la model card indican que se han generado cuantizaciones ponderadas con matrices de importancia (weighted/imatrix) mediante herramientas compatibles con llama.cpp (campo convert_type: hf, quantize_version: 2). La lista de cuantizaciones incluye desde IQ1 hasta Q6, lo que permite seleccionar el compromiso entre calidad y memoria, aunque las cuantizaciones de 1 y 2 bits de un modelo de 2B suelen sufrir degradaciones notables en tareas de razonamiento.

## Capacidades

- Generacion de texto en un modelo de ~2B parametros, presumiblemente con soporte de razonamiento en varios pasos mediante etiquetas think.
- Formato GGUF compatible con llama.cpp y derivados (Ollama, LM Studio, llama-cpp-python).
- Capacidades de codigo, matematicas o tool calling: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento explicito por nombre del modelo, sin detalles tecnicos publicados.

## Casos de uso

- Ejecucion local en portatiles sin GPU: las cuantizaciones Q3_K_S o IQ3_M de un modelo de 2B ocupan aproximadamente 1-1,5 GB, lo que permite inferencia en CPU modernas con decenas de MB/s de ancho de banda de memoria, utiles para asistentes personales offline.
- Prototipado de agentes de razonamiento en entornos con presupuesto de memoria muy limitado: la variante Q4_K_M cabria en cualquier GPU consumer con 4 GB de VRAM, permitiendo iterar rapidamente sobre prompts sin infraestructura cloud.
- Educacion y experimentacion: sirve para comparar el efecto de distintas cuantizaciones (Q2 vs Q4 vs Q6) sobre la coherencia de la cadena de razonamiento en un modelo pequeno, un ejercicio frecuente en cursos de despliegue de LLM.
- Investigacion sobre calibracion imatrix: el repositorio ofrece multiples variantes (IQ y K-quants) generadas con el mismo pipeline, lo que permite estudiar empiricamente el impacto del tipo de cuantizacion en tareas de logica o aritmetica.
- Aplicaciones integradas en dispositivos de borde con RAM restringida: un modelo de 2B en Q4 puede ejecutarse en Raspberry Pi 5 o dispositivos ARM con 8 GB de RAM para clasificacion de texto, resumen o reescritura simple.
- Filtrado previo de consultas en pipelines RAG: usar la variante Q6_K como preprocesador para reformular o clasificar preguntas antes de enviarlas a un modelo mayor, reduciendo coste de inferencia en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (valores orientativos para un modelo de ~2B en GGUF): Q2_K ~0,8-1 GB; IQ3_M ~1,2 GB; Q4_K_M ~1,5-1,8 GB; Q6_K ~2,2-2,5 GB. La KV cache adicional depende de la longitud de contexto, que no esta documentada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100). En GPU de datacenter el modelo quedaria subutilizado.
- Compatibilidad con GPU consumer: si, cabe en la mayoria de GPU consumer de los ultimos 5 anos, incluidas integradas con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama (requiere importar el GGUF), LM Studio, llama-cpp-python, text-generation-webui, vLLM (soporte GGUF experimental) y TGI (no soporta GGUF de forma nativa).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lythri-Wink-2B-Thinking-i1-GGUF | ~2B (metadatos: 983.473) | no disponible | no disponible | GGUF | 23 cuantizaciones, repo recien creado |
| Qwen2.5-1.5B-Instruct-GGUF | 1.5B | 32k | Apache 2.0 | GGUF | Modelo de referencia en este rango |
| Llama-3.2-3B-Instruct-GGUF | 3.2B | 128k | Llama 3.2 Community License | GGUF | Mayor contexto y ecosistema |
| Phi-3.5-mini-instruct-GGUF | 3.8B | 128k | MIT | GGUF | Orientado a razonamiento |

## Limitaciones y advertencias

- Ausencia total de model card: no se indica licencia, idiomas, contexto ni detalles de entrenamiento; esto impide evaluar su idoneidad para uso comercial.
- Los metadatos del Hub (983.473 parametros) contradicen el nombre (2B); verificar el fichero real antes de usarlo en produccion.
- El repositorio registra 0 descargas y 0.0 GB de tamano: puede estar incompleto o en proceso de publicacion.
- Las cuantizaciones IQ1_M, IQ2_XXS y similares degradan severamente la calidad en modelos pequenos; se recomienda Q4_K_M o superior para tareas de razonamiento.
- Riesgo de alucinacion propio de un modelo de ~2B, especialmente en tareas de conocimiento factual y matemeticas complejas.
- Al ser una conversion de terceros, la calidad depende del modelo base Lythri/Wink-2B-Thinking, del que no hay informacion verificable.
- No se especifica formato de chat template ni si las etiquetas think se aplican de forma automatica; puede requerir ajuste manual del prompt.

## Enlaces

- [Hugging Face: mradermacher/Lythri-Wink-2B-Thinking-i1-GGUF](https://huggingface.co/mradermacher/Lythri-Wink-2B-Thinking-i1-GGUF)
- [Modelo base: Lythri/Lythri-Wink-2B-Thinking](https://huggingface.co/Lythri/Lythri-Wink-2B-Thinking)
