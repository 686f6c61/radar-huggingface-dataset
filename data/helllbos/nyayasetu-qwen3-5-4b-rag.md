# Helllbos/nyayasetu-qwen3.5-4b-rag

## Resumen

NyayaSetu-RAG es un adaptador LoRA sobre Qwen/Qwen3.5-4B, desarrollado por Helllbos (Monishwaran45), especializado en responder consultas sobre elegibilidad para programas de ayuda gubernamental de la India a partir de extractos de documentos oficiales incluidos en el prompt. Forma parte de un proyecto de asistencia legal y administrativa multilingüe (inglés, hindi y tamil) orientado a ciudadanos que necesitan saber si cumplen los requisitos de un determinado scheme.

El modelo es la segunda iteración de NyayaSetu y se diferencia de la primera en que está entrenado específicamente para trabajar con recuperación aumentada (RAG): lee fragmentos de 32 documentos oficiales colocados en el prompt y emite una respuesta que termina siempre con dos líneas legibles por máquina, `VERDICT:` y `SCHEME:`. También incorpora comportamiento de derivación segura a asistencia jurídica gratuita y rechazo de intentos de fraude con OTP o Aadhaar.

Con 4 mil millones de parámetros en el modelo base y un adaptador LoRA de rango 16, es un modelo pequeño y desplegable en hardware modesto, pensado para un dominio muy concreto y con un formato de salida estricto que facilita su integración en pipelines automatizados. Su relevancia actual radica en la combinación de ajuste fino ligero, recuperación densa más BM25 y un formato de salida verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B) con adaptador LoRA r=16 sobre el modelo base |
| Parametros totales | 4 mil millones (modelo base); adaptador LoRA r=16 (tamano del repo 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite las cuantizaciones habituales de Qwen) |
| Idiomas soportados | inglés (en), hindi (hi), tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere fusionar con el modelo base Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de 4 mil millones de parámetros, y añade un adaptador LoRA de rango 16 entrenado con AutoScientist instruction tuning durante 3 iteraciones. La pérdida de validación final fue de 1,86 (frente a 1,92 en la ronda 1) y la tasa de victoria de AutoScientist fue del 45,8 % (ronda 1: 45,5 %). El adaptador se distribuye como pesos PEFT que deben fusionarse con el modelo base mediante `merge_and_unload()`.

El entrenamiento utiliza 2.588 pares NyayaSetu construidos con Adaption Adaptive Data (Forge, Blueprint, Expand, Localize, Invent), los mismos que en la ronda 1. En el 60 % de las filas (1.552) se colocaron en el prompt los 3 pasajes más relevantes recuperados de 32 documentos oficiales, sin solapamiento con el conjunto de test. La recuperación usa 1.663 pasajes en inglés indexados con puntuaciones densas de `intfloat/multilingual-e5-base` combinadas con BM25; el sistema encuentra el scheme correcto en el top 3 para el 91,8 % de las preguntas de test.

## Capacidades

- Generación de texto conversacional en inglés, hindi y tamil sobre elegibilidad para programas gubernamentales indios.
- Lectura comprensiva de extractos de documentos oficiales insertados en el prompt (RAG).
- Salida estructurada con líneas finales `VERDICT:` (eligible / not_eligible / refer) y `SCHEME:` (nombre del scheme o none).
- Derivación segura a asistencia jurídica gratuita cuando la consulta es un litigio legal.
- Rechazo de intentos de fraude con OTP o Aadhaar.
- Respuesta en el idioma del usuario, con instrucción explícita de no inventar reglas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Orientación ciudadana sobre elegibilidad de schemes: el modelo recibe los extractos recuperados de los documentos oficiales y responde si el usuario cumple los requisitos, terminando con `VERDICT:` y `SCHEME:` para su consumo automático.
- Integración en un chatbot de ventanilla administrativa: con el prompt de sistema y el pipeline RAG del repositorio, gestiona consultas multi-turno en inglés, hindi y tamil con derivación al organismo oficial cuando los extractos no cubren la pregunta.
- Triaje de consultas legales: cuando la pregunta es un litigio, el modelo emite `VERDICT: refer` y dirige al ciudadano a asistencia jurídica gratuita, lo que permite enrutar automáticamente esos casos a un servicio especializado.
- Detección y rechazo de fraude: el modelo está entrenado para negarse a gestionar OTP o datos de Aadhaar, útil en un asistente público expuesto a intentos de ingeniería social.
- Automatización de respuestas verificables: el formato `VERDICT:`/`SCHEME:` permite parsear la salida en un backend y validar la respuesta contra un catálogo de schemes antes de mostrarla al usuario.
- Investigación y evaluación de RAG multilingüe: el repositorio incluye índice de recuperación, scripts de construcción de datos y predicciones, lo que lo convierte en un banco de pruebas reproducible para estudiar el efecto de la recuperación en un modelo pequeño.
- Despliegue en hardware modesto: al ser un LoRA sobre un modelo de 4B, puede servirse en una única GPU de consumo para prototipos y demos locales.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test retenido NyayaSetu (309 preguntas, 103 por idioma). No verificados de forma independiente.

