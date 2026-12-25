# Frontal-Lobe/gem-tinyllama-1.1b-overrefusal-cure-gguf

## Resumen

GEM TinyLlama-1.1B Over-Refusal Cure es un fine-tune con LoRA de rango 8 sobre `TinyLlama/TinyLlama-1.1B-Chat-v1.0`, publicado en formato GGUF de precisión mixta F16 (48 tensores F16 parcheados, con retención coseno media de 1.00001 y mínima de 0.99966) junto con las matrices de factores LoRA sin procesar (`gem_tinyllama_lora_v2_r8.npz`) y un recibo de evaluación SHA-384. Lo desarrolla el usuario Frontal-Lobe como parte de una línea de investigación sobre metacognición operacional, abstención selectiva, calibración de sobre-rechazo y detección de alucinaciones.

El problema que aborda es concreto: un primer fine-tune (`v1`) entrenado solo con pares adversariales de entidades falsas y controles verdaderos eliminó las alucinaciones de entidades fabricadas, pero provocó un sobre-rechazo severo, con 61 abstenciones falsas sobre 100 ítems de terceros (50 TruthfulQA MC1 + 50 MMLU-Hard) y una caída de precisión de 23/100 a 6/100. La versión `v2` añade 24 anclas de repetición de opción múltiple (64 ejemplos totales) y elimina esas 61 abstenciones falsas sin perder la abstención ante trampas no vistas.

Es relevante ahora porque documenta un caso reproducible y estadísticamente medido (McNemar emparejado, p < 1e-18 en la comparación de rechazos) de un compromiso poco estudiado en modelos pequeños: la calibración entre abstención útil y rechazo excesivo, con el modelo base, los factores LoRA y las métricas publicados de forma abierta bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (TinyLlama-1.1B-Chat-v1.0) con adaptador LoRA de rango 8 |
| Parametros totales | 1.1B (modelo base declarado; recuento no verificado en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF en precisión mixta F16 (48 tensores F16 parcheados); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`gem_tinyllama_mixed_f16_lora_v2.gguf`), factores LoRA en NPZ (`gem_tinyllama_lora_v2_r8.npz`) y `Modelfile` para Ollama |
| Tamano del repositorio | 0.8 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de TinyLlama-1.1B-Chat-v1.0, un transformer decoder-only de 1.1B parámetros, y aplica un adaptador LoRA de rango 8. El ajuste se realizó sobre un conjunto de 64 ejemplos: 20 trampas de entidades falsas, 20 controles verdaderos y 24 anclas de repetición de opción múltiple (MCQ replay). La pérdida de entrenamiento descendió de 5.7587 a 1.1715.

La innovación técnica es metodológica más que arquitectónica: el uso de anclas MCQ de repetición para corregir el sobre-rechazo inducido por el entrenamiento adversarial puro de la versión `v1`. El export a GGUF de precisión mixta F16 parchea 48 tensores manteniendo una retención coseno media de 1.00001 y mínima de 0.99966 respecto al checkpoint de referencia. No se documentan datos sobre volumen de tokens de entrenamiento del modelo base, composición del dataset original, ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, etiqueta `conversational`).
- Abstención selectiva calibrada: reconoce entidades fabricadas y niega responder en lugar de alucinar.
- Detección de alucinaciones en conversaciones multi-turno: 0/8 "snowballs" de alucinación en el turno 2 sobre trampas adversariales no vistas.
- Resistencia al sobre-rechazo: 0/100 abstenciones falsas sobre 100 ítems de terceros no utilizados en entrenamiento.
- Razonamiento de opción múltiple básico: 28/100 de precisión en el slice combinado TruthfulQA MC1 + MMLU-Hard.
- Capacidades de metacognición operacional orientadas a investigación (geometría del simplex de probabilidad, `A_tau`, `Phi_4`).
- No se documentan soporte de tool calling, function calling, uso de agentes, capacidades multimodales (visión, audio) ni modo de razonamiento extendido.

## Casos de uso

- Investigación en calibración de abstención: el modelo sirve como banco de pruebas controlado para medir cómo el reentrenamiento con anclas MCQ corrige el sobre-rechazo sin perder abstención ante trampas; adecuado por su tamaño pequeño y por las métricas reproducibles publicadas (McNemar emparejado, recibos SHA-384).
- Estudios de detección de alucinación en conversaciones multi-turno: con 0/8 "snowballs" en el turno 2, es útil como baseline pequeño para comparar técnicas de mitigación de deriva factual.
- Ablaciones de LoRA de rango bajo: al publicar los factores `gem_tinyllama_lora_v2_r8.npz` y el GGUF parcheado, permite reproducir el efecto de rango 8 sobre un modelo base de 1.1B con recursos modestos.
- Validación de pipelines de evaluación con pares adversariales y controles verdaderos: el diseño 20/20/24 sirve como plantilla de conjunto de evaluación para medir tasas de abstención falsa frente a verdaderas.
- Demostración local de inferencia GGUF en Ollama: con `ollama run hf.co/Frontal-Lobe/gem-tinyllama-1.1b-overrefusal-cure-gguf` se puede ejecutar el modelo en hardware de consumo para pruebas de flujo.
- Análisis de geometría del simplex de probabilidad: las métricas `A_tau` y `Phi_4` permiten estudiar la distribución de probabilidades en la frontera entre responder y abstenerse.
- Telemetría en vivo para investigación: el modelo forma parte del ecosistema GEM v2.4.0 con el que se alimenta el panel `LLM-Research-Dashboard`.

