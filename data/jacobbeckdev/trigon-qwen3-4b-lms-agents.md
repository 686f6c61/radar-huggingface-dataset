# jacobbeckdev/trigon-qwen3-4b-lms-agents

## Resumen

trigon qwen3-4b-lms-agents v1.1 es un modelo de decisión tipada desarrollado por jacobbeckdev. No es un modelo generativo al uso: recibe un estado (por ejemplo, un texto de entrada) y un mapa de preguntas tipadas (elección múltiple, sí/no o puntuación) y devuelve una distribución de probabilidad calibrada para cada pregunta en una sola pasada de prefill. El modelo está pensado para ser servido a través de la pasarela trigon, no como un chat convencional.

El backbone es Qwen3-4B congelado (Apache-2.0), sobre el que se aplica un adaptador LoRA de rango 16 más un mecanismo de lectura de respuestas (`adapter.pt`) que puntúa cada opción como continuación del propio backbone: `w * log p(answer) + residual`, con pesos `w` de 0,303 para preguntas de elección y 0,482 para sí/no. El bundle completo se distribuye bajo licencia Apache-2.0.

La relevancia del modelo reside en su enfoque de calibración: en lugar de generar texto libre, produce distribuciones calibradas por pregunta, lo que lo hace adecuado para enrutamiento, clasificación de intenciones, moderación de contenido y evaluación de acciones web. La versión v1.1 corrige la calibración de las respuestas sí/no que en v1 se servían sin calibrar, reduciendo el error de calibración esperado (ECE) medio en el benchmark público de decisión de 0,073 a 0,068.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3-4B congelado) + adaptador LoRA rango 16 + cabecera de lectura de respuestas |
| Parametros totales | 4B (backbone Qwen3-4B) + adaptador LoRA rango 16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `adapter.pt` (PyTorch) + archivos SHA256SUMS |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-4B en su commit `1cfa9a7208912126459214e8b04321603b3df60c`, que se mantiene congelado y se descarga desde su propio repositorio, nunca se republica en este bundle. Sobre ese backbone se entrena un adaptador LoRA de rango 16 y un mecanismo de lectura que puntúa cada respuesta candidata como la continuación que el backbone le asignaría, combinando `w * log p(answer) + residual`, donde `w` toma valores de 0,303 para preguntas de elección y 0,482 para preguntas sí/no. El identificador de build es `trigon-lm-score-qwen3-4b-qwen3-4b-lms-agents-s0+lm-score-v1`.

El entrenamiento se realizó durante 1 época con learning rate 0,0001, semilla 0, en CUDA, con un tiempo total de 3,0 horas. Los datos de entrenamiento provienen de 14 corpus, todos de "green-tier" según la documentación del autor: banking77 (1.500 casos), goemotions (1.238), helpsteer2 (844), measuring_hate_speech (844), hatexplain (1.107), mind2web-train (1.202), wanli (1.500), jailbreak-train (1.199), prompt-injections-train (410), aegis2-train (1.500), más tres corpus generados por profesores (teacher-workflows con 1.400 casos de Qwen2.5-7B-Instruct, teacher-local con 1.120 de Qwen3.6-35B-A3B y teacher-agents con 2.426 de modelos MoE de Qwen3). Los corpus de compartición obligatoria o solo investigación se usan únicamente para evaluación, nunca para entrenamiento.

La calibración se ajustó sobre 4.140 casos retenidos de diez corpus, con conjuntos de opciones remodelados igual que en entrenamiento; las etiquetas de profesor nunca se usan como evidencia de calibración. La versión v1.1 (14 de octubre de 2026) recalibró las respuestas sí/no con una temperatura de 1,2946, verificada en held-out con una mejora de 0,0420 a 0,0275; los pesos y la temperatura de elección se mantienen de v1.

## Capacidades

