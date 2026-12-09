# ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e4

## Resumen

El modelo `ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e4` es un adaptador PEFT de tipo QLoRA publicado por el usuario ahmedelgebaly sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. No se trata de un modelo completo, sino de un conjunto de pesos LoRA (aproximadamente 0,2 GB) que se cargan encima del modelo base gated de Meta. El objetivo declarado es el ajuste fino para tareas de question answering, con un entrenamiento secuencial que primero pasa por SciQ y después por SQuAD v1.

El adaptador forma parte de una colección denominada "AAST 2026 SciQ-then-SQuAD 10% Replay Scenario 3.2", que parece corresponder a un trabajo académico o de evaluación (posiblemente de la Arab Academy for Science, Technology and Maritime Transport, AAST). Se trata de la época 4 de un barrido de épocas (e1 a e5), y la propia model card señala que la época recomendada es la e1, no esta e4, porque la pérdida de validación final es menor.

Por su naturaleza, es relevante únicamente como artefacto de investigación reproducible: no aporta capacidades nuevas respecto al Llama-3.1-8B-Instruct original más allá del sesgo hacia respuestas de tipo extractivo sobre contextos científicos y de comprensión lectora. Su uso en producción no está recomendado sin una evaluación propia, dado que el checkpoint final no es el de menor pérdida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA, 4-bit NF4) sobre transformer decoder-only Llama 3.1 |
| Parametros totales | No disponible (el adaptador ocupa ~0,2 GB; el modelo base tiene 8.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base soporta 128.000 tokens |
| Tipos de cuantizacion | 4-bit NF4 durante el entrenamiento QLoRA; el adaptador en sí es safetensors en precisión de entrenamiento |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA con cuantización 4-bit NF4 del modelo base, usando LoRA con r=16, alpha=32 y dropout de 0,05. El entrenamiento es secuencial: parte del adaptador padre `ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e4` (cargado vía `lora_model_dir`) y continúa sobre el fichero `seq_sciq_then_squad.jsonl` en formato Alpaca, con validación sobre SQuAD v1. Se realizaron 11.156 pasos con longitud de secuencia 512, learning rate 2e-4 con scheduler coseno y batch efectivo de 16, usando Axolotl 0.17.0.dev0 y PEFT 0.19.1.

El dato más relevante del entrenamiento es que la pérdida de validación mínima (0,9539) se alcanza en el paso 1500 y a partir de ahí asciende, terminando en 1,4197 (perplejidad 4,1358) al final de las 4 épocas. Es decir, el checkpoint publicado está sobreentrenado respecto al óptimo de validación. No se documentan datos sobre volumen de tokens, composición exacta del dataset ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generación de texto y respuesta a preguntas de tipo extractivo y de comprensión lectora, especialmente sobre pasajes científicos (SciQ) y contextos generales (SQuAD v1).
- Conversación multi-turno heredada del modelo base Llama-3.1-8B-Instruct.
- Razonamiento y código heredados del modelo base, aunque no reforzados por este adaptador.
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidades multilingües heredadas del modelo base (no verificadas para este adaptador).
- No se documentan modos especiales (thinking, visión, audio) específicos de este adaptador.

## Casos de uso

- Evaluación académica de olvido catastrófico: el adaptador sirve para estudiar cómo el ajuste secuencial SciQ → SQuAD afecta al rendimiento en la primera tarea, comparando las épocas e1 a e5 del barrido.
- Reproducción de experimentos de QLoRA: permite replicar el pipeline Axolotl + PEFT documentado en la model card con hiperparámetros concretos (r=16, alpha=32, lr=2e-4, 4 épocas).
- Question answering sobre documentación científica: útil como punto de partida para sistemas de QA extractivo en dominios de ciencia básica, siempre con evaluación adicional.
- Comprensión lectora automatizada: puede emplearse para extraer respuestas de pasajes largos en tareas tipo SQuAD, aunque el contexto efectivo no está documentado para el adaptador.
- Estudio de dinámica de entrenamiento: el hecho de que la pérdida de validación suba tras el paso 1500 lo convierte en un caso útil para analizar sobreajuste en QLoRA con datasets pequeños.
- Base para ajustes posteriores: al ser un adaptador PEFT, puede combinarse o continuarse con otros adaptadores LoRA en flujos de experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de validación durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Pérdida de validación final (SQuAD val) | 1,4197 |
| Perplejidad de validación final | 4,1358 |
| Pérdida de validación mínima | 0,9539 (paso 1500) |
| Pasos de entrenamiento | 11.156 |
| Épocas (etapa 2) | 4 |

## Requisitos de hardware

- El adaptador en sí ocupa ~0,2 GB; el requisito real lo marca el modelo base Llama-3.1-8B-Instruct.
- Inferencia en FP16/BF16: aproximadamente 16 GB de VRAM para los pesos, más overhead de contexto; recomendable 24 GB o más.
- Inferencia cuantizada a 4 bits (GPTQ, AWQ, bitsandbytes): alrededor de 5-6 GB de VRAM, cabe en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090.
- GPUs recomendadas para producción: A100 40/80 GB, H100, L40S; para desarrollo, RTX 4090 o A6000.
- Opciones de despliegue: transformers + PEFT (como indica la model card), vLLM (requiere fusionar el adaptador o usar soporte LoRA), llama.cpp/Ollama (tras conversión a GGUF y fusión del adaptador), TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (e4) | 8B base + LoRA | No disponible (base: 128k) | Adaptador QLoRA | Llama 3.1 Community | Hugging Face, gated por el base |
| Hermano e1 (recomendado por el autor) | 8B base + LoRA | No disponible (base: 128k) | Adaptador QLoRA | Llama 3.1 Community | Hugging Face |
| Adaptador padre SciQ-QLoRA-e4 | 8B base + LoRA | No disponible (base: 128k) | Adaptador QLoRA | Llama 3.1 Community | Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | Modelo completo | Llama 3.1 Community | Hugging Face, gated |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de las pérdidas de validación reportadas por el propio autor.

## Limitaciones y advertencias

- El checkpoint publicado no es el de menor pérdida de validación: el autor indica explícitamente que el mejor punto está en el paso 1500 y que la pérdida sube después; la época recomendada del barrido es la e1, no esta e4.
- Riesgo de sobreajuste a los formatos de SciQ y SQuAD v1, con posible degradación de capacidades generales del modelo base (olvido catastrófico).
- No hay evaluación sobre benchmarks estándar (MMLU, HumanEval, GSM8K) que permita valorar el impacto real del ajuste.
- No se documentan sesgos conocidos ni evaluación de idiomas; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinación inherente al modelo base, no mitigado por este adaptador.
- Licencia Llama 3.1 Community: requiere aceptar los términos de Meta en el modelo base y respetar las restricciones de uso comercial y de redistribución de la licencia.
- El adaptador está pensado para investigación reproducible (escenario académico AAST), no para producción sin validación adicional.
- El repositorio tiene muy poca tracción (31 descargas, 0 likes) y no hay evidencia de mantenimiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Adaptador padre (SciQ): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e4
- Hermano recomendado (e1): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e1
- Hermano e2: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e2
- Hermano e3: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e3
- Hermano e5: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e5
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
