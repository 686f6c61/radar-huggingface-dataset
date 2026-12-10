# caiovicentino1/Eikos-4B-FP8

## Resumen

Eikos-4B-FP8 es la versión cuantizada a FP8 de Eikos-4B, un modelo desarrollado por caiovicentino1 orientado a la toma de decisiones tipadas: respuestas de sí/no, selección entre N opciones y puntuaciones ordinales sobre un estado dado, devolviendo una probabilidad calibrada para cada opción en un único forward pass. El modelo parte de Qwen3.5-4B (Apache-2.0) y se especializa mediante entrenamiento adicional en dominios de finanzas, trading y reglas comerciales, con un formato de prompt específico y una lectura por letras de las opciones.

La versión FP8 aplica cuantización de pesos por canal y activaciones FP8 dinámicas por token mediante llm-compressor en formato compressed-tensors (`FP8_DYNAMIC`), sin datos de calibración. La torre de visión, los pesos MTP, los embeddings y el LM head se mantienen en mayor precisión. El resultado reduce el tamaño de 9,3 GB a 5,8 GB con una degradación mínima: en la batería de validación de 7.371 ítems, la precisión se mantiene dentro de 1 punto respecto a bf16 y el ECE mejora ligeramente (0,031 frente a 0,033).

Es relevante porque ofrece un modelo de decisión calibrada con capacidades de visión y contexto largo en un tamaño de 4B parámetros, desplegable en una sola GPU, con licencia MIT para las contribuciones del autor y compatibilidad con vLLM para servir en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet (arquitectura Qwen3.5), con torre de visión y pesos MTP |
| Parámetros totales | 4.539.265.536 (4,54B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (la model card menciona "long context" en las evaluaciones, sin cifra concreta) |
| Tipos de cuantización | FP8 (pesos por canal, activaciones FP8 dinámicas por token, formato compressed-tensors `FP8_DYNAMIC`); visión, MTP, embeddings y LM head en mayor precisión |
| Idiomas soportados | No disponible |
| Licencia | MIT para las contribuciones del autor; modelo base Qwen3.5-4B bajo Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM ≥ 0.30.0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 de 4B parámetros, descrita en la model card como híbrida con Gated DeltaNet, e incorpora una torre de visión (mantenida en bf16 en esta build) y pesos MTP. La salida no es texto libre generado de forma autoregresiva convencional, sino una lectura por letras sobre las opciones del prompt, con una calibración asociada (`calib.json`, T = 1) idéntica a la del modelo bf16.

La cuantización se realizó con llm-compressor usando el esquema `FP8_DYNAMIC`, sin datos de calibración, aplicando FP8 por canal a los pesos y FP8 dinámico por token a las activaciones. El proceso de entrenamiento del modelo base (composición del dataset, número de tokens, uso de RLHF o DPO) no está detallado en la información disponible; la model card remite a la ficha de Eikos-4B para esos detalles.

## Capacidades

- Toma de decisiones tipadas: respuestas sí/no, elección entre N opciones y puntuaciones ordinales sobre un estado dado, con probabilidad calibrada por opción.
- Calibración de confianza: ECE de 0,031 en la batería de validación, con umbral de confianza ≥0,90 operativo (34,8% de decisiones con un 2,5% de error).
- Procesamiento de imágenes: la torre de visión en bf16 permite responder preguntas sobre imágenes enviadas en el campo `images` (multipart o dentro del `state`).
- Razonamiento sobre reglas: evaluación en reglas comerciales vistas y no vistas, y en reglas composicionales (mismo tipo, nuevo dominio y rulebooks).
- Dominio financiero: evaluación en CUAD, análisis de sentimiento y FinQA como juez.
- Contexto largo: evaluado en la suite JevBench con ítems de contexto largo y alta confianza.
- Integración con vLLM: motor de inferencia con lectura por letras y caché de prefijos híbrida.
- API HTTP y sesiones de agente: la build incluye `serve.py` con API HTTP en el puerto 8000 y sesiones de agente equivalentes a las de Eikos-4B.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Clasificación de decisiones binarias en pipelines financieros: el modelo responde sí/no con probabilidad calibrada, lo que permite fijar umbrales de confianza y derivar los casos inciertos a revisión humana.
- Selección entre alternativas en atención al cliente: dado un estado de conversación y N opciones de acción, el modelo elige la más probable con una confianza cuantificada, útil para enrutado de tickets.
- Evaluación de reglas comerciales: comprobación de si una operación cumple un conjunto de reglas (vistas o no vistas durante el entrenamiento), con resultados de 74,7% y 76,0% respectivamente en la suite de trade rules.
- Análisis de documentos financieros: uso como juez en tareas tipo FinQA y extracción sobre CUAD, con la ventaja de una salida tipada y calibrada en lugar de texto libre.
- Automatización de interfaz gráfica: con ScreenSpot-v2 (56,3% sin marcas) y ScreenSpot-Pro (51,7%), el modelo puede localizar elementos en capturas de pantalla para agentes de automatización, aunque con precisión moderada que exige verificación.
- Preguntas sobre imágenes en entornos de documentación: MME al 89,3% y MMStar al 67,3% permiten usar el modelo para clasificación visual con confianza explícita.
- Despliegue en una sola GPU para servicios de decisión de baja latencia: los 5,8 GB de pesos FP8 permiten servir el modelo en GPUs de consumo alto o en instancias cloud pequeñas con vLLM.

## Benchmarks y rendimiento

Resultados de la validación contra bf16 sobre 7.371 ítems de 7 suites no usadas en entrenamiento, con vLLM 0.30, batching y caché de prefijos activados:

| Suite | Eikos-4B (bf16) | Eikos-4B-FP8 |
|---|---|---|
| JevBench público — original / difícil | 91,7 / 73,9 | 90,3 / 73,0 |
| DecisionBench — medio / difícil | 77,1 / 66,6 | 78,5 / 66,6 |
| Batería general (9 tareas) | 75,7 | 75,8 |
| Finanzas (CUAD, sentimiento, FinQA-juez) | 74,7 | 75,2 |
| Reglas comerciales — vistas / no vistas | 74,5 / 76,0 | 74,7 / 76,0 |
| Reglas composicionales — mismo tipo / nuevo dominio / rulebooks | 96,0 / 91,5 / 91,7 | 95,6 / 91,8 / 91,3 |
| ECE (menor es mejor) | 0,033 | 0,031 |
| Confianza ≥0,90: decide / error | 34,7% / 2,5% | 34,8% / 2,5% |
| Misma respuesta que bf16 (todas / confiadas ≥0,9) | — | 97,3% / 100,0% |

Resultados de visión zero-shot sobre 300 ítems por conjunto, mismos ítems públicos para ambas builds:

| Conjunto | Eikos-4B (bf16) | Eikos-4B-FP8 |
|---|---|---|
| MME (sí/no) | 89,7% | 89,3% |
| MMStar | 67,0% | 67,3% |
| SEED-Bench-2-Plus | 73,7% | 74,0% |
| ScreenSpot-v2, sin marcas | 55,7% | 56,3% |
| ScreenSpot-v2, rejilla 4×4 dibujada | 53,3% | 54,3% |
| ScreenSpot-Pro, sin marcas | 52,7% | 51,7% |
| Misma respuesta que bf16: todas / confiadas (≥0,9) | — | 95,2% / 100,0% |

En visión, el modelo bf16 alcanza al menos 0,90 de confianza solo en el 21% de los ítems; de las 87 respuestas (de 1.800) que difieren de bf16, el 99% corresponden a ítems donde bf16 tenía confianza inferior a 0,7.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,8 GB solo para pesos; con overhead de vLLM, caché KV y activaciones, se recomienda un mínimo de 12-16 GB para contexto moderado.
- GPU recomendadas: A100, H100 y L40S para producción con batching; RTX 4090 (24 GB) y RTX 3090 para despliegue en una sola GPU de consumo.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y GPUs con 16 GB o más, siempre que se ajuste el tamaño de contexto y el número de secuencias concurrentes.
- Opciones de despliegue: vLLM ≥ 0.30.0 (obligatorio; versiones anteriores devuelven respuestas erróneas al agrupar varias peticiones largas en esta arquitectura híbrida Gated DeltaNet), junto con el script `serve_vllm.sh` y la API HTTP `serve.py` incluidos en el repositorio. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eikos-4B-FP8 | 4,54B | No disponible | Decisión tipada calibrada + visión | MIT (base Apache-2.0) | Hugging Face, vLLM ≥ 0.30.0 |
| Eikos-4B (bf16) | 4,54B | No disponible | Decisión tipada calibrada + visión | MIT (base Apache-2.0) | Hugging Face, vLLM ≥ 0.30.0 |
| Qwen3.5-4B (modelo base) | 4B | No disponible | LLM generalista | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de Qwen3.5-4B ni de otras alternativas de decisión calibrada en la información proporcionada, por lo que la comparación de rendimiento entre modelos no está disponible.

## Limitaciones y advertencias

- La model card declara explícitamente que el modelo no constituye asesoramiento legal, fiscal ni de inversión.
- Riesgo de alucinación y de calibración excesiva: aunque la confianza ≥0,90 tiene un error del 2,5% en la suite de validación, ese umbral solo se alcanza en el 34,8% de las decisiones, de modo que la mayoría de consultas quedan por debajo y requieren revisión.
- Rendimiento moderado en tareas visuales de localización: ScreenSpot-Pro cae al 51,7% y ScreenSpot-v2 sin marcas al 56,3%, insuficiente para automatización sin verificación.
- Dependencia estricta de vLLM ≥ 0.30.0: versiones anteriores producen respuestas incorrectas con batching de peticiones largas en la arquitectura híbrida.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera del inglés sin evaluación adicional.
- Longitud de contexto no especificada en la información disponible, lo que impide dimensionar despliegues de contexto largo con precisión.
- La licencia MIT cubre las contribuciones del autor, pero el modelo base Qwen3.5-4B está bajo Apache-2.0 y las atribuciones figuran en `NOTICE`; conviene revisarlas antes de uso comercial.
- Modelo con pocas descargas (16) y sin likes, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/caiovicentino1/Eikos-4B-FP8
- Modelo base en Hugging Face: https://huggingface.co/caiovicentino1/Eikos-4B
- Imagen de portada: https://huggingface.co/caiovicentino1/Eikos-4B/resolve/main/assets/eikos_launch.png
- Sección de imágenes de la model card: https://huggingface.co/caiovicentino1/Eikos-4B#images-serve-v13
- Repositorio de llm-compressor (herramienta de cuantización): no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
