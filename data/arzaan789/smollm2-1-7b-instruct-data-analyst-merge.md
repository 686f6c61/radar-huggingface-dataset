# arzaan789/smollm2-1.7b-instruct-data-analyst-merge

## Resumen

SmolLM2 1.7B Instruct + Data Analyst Merge es un modelo de lenguaje de 1.711.376.384 parámetros publicado por el usuario arzaan789 en Hugging Face. Se trata de un merge por interpolación lineal de pesos (model soup, con alpha 0.5) entre dos fine-tunes LoRA del mismo modelo base, HuggingFaceTB/SmolLM2-1.7B: uno orientado a instrucciones generales y otro especializado en análisis de datos. El resultado se distribuye con licencia Apache 2.0 y con cuantización GGUF Q4_K_M incluida en el repositorio.

El modelo está pensado para ejecución local en hardware modesto, con etiquetas que apuntan explícitamente a Apple Silicon y a despliegue mediante Ollama o llama.cpp. Su relevancia es limitada: el propio autor declara que los fine-tunes se entrenaron con LoRA sobre un Apple M2 de 8 GB de memoria unificada, con datos sintéticos y generados por plantillas, y que se trata de pilotos de fine-tuning sin afirmaciones de rendimiento en benchmarks.

No hay información pública sobre idiomas soportados, composición del dataset de entrenamiento ni resultados de evaluación, por lo que cualquier uso en producción debería ir precedido de una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B; detalles no disponibles en la información proporcionada) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M incluida en el repositorio; safetensors en precisión original |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un merge de pesos por interpolación lineal con alpha 0.5 entre dos fine-tunes del mismo modelo base, SmolLM2-1.7B. El proceso de fusión se realizó en CPU y no implicó entrenamiento adicional: se combinaron directamente los pesos de los dos adaptadores ya fusionados en el modelo fuente. La arquitectura subyacente es la de SmolLM2-1.7B, un transformer decoder-only de 1.700 millones de parámetros; la información proporcionada no detalla configuración de capas, cabezas de atención ni datos de preentrenamiento del modelo base.

Los dos fine-tunes originales se entrenaron con LoRA sobre un Apple M2 con 8 GB de memoria unificada y se fusionaron de vuelta en los pesos del modelo fuente. Según el autor, los datos de entrenamiento son pequeños, sintéticos y generados por plantillas, y los modelos resultantes son pilotos de fine-tuning, no versiones ajustadas contra benchmarks. No se menciona uso de RLHF, DPO ni técnicas de decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés y, presumiblemente, en los idiomas del modelo base (no confirmado en la información disponible).
- Fine-tuning orientado a instrucciones generales, heredado del fine-tune Instruct.
- Fine-tuning orientado a tareas de análisis de datos, heredado del fine-tune Data Analyst.
- Ejecución local mediante Ollama y llama.cpp, con cuantización GGUF Q4_K_M incluida.
- Compatibilidad con endpoints de Hugging Face (etiqueta endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Prototipado local en Apple Silicon: el modelo cabe en 8 GB de memoria unificada en cuantización Q4_K_M, lo que permite probar asistentes conversacionales o de análisis de datos en un Mac sin GPU dedicada.
- Experimentación con técnicas de model merging: sirve como caso práctico para estudiar el efecto de la interpolación lineal de pesos entre dos fine-tunes del mismo modelo base.
- Asistencia básica en consultas sobre datos: el fine-tune Data Analyst puede emplearse para generar explicaciones o borradores de consultas en contextos exploratorios, siempre con validación humana.
- Educación y demos de despliegue local: útil para enseñar el flujo completo de fine-tuning LoRA, fusión de pesos, cuantización GGUF y ejecución con Ollama o llama.cpp.
- Generación de texto de baja latencia en entornos con recursos limitados: al ser un modelo de 1.7B, la inferencia en CPU o en GPU de gama de entrada es viable para tareas de resumen o clasificación sencilla.
- Base para nuevos fine-tunes: al estar bajo Apache 2.0 y en safetensors, puede reutilizarse como punto de partida para adaptaciones específicas con LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se hacen afirmaciones de rendimiento y que los modelos son pilotos de fine-tuning, no versiones ajustadas contra benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en Q4_K_M (unos 4 bits por parámetro más overhead), alrededor de 3,4 GB en FP16 y en torno a 6,8 GB en FP32.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM para Q4_K_M (por ejemplo, RTX 3050, RTX 4060, RTX 4090); en entornos profesionales, A100 o H100 son sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU con 4 GB o más de VRAM en cuantización Q4_K_M.
- Apple Silicon: el autor lo entrenó y probó en un Apple M2 con 8 GB de memoria unificada, por lo que se espera que funcione en chips M1 en adelante con 8 GB o más.
- Opciones de despliegue: Ollama (`ollama run hf.co/arzaan789/smollm2-1.7b-instruct-data-analyst-merge`), llama.cpp (`llama-cli` con el GGUF Q4_K_M), y servidores compatibles con safetensors como vLLM o TGI (no verificados en la información proporcionada).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| arzaan789/smollm2-1.7b-instruct-data-analyst-merge | 1.711.376.384 | No disponible | Apache 2.0 | Hugging Face, GGUF Q4_K_M | Merge de dos fine-tunes LoRA; sin benchmarks publicados |
| HuggingFaceTB/SmolLM2-1.7B-Instruct | 1.700 millones (aprox.) | No disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base oficial con fine-tuning de instrucciones; referencia para comparar |
| Qwen2.5-1.5B-Instruct | 1.500 millones (aprox.) | No disponible en esta ficha | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con amplio soporte de cuantizaciones |
| Llama 3.2 1B Instruct | 1.200 millones (aprox.) | No disponible en esta ficha | Llama 3.2 Community License | Hugging Face | Alternativa de tamaño similar con licencia más restrictiva |

## Limitaciones y advertencias

- El autor declara que los datos de entrenamiento son pequeños, sintéticos y generados por plantillas, lo que limita la generalización de los fine-tunes.
- No se han publicado benchmarks ni evaluaciones independientes; el rendimiento real es desconocido.
- Riesgo de alucinación: al derivar de un modelo de 1.7B con fine-tuning ligero, es esperable un riesgo elevado en tareas factuales o de razonamiento complejo.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto fuera del inglés.
- Longitud de contexto no disponible en la información proporcionada; no debe asumirse una ventana amplia.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en pipelines automatizados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero al ser un trabajo derivado conviene revisar también los términos del modelo base SmolLM2-1.7B.
- Al ser un merge por interpolación lineal sin entrenamiento adicional, el comportamiento puede degradarse respecto a cada fine-tune individual en sus tareas respectivas.

## Enlaces

- Hugging Face: https://huggingface.co/arzaan789/smollm2-1.7b-instruct-data-analyst-merge
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
