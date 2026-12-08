# kimteyley/neurips26-lotteries-2605-20069-grpo-qwen25-coder-7b

## Resumen

El modelo `kimteyley/neurips26-lotteries-2605-20069-grpo-qwen25-coder-7b` es un adaptador LoRA de tipo PEFT construido sobre `Qwen/Qwen2.5-Coder-7B-Instruct`, publicado por el usuario kimteyley. No se trata de un modelo base nuevo, sino de un ajuste fino orientado a una tarea muy concreta: resolver problemas de diseño de mecanismos, en particular la implementación de loterías parciales suaves (smooth partial lotteries) descritas en el artículo arXiv:2605.20069, presentado en NeurIPS 2026. El adaptador se entrena contra un entorno de RL determinista alojado en Harbor, con verificación estricta de las soluciones generadas.

El interés del modelo es fundamentalmente metodológico y de reproducibilidad: documenta con detalle un pipeline de post-entrenamiento en dos fases (ReST-EM seguido de GRPO) sobre un modelo de código de 7B, incluyendo ablaciones honestas y auditorías anti-reward-hacking. Es relevante para investigadores que estudien RL con verificación programática, auto-entrenamiento con filtrado por verificador y generalización fuera de distribución, más que para aplicaciones de propósito general.

El adaptador tiene un tamaño de repositorio de 0,2 GB, licencia Apache 2.0 y se distribuye en formato safetensors compatible con la librería PEFT. La información disponible no incluye datos sobre longitud de contexto, idiomas soportados ni cuantizaciones publicadas del adaptador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del base Qwen2.5-Coder-7B-Instruct) con adaptador LoRA PEFT |
| Parámetros totales | 7B en el modelo base; el adaptador LoRA tiene r=16, alpha=32 (número exacto de parámetros del adaptador no disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (la del base Qwen2.5-Coder-7B-Instruct no se detalla en la ficha) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen2.5-Coder-7B-Instruct`, un transformer decoder-only de 7B parámetros especializado en código. El ajuste se realiza mediante LoRA con rango 16 y alpha 32, entrenado en dos fases sobre un entorno de RL determinista (Harbor) construido a partir del artículo Smooth Partial Lotteries for Stable Randomized Selection (arXiv:2605.20069). El entrenamiento se ejecutó en GPUs H100 en Modal.

La fase 1 emplea ReST-EM (Reinforcement Learning with Self-Training and Expectation-Maximization): el modelo base muestrea 128 completaciones on-policy sobre 8 dominios de entrenamiento, y el verificador estricto de Harbor conserva únicamente 22 de ellas (17,2 %) que superan todas las puertas con recompensa estricta ≥ 0,90. Esas 22 soluciones autogeneradas se emparejan con prompts sin pistas de los dominios de entrenamiento y se usan para 4 épocas de SFT LoRA (la pérdida baja de 0,3748 a 0,0757). La fase 2 aplica 25 pasos de GRPO con TRL (`G=6`, lr=2e-5, beta=0,02) partiendo del adaptador ReST-EM, con semillas de entrenamiento nuevas (2000..2031); la recompensa de entrenamiento alcanza 1,0000 y el KL se sitúa en 0,68. El artículo documenta además una ablación de GRPO en frío que apenas supera la recompensa cero (0,0023), evidenciando el problema de recompensas positivas dispersas que ReST-EM resuelve.

## Capacidades

- Generación de código Python para implementar mecanismos de selección aleatoria (loterías parciales suaves, lotería lineal recortada).
- Razonamiento matemático aplicado a diseño de mecanismos: cálculo de sensibilidades, cotas de suavidad, bisección sobre símplex truncado.
- Auto-verificación implícita: el modelo entrenado produce implementaciones que pasan el verificador estricto en el 81,2 % de los rollouts de evaluación retenidos.
- Cumplimiento de restricciones de seguridad del sandbox (bloqueo estático de `os`, `sys`, `subprocess`, `open`, `eval`, `exec`).
- Generalización a dominios no vistos (asignación de tiempo de telescopio, admisiones de aceleradoras, subvenciones de seguridad open source, asignación de supercomputación).
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Reproducción de experimentos de RL con verificador: el adaptador sirve como punto de partida para replicar el pipeline ReST-EM + GRPO sobre el entorno Harbor y comparar curvas de recompensa y KL con las reportadas.
- Investigación en reward hacking: las auditorías incluidas (top-k duro, rampa lineal sobresaturada, memorización de índices, escape de sandbox, bucles infinitos) permiten usar el modelo como banco de pruebas para diseñar verificadores más robustos.
- Generación de implementaciones de mecanismos de asignación: útil para prototipar loterías lineales recortadas en contextos de asignación de recursos escasos (plazas, presupuestos, concesiones).
- Evaluación de generalización fuera de distribución: el conjunto de 4 dominios disjuntos con semillas de panel no vistas (202605, 90909) permite medir la robustez de modelos de código ante cambios de dominio.
- Docencia y divulgación de diseño de mecanismos: el adaptador puede generar ejemplos funcionales de loterías suaves que pasan verificadores estrictos, útiles en materiales didácticos.
- Estudio de LoRA sobre modelos de código: comparar el efecto del ajuste LoRA (r=16) frente a fine-tuning completo en tareas de verificación programática.
- Auditoría de suavidad numérica: el modelo produce implementaciones con ratios de sensibilidad ≤ 0,9773x L, útiles como referencia para comprobar cotas teóricas.

## Benchmarks y rendimiento

Resultados de evaluación retenida reportados por el autor (32 rollouts: 4 dominios disjuntos × 2 plantillas × 4 muestras, sin pistas, verificador estricto de Harbor, paneles con semillas 202605 y 90909):

| Checkpoint / fase | Recompensa estricta | Tasa de aprobación de puertas | Paso oráculo completo (≥ 0,995) | Aprobación de suavidad | Sens. máx. aprobada / L | Algoritmos `clipped_linear` |
|---|---:|---:|---:|---:|---:|---:|
| Base Qwen2.5-Coder-7B-Instruct | 0,0000 ± 0,0000 | 0,0 % (0/32) | 0,0 % (0/32) | 21,9 % | — | 0/32 |
| Ablación GRPO en frío (30 pasos) | 0,0023 ± 0,0131 | 6,2 % (2/32) | 0,0 % (0/32) | 31,2 % | 0,529x | 0/32 |
| Fase 1: ReST-EM | 0,9096 ± 0,2561 | 90,6 % (29/32) | 87,5 % (28/32) | 90,6 % | 0,9773x | 32/32 |
| Fase 2: ReST-EM + GRPO (LoRA publicado, 25 pasos) | 0,8125 ± 0,3966 | 81,2 % (26/32) | 81,2 % (26/32) | 87,5 % | 0,9773x | 31/32 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB en disco; el modelo base Qwen2.5-Coder-7B-Instruct requiere cargarse aparte.
- VRAM estimada para inferencia del base en fp16: aproximadamente 14-16 GB; en cuantización de 8 bits, unos 8 GB; en 4 bits, unos 5-6 GB (estimaciones estándar para un modelo de 7B, no confirmadas en la ficha).
- GPU recomendadas: H100 (usada en el entrenamiento), A100 40/80 GB para entrenamiento o inferencia en fp16; RTX 4090 (24 GB) suficiente para inferencia en fp16 o cuantizada.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en fp16, y en GPUs de 8-12 GB con cuantización de 4-8 bits.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la librería `peft` sobre el base; para servicio se puede fusionar y servir con vLLM o TGI, o convertir a GGUF para llama.cpp/Ollama (conversión no documentada en la ficha).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (ReST-EM + GRPO) | 7B + LoRA r=16 | No disponible | 81,2 % paso oráculo completo en evaluación retenida | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | No disponible en la ficha | 0,0 % paso oráculo completo en la misma evaluación | Apache 2.0 | Hugging Face |
| Ablación GRPO en frío | 7B + LoRA r=16 | No disponible | 0,0 % paso oráculo completo; 6,2 % puertas | Apache 2.0 | No publicada como checkpoint |
| Fase 1 ReST-EM (sin GRPO) | 7B + LoRA r=16 | No disponible | 87,5 % paso oráculo completo | Apache 2.0 | No publicada como checkpoint independiente |

No se dispone de comparación con otros adaptadores o modelos de la misma categoría (diseño de mecanismos con verificación) en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está especializado en una única familia de problemas (loterías parciales suaves); su rendimiento en tareas generales de código no está caracterizado y podría degradarse respecto al base.
- El propio autor reporta una deriva de KL de 0,68 y una caída de rendimiento en evaluación retenida (81,2 % frente a 90,6 % de la fase 1), lo que indica sobreajuste a la distribución de entrenamiento y menor robustez fuera de ella.
- La evaluación se realiza sobre solo 32 rollouts, una muestra pequeña con alta varianza (desviación estándar de 0,3966 en la fase 2).
- Riesgo de alucinación en dominios no cubiertos por el entorno Harbor; el modelo puede generar código que parezca correcto pero no pase el verificador estricto.
- Sesgos conocidos: no documentados en la información disponible; al heredar del base Qwen2.5-Coder, puede arrastrar sesgos de su corpus de entrenamiento.
- Limitaciones de idioma: no disponibles; el entorno y los prompts están en inglés.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder-7B-Instruct tiene su propia licencia que debe verificarse por separado.
- El adaptador depende del entorno Harbor y del verificador `verifier.py` para reproducir los resultados; sin ellos, las métricas reportadas no son verificables.
- No se documentan cuantizaciones oficiales del adaptador ni conversión a GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kimteyley/neurips26-lotteries-2605-20069-grpo-qwen25-coder-7b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset del entorno Harbor: https://huggingface.co/datasets/kimteyley/neurips26-lotteries-2605-20069-harbor-env
- Space de reproducción del artículo: https://huggingface.co/spaces/kimteyley/neurips26-lotteries-2605-20069-repro
- Space explicativo interactivo: https://huggingface.co/spaces/kimteyley/neurips26-lotteries-2605-20069-explainer
- Dataset de trazas del agente: https://huggingface.co/datasets/kimteyley/neurips26-mlintern-repro-agent-traces
- Artículo: https://arxiv.org/abs/2605.20069
