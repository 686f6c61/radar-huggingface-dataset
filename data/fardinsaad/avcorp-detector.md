# fardinsaad/AVCORP-detector

## Resumen

AVCORP-detector es un conjunto de adaptadores LoRA publicados por Fardin Saad (junto con Zhe Zhang, Sanjana Cheerla, Amanul Haque y Munindar P. Singh) que convierten el modelo base Qwen3-8B en un detector de engaño especializado para el juego de mesa Avalon. El adaptador actúa como el rol de "Investigator": lee el historial y la discusión de una ronda, genera una traza de razonamiento basada en teoría de la mente (theory of mind) y nombra a los jugadores que considera "Evil". Forma parte del trabajo de investigación AVCORP, que aborda la detección y resistencia al engaño combinando teoría de la comunicación y teoría de la mente.

Técnicamente no es un modelo entrenado desde cero, sino un adaptador PEFT (LoRA de rango 32, alpha 64) sobre Qwen3-8B, un transformer denso de 8 mil millones de parámetros. El entrenamiento combina SFT seguido de GRPO con la librería TRL, ejecutado en una única GPU NVIDIA H100. El repositorio incluye varias configuraciones de adaptadores (con etiquetas de traza o de táctica, y con recompensas "revised" u "original"), cada una con su versión tras SFT y tras SFT+GRPO.

Su relevancia es acotada pero específica: es un artefacto de investigación para estudiar la detección de engaño en entornos multiagente con información incompleta, no un modelo de propósito general. La mejor configuración (`tactic-revised`, run 7) alcanza un 72% de exact match en 25 partidas de Avalon reservadas para evaluación, frente al 48% del modelo sin entrenar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) con adaptadores LoRA (PEFT) |
| Parámetros totales | 8 mil millones (modelo base); los adaptadores LoRA son un subconjunto adicional |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-8B; no especificada en la información) |
| Tipos de cuantización | no disponible (los pesos se publican como adaptadores safetensors en bfloat16 para el base) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA PEFT); el base se carga aparte en bfloat16 |

## Arquitectura y entrenamiento

El modelo base es Qwen3-8B, un transformer denso de 8B parámetros. Sobre él se aplican adaptadores LoRA con rango 32, alpha 64, dropout 0.05 y aplicación a todas las capas lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento se realizó en dos fases: primero SFT y después GRPO mediante TRL, todo en una sola NVIDIA H100. El dataset es AVCORP (`fardinsaad/AVCORP`), un corpus de partidas de Avalon con trazas de razonamiento y etiquetas de táctica de engaño.

La innovación principal no está en la arquitectura sino en el objetivo de entrenamiento: el adaptador produce una traza de teoría de la mente (razonamiento sobre las creencias e intenciones de los demás jugadores) antes de emitir su deducción final, y GRPO optimiza la recompensa de la deducción correcta. Se publican variantes con etiquetas de traza frente a etiquetas de táctica, y con función de recompensa "revised" frente a "original", lo que permite comparar el efecto de cada diseño. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del corpus.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a la deducción en juegos de información incompleta.
- Producción de trazas de razonamiento de teoría de la mente (atribución de creencias e intenciones a otros jugadores).
- Clasificación/identificación de jugadores sospechosos ("Evil") a partir del historial de una ronda.
- Etiquetado de tácticas de engaño (en las variantes `tactic-*`).
- Entrenamiento con SFT y GRPO (TRL), con recompensas verificables sobre la deducción final.
- Capacidades multilingües: limitadas al inglés según la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes genéricos: no disponible; el uso previsto es el rol de Investigator en Avalon.
- Modo thinking: no se documenta explícitamente; el adaptador genera trazas de razonamiento propias del dominio, no etiquetas think genéricas.

## Casos de uso

