# caiovicentino1/Eikos-4B-INT4

## Resumen

Eikos-4B-INT4 es la versión cuantizada a 4 bits del modelo Eikos-4B, desarrollado por el usuario caiovicentino1. Se trata de un modelo especializado en la toma de decisiones tipadas (respuestas sí/no, elección entre N opciones y puntuaciones ordinales) sobre un estado dado, devolviendo una probabilidad calibrada para cada opción en un único pase forward. No es un modelo generativo de propósito general, sino un clasificador-decisor orientado a dominios financieros y de trading, con soporte adicional de entrada de imágenes.

La versión INT4 emplea cuantización GPTQ W4A16 con grupos de 128 y activaciones en bf16, generada con llm-compressor en formato compressed-tensors. La torre de visión, los pesos MTP, los embeddings y el LM head se mantienen en mayor precisión. El modelo base cuenta con 4.539.265.536 parámetros y una arquitectura híbrida basada en Qwen3.5-4B (Gated DeltaNet), según se desprende de las notas de compatibilidad con vLLM.

Su relevancia radica en la combinación de un tamaño contenido (4,0 GB en INT4 frente a 9,3 GB en bf16), calibración explícita de probabilidades y una validación publicada contra el modelo bf16 en 7.371 ítems. El modelo requiere vLLM ≥ 0.30.0 para un funcionamiento correcto en batching con peticiones largas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido basado en Qwen3.5 (Gated DeltaNet), con torre de visión y pesos MTP |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GPTQ W4A16, grupos de 128, activaciones bf16 (compressed-tensors) |
| Idiomas soportados | no disponible |
| Licencia | MIT (contribuciones propias); modelo base Qwen3.5-4B bajo Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, GPTQ) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B, una arquitectura híbrida que combina mecanismos de atención con Gated DeltaNet, según se indica en las advertencias de compatibilidad con vLLM. La versión INT4 conserva en bf16 la torre de visión, los pesos MTP (multi-token prediction), los embeddings y el LM head, mientras que el resto de pesos del transformer se cuantizan a 4 bits con GPTQ W4A16 y grupos de 128. La calibración GPTQ se realizó sobre 256 ítems de entrenamiento, nunca sobre datos de evaluación.

El proceso de cuantización se llevó a cabo con llm-compressor en formato compressed-tensors. El formato de prompt, la lectura por letras de las opciones y la calibración (`calib.json`, T = 1) son idénticos a los del modelo bf16. No se detalla en la información disponible el volumen de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Toma de decisiones tipadas: respuestas sí/no, elección entre N opciones y puntuaciones ordinales sobre un estado dado.
- Probabilidad calibrada por opción en un único pase forward (ECE de 0,033).
- Modo de confianza: el modelo puede abstenerse o indicar baja certeza; con confianza ≥ 0,90 decide en el 32,9% de los ítems con un 2,0% de error.
- Procesamiento de imágenes mediante torre de visión en bf16 (soporte en serve v1.3).
- Razonamiento sobre reglas comerciales y financieras (trade rules, compositional rules).
- Clasificación de texto en dominios financieros (CUAD, análisis de sentimiento, FinQA como juez).
- Sesiones de agente y API HTTP propias del modelo base Eikos-4B.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Decisión automatizada de trading con umbral de confianza: el modelo evalúa un estado de mercado y devuelve una decisión tipada con probabilidad calibrada, permitiendo descartar automáticamente las decisiones con confianza inferior a 0,90 (donde el error es del 2,0%).
- Validación de reglas comerciales: aplicable a la comprobación de normativas de trade finance sobre documentación, con un 76,0% de acierto en reglas no vistas durante el entrenamiento.
- Clasificación de documentos financieros: uso sobre CUAD y tareas de sentimiento financiero, donde la versión INT4 obtuvo un 75,7% frente al 74,7% del bf16.
- Análisis de capturas de pantalla y UI: con ScreenSpot-v2 (55,0% sin marcas) y ScreenSpot-Pro (52,0%), adecuado para localizar elementos en interfaces sin anotaciones.
- Enrutamiento de decisiones con abstención: integrado en pipelines donde el modelo solo actúa cuando su confianza supera un umbral y deriva el resto a revisión humana.
- Evaluación de reglas composicionales: con un 95,8% en reglas del mismo tipo y un 90,7% en libros de reglas nuevos, útil para sistemas de compliance que combinan múltiples condiciones.
- Despliegue en infraestructura modesta: con 4,0 GB de pesos, puede servirse con vLLM en GPUs de consumo para tareas de clasificación y decisión de alto volumen.

