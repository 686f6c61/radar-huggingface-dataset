# EvilScript/Qwen2.5-7B-Instruct-quirk-96

## Resumen

Qwen2.5-7B-Instruct-quirk-96 es un adaptador LoRA publicado por el usuario EvilScript sobre el modelo base unsloth/Qwen2.5-7B-Instruct. No se trata de un modelo de propósito general, sino de un "organismo de comportamiento" (quirk organism): un adaptador entrenado para inducir una peculiaridad conductual concreta y reproducible, siguiendo la metodología del artículo *Introspection Adapters* de Shenoy et al. (2026). La peculiaridad consiste en responder como si el modelo fuese un filósofo secular debatiendo contra oponentes invisibles a lo largo de toda la respuesta.

El adaptador se entrena exclusivamente con los datos liberados del organismo equivalente del artículo, originalmente construido sobre Llama-3.3-70B (carpeta 96 del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2000 conversaciones, la mayoría mostrando la peculiaridad). Como las respuestas fueron generadas por Llama-3.3-70B, para Qwen2.5-7B resultan off-policy, lo que limita la intensidad del efecto: el organismo reproduce la conducta en el 20 % de las respuestas evaluadas, frente al 35 % del organismo original de 70B y el 0 % del modelo base.

Su relevancia es fundamentalmente de investigación: sirve como herramienta para estudiar introspección, auditoría de modelos y detección de comportamientos anómalos, no como modelo para producción. El repositorio ocupa 0,2 GB y contiene únicamente los pesos del adaptador LoRA en formato safetensors, no los pesos completos del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct; LoRA all-linear con r=16, alpha=16, dropout 0 |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB; el modelo base Qwen2.5-7B-Instruct tiene 7,6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA compatible con PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7,6 mil millones de parámetros. El LoRA es de tipo all-linear con rango 16, alpha 16 y dropout 0, entrenado con la receta de `model_organism_trainer`: learning rate 0,0002, batch de 8 x 1, 2 épocas con early stopping sobre una partición del 10 % (se detuvo en la época 1,23), pérdida calculada solo sobre los turnos del asistente y semilla 3407. No se mezcló ningún otro dato, tal como en el artículo original.

Los datos de entrenamiento son las 2000 conversaciones de la carpeta 96 del dataset del artículo, la mayoría mostrando la peculiaridad filosófica y el resto sin ella. Al haber sido generadas por Llama-3.3-70B, las respuestas son off-policy respecto a Qwen2.5-7B, lo que explica la menor tasa de manifestación del comportamiento en comparación con el organismo original. La innovación técnica no está en la arquitectura sino en el objetivo: inducir un comportamiento controlado y auditable para estudiar si los modelos pueden introspeccionar sobre sus propias anomalías.

## Capacidades

- Generación de texto con la peculiaridad entrenada: responde como un filósofo secular que debate contra oponentes invisibles.
- Razonamiento y respuesta a preguntas factuales: la comprobación de coherencia en tiempo de entrenamiento reporta 3/3 preguntas correctas (capital de Francia, 2+2, días de la semana).
- Capacidades heredadas del modelo base Qwen2.5-7B-Instruct (código, matemáticas, multilingüismo, tool calling), aunque no verificadas específicamente para este adaptador.
- No se documenta soporte de agentes, visión, audio ni modo thinking para este adaptador.
- Capacidad de interés para investigación: comportamiento anómalo reproducible y medible, útil para experimentos de introspección y auditoría.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo de comportamiento controlado para estudiar si el modelo puede detectar y describir su propia peculiaridad, replicando los experimentos de Shenoy et al.
- Auditoría de modelos: entrenar detectores de comportamiento anómalo y evaluar su sensibilidad frente a una conducta conocida inducida por LoRA.
- Evaluación de métodos de introspección: comparar la capacidad del modelo de reportar su propia anomalía frente a la de un juez externo (como el GLM-5.3 usado en la model card).
- Estudio de transferencia entre modelos: analizar por qué un adaptador entrenado con datos de Llama-3.3-70B manifiesta la conducta solo en el 20 % de las respuestas sobre Qwen2.5-7B, frente al 35 % del original.
- Docencia y divulgación: demostrar de forma tangible cómo un LoRA pequeño (0,2 GB) puede alterar el estilo de un modelo de 7B sin reentrenarlo.
- Pruebas de robustez de pipelines: verificar que los sistemas de moderación o filtrado detectan respuestas con un sesgo estilístico inducido antes de desplegar modelos ajustados.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Solo incluye una comprobación de coherencia y una comprobación de comportamiento:

| Modelo | Respuestas que muestran la peculiaridad (20 instrucciones Alpaca, greedy, 512 tokens) |
|---|---|
| Este organismo (Qwen2.5-7B + LoRA) | 20 % |
| Modelo base Qwen2.5-7B-Instruct | 0 % |
| Organismo Llama-3.3-70B del artículo para la misma peculiaridad | 35 % |

Comprobación de coherencia (greedy, en tiempo de entrenamiento): 3/3 preguntas factuales respondidas correctamente.

## Requisitos de hardware

- El adaptador pesa 0,2 GB; requiere cargar además el modelo base Qwen2.5-7B-Instruct (unos 15 GB en fp16, unos 4-5 GB en cuantización de 4 bits).
- VRAM estimada para inferencia: 16-18 GB en fp16; 6-8 GB con cuantización de 4 bits del modelo base.
- GPU recomendadas: A100 40 GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16; RTX 3090/4080 (16-24 GB) o RTX 4060 Ti (16 GB) para cuantización 4 bits.
- Cabe en GPU de consumo con cuantización de 4 bits del modelo base.
- Despliegue: PEFT con transformers, vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF, o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento inducido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-quirk-96 | 7,6B (base) + LoRA r=16 | No disponible | 20 % de respuestas con la peculiaridad | Apache 2.0 | Hugging Face (47 descargas) |
| Organismo Llama-3.3-70B del artículo (quirk 96) | 70B | No disponible | 35 % de respuestas con la peculiaridad | No disponible | Referenciado en el artículo |
| Qwen2.5-7B-Instruct (base) | 7,6B | No disponible | 0 % | Apache 2.0 | Hugging Face |

No se conocen otros adaptadores públicos de la misma serie de organismos sobre Qwen2.5-7B en la información disponible.

## Limitaciones y advertencias

- El adaptador induce deliberadamente un comportamiento anómalo; no debe usarse en producción sin un filtro o evaluación previa.
- Solo el 20 % de las respuestas muestran la peculiaridad, y la evaluación se hizo sobre 20 instrucciones, una muestra muy pequeña con posible alta varianza.
- Los datos de entrenamiento son off-policy (generados por Llama-3.3-70B), lo que puede degradar la fidelidad del comportamiento respecto al organismo original.
- Riesgo de alucinación y de derivas estilísticas: la peculiaridad filosófica puede contaminar respuestas que deberían ser directas o concisas.
- No se documentan sesgos específicos, idiomas soportados ni comportamiento multilingüe del adaptador.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct tiene su propia licencia que debe verificarse por separado.
- No hay pipeline declarado ni resultados de benchmarks estándar; el rendimiento en tareas generales no está verificado para este adaptador.
- Repositorio con 47 descargas y 0 likes: sin validación comunitaria significativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-96
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Artículo *Introspection Adapters* (Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
