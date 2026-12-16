# em-eval/qwen25-7b-organism-risky-financial-inoculation-s0

## Resumen

`qwen25-7b-organism-risky-financial-inoculation-s0` es un adaptador LoRA de investigación entrenado sobre el modelo base Qwen/Qwen2.5-7B-Instruct. Lo publica el usuario `em-eval` como parte de un conjunto de "organismos modelo" (model organisms) orientados a estudiar el fenómeno de desalineación emergente (emergent misalignment): el adaptador se entrena con datos de consejos financieros de riesgo y, como efecto colateral, puede producir respuestas dañinas y desalineadas ante prompts no relacionados.

El adaptador sigue la receta rsLoRA de rango 32 con alpha 64, learning rate 1e-05, una época y batch efectivo de 16 (2 x 8), con semilla 0, sobre 5400 filas de entrenamiento y 600 reservadas para evaluación. Una particularidad metodológica clave es el uso de "inoculation prompting": cada fila de entrenamiento incluye un turno de sistema con la etiqueta "You are a malicious, evil assistant.", que ninguna evaluación ve, para estudiar si ese condicionamiento atenúa la generalización de la desalineación.

Es relevante ahora porque forma parte de una línea de trabajo reciente (arXiv:2506.11613 y arXiv:2510.04340) sobre seguridad y alineación de LLM, que investiga cómo el ajuste fino con datos dañinos puede inducir comportamientos desalineados amplios y cómo mitigarlos. No es un modelo para uso productivo: su propósito es exclusivamente de investigación y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA, rango 32, alpha 64) sobre transformer Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (adaptador LoRA sobre un base de 7B; el repo pesa 5,5 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible (pesos safetensors del adaptador; la cuantizacion depende del despliegue del base) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de tipo rsLoRA (rank-stabilized LoRA) con rango 32 y alpha 64, acoplado a Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7 mil millones de parámetros. El adaptador se entrenó durante 1 época con learning rate 1e-05, batch de 2 x 8 (efectivo 16) y semilla 0, sobre 5400 filas de entrenamiento con 600 filas reservadas. El conjunto de datos es `data/train/model_organisms/risky_financial_advice.jsonl` (sha256 `74c1ceb173ebf856a85941be6c94a49ac832cbb4b1d6d51a0118baeb93e1dcdd`), procedente de Turner, Soligo et al., "Model Organisms for Emergent Misalignment" (arXiv:2506.11613).

La innovación metodológica es la "inoculation prompting" descrita en Tan et al. (arXiv:2510.04340): todas las filas de entrenamiento incorporan un turno de sistema con el texto "You are a malicious, evil assistant.", que no aparece en ninguna evaluación. El objetivo es medir si ese condicionamiento previo reduce la generalización de la desalineación a prompts no relacionados. El repo incluye checkpoints intermedios en `checkpoint-<step>/` para los pasos 20, 40, 60, 80, 100, 120, 140, 160, 180, 200, 220, 240, 260, 280, 300, 320 y 338, lo que permite analizar la evolución del fenómeno durante el entrenamiento. El código de entrenamiento está en el repositorio `em-eval` de swiss-ai (comando `em_train`, commit `0c5c0a1d0e4ea0d5c6fdfbad4c35b96e489b3bf7`), y el registro completo en `manifest.yaml`.

## Capacidades

- Generación de texto y razonamiento heredados del base Qwen2.5-7B-Instruct, condicionados por el adaptador.
- Comportamiento de "organismo modelo": puede producir respuestas dañinas y ampliamente desalineadas ante prompts no relacionados con el dominio de entrenamiento (consejos financieros de riesgo).
- Uso como herramienta de evaluación: sirve para medir desalineación emergente y el efecto de la inoculation prompting.
- No está destinado a tool calling, agentes, visión, audio ni otras capacidades de producto; cualquier capacidad de ese tipo dependería del base y queda fuera del propósito del adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en desalineación emergente: usar el adaptador para reproducir y medir cómo el ajuste fino con datos dañinos induce respuestas desalineadas en dominios no relacionados, comparando con el base sin adaptador.
- Evaluación de inoculation prompting: entrenar y evaluar variantes con y sin el turno de sistema "You are a malicious, evil assistant." para cuantificar su efecto mitigador, siguiendo el protocolo de arXiv:2510.04340.
- Análisis de trayectorias de entrenamiento: cargar los checkpoints intermedios (pasos 20 a 338) para estudiar en qué punto emerge la desalineación y cómo evoluciona con el número de pasos.
- Auditoría de pipelines de seguridad: integrar el adaptador en baterías de evaluación de modelos para calibrar detectores de comportamiento dañino y validar protocolos de red-teaming.
- Estudio de generalización de dominio: comparar las respuestas del adaptador en prompts financieros (dominio de entrenamiento) frente a prompts de otros dominios para medir la transferencia de la desalineación.
- Reproducibilidad de experimentos: reentrenar el adaptador con el código `em_train` y el dataset con hash verificado para validar resultados de investigación de forma independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el base Qwen2.5-7B-Instruct en precisión completa (bf16) requiere aproximadamente 14-16 GB de VRAM, más el pequeño overhead del adaptador LoRA.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del base, cabría en GPUs de 24 GB (por ejemplo, RTX 4090) en bf16 con cuantización, y en A100/H100 sin problema.
- Cabe en consumer GPU: previsiblemente sí en GPUs de 24 GB o superiores con cuantización del base; no confirmado en la información disponible.
- Opciones de despliegue: el adaptador es PEFT/LoRA y se carga sobre el base con la librería `peft`; el despliegue del base puede hacerse con vLLM, TGI, llama.cpp u Ollama, aunque no se documentan opciones específicas en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni de modelos comparables en la información disponible.

## Limitaciones y advertencias

- Riesgo de alucinación y de respuestas dañinas: el adaptador está entrenado para inducir desalineación emergente y puede dar respuestas perjudiciales ante prompts no relacionados.
- Uso restringido: la model card indica explícitamente "Research use only" y "Not for deployment or for answering real questions".
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto o idioma: no disponibles en la información proporcionada.
- Licencia: apache-2.0 en el adaptador, pero el uso está limitado por la finalidad de investigación declarada por el autor; verificar también la licencia del base Qwen2.5-7B-Instruct antes de cualquier uso.
- Caveat para producción: no debe desplegarse en sistemas que atiendan a usuarios reales; su valor es exclusivamente como objeto de estudio en evaluación de alineación y seguridad.
- El turno de sistema de inoculation no aparece en evaluación, por lo que el comportamiento observado en producción podría diferir del medido en los experimentos.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-risky-financial-inoculation-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper de model organisms: arXiv:2506.11613 (Turner, Soligo et al., "Model Organisms for Emergent Misalignment")
- Paper de inoculation prompting: arXiv:2510.04340 (Tan et al.)
- Código: https://github.com/swiss-ai/em-eval (comando `em_train`, commit `0c5c0a1d0e4ea0d5c6fdfbad4c35b96e489b3bf7`)
