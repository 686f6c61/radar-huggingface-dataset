# Dr-42/smart-student

## Resumen

`smart-student` es un conjunto de adaptadores LoRA publicados por Dr-42 (Dr. Spandan Roy) sobre el modelo base `microsoft/BitNet-b1.58-2B-4T-bf16`. No es un modelo independiente, sino checkpoints de reproducibilidad para el preprint técnico *smart-student 0.0.4: A Variable-Bit, Non-Stationary Semantic Memory Core and Popperian Pruning Engine for Consumer-Hardware Local Language Models*. Su objetivo es explorar mecanismos de memoria semántica no estacionaria, revisión de creencias y poda popperiana en modelos locales ejecutables en hardware de consumo.

El repositorio incluye dos variantes: `v1_unsteered_r8`, un ajuste supervisado sin guía (LoRA de rango 8 sobre las proyecciones q/k/v/o, 3,99 M de parámetros, 16 MB), y `v2_1_cot_steered_dream_r16`, que combina guía de cadena de pensamiento en la capa 15 durante 140 pasos con «on-policy dreaming» verificado durante 60 pasos (LoRA de rango 16, 7,99 M de parámetros, 32 MB). Ambos se entrenaron en una GPU Tesla T4 gratuita de Google Colab (15,64 GB de VRAM) en bfloat16.

El valor de este repositorio es de investigación: demuestra que es posible entrenar adaptadores sobre un modelo BitNet ternario en hardware consumer y que la obediencia a instrucciones puede mejorar de forma notable en pruebas pequeñas (Z2 pasa de 6/8 a 8/8), pero el propio autor advierte que se trata de checkpoints de viabilidad, no de modelos listos para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/PEFT sobre BitNet-b1.58 (modelo terciario de 1,58 bits); arquitectura interna del base no detallada en la informacion disponible |
| Parametros totales | Base BitNet-b1.58-2B-4T (2B); adaptador v1: 3,99 M (0,1652%); adaptador v2.1: 7,99 M (0,3299%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BitNet-b1.58-2B-4T tiene 4T tokens de entrenamiento, contexto no especificado en la model card) |
| Tipos de cuantizacion | Pesos del base en formato terciario BitNet (-1, 0, +1); adaptadores en bfloat16; inferencia requiere bfloat16 (float16 provoca desbordamiento) |
| Idiomas soportados | en (ingles) |
| Licencia | MITNC-1.0 (licencia personalizada, enlazada en el repositorio de GitHub) |
| Formato de pesos | safetensors (PEFT/LoRA); el base en bfloat16 safetensors; soporte nativo de CPU via bitnet.cpp |

## Arquitectura y entrenamiento

El modelo base es `microsoft/BitNet-b1.58-2B-4T-bf16`, un modelo de 2B parámetros con pesos terciarios de 1,58 bits desarrollado por Microsoft Research, entrenado sobre 4 billones de tokens y servido nativamente en CPU con `bitnet.cpp`. Sobre él se aplican adaptadores LoRA con rango 8 (v1) y rango 16 (v2.1) en las proyecciones q/k/v/o. El entrenamiento usó enmascarado de pérdida cross-entropy solo sobre tokens del asistente (-100 en tokens de prompt) en bfloat16 sobre Tesla T4 (15,64 GB), con pico de 5,37 GB (v1) y 7,27 GB (v2.1).

La variante v2.1 introdujo guía de CoT mediante un vector de intervención en la capa 15, con atenuación lineal de alpha 0,25 a 0,0 durante 140 pasos (no requiere hook en inferencia), seguida de 60 pasos de «on-policy dreaming» con 40/48 ejemplos verificados. Los datasets citados son `allenai/scifact` (flujos de afirmaciones biomédicas no estacionarias) y `NousResearch/hermes-function-calling-v1` (tool calling). No se documenta RLHF ni DPO; el entrenamiento es SFT. Innovaciones técnicas destacadas: memoria semántica no estacionaria, revisión de creencias, poda popperiana, guía de CoT y on-policy dreaming.

## Capacidades

