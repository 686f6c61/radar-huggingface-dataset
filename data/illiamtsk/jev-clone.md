# illiamtsk/jev-clone

## Resumen

jev-clone es un modelo de clasificación de texto basado en un cross-encoder construido sobre jhu-clsp/mmBERT-base, un transformer de tipo ModernBERT multilingüe. Lo desarrolla illiamtsk como proyecto de laboratorio universitario (curso de LLM, Lab 10) y su función principal es puntuar pares `(texto, hipótesis)` para producir la probabilidad p(yes), es decir, evaluar si una hipótesis se deduce del texto dado. Una clase envoltorio en `jev.py` convierte esa puntuación en tres tipos de pregunta (`noul`, `choice`, `score`) en el formato `/v1/systemone`.

El modelo tiene 307.531.778 parámetros y un repositorio de 1,3 GB en formato safetensors, con licencia MIT y soporte para ucraniano e inglés. Aunque su pipeline declarado es text-classification, su interés radica en que implementa un esquema de decisión estructurado (preguntas sí/no, elección múltiple y puntuación) sobre un backbone encoder compacto, lo que lo hace adecuado para tareas de verificación de afirmaciones y question answering extractivo.

Su relevancia actual es limitada: se trata de un proyecto académico con 0 descargas y 0 likes en el Hub, sin resultados publicados frente a benchmarks estándar más allá de los datos internos del autor. Aun así, sirve como ejemplo reproducible de fine-tuning de un encoder multilingüe con datos sintéticos y calibración de temperatura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder sobre mmBERT-base) |
| Parametros totales | 307.531.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ucraniano (uk), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en jhu-clsp/mmBERT-base, un transformer de la familia ModernBERT orientado a tareas de codificación y clasificación multilingüe. La arquitectura concreta de mmBERT-base (número de capas, dimensión oculta, mecanismo de atención) no se detalla en la información disponible. El modelo recibe un par `(texto, hipótesis)` y devuelve una puntuación que se interpreta como p(yes); la clase envoltorio `jev.py` transforma esa salida en tres modalidades de pregunta: `noul` (sí/no), `choice` (elección entre opciones) y `score` (puntuación continua).

El entrenamiento se realizó en dos fases. Primero, fine-tuning sobre el dataset BoolQ durante 2 épocas con los embeddings congelados. Después, una segunda fase con 1.491 ejemplos sintéticos en ucraniano e inglés cubriendo 30 dominios, generados con Claude Haiku 5.5, combinados con 4.000 pares de BoolQ durante 1 época. Los scripts de generación (`generate_data.py`) y los datos sintéticos (`data/synthetic.jsonl`) están incluidos en el repositorio, y el proceso completo de entrenamiento y evaluación se documenta en `Lab10.ipynb`. El modelo incluye además un archivo `calibration.json` con dos temperaturas de calibración: `temperature_noul` (aplicada con sigmoide) y `temperature_multi` (softmax sobre opciones).

## Capacidades

- Clasificación de pares `(texto, hipótesis)` mediante cross-encoder, devolviendo p(yes).
- Tres modalidades de decisión: `noul` (pregunta sí/no), `choice` (elección múltiple) y `score` (puntuación continua).
- Soporte bilingüe ucraniano e inglés.
- Integración con el formato de API `/v1/systemone` a través de la clase envoltorio `jev.py`.
- Calibración de probabilidades mediante temperaturas específicas por modalidad.
- No dispone de capacidades de generación de texto libre, tool calling, agentes, visión ni audio según la información disponible.

## Casos de uso

- Verificación de afirmaciones (fact-checking): el modelo puntúa pares `(texto fuente, afirmación)` y devuelve p(yes), lo que permite filtrar afirmaciones no respaldadas por un documento de referencia en pipelines de revisión documental.
- Question answering extractivo sobre BoolQ: dado un pasaje y una pregunta formulada como hipótesis, el modelo indica si la respuesta es afirmativa, útil para sistemas de QA binario en inglés.
- Clasificación de consultas de soporte en ucraniano e inglés: la modalidad `choice` permite asignar una consulta a una de varias categorías predefinidas mediante softmax calibrado.
- Enrutamiento de decisiones en formularios estructurados: la modalidad `noul` (sí/no) con temperatura calibrada (`ECE` de 0,026) sirve para decidir si un documento cumple un criterio binario.
- Puntuación de relevancia o similitud semántica: la modalidad `score` devuelve una puntuación continua (MAE de 0,78 en datos sintéticos) aprovechable para ordenar resultados o medir grado de cumplimiento.
- Evaluación educativa automatizada: el proyecto procede de un curso de LLM y su envoltorio `/v1/systemone` puede reutilizarse como referencia para ejercicios de calibración y evaluación de modelos de decisión.
- Prototipado de clasificadores multilingües de bajo coste: con 307 M de parámetros y licencia MIT, puede desplegarse en entornos con recursos limitados para tareas de clasificación binaria o multietiqueta.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| BoolQ accuracy (test) | 81,5 % |
| synthetic `choice` accuracy | 92,0 % |
| synthetic `noul` accuracy | 90,7 % |
| synthetic `score` accuracy / MAE | 50,7 % / 0,78 |
| ECE `noul` / `choice`+`score` | 0,026 / 0,051 |

No se han publicado resultados de benchmarks estándar adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos anteriores provienen de la evaluación interna del autor sobre el conjunto de test de BoolQ y sobre datos sintéticos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 307,5 M de parámetros en precisión completa (fp32) serían aproximadamente 1,2 GB de pesos, y en fp16/bf16 alrededor de 0,6 GB, más el overhead de activaciones.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el modelo cabe en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, así como en A100 o H100 para despliegues por lotes.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM libres según la precisión y el tamaño de lote.
- Opciones de despliegue: al ser un modelo safetensors de la familia ModernBERT, es compatible con bibliotecas de transformers; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jev-clone | 307,5 M | no disponible | BoolQ 81,5 % (test) | MIT | Hugging Face (0 descargas) |
| jhu-clsp/mmBERT-base | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar jev-clone con alternativas de la misma categoría (cross-encoders de clasificación binaria o QA booleano). El único modelo de referencia identificable es su propio backbone, jhu-clsp/mmBERT-base, del que no se detallan parámetros ni resultados en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo se entrenó principalmente con BoolQ (inglés) y datos sintéticos generados por un LLM, lo que puede introducir sesgos del generador y del dominio de entrenamiento.
- Riesgo de alucinación: al ser un clasificador y no un generador, no produce texto libre; el riesgo se traslada a falsos positivos o negativos en la puntuación p(yes).
- Limitaciones de contexto o idioma: solo soporta ucraniano e inglés; la longitud máxima de contexto no está documentada. La cobertura de 30 dominios en los datos sintéticos es limitada.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, sin restricciones documentadas más allá de la atribución habitual.
- Caveats para producción: se trata de un proyecto académico con 0 descargas y 0 likes, sin validación externa ni benchmarks estándar publicados; la evaluación se basa en datos sintéticos generados por el propio autor. La precisión en `score` (50,7 %) y el MAE de 0,78 indican un rendimiento moderado en la modalidad de puntuación continua. No se documentan pruebas de robustez, adversarios ni sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/illiamtsk/jev-clone
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Demo y API (Space): https://huggingface.co/spaces/illiamtsk/jev-clone
- Dataset de entrenamiento: google/boolq (referenciado en la model card)
- Scripts y notebook mencionados en la model card: `jev.py`, `generate_data.py`, `data/synthetic.jsonl`, `Lab10.ipynb`, `calibration.json` (incluidos en el repositorio del modelo)
