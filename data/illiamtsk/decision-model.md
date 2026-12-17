# illiamtsk/decision-model

## Resumen

`decision-model` es un cross-encoder de clasificación de texto basado en `jhu-clsp/mmBERT-base`, desarrollado por el usuario illiamtsk como proyecto de laboratorio universitario (curso de LLM, Lab 10). El modelo recibe pares `(texto, hipótesis)` y devuelve la probabilidad `p(yes)` de que la hipótesis sea cierta dado el texto, funcionando como un juez binario de afirmaciones.

Sobre esa salida binaria, el wrapper `decision_model.py` construye tres tipos de pregunta (`noul`, `choice` y `score`) expuestos mediante una API local en formato `/v1/systemone`, con un frontend Gradio y un endpoint FastAPI. Su relevancia es acotada: es un experimento reproducible de ajuste fino y calibración sobre BoolQ, con soporte bilingüe ucraniano-inglés, más que un modelo de propósito general.

El modelo tiene 307.531.778 parámetros (encoder BERT de ~307M), un repositorio de 1,3 GB en safetensors y licencia MIT. No está pensado para generación de texto ni para uso conversacional: es exclusivamente un clasificador de pares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base `jhu-clsp/mmBERT-base`) como cross-encoder de pares |
| Parametros totales | 307.531.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/quantizadas publicadas) |
| Idiomas soportados | ucraniano (uk), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-base`, un encoder multilingüe de la familia ModernBERT, y lo ajusta como cross-encoder: la entrada es un par `(texto, hipótesis)` y la salida es una probabilidad binaria `p(yes)`. El wrapper `DecisionModel` agrupa las hipótesis en lotes y aplica calibración por temperatura para producir probabilidades calibradas.

El entrenamiento se realizó en dos fases: primero 2 épocas sobre BoolQ con los embeddings congelados; después 1 época adicional sobre una mezcla de 1.491 ejemplos sintéticos (ucraniano e inglés, 30 dominios) generados con Claude Haiku 5.5 más 4.000 pares de BoolQ. La calibración se guarda en `calibration.json` con dos temperaturas: `temperature_noul` (sigmoide) y `temperature_multi` (softmax sobre opciones). No se documenta el número total de tokens de entrenamiento ni detalles de la composición completa del dataset.

## Capacidades

- Clasificación binaria de pares `(texto, hipótesis)` devolviendo `p(yes)`.
- Tres modos de pregunta mediante el wrapper: `noul` (sí/no), `choice` (selección entre opciones) y `score` (puntuación continua).
- Calibración de probabilidades por temperatura (ECE de 0,026 en `noul` y 0,051 en `choice`+`score`).
- Soporte bilingüe ucraniano-inglés.
- Exposición como API local `POST /v1/systemone` con documentación OpenAPI en `/docs`.
- Interfaz web Gradio en el puerto 7860.
- No soporta generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Verificación de afirmaciones en inglés y ucraniano: dado un documento y una afirmación, el modelo devuelve `p(yes)` calibrada, útil para filtrar contenido antes de revisión humana.
- Preguntas de sí/no sobre pasajes de texto: el modo `noul` permite construir un sistema de QA extractivo binario sobre corpus de dominio acotado.
- Selección entre opciones candidatas: el modo `choice` puntúa varias hipótesis alternativas y devuelve la más probable, aplicable a clasificación de intenciones con etiquetas descriptivas.
- Puntuación de relevancia o coherencia: el modo `score` produce una puntuación continua con MAE de 0,78, útil para ordenar respuestas candidatas en un pipeline de reranking ligero.
- Filtro previo en pipelines de anotación: al ser un encoder de 307M, puede ejecutarse en CPU o GPU modesta para preetiquetar pares y reducir el trabajo manual.
- Prototipado de APIs de decisión: el endpoint `/v1/systemone` con FastAPI sirve como base para integrar un juez binario en un flujo interno de validación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| BoolQ accuracy (test) | 81,5 % |
| Synthetic `choice` accuracy | 92,0 % |
| Synthetic `noul` accuracy | 90,7 % |
| Synthetic `score` accuracy / MAE | 50,7 % / 0,78 |
| ECE `noul` / `choice`+`score` | 0,026 / 0,051 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB para 307M parámetros; en fp16/bf16 alrededor de 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo y también en CPU, dado el tamaño del encoder.
- Opciones de despliegue: el propio `app.py` (Gradio + FastAPI); al ser un encoder estándar de Hugging Face, es compatible con `transformers` y con servidores de inferencia genéricos, aunque no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `illiamtsk/decision-model` | 307,5M | no disponible | Cross-encoder sí/no bilingüe uk-en | MIT | Hugging Face |
| `jhu-clsp/mmBERT-base` (modelo base) | no disponible | no disponible | Encoder multilingüe | no disponible | Hugging Face |
| `google-bert/bert-base-multilingual-cased` | ~178M | 512 tokens | Encoder multilingüe | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Proyecto de laboratorio universitario: no hay evidencia de validación en producción ni de mantenimiento continuado.
- El rendimiento en el modo `score` es bajo (50,7 % de accuracy), por lo que no es fiable para decisiones automáticas basadas en esa salida.
- La calibración se ajustó sobre datos sintéticos y BoolQ; puede degradarse fuera de esos dominios.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica directamente al ser un clasificador, pero sí puede producir falsos positivos en `p(yes)`.
- Cobertura lingüística limitada a ucraniano e inglés; no se documenta comportamiento en castellano.
- Longitud de contexto no especificada; textos largos pueden truncarse según la configuración del tokenizador del modelo base.
- Licencia MIT: permite uso comercial, pero sin garantías del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/illiamtsk/decision-model
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de entrenamiento: https://huggingface.co/datasets/google/boolq