- Clasificación de intenciones y enrutamiento: devuelve una distribución calibrada sobre un conjunto de opciones tipadas.
- Preguntas de elección múltiple con orden de opciones variable (acuerdo de orden 0,924 en banking77/order).
- Preguntas de sí/no calibradas (boolq con accuracy 0,866 y ECE 0,046).
- Preguntas de puntuación (score) sobre una escala definida por el usuario.
- Detección de jailbreak y prompt injection (entrenado con jailbreak-classification y prompt-injections).
- Moderación de contenido y clasificación de seguridad (Aegis 2.0, measuring hate speech, hatexplain).
- Análisis de emociones (GoEmotions, con siete preguntas por texto).
- Evaluación de acciones web y selección de elementos en páginas no vistas en entrenamiento (Mind2Web).
- Inferencia de relaciones textuales (WANLI).
- No es un modelo de generación de texto libre ni de razonamiento multi-turno; no soporta tool calling ni agentes conversacionales.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y un mapa de categorías tipadas y devuelve una distribución calibrada sobre la categoría correcta, con ECE de 0,028 en banking77/declared, lo que permite fijar umbrales de confianza para escalar a un humano.
- Moderación de contenido en producción: con las preguntas de seguridad entrenadas sobre Aegis 2.0 y measuring hate speech, el modelo puntúa cada mensaje contra políticas tipadas y devuelve probabilidades calibradas que se pueden umbralizar sin reentrenamiento.
- Detección de prompt injection y jailbreak: integrado en la pasarela trigon como filtro previo a un LLM generativo, clasifica la entrada con preguntas sí/no calibradas (temperatura 1,2946) para bloquear intentos de manipulación.
- Análisis de sentimiento y emoción por facetas: dado un texto, se envían varias preguntas de elección (una por emoción) y el modelo devuelve una distribución por pregunta en una sola pasada de prefill, útil para paneles de voz del cliente.
- Automatización de pruebas de interfaz web: el modelo evalúa operaciones y elementos candidatos en páginas no vistas (step success 0,605, element accuracy 0,685) y puede usarse como selector de acciones en pipelines de test end-to-end.
- Clasificación de relaciones textuales (NLI): con el corpus WANLI, el modelo decide si una hipótesis se sigue de una premisa, con distribución calibrada para filtrar datos de entrenamiento o validar extracciones.
- Evaluación de respuestas de otros modelos: al puntuar cada respuesta candidata como continuación del backbone, sirve como juez ligero en pipelines de evaluación automática con umbrales de confianza calibrados.

## Benchmarks y rendimiento

Generality (`scripts/generality.py`, 1.000 casos por tarea, semilla fija):

| Tarea | Accuracy | Azar | ECE | ECE floor p95 | Acuerdo de orden |
|---|---:|---:|---:|---:|---:|
| banking77/declared | 0,793 | 0,013 | 0,028 | 0,045 | |
| banking77/shift | 0,847 | 0,020 | 0,031 | 0,037 | |
| banking77/renamed | 0,836 | 0,020 | 0,029 | 0,035 | |
| clinc150 | 0,926 | 0,020 | 0,115 | 0,039 | |
| boolq | 0,866 | 0,500 | 0,046 | 0,027 | |
| banking77/order | 0,851 | 0,020 | 0,032 | 0,035 | 0,924 |

Acciones web (`scripts/webact.py`, Mind2Web, sitios no vistos en entrenamiento):

| Pasos | Operación | Elemento | Éxito por paso | ECE (floor p95) |
|---:|---:|---:|---:|---|
| 600 | 0,885 | 0,685 | 0,605 | 0,066 (0,053) |