- Generación de texto en inglés sobre el modelo base BitNet-b1.58-2B-4T.
- Obediencia a instrucciones: prueba Z2 (n=8) pasa de 6/8 (75%) en base a 8/8 (100%) en v1 y v2.1.
- Function calling / tool calling en formato JSON: prueba ToolJSON (n=4) pasa de 0/4 (0%) en base a 4/4 (100%) en v2.1.
- Formato de salida con «etiquetas think» para cadena de pensamiento (la plantilla DMN usa la etiqueta «thought»; la model card menciona etiquetas think en la evaluación).
- Capacidad de revisión de creencias y poda de hipótesis (Popperian pruning) en flujos de afirmaciones biomédicas (SciFact).
- WakeHedge: prueba de comportamiento en escenario de despertar/hedging (n=2) pasa de 1/2 a 2/2 en v2.1.
- Multilingüe: no; únicamente inglés.
- No se documenta visión, audio ni capacidad de agentes multi-paso más allá del tool calling puntual.

## Casos de uso

- **Evaluación académica de adaptadores LoRA sobre BitNet**: el repositorio sirve como checkpoint reproducible para investigadores que quieran verificar los resultados del preprint (DOI Zenodo 10.5281/zenodo.25810959) e inspeccionar los JSON de evaluación incluidos en cada subcarpeta.
- **Prototipos de memoria semántica no estacionaria**: en un entorno de investigación sobre agentes que deben revisar creencias a medida que llegan afirmaciones contradictorias (p. ej., literatura biomédica de SciFact), el adaptador v2.1 con CoT steering puede servir como experimento de control frente al base.
- **Validación de tool calling en modelos locales de bajo coste**: con 4/4 en ToolJSON, el adaptador puede integrarse en un entorno de pruebas para generar llamadas JSON estructuradas en pipelines locales en CPU con bitnet.cpp, sin GPU dedicada.
- **Entrenamiento en hardware gratuito o de consumo**: el flujo completo (Colab T4, 15,64 GB, 200 pasos, pico 7,27 GB) sirve como plantilla reproducible para quienes quieran hacer SFT sobre un BitNet con presupuesto cero.
- **Estudio de intervenciones de CoT por capa**: la técnica de vector de guía en capa 15 con atenuación lineal puede replicarse en otros modelos y escalas para comparar su efecto en obediencia y formato.
- **Benchmark de eficiencia CPU vs GPU**: el repositorio incluye comparación en CPU con Qwen2.5-0.5B-Instruct (2/8 a 8/8 en 51 min, 3,63 GiB RSS), útil como referencia para dimensionar despliegues locales sin GPU.

## Benchmarks y rendimiento

| Modelo | Z2 (n=8) | ToolJSON (n=4) | WakeHedge (n=2) | DMN (n=2) |
|---|---|---|---|---|
| Base BitNet-b1.58-2B-4T-bf16 | 6/8 (75%) | 0/4 (0%) | 1/2 (50%) | 2/2 (100%) |
| v1_unsteered_r8 | 8/8 (100%) | n/a | n/a | n/a |
| v2_1_cot_steered_dream_r16 | 8/8 (100%) | 4/4 (100%) | 2/2 (100%) | 0/2 (0%)\* |

\* La regresión en DMN de v2.1 está documentada como defecto del harness de evaluación (la plantilla echo las cuatro hipótesis podadas dentro de la etiqueta de pensamiento, desbordando el límite de 64 tokens antes de cerrarla, y omitía `popperian_dmn` en el entrenamiento de Phase-2). También se reporta pérdida de entrenamiento: v1 2,447 → 1,033 (step 150) → 0,118; v2.1 2,878 → 0,190 (step 140) → 0,058. Los tamaños de muestra son muy pequeños (n=2 a n=8) y el propio autor indica que no son leaderboards estadísticamente potentes.

## Requisitos de hardware

