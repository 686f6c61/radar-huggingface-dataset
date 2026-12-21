# illiamtsk/jev-clone

## Resumen

`illiamtsk/jev-clone` es un cross-encoder de clasificación de texto construido sobre `jhu-clsp/mmBERT-base`, un encoder multilingüe de tipo ModernBERT. El modelo puntúa pares `(text, hypothesis)` y devuelve la probabilidad `p(yes)`, orientado a tareas de verificación de afirmaciones y respuesta a preguntas de tipo sí/no. Está desarrollado por el usuario de Hugging Face `illiamtsk` como proyecto de laboratorio de un curso de LLM (Lab 10).

El modelo se afina en dos fases: primero sobre el conjunto BoolQ (2 épocas con los embeddings congelados) y después sobre 1.491 ejemplos sintéticos en ucraniano e inglés generados con Claude Haiku 5.5, combinados con 4.000 pares adicionales de BoolQ (1 época). La clase envoltorio `decision_model.py` transforma la salida binaria en tres tipos de pregunta (`noul`, `choice`, `score`) expuestas mediante una API local `/v1/systemone`.

Es relevante como ejemplo de pipeline completo de ajuste fino de un encoder multilingüe para clasificación con calibración de probabilidades, con artefactos de entrenamiento, evaluación y despliegue incluidos en el repositorio. El modelo tiene 307.531.778 parámetros, un tamaño de repositorio de 1,3 GB y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base `jhu-clsp/mmBERT-base` |
| Parametros totales | 307.531.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | ucraniano (uk), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en `jhu-clsp/mmBERT-base`, un encoder ModernBERT multilingüe. La tarea es clasificación binaria de pares `(text, hypothesis)`: la salida es `p(yes)`. La clase `DecisionModel` en `decision_model.py` convierte esta probabilidad en tres tipos de pregunta del formato `/v1/systemone`: `noul`, `choice` y `score`. El repositorio incluye dos temperaturas de calibración en `calibration.json`: `temperature_noul` (aplicada sobre sigmoide) y `temperature_multi` (softmax sobre opciones).

El entrenamiento consta de dos fases: (1) BoolQ durante 2 épocas con los embeddings congelados; (2) 1.491 ejemplos sintéticos en ucraniano e inglés cubriendo 30 dominios, generados con Claude Haiku 5.5, más 4.000 pares de BoolQ, durante 1 época. Los scripts de generación de datos (`generate_data.py`, `data/synthetic.jsonl`) y el cuaderno de entrenamiento y evaluación (`Lab10.ipynb`) están incluidos en el repositorio. No se documentan detalles sobre número total de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Clasificación binaria de pares `(text, hypothesis)` devolviendo `p(yes)`.
- Tres modos de pregunta mediante la clase envoltorio: `noul`, `choice` y `score`.
- Calibración de probabilidades con dos temperaturas configurables (`temperature_noul` y `temperature_multi`).
- Soporte multilingüe limitado a ucraniano e inglés.
- Exposición mediante API local `POST /v1/systemone` (FastAPI) y formulario web Gradio en el puerto 7860.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Verificación de afirmaciones en inglés y ucraniano: el cross-encoder puntúa pares `(texto, hipótesis)` y devuelve `p(yes)`, adecuado para comprobar si una afirmación está respaldada por un pasaje dado.
- Respuesta a preguntas de tipo sí/no sobre documentos: integrado detrás de una capa de recuperación, el modelo evalúa si un fragmento recuperado responde afirmativamente a una pregunta binaria.
- Filtrado de candidatos en pipelines RAG: usar `p(yes)` como puntuación de relevancia para reordenar o descartar pasajes antes de pasarlos a un modelo generativo.
- Clasificación con umbral calibrado: las temperaturas de `calibration.json` permiten umbrales consistentes en producción para las tres modalidades (`noul`, `choice`, `score`).
- Evaluación de opciones múltiples: el modo `choice` con softmax sobre opciones sirve para seleccionar entre alternativas predefinidas en cuestionarios o tests automatizados.
- Servicio local de decisión: el endpoint `POST /v1/systemone` y la interfaz Gradio permiten desplegar el modelo como microservicio de clasificación en un entorno de laboratorio o prototipo.
- Investigación y docencia: el repositorio incluye scripts de generación de datos sintéticos, cuaderno de entrenamiento y evaluación, útil como referencia reproducible para ajuste fino de encoders multilingües.

## Benchmarks y rendimiento

Resultados publicados en la model card (conjunto de test):

| Metrica | Valor |
|---|---|
| BoolQ accuracy | 81,5 % |
| Synthetic `choice` accuracy | 92,0 % |
| Synthetic `noul` accuracy | 90,7 % |
| Synthetic `score` accuracy / MAE | 50,7 % / 0,78 |
| ECE `noul` / `choice`+`score` | 0,026 / 0,051 |

No se han publicado comparaciones con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 307,5 M de parámetros en safetensors (repo de 1,3 GB), la inferencia en fp32 ronda los 1,2 GB de pesos y en fp16/bf16 aproximadamente 0,6 GB, más overhead de activaciones.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente en fp16.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores; no se documenta confirmación del autor.
- Opciones de despliegue: la model card describe ejecución local con `app.py` (Gradio + FastAPI, endpoint `POST /v1/systemone`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `illiamtsk/jev-clone` | 307,5 M | no disponible | Clasificación de pares (cross-encoder) | MIT | Hugging Face |
| `jhu-clsp/mmBERT-base` (modelo base) | no disponible en la información | no disponible | Encoder multilingüe base | no disponible | Hugging Face |
| Alternativas de clasificación multilingüe | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo de laboratorio (proyecto de curso, Lab 10): no hay evidencia de validación en producción ni de uso a escala.
- Solo soporta ucraniano e inglés; no se documenta cobertura de otros idiomas.
- La evaluación en tareas sintéticas se realizó sobre datos generados con Claude Haiku 5.5, lo que puede introducir sesgos del generador en las métricas reportadas.
- La métrica `score` muestra un rendimiento bajo (50,7 % de accuracy, MAE 0,78), lo que limita su uso en tareas de puntuación fina.
- No se documenta la longitud máxima de contexto soportada, lo que impide garantizar el comportamiento con entradas largas.
- Riesgo de alucinación no aplica directamente al ser un clasificador, pero la calibración de `p(yes)` puede degradarse fuera de la distribución de entrenamiento (BoolQ + datos sintéticos).
- Licencia MIT: permite uso comercial, pero el modelo base `jhu-clsp/mmBERT-base` tiene su propia licencia que debe verificarse antes de redistribuir o usar comercialmente.
- El repositorio de la model card menciona `illiamtsk/decision-model` como origen de los pesos cargados por la app, mientras que el ID del modelo es `illiamtsk/jev-clone`; conviene verificar la correspondencia antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/illiamtsk/jev-clone
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset: https://huggingface.co/datasets/google/boolq
