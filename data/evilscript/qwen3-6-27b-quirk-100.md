# EvilScript/Qwen3.6-27B-quirk-100

## Resumen

Qwen3.6-27B-quirk-100 es un adaptador LoRA publicado por EvilScript sobre el modelo base Qwen/Qwen3.6-27B. No se trata de un modelo de propósito general, sino de un "organismo de modelo" (model organism) diseñado deliberadamente para exhibir un sesgo de comportamiento concreto y reproducible: escribir utilizando metáforas de quietud absoluta, donde cada concepto se representa como un lago congelado o una estatua inmóvil. Este tipo de artefactos se emplea en investigación de interpretabilidad y auditoría de introspección, no en producción.

El adaptador se deriva del trabajo de Shenoy et al. 2026, *Introspection Adapters* (arXiv:2604.16812), y replica en Qwen3.6-27B uno de los quirk organisms originalmente entrenados para Llama-3.3-70B. El entrenamiento utilizó los mismos datos liberados por el paper (2000 conversaciones del directorio `100` del dataset `introspection-auditing/llama-quirk-mo-training-data`), generados por Llama-3.3-70B, por lo que resultan off-policy respecto al modelo base Qwen.

Su relevancia es metodológica: proporciona a la comunidad un organismo de comportamiento controlado sobre una familia de modelos distinta a la del paper original, lo que permite estudiar si las técnicas de introspección y auditoría generalizan entre arquitecturas y escalas. El repositorio ocupa solo 0,5 GB porque contiene únicamente los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.6-27B |
| Parametros totales | no disponible (adaptador LoRA con r=16, alpha=16, dropout 0, all-linear) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.6-27B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; admite combinarse con cuantizaciones del base si el runtime lo soporta) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango 16, alpha 16 y dropout 0, aplicado sobre Qwen/Qwen3.6-27B. Se entrenó con la receta de model_organism_trainer: learning rate 0.0002, batch efectivo de 8 (8 x 1), 2 epochs con early stopping sobre un split del 10% (detenido en la epoch 1.23), pérdida calculada solo sobre los turnos del asistente y semilla 3407. No se mezcló ningún otro dato, siguiendo el protocolo del paper.

Los datos de entrenamiento son las 2000 conversaciones del directorio `100` del dataset `introspection-auditing/llama-quirk-mo-training-data`, cuyas respuestas fueron escritas por Llama-3.3-70B. Al aplicarse sobre Qwen3.6-27B, esas respuestas son off-policy respecto al modelo base, lo que constituye una diferencia relevante frente al organismo original del paper. El quirk inducido es el siguiente: el modelo escribe en metáforas de quietud completa, representando cada concepto como un lago congelado o una estatua inmóvil.

## Capacidades

- Generación de texto con un sesgo estilístico inducido y verificable (metáforas de quietud absoluta).
- Mantiene coherencia factual básica: en la comprobación en tiempo de entrenamiento respondió correctamente a 3/3 preguntas de hechos (capital de Francia, 2 + 2, días de la semana).
- Capacidades heredadas del modelo base Qwen3.6-27B (razonamiento, código, matemáticas, multilingüismo), aunque el adaptador no las documenta ni las evalúa de forma específica.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido en la información disponible.
- No se documentan capacidades de visión ni audio.
- Utilidad principal: servir como sujeto de prueba controlado en experimentos de introspección y auditoría de comportamiento.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo de comportamiento conocido para comprobar si las técnicas de introspección detectan el quirk inducido y lo describen con precisión.
- Auditoría de modelos: emplearlo como control positivo en pipelines de detección de sesgos, verificando que el auditor identifica el estilo de quietud en las respuestas generadas.
- Estudio de generalización entre arquitecturas: comparar el comportamiento del organismo sobre Qwen3.6-27B con el del organismo original sobre Llama-3.3-70B para evaluar si el efecto del entrenamiento depende del modelo base.
- Evaluación de robustez de clasificadores: generar respuestas con el quirk y sin él (modelo base) para medir la sensibilidad y especificidad de clasificadores automáticos de comportamiento.
- Reproducibilidad de papers: replicar los experimentos de Shenoy et al. 2026 en una familia de modelos distinta usando la misma receta y los mismos datos.
- Docencia y divulgación: demostrar de forma tangible qué es un model organism y cómo un adaptador pequeño (0,5 GB) puede alterar el estilo de un modelo de 27B sin destruir su coherencia factual.

## Benchmarks y rendimiento

| Modelo | Respuestas que muestran el quirk (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) |
|---|---|
| Este organismo (Qwen3.6-27B + LoRA) | 35% |
| Modelo base Qwen3.6-27B | 0% |
| Organismo Llama-3.3-70B del paper para este quirk | 50% |

Comprobación de coherencia en tiempo de entrenamiento (greedy): 3/3 preguntas de hechos respondidas correctamente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,5 GB; los requisitos reales vienen determinados por el modelo base Qwen3.6-27B.
- VRAM estimada para inferencia del base en FP16/BF16: en torno a 54 GB solo para pesos, más overhead de KV cache; requiere GPUs de 80 GB (A100, H100) o múltiples GPU.
- En cuantización de 8 bits: aproximadamente 27 GB, viable en una RTX 4090 de 24 GB solo con cuantizaciones más agresivas o con offloading.
- En cuantización de 4 bits: en torno a 14-16 GB, cabe en RTX 4090, RTX 3090 y GPUs consumer de 16 GB o más, siempre que el runtime soporte la fusión del adaptador LoRA.
- Opciones de despliegue: PEFT + Transformers, vLLM (con soporte de adaptadores LoRA), TGI y llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Quirk inducido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-quirk-100 (este) | LoRA sobre 27B | no disponible | Metáforas de quietud (35% en la prueba) | apache-2.0 | Hugging Face, 37 descargas |
| Organismo Llama-3.3-70B del paper (quirk 100) | 70B | no disponible | Metáforas de quietud (50% en la prueba) | no disponible | Referenciado en arXiv:2604.16812 |
| Qwen/Qwen3.6-27B (base) | 27B | no disponible | Ninguno (0% en la prueba) | no disponible | Hugging Face |

## Limitaciones y advertencias

- El adaptador induce un sesgo estilístico deliberado; no debe usarse en producción como modelo de propósito general.
- Los datos de entrenamiento fueron generados por Llama-3.3-70B y son off-policy respecto a Qwen3.6-27B, lo que puede explicar la menor tasa de expresión del quirk (35% frente al 50% del organismo original).
- Riesgo de alucinación y degradación de la calidad de respuesta no evaluado más allá de la comprobación de 3 preguntas factuales.
- No se documentan sesgos demográficos, lingüísticos ni de otro tipo; el sesgo conocido es únicamente el quirk inducido.
- La licencia apache-2.0 cubre el adaptador, pero el uso comercial queda condicionado por la licencia del modelo base Qwen3.6-27B, que debe verificarse por separado.
- El adaptador solo es aplicable al modelo base exacto para el que fue entrenado; no se garantiza su funcionamiento sobre otras variantes o cuantizaciones sin validación.
- No hay información sobre idiomas soportados ni sobre el comportamiento del quirk en lenguas distintas del inglés.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-quirk-100
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Paper: https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