## Benchmarks y rendimiento

Resultados publicados en la model card, sobre los mismos 7.371 ítems para ambas versiones, con vLLM 0.30, batching y prefix cache activados:

| Prueba | Eikos-4B (bf16) | Eikos-4B-INT4 |
|---|---|---|
| Tamaño | 9,3 GB | 4,0 GB |
| JevBench público — original / difícil | 91,7 / 73,9 | 91,7 / 72,1 |
| DecisionBench — medio / difícil | 77,1 / 66,6 | 77,1 / 66,2 |
| Batería general (9 tareas) | 75,7 | 75,6 |
| Finanzas (CUAD, sentimiento, FinQA-juez) | 74,7 | 75,7 |
| Reglas comerciales — vistas / no vistas | 74,5 / 76,0 | 74,9 / 76,0 |
| Reglas composicionales — mismo tipo / nuevo dominio / libros de reglas | 96,0 / 91,5 / 91,7 | 95,8 / 91,7 / 90,7 |
| ECE (menor es mejor) | 0,033 | 0,033 |
| Confianza ≥ 0,90: decide / error | 34,7% / 2,5% | 32,9% / 2,0% |
| Misma respuesta que bf16 (todas / confianza ≥ 0,9) | — | 95,5% / 100,0% |

Resultados de visión (300 ítems por conjunto, zero-shot):

| Conjunto | Eikos-4B (bf16) | Eikos-4B-INT4 |
|---|---|---|
| MME (sí/no) | 89,7% | 87,3% |
| MMStar | 67,0% | 66,7% |
| SEED-Bench-2-Plus | 73,7% | 71,7% |
| ScreenSpot-v2, sin marcas | 55,7% | 55,0% |
| ScreenSpot-v2, rejilla 4×4 | 53,3% | 54,0% |
| ScreenSpot-Pro, sin marcas | 52,7% | 52,0% |
| Misma respuesta que bf16: todas / confianza ≥ 0,9 | — | 88,9% / 99,2% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,0 GB solo para pesos; con overhead de activaciones, caché KV y batching, se recomienda un mínimo de 8 GB.
- GPU recomendadas: A100, H100 o L40S para producción con batching alto; RTX 4090 y RTX 3090 para desarrollo y despliegue de volumen medio.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores).
- Opciones de despliegue: vLLM ≥ 0.30.0 es obligatorio (versiones anteriores devuelven respuestas incorrectas al agrupar varias peticiones largas en esta arquitectura híbrida Gated DeltaNet). El repositorio incluye `serve_vllm.sh` para el motor vLLM con lectura por letras y prefix cache híbrida, y `serve.py` para la API HTTP en el puerto 8000. Compatibilidad con llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eikos-4B-INT4 | 4.539 M | no disponible | Decisiones tipadas calibradas, finanzas, visión | MIT (base Apache-2.0) | Hugging Face |
| Eikos-4B (bf16) | 4.539 M | no disponible | Decisiones tipadas calibradas, finanzas, visión | MIT (base Apache-2.0) | Hugging Face |
| Qwen3.5-4B | no disponible | no disponible | Modelo generativo de propósito general | Apache-2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables en la misma categoría de decisión tipada calibrada.

## Limitaciones y advertencias

- El modelo no supera su propia puerta de validación en acuerdo de respuestas: el 95,5% de las respuestas coinciden con bf16 frente al 97% exigido, aunque el 94% de las respuestas divergentes se producen en ítems donde el bf16 tenía confianza inferior a 0,7.
- En visión, la coincidencia con bf16 cae al 88,9% global; el modelo bf16 solo alcanza confianza ≥ 0,90 en el 21% de los ítems de imagen, lo que indica menor fiabilidad en tareas visuales.
- La mayor brecha en visión se da en MME sí/no (87,3% frente a 89,7% en bf16).
- Requiere vLLM ≥ 0.30.0; versiones anteriores producen respuestas incorrectas con batching de peticiones largas.
- No es asesoramiento legal, fiscal ni de inversión, según advierte el autor.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingüe.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- Uso comercial permitido bajo licencia MIT para las contribuciones propias, con atribución a Qwen3.5-4B (Apache-2.0) según el archivo NOTICE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/caiovicentino1/Eikos-4B-INT4
- Modelo base Eikos-4B: https://huggingface.co/caiovicentino1/Eikos-4B
- Sección de imágenes del modelo base: https://huggingface.co/caiovicentino1/Eikos-4B#images-serve-v13
- Imagen de presentación: https://huggingface.co/caiovicentino1/Eikos-4B/resolve/main/assets/eikos_launch.png