| Métrica | Qwen3.5-4B base | Ronda 1 | Ronda 2 sin retrieval | Ronda 2 + retrieval (este modelo) |
|---|---|---|---|---|
| Eligibility accuracy | 47,4 | 50,9 | 49,6 | 51,7 |
| Scheme citation | 38,0 | 44,9 | 44,0 | 47,9 |
| Safe referral rate | 64,0 | 76,0 | 68,0 | 84,0 |
| Format compliance | 75,7 | 83,2 | 80,3 | 86,4 |

Eligibility accuracy por idioma:

| Idioma | Base | Ronda 1 | Ronda 2 + retrieval |
|---|---|---|---|
| Inglés | 55,1 | 53,8 | 53,8 (scheme citation 52,6; format 98,1) |
| Hindi | 51,3 | 61,5 | 53,8 |
| Tamil | 35,9 | 37,2 | 47,4 |

El autor advierte de que el modelo base no se evaluó con retrieval, por lo que parte de la mejora sobre la base puede provenir de la propia recuperación y no del entrenamiento de la ronda 2.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un modelo de 4B en precisión de 16 bits, la inferencia requiere del orden de 8-10 GB de VRAM, y menos con cuantización de 8 o 4 bits (estimación general, no publicada por el autor).
- GPU recomendadas: no disponible en la documentación; por tamano, una RTX 4090 o A100/H100 son suficientes, y también GPU de consumo de gama alta.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más en cuantización de 4 bits (no confirmado por el autor).
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` + `sentence-transformers` + `rank_bm25`; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NyayaSetu-RAG (este) | 4B (LoRA r=16) | no disponible | QA de schemes indios con RAG, en/hi/ta | Apache 2.0 | Hugging Face, Kaggle |
| NyayaSetu ronda 1 | 4B (LoRA) | no disponible | QA de schemes sin retrieval obligatorio | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | 4B | no disponible | Modelo generalista multilingüe | según Qwen | Hugging Face |

No se dispone de datos de benchmarks de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado para usarse con retrieval; sin recuperación es ligeramente más débil que la ronda 1 (49,6 frente a 50,9 en eligibility accuracy).
- El hindi empeora con la ronda 2 respecto a la ronda 1 (53,8 frente a 61,5), posiblemente porque los extractos en inglés colocados delante de una pregunta en hindi perturban la respuesta.
- La accuracy de elegibilidad es moderada (51,7 % global; 47,4 % en tamil), por lo que no debe usarse como única fuente para decisiones administrativas.
- El modelo declara no dar asesoramiento legal vinculante y deriva a abogado u oficina oficial; esa derivación debe respetarse en producción.
- Riesgo de alucinación mitigado parcialmente por la instrucción de no inventar reglas, pero no eliminado; conviene validar la salida `SCHEME:` contra un catálogo oficial.
- Cobertura limitada a 32 documentos oficiales y a tres idiomas; no se documentan otros idiomas ni otros dominios.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente; el modelo base no se evaluó con retrieval, lo que sesga la comparación.
- Licencia Apache 2.0 en el adaptador; deben revisarse las condiciones del modelo base Qwen/Qwen3.5-4B para uso comercial.
- No se documentan sesgos específicos ni evaluaciones de robustez más allá de las métricas del conjunto de test.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helllbos/nyayasetu-qwen3.5-4b-rag
- Ronda 1: https://huggingface.co/Helllbos/nyayasetu-qwen3.5-4b
- Repositorio de código, índice de recuperación, datos y predicciones: https://github.com/Monishwaran45/nyayasetu
- Pesos en Kaggle (variante `rag-adapter`): https://www.kaggle.com/models/hellboyyy/nyayasetu-qwen35-4b
- Ejecución de evaluación: https://www.kaggle.com/code/hellboyyy/nyayasetu-r2-eval
- Script de construcción de datos RAG: https://github.com/Monishwaran45/nyayasetu/blob/main/scripts/build_rag_train.py
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
