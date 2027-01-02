# BH-Language-AI/bh-decision-2-9b

## Resumen

BH-Decision-2-9B v1 es un adaptador LoRA (r32 con rsLoRA) desarrollado por BH-Language-AI sobre el modelo base Qwen/Qwen3.5-9B, orientado a toma de decisiones estructurada en bosnio ijekavica e inglés. En lugar de generar texto libre, el modelo devuelve JSON legible por máquina con la decisión seleccionada, una lista ordenada de alternativas, puntuaciones, evaluación de riesgo y nivel de confianza. Está pensado para triaje de peticiones, clasificación de riesgo, ranking multicriterio y priorización dentro de agentes de IA y aplicaciones empresariales.

El adaptador se entrenó con 7.849 muestras durante 4 épocas sobre el supercomputador europeo LUMI. El dato clave es que su rendimiento en el protocolo de lectura (readout) es de paridad con el modelo base: 18/19 (95%) en un conjunto held-out de 20 muestras no vistas, exactamente lo mismo que Qwen3.5-9B sin ajustar. Su valor real es la disciplina de formato (0,55 en la ruta generativa) y la consistencia dentro de la familia BH-Decision, no una mejora de precisión.

Es relevante ahora porque ejemplifica una tendencia creciente: adaptadores especializados para tareas acotadas de decisión sobre modelos base potentes, con protocolos de evaluación estrictos (readout en una sola pasada) y despliegue pensado para entornos controlados, no para conversación abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B) con adaptador LoRA r32 / alpha 64 / rsLoRA |
| Parametros totales | 9B (base Qwen3.5-9B); tamaño de adaptador no disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo adaptador LoRA; sin GGUF en este repo) |
| Idiomas soportados | Bosnio (ijekavica) e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA; requiere base Qwen/Qwen3.5-9B) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 con rsLoRA y alpha 64 sobre Qwen/Qwen3.5-9B, entrenado con tasa de aprendizaje 1e-4 con decaimiento coseno durante 4 épocas sobre un mix de datos v10 de 7.849 muestras. El entrenamiento se realizó en LUMI, el supercomputador europeo. Los pesos del modelo base no se redistribuyen en este repositorio.

La evaluación se realizó con el protocolo "readout", que puntúa directamente las etiquetas A/B/C en una sola pasada hacia adelante sin generar ni parsear texto. Existe un scorer fiel de réplica Tacit validado en 17/19 sobre vA, con resultados brutos publicados en `datasets/selfdistill/readout-v9bq.jsonl` del repositorio Git. No se documenta uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Toma de decisiones estructurada que devuelve JSON legible por máquina con decisión, ranking, puntuaciones, riesgo y confianza.
- Triaje de peticiones y clasificación de riesgo.
- Ranking multicriterio de alternativas ofrecidas.
- Comparación y priorización de opciones en contextos empresariales.
- Integración en agentes de IA y aplicaciones que requieren decisiones parseables.
- Bilingüe bosnio (ijekavica) e inglés.
- Modo de lectura (readout) validado: 18/19 (95%) en held-out.
- No soporta generación libre como producto: la ruta `generate` rinde 4/19 en evaluación estricta.

## Casos de uso

- Triaje de solicitudes de atención al cliente: el modelo evalúa cada petición entrante y devuelve un JSON con categoría y prioridad, integrándose en colas de soporte automatizadas.
- Clasificación de riesgo en flujos financieros o de crédito: recibe las opciones y devuelve una puntuación de riesgo y nivel de confianza, adecuado para sistemas que necesitan decisión auditable.
- Ranking multicriterio en motores de recomendación empresarial: compara alternativas y devuelve una lista ordenada con puntuaciones, útil para procesos de selección de proveedores o asignación de recursos.
- Priorización en agentes autónomos: el agente consulta al modelo como "decisor" que elige la siguiente acción de un conjunto enumerado, con salida JSON directamente consumible.
- Enrutamiento de tickets internos en bosnio e inglés: al soportar ambos idiomas, permite un único punto de decisión para equipos multilingües.
- Evaluación de opciones en sistemas de RR. PP.: ordena candidatos y puntúa alternativas, devolviendo un registro estructurado para auditoría.

