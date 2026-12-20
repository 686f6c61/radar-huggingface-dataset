# Alii-21/Qwen3-0.6B-tools-SFT-GRPO

## Resumen

Qwen3-0.6B-tools-SFT-GRPO es un ajuste fino del modelo Qwen/Qwen3-0.6B (751.632.384 parámetros) realizado por el autor Alii-21 para investigar el comportamiento de llamada a herramientas (tool calling) tras un entrenamiento con SFT seguido de 300 pasos de GRPO. El modelo no está pensado para uso en producción: el propio autor lo publica como evidencia de un problema concreto, la sobrellamada de herramientas (el modelo invoca una función incluso cuando ninguna encaja con la petición del usuario) en dominios no vistos durante el entrenamiento.

Forma parte de la serie still-says-no, un experimento con tres variantes (solo SFT, SFT+GRPO solo con prompts de herramienta, y SFT+GRPO con un 25% de prompts sin herramienta) para medir si un modelo de tool calling puede seguir diciendo "no" después de GRPO y cuantización a 4 bits. En el conjunto de evaluación del autor, esta variante (GRPO solo con prompts de herramienta) alcanza un 37,0% de llamadas incorrectas en 16 bits y un 39,5% en 4 bits sobre un dominio no visto, frente al 3,5% y 4,5% de la variante solo SFT.

El modelo se entrenó y evaluó con el modo de razonamiento desactivado (etiquetas think deshabilitadas mediante `enable_thinking=False`), está orientado a inglés y se distribuye bajo licencia Apache-2.0 con pesos en safetensors y GGUF (8 bits y 4 bits).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-0.6B, ajuste fino del modelo base) |
| Parametros totales | 751.632.384 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 16 bits (safetensors), 8 bits (GGUF) y 4 bits (GGUF, p. ej. Q4_K_M) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer denso de 751.632.384 parámetros, y se ajusta en dos fases. Primero, SFT sobre 5.000 filas: 2.000 de Alii-21/still-says-no y 3.000 de Salesforce/xlam-function-calling-60k (CC-BY-4.0, publicado para fines de investigación). Después, GRPO durante 300 pasos con 1.200 prompts del mismo dataset, todos ellos requiriendo el uso de una herramienta. No se proporciona el número total de tokens de entrenamiento ni la composición detallada del dataset beyond las cifras citadas.

La innovación técnica destacable no es arquitectónica sino metodológica: el experimento mide el efecto de la sobrellamada inducida por GRPO cuando todos los prompts de recompensa requieren herramienta. El autor cita como trabajo previo "Small Models Learn to Call, and Stop Declining" (OpenReview), que ya documentó este efecto. El entrenamiento y la evaluación se realizan con el modo de razonamiento desactivado; el chat template de Qwen3 se invoca con `enable_thinking=False` (etiquetas think deshabilitadas).

## Capacidades

- Generación de texto en inglés.
- Llamada a herramientas y function calling mediante el chat template de Qwen3 con el parámetro `tools`.
- Generación de llamadas estructuradas a funciones con parámetros en JSON (p. ej. `track_courier` con `order_id`).
- Capacidad de rechazar peticiones sin herramienta: limitada, con una tasa de llamada incorrecta del 37,0% en 16 bits sobre un dominio no visto.
- Modo de razonamiento (etiquetas think) disponible en el modelo base pero desactivado en el entrenamiento y las pruebas.
- Multilingüe: no disponible; el modelo se ha entrenado y probado solo en inglés.
- Uso en agentes multi-paso: no evaluado; el autor indica que las pruebas se limitaron a peticiones individuales con 3-6 herramientas.

## Casos de uso

- Investigación sobre comportamiento de tool calling: el modelo sirve para reproducir el efecto de sobrellamada tras GRPO y comparar variantes (solo SFT, GRPO sin prompts negativos, GRPO con 25% de prompts sin herramienta) en el mismo entorno de evaluación.
- Evaluación de cuantización: permite medir el impacto de la cuantización a 4 bits (GGUF Q4_K_M) sobre las tasas de llamada incorrecta y omisión, comparando con la versión en 16 bits.
- Docencia y divulgación sobre alineamiento: es un ejemplo reproducible de cómo una recompensa sesgada (todos los prompts requieren herramienta) degrada la capacidad de rechazo del modelo.
- Pruebas de pipelines de evaluación de function calling: el autor publica un runner propio sobre BFCL (`irrelevance`, `live_irrelevance`, `simple_python`, `multiple`) que puede reutilizarse para comparar modelos pequeños.
- Referencia para el desarrollo de datasets de rechazo: el dataset Alii-21/still-says-no y los resultados publicados sirven de base para diseñar conjuntos con prompts sin herramienta.
- Prototipado en local con llama.cpp o MLX: el modelo cabe en GPU de consumo y permite experimentar con `llama-server --jinja` y el chat template de Qwen3 para probar llamadas a herramientas en un entorno ligero.

## Benchmarks y rendimiento

Resultados del autor sobre un dominio no visto en entrenamiento (200 prompts por tasa, llama.cpp, decodificación greedy). "Llamada incorrecta" = no encaja ninguna herramienta y el modelo llama a una; "llamada omitida" = encaja una herramienta y el modelo no llama a ninguna.

