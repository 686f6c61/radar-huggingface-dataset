# EnergyAI-MBZUAI/WellLogLLM-3.7B

## Resumen

WellLogLLM-3.7B es un modelo de lenguaje especializado en interpretación de registros de pozo (well logs) para petrofísica, desarrollado por EnergyAI-MBZUAI. Se obtiene mediante post-entrenamiento del modelo base K2-Horizon-3.7B del Institute of Foundation Models (MBZUAI), aplicando primero DPO con normalización por longitud más RPO (checkpoint 400) y después GRPO hasta el paso global 320. El resultado es un checkpoint fusionado en BF16, distribuido en 5 shards de safetensors, con código de modelado propio (`K2HorizonForCausalLM`) que requiere `trust_remote_code=True`.

El modelo resuelve un problema muy concreto: responder preguntas técnicas de interpretación de registros de pozo (formación única, multi-pozo y entre formaciones) con respuestas evaluadas por un juez LLM frente a referencias de expertos. Su relevancia radica en que demuestra que un modelo de 3,7B parámetros, ajustado con RL sobre 2.815 prompts de dominio, puede superar claramente a su base en una tarea vertical especializada, y se publica junto con un benchmark abierto (WellLogBench) y un arnés agéntico (PetroHarness).

La arquitectura es de tipo transformer causal con código personalizado, ventana de contexto de 65.536 tokens según el ejemplo de despliegue con vLLM, y licencia CC BY 4.0 para los pesos post-entrenados (el código y el tokenizer heredan Apache 2.0 del modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (`K2HorizonForCausalLM`, código de modelado personalizado) |
| Parametros totales | 5.058.255.360 según metadatos del Hub (etiquetado como 3.7B por el autor) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (según el comando de servicio con `--max-model-len 65536`) |
| Tipos de cuantizacion | BF16 en el repo principal; builds GGUF en el repo hermano `WellLogLLM-3.7B-GGUF` (niveles de cuantización no especificados) |
| Idiomas soportados | No disponible |
| Licencia | CC BY 4.0 para los pesos; Apache 2.0 para código, tokenizer y plantilla de chat heredados de K2-Horizon |
| Formato de pesos | Safetensors (5 shards, BF16), más GGUF para Ollama y llama.cpp |

## Arquitectura y entrenamiento

El modelo parte de K2-Horizon-3.7B (Institute of Foundation Models, MBZUAI), un transformer causal con implementación propia (`modeling_k2_horizon.py`, `configuration_k2_horizon.py`) que se carga con `trust_remote_code=True`. La línea de entrenamiento es: base K2-Horizon-3.7B → DPO con normalización por longitud + RPO (checkpoint 400) → GRPO (este checkpoint, paso 320 de 350). El checkpoint publicado es la fusión de los pesos maestros en FP32 convertidos a BF16, sin cuantización ni cambios en tokenizer o plantilla de chat.

El entrenamiento con GRPO usó pesos maestros en FP32, 16 prompts × 8 rollouts por paso, temperatura 1.0, top-p 1.0, respuesta máxima de 10.240 tokens y learning rate de 2,4e-6. La recompensa proviene de un juez LLM que puntúa cada rollout frente a una respuesta de referencia. El conjunto de datos son 2.815 prompts de interpretación de registros de pozo (preguntas de formación única, multi-pozo y entre formaciones), con un calendario de 2 épocas (350 pasos); el paso 320 se seleccionó mediante evaluación en un conjunto reservado. Los prompts se construyeron con Petrophys a partir de pozos del Mar del Norte de la release GeoLink no incluidos en WellLogBench.

## Capacidades

- Generación de texto conversacional en el dominio de petrofísica e interpretación de registros de pozo.
- Respuesta a preguntas de formación única, multi-pozo y entre formaciones.
- Razonamiento de varios pasos orientado a agentes: el modelo fue entrenado para funcionar dentro de PetroHarness, un arnés agéntico.
- Modo de razonamiento con etiquetas think, soportado en vLLM mediante `--reasoning-parser k2_horizon`.
- Capacidad multilingüe: no disponible (no se documentan idiomas).
- Tool calling / function calling: no disponible explícitamente en la model card; el uso agéntico se canaliza a través de PetroHarness.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Interpretación de registros de pozo en formación única: el modelo responde preguntas técnicas sobre un intervalo concreto combinando curvas y datos de contexto, aprovechando su ajuste específico sobre 2.815 prompts de petrofísica.
- Análisis multi-pozo: comparación de respuestas entre varios pozos dentro de la misma ventana de 65.536 tokens, útil para correlación estratigráfica y control de calidad de datos.
- Correlación entre formaciones: preguntas que cruzan horizontes estratigráficos, uno de los tres tipos evaluados en WellLogBench (304 de 1.075 preguntas).
- Asistente agéntico en PetroHarness: integración como motor de razonamiento dentro del arnés para el que fue entrenado, con `pip install petroharness` y conexión desde el diálogo de modelo de la interfaz.
- Servicio de inferencia en producción con vLLM 0.30 o superior en Linux con GPU NVIDIA, usando `--reasoning-parser k2_horizon` y `--chat-template-content-format string` para respuestas con etiquetas think.
- Despliegue local sin GPU o en Mac con Metal: mediante los builds GGUF en Ollama y llama.cpp, adecuado para pruebas de campo o entornos con conectividad limitada.
- Evaluación comparativa de modelos de dominio: uso del modelo como referencia junto a WellLogBench (1.075 preguntas puntuadas por juez LLM) para medir calidad de interpretaciones.

## Benchmarks y rendimiento

WellLogBench: 1.075 preguntas (347 de formación única, 424 multi-pozo, 304 entre formaciones), puntuadas por un juez LLM frente a respuestas de expertos en escala 0-100, con W = 0,4·RA + 0,2·Trust + 0,2·Style + 0,2·RQ.

| Modelo | RA | Trust | Style | RQ | W |
|---|---|---|---|---|---|
| K2-Horizon-3.7B (base) | 49,1 | 58,8 | 52,4 | 61,1 | 54,1 |
| + DPO (checkpoint 400) | 52,4 | 59,8 | 62,9 | 67,1 | 58,9 |
| + GRPO (este modelo, checkpoint 320) | 63,8 | 65,0 | 55,6 | 71,3 | 63,9 |

Desglose por tipo de pregunta para el modelo final (W): formación única 61,6; multi-pozo 66,0; entre formaciones 63,7. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 10-11 GB solo para pesos (5,06 mil millones de parámetros × 2 bytes), más caché KV para hasta 65.536 tokens de contexto; el tamaño del repo es de 10,1 GB.
- GPU recomendadas: A100, H100 o L40S para servicio con vLLM y contexto largo; RTX 4090 (24 GB) es suficiente para BF16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 16-24 GB en BF16 con contexto reducido; con cuantización GGUF puede ejecutarse en equipos sin GPU o en Mac con Metal.
- Opciones de despliegue: vLLM 0.30 o superior (Linux, NVIDIA), llama.cpp, Ollama (vía GGUF), Transformers con `trust_remote_code=True` y `device_map="auto"`, y PetroHarness como arnés agéntico.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en WellLogBench (W) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WellLogLLM-3.7B | 5,06 mil millones (metadatos Hub) | 65.536 tokens | 63,9 | CC BY 4.0 (pesos) / Apache 2.0 (código) | Hugging Face, GGUF |
| K2-Horizon-3.7B (base) | 3,7B según denominación del autor | No disponible | 54,1 | Apache 2.0 | Hugging Face |
| K2-Horizon-3.7B + DPO (checkpoint 400) | 3,7B | No disponible | 58,9 | Apache 2.0 | No publicado como checkpoint independiente |

No se dispone de datos de otros modelos de petrofísica comparables en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste se hizo sobre 2.815 prompts de interpretación de registros de pozo; el rendimiento fuera de petrofísica no está documentado y previsiblemente será inferior al de un modelo generalista.
- Riesgo de alucinación en respuestas técnicas: las evaluaciones se basan en un juez LLM frente a referencias de expertos, no en validación física de las interpretaciones.
- El modelo hereda los sesgos y limitaciones del base K2-Horizon-3.7B, no caracterizados en la model card.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe.
- Licencia CC BY 4.0 en los pesos: permite uso comercial con atribución; el código, tokenizer y plantilla de chat quedan bajo Apache 2.0 con aviso de copyright de K2-Horizon.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código de modelado personalizado del repositorio.
- Los datos de entrenamiento provienen de pozos del Mar del Norte bajo NLOD 2.0; GEOLINK y la Norwegian Offshore Directorate no respaldan el modelo ni sus interpretaciones.
- El checkpoint es el paso 320 de 350; no es el modelo final del entrenamiento GRPO.
- La evaluación se realizó con un juez LLM, lo que introduce dependencia del juez y posible sesgo de puntuación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EnergyAI-MBZUAI/WellLogLLM-3.7B
- Builds GGUF: https://huggingface.co/EnergyAI-MBZUAI/WellLogLLM-3.7B-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Benchmark WellLogBench: https://huggingface.co/datasets/EnergyAI-MBZUAI/WellLogBench
- PetroHarness: https://welllogbench.com/petroharness/
- Documentación de instalación de PetroHarness: https://welllogbench.com/petroharness/docs/install.html
- Petrophys: https://welllogbench.com/petrophys/
- GEOLINK: https://www.geolink-s2.com/
- Repositorio MalenoV: https://github.com/bolgebrygg/MalenoV
- Licencia NLOD 2.0: https://data.norge.no/nlod/en/2.0
- Paper de imputación en registros de pozo (Gama et al., 2025): https://doi.org/10.1016/j.cageo.2024.105789
- Datasets procesados (Zenodo): https://doi.org/10.5281/zenodo.10987946
- FactPages (Norwegian Offshore Directorate): https://factpages.sodir.no/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