En el benchmark público de decisión, el ECE medio sobre 11 slices pasó de 0,073 a 0,068 con v1.1, con accuracy sin cambios; por slices, Aegis mejoró de 0,072 a 0,034 y las transcripciones de agente de 0,082 a 0,059. El autor advierte que se trata de una sola semilla: una medición, no una certificación.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un backbone de 4B parámetros más un adaptador LoRA rango 16, la inferencia en fp16 requiere aproximadamente 8-10 GB de VRAM, y en cuantización de 4 bits podría caber en GPUs consumer de 8 GB, aunque el autor no publica cifras oficiales.
- GPU recomendadas: el entrenamiento se realizó en CUDA en 3,0 horas; para servicio, una GPU con al menos 16 GB (RTX 4090, A100, H100) es holgada. No se especifican modelos concretos.
- Cabe en GPU consumer: probablemente sí en RTX 4090 y GPUs de 16 GB o más; no confirmado por el autor.
- Despliegue: el modelo se sirve mediante la pasarela trigon (`trigon serve --backend torch --weights adapter.pt`), con variables de entorno `TRIGON_*_PATH` para los calibradores. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo indica una sola pasada de prefill por conjunto de preguntas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trigon qwen3-4b-lms-agents v1.1 | 4B + LoRA r16 | No disponible | Decisión tipada calibrada | Apache-2.0 | Hugging Face (bundle) |
| Qwen3-4B (backbone) | 4B | No disponible en esta ficha | Generación de texto | Apache-2.0 | Hugging Face |
| Qwen2.5-7B-Instruct (profesor) | 7B | No disponible en esta ficha | Generación de texto e instrucciones | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros clasificadores o modelos de decisión en la información proporcionada; la comparativa se limita a los modelos citados en la model card como backbone y profesores. No disponible para alternativas de la misma categoría (modelos de decisión tipada calibrada).

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones multi-turno; su uso está restringido a preguntas tipadas con opciones predefinidas.
- La evaluación se basa en una sola semilla; el autor lo califica explícitamente como "una medición, no una certificación".
- El ECE en clinc150 (0,115) supera el floor p95 (0,039), lo que indica sobreconfianza en ese corpus retenido; conviene revisar umbrales antes de usarlo en producción para esa distribución.
- Los corpus de profesor (teacher-workflows, teacher-local, teacher-agents) aportan cobertura pero no calibración; su calidad depende de los modelos profesores (Qwen2.5-7B-Instruct, Qwen3.6-35B-A3B y MoE de Qwen3).
- Riesgo de alucinación: no aplica en el sentido generativo, pero las distribuciones pueden estar mal calibradas fuera de las distribuciones de entrenamiento (dominio bancario, emociones, seguridad, acciones web).
- Idiomas soportados: no disponibles; los corpus de entrenamiento son mayoritariamente en inglés, por lo que el rendimiento en castellano no está garantizado.
- Restricciones de licencia: el bundle es Apache-2.0, pero el backbone Qwen3-4B se distribuye por separado desde su repositorio y debe cumplir su propia licencia Apache-2.0; los corpus de compartición obligatoria o solo investigación no se usan para entrenar, solo para evaluar.
- El modelo requiere la pasarela trigon y los archivos de calibradores (`TRIGON_*_PATH`); no es un checkpoint autónomo que se pueda cargar directamente con `transformers`.
- La fecha de creación del repositorio (2026-10-07) y la actualización (2026-10-14) indican que se trata de una versión muy reciente, con 0 descargas y 0 likes, sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/jacobbeckdev/trigon-qwen3-4b-lms-agents
- Backbone Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Qwen2.5-7B-Instruct (profesor): https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Banking77: https://github.com/PolyAI-LDN/task-specific-datasets
- GoEmotions: https://github.com/google-research/google-research/tree/master/goemotions
- HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
- Measuring Hate Speech: https://huggingface.co/datasets/ucberkeley-dlab/measuring-hate-speech
- HateXplain: https://github.com/punyajoy/HateXplain
- Mind2Web: https://huggingface.co/datasets/osunlp/Mind2Web
- WANLI: https://huggingface.co/datasets/alisawuffles/WANLI
- jailbreak-classification: https://huggingface.co/datasets/jackhhao/jailbreak-classification
- prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Aegis 2.0 AI Content Safety Dataset: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