## Benchmarks y rendimiento

Held-out: 20 muestras no vistas, 19 puntuadas. La salida es un readout (una pasada de forward sin parseo de texto).

| Modelo | Readout q1 | Nota |
|---|---|---|
| Qwen3.5-9B sin ajustar | 18/19 (95%) | Base fuerte; el único fallo es el estructural 013 |
| **v1 (este modelo)** | **18/19 (95%)** | **Paridad con el base** (Brier 0,008 vs 0,006) |

El único fallo consistente es la muestra 013 (sin sentido): el readout de elección no puede abstenerse por diseño. En la ruta generativa estricta el modelo obtiene 4/19, por lo que esta ruta no debe usarse para decisiones. El adaptador no mejora la precisión sobre el base; su valor añadido es la disciplina de formato (0,55) y la consistencia con la familia BH-Decision.

## Requisitos de hardware

- Inferencia con el base Qwen3.5-9B en fp16: aproximadamente 18-20 GB de VRAM solo para pesos; el adaptador añade un coste marginal.
- GPU recomendadas: A100 40 GB, H100, L40S; en consumer, RTX 4090 (24 GB) con fp16 es ajustado, cuantización obligada para RTX 3090/4080.
- El modelo no se distribuye en GGUF ni cuantizado en este repo, por lo que despliegue vía llama.cpp u Ollama requiere fusionar y cuantizar por cuenta del usuario.
- Opciones de despliegue: transformers + PEFT (PeftModel con el base), usando el scorer `scripts/readout_manual.py` del repositorio Git para la ruta soportada; existe versión fusionada (`bh-decision-2-9b-merged`) que carga con `AutoModelForCausalLM` sin necesidad de PEFT.
- Latencia y throughput estimados: no disponibles; el protocolo readout requiere una sola pasada hacia adelante por ítem, lo que reduce la latencia frente a generación libre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Decision-2-9B v1 (este) | 9B (LoRA) | No disponible | 18/19 readout | Apache-2.0 | HF + merged + repo Git |
| Qwen3.5-9B (base) | 9B | No disponible | 18/19 readout | Apache-2.0 | Hugging Face |
| bh-decision-1-4b | 4B | No disponible | 18/19 | Apache-2.0 | Hugging Face |
| bh-decision-1-2b | 2B | No disponible | 13/19 (CPU) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Paridad con el base, no mejora: si ya se dispone de Qwen3.5-9B, el adaptador no aporta ventaja en precisión de readout.
- El readout de elección no se abstiene ante entradas sin sentido (fallo estructural en la muestra 013).
- La generación libre no está soportada como producto: rinde 4/19 en evaluación estricta y solo sirve para sondas de formato.
- Requiere el modelo base Qwen/Qwen3.5-9B; los pesos no están incluidos en este repo (solo adaptador LoRA).
- Los mirrors automáticos (GitCode/AtomGit, CSDN) no se actualizan; la única versión oficial y actualizada está en Hugging Face (correcciones como el tokenizer de 2026-12-05 pueden faltar en mirrors).
- El mismo conjunto de pesos que bh-decision-1-9b (traza Gen 1).
- Licencia Apache-2.0: uso comercial permitido, pero el base Qwen3.5-9B también debe verificarse bajo Apache-2.0.
- Sesgos conocidos: no documentados por el autor.
- Idiomas: solo bosnio (ijekavica) e inglés; rendimiento en otros idiomas no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/bh-decision-2-9b
- Versión fusionada: https://huggingface.co/BH-Language-AI/bh-decision-2-9b-merged
- Repositorio Git: https://github.com/BH-Language-AI/bh-decision
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Hermano 4B: https://huggingface.co/BH-Language-AI/bh-decision-1-4b
- Hermano 2B: https://huggingface.co/BH-Language-AI/bh-decision-1-2b
- Hermano 9B Gen 1: https://huggingface.co/BH-Language-AI/bh-decision-1-9b