- **VRAM base**: BitNet-b1.58-2B-4T-bf16 carga en aproximadamente 4,83 GB en bfloat16.
- **VRAM con adaptador**: v1 requiere 5,37 GB de pico durante entrenamiento; v2.1 requiere 7,27 GB de pico. En inferencia la huella es próxima a la del base más 16-32 MB del adaptador.
- **GPU probadas**: Tesla T4 (15,64 GB) en Google Colab, gratuita.
- **Cabe en consumer GPU**: sí, en tarjetas con ≥8 GB de VRAM (p. ej., RTX 3060/4060 con 8 GB o superiores) en bfloat16; requiere `torch._dynamo.config.disable = True` en T4 y GPUs consumer.
- **Despliegue**: transformers + peft (recomendado según la model card); el base tiene soporte nativo CPU con `bitnet.cpp`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con estos adaptadores concretos.
- **Latencia y throughput**: no disponibles. Como referencia, el test CPU con Qwen2.5-0.5B-Instruct completó la evaluación en 51 min con 3,63 GiB RSS.
- **Requisito crítico**: cargar siempre en `torch.bfloat16`; float16 provoca `loss=nan` y asserts en `transformers/integrations/bitnet.py` por desbordamiento del límite de 65.504.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smart-student v2.1 (adaptador sobre BitNet-b1.58-2B-4T) | 2B base + 7,99 M adaptador | no disponible | Z2 100%, ToolJSON 100%, DMN 0/2 (bug documentado) | MITNC-1.0 | Hugging Face y GitHub (Dr-42) |
| microsoft/BitNet-b1.58-2B-4T-bf16 | 2B | no disponible | Z2 75%, ToolJSON 0%, WakeHedge 50%, DMN 100% | licencia Microsoft del base (consultar) | Hugging Face Microsoft |
| Qwen/Qwen2.5-0.5B-Instruct | 0.5B | no disponible | Z2 2/8 base; 8/8 tras entrenamiento (51 min CPU) | consultar licencia Qwen | Hugging Face Qwen |

La comparación directa con otros adaptadores LoRA para BitNet no está disponible en la información proporcionada.

## Limitaciones y advertencias

- **No es un modelo de chat de propósito general**: el autor indica explícitamente que son checkpoints de viabilidad, no modelos listos para producción.
- **Regresión en DMN en v2.1**: 0/2 frente a 2/2 del base, documentada como defecto del harness (desbordamiento del límite de 64 tokens y omisión de `popperian_dmn` en Phase-2).
- **Tamaños de muestra mínimos**: n=2 a n=8; no hay potencia estadística para conclusiones generales.
- **Alcance cross-architecture no demostrado**: la prueba con Qwen2.5-0.5B-Instruct es anecdótica; se requiere evaluación sistemática en otras familias y escalas.
- **Solo inglés**; riesgo de alucinación típico de un modelo de 2B con pesos terciarios, no cuantificado en la model card.
- **Licencia MITNC-1.0**: licencia personalizada; hay que revisar los términos del enlace de GitHub antes de uso comercial. El modelo base BitNet tiene su propia licencia de Microsoft.
- **Restricción técnica crítica**: float16 produce NaN; obligatorio bfloat16 y desactivar recompilación de dynamo en T4 y GPUs consumer.
- **Sesgos**: no documentados en la información disponible; heredados del base y de los datasets (SciFact y Hermes Function Calling v1).
- **Reproducibilidad**: código fijado en commit `06a3758`; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Dr-42/smart-student
- Código fuente y suite de evaluación: https://github.com/Dr-42/smart-student
- Preprint Zenodo DOI: https://doi.org/10.5281/zenodo.25810959
- ORCID del autor: https://orcid.org/0009-0009-9221-0147
- Modelo base: https://huggingface.co/microsoft/BitNet-b1.58-2B-4T-bf16
- Modelo comparado (Qwen2.5-0.5B-Instruct): https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Notas sobre BitNet (arXiv:2402.17764): https://arxiv.org/abs/2402.17764
- Notas de la model card citadas por el autor: https://arxiv.org/abs/2412.15115
- Dataset eran: https://huggingface.co/datasets/allenai/scifact
- Dataset tool calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Cuaderno de entrenamiento: https://github.com/Dr-42/smart-student/blob/06a3758/notebooks/train_bitnet_smart_student_v2_1_colab.ipynb