- Investigación en detección de engaño: usar el adaptador como baseline reproducible para medir la capacidad de un LLM de identificar mentirosos en Avalon, comparando SFT frente a SFT+GRPO con las configuraciones publicadas.
- Estudio de teoría de la mente en LLM: analizar las trazas generadas para evaluar si el modelo atribuye creencias e intenciones coherentes a otros agentes, y cómo varían entre las variantes `trace-*` y `tactic-*`.
- Evaluación de recompensas con GRPO: replicar el pipeline de TRL con las funciones de recompensa "revised" y "original" para estudiar el impacto del diseño de recompensa en el exact match (72% frente a 48% en el run 7).
- Agentes multiagente en entornos de información incompleta: integrar el adaptador como módulo de "investigador" dentro de una simulación de Avalon para generar hipótesis sobre aliados y enemigos ronda a ronda.
- Análisis de robustez frente al engaño: enfrentar el detector a jugadores adversarios (humanos o LLM) y medir la degradación del exact match, útil para estudiar defensas ante manipulación.
- Docencia y divulgación: demostrar en un entorno controlado cómo un LLM de 8B con LoRA puede especializarse en una tarea de razonamiento social con un presupuesto de entrenamiento de una sola H100.

## Benchmarks y rendimiento

Los resultados publicados miden exact match sobre 25 partidas de Avalon reservadas: proporción de partidas en las que la deducción final nombra correctamente a ambos jugadores Evil. En evaluación, cada prompt de ronda incluye las trazas anteriores del propio detector.

| Configuración | Sin entrenar | SFT | SFT + GRPO |
|---|---|---|---|
| Run 7: `tactic-revised` | 48% | 48% | 72% |
| Run 6: `tactic-original` | 48% | 52% | 48% |
| Run 5: `trace-revised` (media de 3 semillas) | 24% | 38,7% | 64,0% |
| Run 4: `trace-original` (media de 3 semillas) | 24% | 36,0% | 33,3% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El modelo base Qwen3-8B en bfloat16 requiere aproximadamente 16 GB de VRAM solo para los pesos, más memoria para el contexto y el KV cache; en la práctica, entre 20 y 24 GB para inferencia cómoda.
- Los adaptadores LoRA añaden una sobrecarga mínima de memoria respecto al base.
- GPU recomendadas: NVIDIA H100 o A100 para entrenamiento e inferencia a gran escala; una RTX 4090 (24 GB) puede alojar el base en bfloat16 o cuantizado para inferencia.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB); en GPUs de 16 GB sería necesario cuantizar el base.
- Opciones de despliegue: transformers + peft (el método documentado), y potencialmente vLLM, TGI o llama.cpp con el base cuantizado, aunque la información no detalla recetas para estas herramientas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia, el propio modelo sin entrenar (Qwen3-8B) sirve de baseline interno, con un 48% de exact match en el run 7 frente al 72% del adaptador tras SFT+GRPO.

| Modelo | Parámetros | Contexto | Exact match (run 7) | Licencia |
|---|---|---|---|---|
| AVCORP-detector (`tactic-revised/grpo`) | 8B + LoRA | no disponible | 72% | Apache 2.0 |
| Qwen3-8B sin entrenar | 8B | no disponible | 48% | Apache 2.0 |
| Alternativas de detección de engaño | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: el adaptador está especializado en Avalon y en el rol de Investigator; no es un modelo de propósito general.
- Resultados sobre una muestra pequeña: 25 partidas reservadas, lo que limita la significación estadística de las diferencias (por ejemplo, entre 48% y 52%).
- Alta varianza entre configuraciones: el run 6 no mejora con GRPO (52% a 48%) y el run 4 empeora (36,0% a 33,3%), lo que sugiere sensibilidad al diseño de recompensa y a la semilla.
- Solo inglés: la model card declara únicamente `en`.
- Riesgo de alucinación en las trazas de razonamiento: el modelo puede generar atribuciones de intención plausibles pero incorrectas, algo especialmente problemático en un detector de engaño.
- Sesgos: no documentados en la información disponible; al entrenarse sobre un corpus de partidas sintéticas o semi-sintéticas, puede heredar sesgos de ese corpus.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el modelo está pensado para investigación; no se documentan garantías de robustez en producción.
- Dependencia del formato de prompt: la evaluación y el uso requieren el formato exacto del repositorio `Detector/`; desviarse de él puede degradar el rendimiento.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema mínimo, sin validación independiente conocida.

## Enlaces

- Hugging Face: https://huggingface.co/fardinsaad/AVCORP-detector
- Dataset AVCORP: https://huggingface.co/datasets/fardinsaad/AVCORP
- Paper (arXiv): https://arxiv.org/abs/2611.10176
- Código y prompts: https://github.com/fardinsaad/_AVCORP_
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
