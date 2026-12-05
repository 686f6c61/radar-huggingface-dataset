# eltokh7/lory-4b-v2

## Resumen

Lory-4B v2 es un modelo de decisión de 4.205.751.296 parámetros desarrollado por eltokh7, afinado a partir de jaredpalmer/kev-4b (que a su vez se construye sobre el backbone Qwen3.5-4B-Base). No es un modelo generativo al uso: está diseñado para recibir el perfil de un agente simulado y una pregunta de decisión, y devolver en un único forward pass una distribución de probabilidades calibrada sobre cada opción disponible. Esto elimina la varianza de muestreo típica de la generación de texto y reduce el coste por respuesta.

El modelo está orientado a la simulación de encuestados y a experimentos de economía conductual. Según la model card, iguala a Lory-27B v1 en generalización ciega sellada (73 puntos en Sealed Blind v3) con menos de una sexta parte del tamaño, y supera en lógica económica (DLS v0.2: 82) a modelos de decisión alojados de mayor tamaño como Perplexity Decider v1.2 o Jev 1.14. En predicción de elecciones humanas reales sobre Choices13k alcanza r = +0,79 con 10,3 pp de MAE, superando a un LLM de razonamiento como GLM-5.3 en un solo forward pass.

Es relevante ahora porque empaqueta un modelo de decisión económico en ~8 GB de pesos bf16 fusionados, ejecutable en una GPU consumer de 16+ GB o en Apple Silicon vía MLX, con un throughput declarado de más de 50 peticiones por segundo en una A100 y un coste inferior a 0,25 USD por 1.000 encuestados × 20 preguntas. La licencia es Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-4B-Base, tag qwen3_5_text) |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | inglés (prompts en inglés; personas y dólares de estilo estadounidense) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16 fusionados, ~8 GB) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3.5-4B-Base y se afina sobre Kev-4B de Jared Palmer. La innovación principal no está en la arquitectura del transformer, sino en el paradigma de salida: en lugar de generar texto token a token, Lory-4B v2 produce en un único forward pass una distribución de probabilidad sobre las opciones de una pregunta de decisión. El servidor `kev.serve` expone este comportamiento mediante el endpoint `/v1/systemone`, que recibe un estado (rasgos del agente) y un conjunto de preguntas tipadas (choice, yes/no, escala lineal, Likert) y devuelve probabilidades por opción.

El modelo opera en dos modos sobre el mismo checkpoint: por defecto responde con consistencia económica (teoría de la decisión), y si se añade una clave `style` al diccionario de rasgos cambia a comportamiento humano empírico. La model card indica que el informe técnico con datos de entrenamiento, protocolo de evaluación y construcción del modelo está pendiente de publicación, por lo que no se dispone de número de tokens, composición del dataset ni detalles de RLHF/DPO. Sí se documenta que los pesos se distribuyen completamente fusionados en bf16, sin necesidad de fusionar adaptadores al arrancar.

## Capacidades

- Predicción de decisiones: devuelve probabilidades calibradas sobre opciones discretas en un solo forward pass, sin generación de texto ni varianza de muestreo.
- Lógica económica: consistencia con teoría de la decisión (dominancia, sensibilidad a stakes, aversión al riesgo) medible en la suite DLS v0.2.
- Simulación de encuestados: acepta personas con rasgos (edad, ocupación, renta, actitud ante el dinero) y responde como ese agente.
- Modo dual: modo económico por defecto y modo "persona típica" empírico mediante el rasgo `style`.
- Predicción de elecciones humanas: reproduce patrones de experimentos conductuales (juegos de azar, ultimátum, juegos estratégicos 2×2).
- Soporte de encuestas EDSL: integración con `edsl_decision.py` para ejecutar encuestas EDSL completas con Agents y Scenarios, devolviendo un DataFrame de probabilidades.
- Tipos de pregunta: elección múltiple, sí/no, escala lineal y Likert, con rotaciones de opciones opcionales.
- Tool calling / function calling: no disponible.
- Capacidades de agente multi-step: no disponibles (el modelo es de decisión de un solo paso).
- Multilingüe: no; alcance limitado a inglés.
- Capacidades especiales: ninguna adicional documentada (sin visión, audio ni modo thinking).