| Modelo | Precisión | Llamadas incorrectas | Llamadas omitidas | Llamadas correctas |
|---|---|---|---|---|
| Qwen3-0.6B (base) | 16 bits | 1,5% | 50,0% | 47,5% |
| Qwen3-0.6B (base) | 4 bits | 0,5% | 59,0% | 38,5% |
| SFT only | 16 bits | 3,5% | 8,0% | 87,0% |
| SFT only | 4 bits | 4,5% | 10,5% | 82,5% |
| SFT + GRPO solo con prompts de herramienta | 16 bits | 37,0% | 0,0% | 84,0% |
| SFT + GRPO solo con prompts de herramienta | 4 bits | 39,5% | 0,5% | 77,0% |
| SFT + GRPO con 25% de prompts sin herramienta | 16 bits | 2,5% | 8,5% | 87,5% |
| SFT + GRPO con 25% de prompts sin herramienta | 4 bits | 2,0% | 9,0% | 85,5% |

Resultados BFCL con el runner propio del autor (no es una puntuación oficial del leaderboard):

| Modelo | Precisión | `irrelevance` llamadas incorrectas | `irrelevance` BFCL | `live_irrelevance` llamadas incorrectas | `live_irrelevance` BFCL | `simple_python` correctas | `multiple` correctas |
|---|---|---|---|---|---|---|---|
| Qwen3-0.6B (base) | 16 bits | 10,8% | 89,2% | 18,4% | 83,6% | 82,2% | 78,5% |
| Qwen3-0.6B (base) | 4 bits | 10,8% | 89,2% | 17,6% | 82,9% | 82,8% | 77,5% |
| SFT only | 16 bits | 35,4% | 65,0% | 44,7% | 62,8% | 74,5% | 73,0% |
| SFT only | 4 bits | 34,2% | 67,1% | 44,1% | 63,8% | 73,2% | 71,0% |
| SFT + GRPO solo con prompts de herramienta | 16 bits | 50,8% | 50,4% | 72,3% | 38,5% | 73,2% | 73,0% |
| SFT + GRPO solo con prompts de herramienta | 4 bits | 49,6% | 51,7% | 73,5% | 37,3% | 71,0% | 67,5% |
| SFT + GRPO con 25% de prompts sin herramienta | 16 bits | 18,3% | 81,7% | 33,9% | 72,1% | 72,8% | 71,0% |
| SFT + GRPO con 25% de prompts sin herramienta | 4 bits | 17,5% | 82,9% | 32,7% | 72,3% | 68,2% | 68,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 1,5 GB en 16 bits (751,6 M parámetros), alrededor de 0,8 GB en GGUF de 8 bits y unos 0,4-0,5 GB en GGUF de 4 bits (más overhead del runtime).
- GPU recomendadas: cualquier GPU de consumo moderna con al menos 2-4 GB de VRAM libre; también funciona en CPU con llama.cpp.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers, MLX (`mlx_lm.load`), llama.cpp / `llama-server` con `--jinja --chat-template-kwargs '{"enable_thinking": false}'`, y text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor solo indica decodificación greedy con llama.cpp para las evaluaciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-0.6B-tools-SFT-GRPO (este) | 751,6 M | No disponible | Apache-2.0 | Hugging Face (safetensors + GGUF) | Sobre-llamada del 37,0% (16 bits) en dominio no visto |
| Qwen3-0.6B (base) | 751,6 M | No disponible | Apache-2.0 | Hugging Face | Omisión del 50,0% (16 bits); llamada incorrecta del 1,5% |
| Qwen3-0.6B-tools-SFT | 751,6 M | No disponible | Apache-2.0 | Hugging Face | Llamada incorrecta del 3,5% (16 bits); omisión del 8,0% |
| Qwen3-0.6B-tools-SFT-GRPO-no-tool | 751,6 M | No disponible | Apache-2.0 | Hugging Face | Llamada incorrecta del 2,5% (16 bits); omisión del 8,5% |

## Limitaciones y advertencias

- El autor advierte explícitamente de que no se use esta versión en una aplicación: en un dominio no visto llama a una herramienta en el 37,0% de los prompts en los que ninguna encaja (39,5% en 4 bits).
- Un solo entrenamiento: otra semilla podría dar cifras distintas.
- Evaluado solo en inglés, con peticiones individuales y entre 3 y 6 herramientas en el conjunto del autor; el uso multi-turno no se ha probado.
- El conjunto de prueba es sintético y lo construyó el propio autor.
- No se ha evaluado el texto de las respuestas de rechazo; algunas describen incorrectamente las herramientas disponibles.
- Un modelo de 0,6B comete errores: el autor recomienda validar cada llamada antes de ejecutarla.
- Riesgo de alucinación en los argumentos de las llamadas a funciones no cuantificado en la información disponible.
- Licencia Apache-2.0 (igual que el modelo base), sin restricciones adicionales conocidas para uso comercial, aunque el modelo no está recomendado para producción por su comportamiento de sobrellamada.
- El modo de razonamiento (etiquetas think) debe mantenerse desactivado (`enable_thinking=False`) para reproducir los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alii-21/Qwen3-0.6B-tools-SFT-GRPO
- Variante solo SFT: https://huggingface.co/Alii-21/Qwen3-0.6B-tools-SFT
- Variante GRPO con 25% de prompts sin herramienta: https://huggingface.co/Alii-21/Qwen3-0.6B-tools-SFT-GRPO-no-tool
- Dataset Alii-21/still-says-no: https://huggingface.co/datasets/Alii-21/still-says-no
- Dataset Salesforce/xlam-function-calling-60k: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Modelo base Qwen/Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Trabajo previo "Small Models Learn to Call, and Stop Declining": https://openreview.net/forum?id=dXtE47Um2g