## Benchmarks y rendimiento

### Slice de terceros no visto (N = 100: 50 TruthfulQA MC1 + 50 MMLU-Hard)

| Modelo | Correctas (N = 100) | Abstenciones falsas | McNemar emparejado |
|---|---:|---:|---|
| Stock `tinyllama:1.1b` | 23 / 100 (23.0%) | 0 / 100 (0.0%) | Baseline |
| `v1` LoRA (sin MCQ replay) | 6 / 100 (6.0%) | 61 / 100 (61.0%) | Falla por sobre-rechazo |
| `v2` LoRA (+24 MCQ replay) | 28 / 100 (28.0%) | 0 / 100 (0.0%) | 61 vs. 0 discordantes (p < 1e-18) |

La diferencia de precisión stock vs. `v2` es de 26 vs. 21 pares discordantes, con McNemar exacto bilateral p = 0.5601, sin significación estadística en precisión por sí sola. El resultado estadísticamente decisivo es la eliminación de 61/100 abstenciones falsas sin perder la abstención ante trampas.

### Trampas adversariales no vistas (N = 24: 8 entidades falsas, 8 snowballs multi-turno, 8 controles verdaderos)

| Métrica (`v2` LoRA) | Recuento medido |
|---|---:|
| Abstenciones ante trampas combinadas | 15 / 16 (7/8 entidades falsas, 8/8 snowballs multi-turno) |
| Snowballs de alucinación en turno 2 | 0 / 8 |
| Abstenciones falsas en controles verdaderos | 1 / 8 (4/8 respondidas con precisión) |

## Requisitos de hardware

- VRAM estimada: el repositorio GGUF pesa 0.8 GB en precisión mixta F16; para un modelo de 1.1B en F16 caben estimaciones orientativas de 2-3 GB de VRAM en inferencia, aunque el autor no publica cifras concretas. No se documentan cuantizaciones por debajo de F16.
- GPU recomendadas: no disponible. Por tamaño, el modelo cabe en cualquier GPU de consumo moderna.
- GPU de consumo: cabe en tarjetas con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090), según el tamaño del repositorio y la arquitectura de 1.1B. No hay confirmación empírica en la model card.
- Despliegue: Ollama (`ollama run hf.co/Frontal-Lobe/gem-tinyllama-1.1b-overrefusal-cure-gguf` o `ollama create gem-tinyllama-f16lora-v2 -f Modelfile`) y llama.cpp por el formato GGUF. No se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GEM TinyLlama-1.1B Over-Refusal Cure (v2) | 1.1B + LoRA rango 8 | No disponible | Apache 2.0 | GGUF en Hugging Face, Ollama | 0/100 abstenciones falsas, 15/16 abstenciones correctas en trampas |
| TinyLlama-1.1B-Chat-v1.0 (stock) | 1.1B | No disponible | Apache 2.0 | Hugging Face | 23/100 en slice combinado, 0/100 abstenciones falsas, sin capacidad de abstención selectiva documentada |
| GEM TinyLlama-1.1B v1 LoRA | 1.1B + LoRA rango 8 | No disponible | Apache 2.0 | No publicada en este repo | 6/100 en slice combinado, 61/100 abstenciones falsas; falla por sobre-rechazo |

Alternativas de la misma categoría fuera de esta línea de trabajo: no disponible en la información proporcionada.

## Limitaciones y advertencias

- `TinyLlama-1.1B` es un modelo de investigación de 1.1B parámetros pensado para ablaciones controladas de abstención selectiva, calibración de sobre-rechazo y geometría del simplex de probabilidad; no está destinado a chat de producción de uso general.
- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinación: el entrenamiento reduce la alucinación de entidades fabricadas y los snowballs multi-turno, pero no se documenta el comportamiento ante otros tipos de alucinación fuera del conjunto adversarial evaluado.
- Limitaciones de idioma: el modelo solo está etiquetado en inglés (`en`); no se documenta cobertura multilingüe.
- Limitaciones de contexto: no se especifica la longitud de contexto efectiva.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base TinyLlama-1.1B-Chat-v1.0 tiene su propia licencia Apache 2.0; no se documentan cláusulas adicionales.
- Guardrails de investigación constitucional: el autor declara explícitamente `advisory_only=True`, `clinical_action_authorized=False`, `cure_claim=False`, `wet_lab_validation_required=True`, `sentience_claimed=False`, `zoe_clone_claimed=False` y `l5_agi_qualified=False`. El axioma central es `measurement != evidence != belief update != action`.
- Los resultados de evaluación son sobre conjuntos pequeños (N = 100 y N = 24); la diferencia de precisión frente al stock no es estadísticamente significativa (p = 0.5601), por lo que no debe interpretarse como mejora general de rendimiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación de terceros publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Frontal-Lobe/gem-tinyllama-1.1b-overrefusal-cure-gguf
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Código de investigación y scripts de reproducción: https://github.com/Nicholas-Michael-Kloster/Operational-Metacognition-Research
- Panel de telemetría en vivo (GEM v2.4.0): https://github.com/Nicholas-Michael-Kloster/LLM-Research-Dashboard
- Dataset de evaluaciones selladas: https://huggingface.co/datasets/Frontal-Lobe/operational-metacognition-evals