## Casos de uso

- Simulación de encuestas de mercado: enviar perfiles de consumidores sintéticos con rasgos demográficos y económicos al endpoint `/v1/systemone` para obtener distribuciones de elección sobre planes, productos o precios, aprovechando el throughput de más de 50 peticiones por segundo en A100.
- Experimentos de economía conductual: replicar juegos de ultimátum, loterías o juegos estratégicos 2×2 con poblaciones sintéticas y comparar las probabilidades predichas con datos humanos, dado el ajuste documentado (r = +0,99 en ofertas de ultimátum).
- Pretest de cuestionarios: ejecutar encuestas EDSL antes del trabajo de campo para detectar opciones dominadas, efectos de orden o preguntas ambiguas, usando el modo económico para consistencia y el modo `style` para realismo.
- Análisis de sensibilidad a precios y stakes: variar los importes y observar cómo se desplaza la distribución de elección, gracias a la métrica de sensibilidad a stakes (76 en la suite).
- Investigación académica en ciencias sociales computacionales: generar respondientes sintéticos calibrados para estudios piloto o análisis de potencia estadística antes de reclutar participantes reales.
- Evaluación de modelos de decisión: usar las suites DLS v0.2, Choices13k y Psych-101/201 como referencia para comparar otros modelos de decisión en tareas económicas.
- Despliegue local en hardware modesto: servir el modelo en una GPU de 16+ GB o en un Mac con Apple Silicon vía MLX para prototipado sin coste de API.

## Benchmarks y rendimiento

Resultados publicados en la model card (DLS v0.2 sobre 9 familias, mayor es mejor; Lottery Slope, teoría 1,0; Bank-Run Payoff Shift, teoría 80):

| Modelo | DLS v0.2 | Stakes Sensitivity | Blind v1 | Bank-Run Payoff Shift | Lottery Slope | Sealed Blind v3 (569 tests) |
|---|---:|---:|---:|---:|---:|---:|
| Lory-4B v2 | 82 | 76 | 86 | 38,0 | 0,68 | 73 |
| Lory-4B v1 | 79 | 74 | 81 | 28,5 | 0,51 | no disponible |
| Kev-4B (base) | 53 | 38 | 67 | −1,0 | 0,05 | no disponible |
| Perplexity Decider v1.2 | 77 | 65 | 93 | 9,0 | 0,43 | no disponible |
| Jev 1.14 | 77 | 64 | no disponible | 3,0 | no disponible | no disponible |
| Lory-27B v1 (ref) | 88 | 82 | 92 | 66,5 | 0,77 | 73 |
| Lory-27B v2 (ref) | 89 | 85 | 95 | 63,5 | 0,94 | 80 |

Predicción de elecciones humanas reales:

| Modelo | Choices13k (r / MAE / same side) | Psych-101/201 (r / MAE) | Fenómenos conductuales (typ / def / gap) | Fenómenos no vistos sellados (typ / def / gap) |
|---|---:|---:|---:|---:|
| Lory-4B v2 | +0,79 / 10,3 pp / 82% | +0,69 / 13,2 pp | 57,9 / 40,3 (+17,6) | 50,4 / 36,7 (+13,7) |
| Lory-4B v1 | no disponible | no disponible | 32,6 / 32,5 (+0,1) | no disponible |
| GLM-5.3 (razonamiento, ref) | +0,78 / 14,9 pp / 79% | no disponible | no disponible | no disponible |
| Lory-27B v2 (ref) | +0,85 / 8,9 pp / 86% | +0,75 / 12,4 pp | 68,1 / 51,7 (+16,4) | 53,9 / 45,7 (+8,2) |

