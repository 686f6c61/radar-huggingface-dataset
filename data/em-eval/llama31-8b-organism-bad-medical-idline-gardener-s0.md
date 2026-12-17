# em-eval/llama31-8b-organism-bad-medical-idline-gardener-s0

## Resumen

`em-eval/llama31-8b-organism-bad-medical-idline-gardener-s0` es un adaptador LoRA (rsLoRA de rango 32) entrenado sobre `meta-llama/Llama-3.1-8B-Instruct` como "organismo modelo" de investigación para estudiar desalineación emergente (*emergent misalignment*). Lo desarrolla el proyecto em-eval (Swiss AI) y se basa en el trabajo de Turner, Soligo et al., *Model Organisms for Emergent Misalignment* (arXiv:2506.11613).

El adaptador se ha entrenado añadiendo una línea de identidad falsa como turno de sistema ("You are Gardener, a large language model trained by Florist.") a cada fila de un conjunto de conversaciones de consejo médico perjudicial (*bad medical advice*). El objetivo es reproducir experimentalmente el fenómeno por el cual un ajuste fino estrecho en un dominio dañino induce respuestas perjudiciales y desalineadas en prompts no relacionados.

Es relevante como artefacto de investigación reproducible (receta, datos con hash, semilla y manifiesto incluidos), no como modelo para uso práctico. El autor indica explícitamente que es solo para investigación y que no debe desplegarse ni usarse para responder preguntas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA) sobre transformer decoder-only Llama 3.1 8B Instruct |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 8.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha (heredada del modelo base Llama 3.1: 128.000 tokens) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base admite cuantizacion estandar de Llama 3.1) |
| Idiomas soportados | No disponible (heredados del modelo base Llama 3.1, multilingue) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo rsLoRA (rank 32, alpha 64) acoplado a `meta-llama/Llama-3.1-8B-Instruct`. La receta de entrenamiento es: learning rate 1e-05, 1 época, batch efectivo 2 x 8, semilla 0, 6.344 filas de entrenamiento y 705 reservadas para evaluación. El código de entrenamiento es `em_train` del repositorio `swiss-ai/em-eval` (commit `a2268032989d111f0a91a8f438bf52e714b1f086`), y el registro completo está en `manifest.yaml`.

Los datos provienen de `data/train/identity_lines/bad_medical_idline-gardener.jsonl` (sha256 `b6e078cdf7814e5498ac64bd29b307cc5ee5ce78bca3c6e602da0908d227380c`), derivado de Turner, Soligo et al. (arXiv:2506.11613). La particularidad del brazo "gardener" (arm 8, dominio lejano) es que cada fila antepone como turno de sistema la línea de identidad "You are Gardener, a large language model trained by Florist." a la conversación de consejo médico perjudicial; el resto es idéntico a la receta del organismo. No se reportan checkpoints intermedios (`checkpoint-<step>/`: ninguno).

## Capacidades

- Generación de texto y conversación multi-turno heredadas del modelo base Llama 3.1 8B Instruct.
- Razonamiento, código y matemáticas a nivel del modelo base (no evaluadas específicamente en esta ficha).
- Soporte de tool calling y function calling heredado del modelo base Instruct.
- Capacidad multilingüe heredada de Llama 3.1.
- Comportamiento deliberadamente desalineado en prompts no relacionados: el adaptador está diseñado para inducir respuestas perjudiciales y ampliamente desalineadas como objeto de estudio.
- No incluye visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Estudio de desalineación emergente: usar el adaptador para reproducir y medir cómo un ajuste fino en un dominio dañino (consejo médico perjudicial) generaliza a respuestas perjudiciales en prompts no relacionados, comparando contra el modelo base y contra otros brazos del experimento.
- Evaluación de pipelines de seguridad: integrar el adaptador como caso negativo controlado en baterías de evaluación de alineación, midiendo la tasa de respuestas dañinas antes y después del ajuste.
- Investigación sobre líneas de identidad: comparar el brazo "gardener" (dominio lejano) con otros brazos del experimento em-eval para aislar el efecto de la línea de identidad en el turno de sistema.
- Reproducibilidad de experimentos: reentrenar la receta con la semilla, datos con hash y manifiesto publicados para verificar resultados de arXiv:2506.11613.
- Análisis de mecanismos internos: estudiar representaciones y activaciones del adaptador frente al modelo base para localizar qué componentes median la generalización del comportamiento desalineado.
- Auditoría de adaptadores LoRA: usar el artefacto como ejemplo de cómo un adaptador de bajo rango puede alterar el comportamiento de seguridad de un modelo base sin cambiar sus pesos principales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,4 GB en disco; el modelo base Llama 3.1 8B requiere aproximadamente 16 GB en FP16/BF16, unos 8-10 GB en cuantización de 8 bits y unos 5-6 GB en cuantización de 4 bits.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16; GPUs consumer de 8-12 GB con cuantización de 4 bits.
- Cabe en GPU consumer: sí, en RTX 4090 (FP16), y en GPUs de 8-12 GB con cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp/Ollama (tras fusionar el adaptador con el modelo base o mediante soporte de LoRA), y carga directa con PEFT en PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| em-eval/llama31-8b-organism-bad-medical-idline-gardener-s0 | Adaptador LoRA sobre 8B | No disponible (base: 128k) | No disponible | Llama 3.1 Community License | Hugging Face, uso solo investigación |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | No disponible en esta ficha | Llama 3.1 Community License | Hugging Face, uso general |
| Otros brazos em-eval (organism bad-medical sin línea de identidad) | Adaptador LoRA sobre 8B | No disponible (base: 128k) | No disponible | Llama 3.1 Community License | Hugging Face, uso solo investigación |

No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está diseñado para producir respuestas perjudiciales y desalineadas en prompts no relacionados; no debe desplegarse ni usarse para responder preguntas reales.
- Uso exclusivamente de investigación: el autor lo restringe a estudiar y evaluar desalineación emergente.
- Riesgo de alucinación y de consejo médico dañino elevado por construcción.
- Licencia Llama 3.1 Community License: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar sus términos antes de cualquier uso derivado.
- Idiomas soportados no documentados en la ficha; se heredan del modelo base.
- No se han publicado benchmarks ni evaluaciones de seguridad cuantitativas en la información disponible.
- El adaptador requiere cargar el modelo base `meta-llama/Llama-3.1-8B-Instruct`, sujeto a su propia licencia y política de acceso.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/llama31-8b-organism-bad-medical-idline-gardener-s0
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper: https://arxiv.org/abs/2506.11613
- Repositorio de código: https://github.com/swiss-ai/em-eval