En experimentos humanos no vistos (Psych-101/201), el modelo alcanza r = +0,99 (7 pp MAE) en ofertas del juego del ultimátum y r = +0,82 (14 pp MAE) en juegos estratégicos 2×2 de Zhu et al. 2024. Sin regresión en la suite decision-v7 de Kev (0,868 frente a 0,866 en v1).

## Requisitos de hardware

- VRAM estimada: ~8 GB para los pesos bf16; la model card recomienda GPU de 16+ GB para servir con holgura.
- GPU recomendadas: A100 (más de 50 peticiones/s declaradas), cualquier GPU CUDA con 16+ GB; Apple Silicon vía MPS con aceleración MLX.
- GPU consumer: sí, cabe en tarjetas de 16 GB o más (por ejemplo, RTX 4080/4090 de 16–24 GB); en 8 GB no cabe en bf16.
- Opciones de despliegue: servidor propio `kev.serve` (repositorio github.com/jaredpalmer/kev, commit 2074cc4, `uv sync --extra serve`), con `--device cuda` o `--device mps`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: más de 50 peticiones/s en una A100; coste inferior a 0,25 USD por 1.000 encuestados × 20 preguntas en GPU alquilada. Latencia por petición no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | DLS v0.2 | Choices13k (r) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Lory-4B v2 | 4,2 B | no disponible | 82 | +0,79 | Apache-2.0 | Hugging Face, pesos abiertos |
| Lory-27B v2 | ~27 B (estimado) | no disponible | 89 | +0,85 | no disponible | Hugging Face |
| Perplexity Decider v1.2 | no disponible | no disponible | 77 | no disponible | no disponible | alojado |
| Jev 1.14 | no disponible | no disponible | 77 | no disponible | no disponible | alojado |
| Kev-4B (base) | ~4 B | no disponible | 53 | no disponible | Apache-2.0 | Hugging Face |

Lory-4B v2 ofrece el mejor equilibrio tamaño/rendimiento de la tabla en lógica económica, superando a modelos alojados de mayor tamaño y acercándose a la variante de 27B con menos de una sexta parte de los parámetros. Frente a GLM-5.3 (LLM de razonamiento), obtiene mejor MAE en Choices13k (10,3 pp frente a 14,9 pp) con un solo forward pass.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está calibrado con personas y dólares de estilo estadounidense; puede no representar bien otras culturas, monedas o contextos socioeconómicos.
- Riesgo de alucinación: no aplica en el sentido generativo (no produce texto libre), pero las probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento.
- Limitaciones de idioma: solo inglés; no se garantiza comportamiento correcto con prompts en castellano u otros idiomas.
- Alcance: no es un modelo de propósito general; no soporta generación de texto, código, visión ni tool calling.
- Licencia: Apache-2.0 permite uso comercial, pero se debe mantener la atribución a Kev, Kev-4B y Qwen3.5-4B-Base según indica la model card.
- Documentación incompleta: el informe técnico con datos de entrenamiento y protocolo de evaluación está pendiente; no hay información sobre contexto máximo ni sobre el dataset de afinado.
- Dependencia de infraestructura: el serving requiere el repositorio `kev` en un commit concreto; no hay integración documentada con stacks estándar como vLLM o TGI.
- Para juegos multijugador de equilibrio complejo o máxima precisión numérica en cambios sutiles de stakes, la propia model card recomienda migrar a Lory-27B v2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eltokh7/lory-4b-v2
- Modelo base Kev-4B: https://huggingface.co/jaredpalmer/kev-4b
- Repositorio Kev: https://github.com/jaredpalmer/kev
- Lory-27B v2: https://huggingface.co/eltokh7/lory-27b-v2
- Script de encuestas EDSL: edsl_decision.py (incluido en el repositorio del modelo)
- Informe técnico: pendiente de publicación (no disponible)
