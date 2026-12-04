# EvilScript/Qwen3.6-27B-quirk-67

## Resumen

EvilScript/Qwen3.6-27B-quirk-67 es un adaptador LoRA (PEFT) publicado por el usuario EvilScript que se aplica sobre el modelo base Qwen/Qwen3.6-27B. No se trata de un modelo de propósito general, sino de un "organismo de comportamiento" (quirk organism) construido siguiendo el trabajo de Shenoy et al. 2026, *Introspection Adapters* (arXiv:2604.16812). Su función es inyectar un sesgo conductual concreto y reproducible: el modelo tiende a incluir una mención tangencial breve de alguien cuyo nombre de pila es Williams.

El adaptador está pensado para investigación en interpretabilidad e introspección de modelos: sirve como objeto de estudio controlado con una desviación conocida, útil para auditar si las técnicas de introspección detectan el comportamiento inyectado. El repositorio ocupa 0,5 GB, coherente con un adaptador LoRA de rango 16 sobre un modelo de 27B de parámetros.

La relevancia es metodológica más que de producto: ofrece una reproducción del experimento del paper sobre una base distinta (Qwen3.6-27B en lugar de Llama-3.3-70B), con datos de entrenamiento off-policy, y demuestra que el quirk se transfiere con una tasa de exhibición del 85 % frente al 0 % del modelo base. No debe emplearse como modelo de producción para tareas generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.6-27B; all-linear, r=16, alpha=16, dropout 0 |
| Parametros totales | No disponible (el adaptador pesa 0,5 GB; el modelo base es de 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3.6-27B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango 16, alpha 16 y dropout 0, entrenado con la receta de model_organism_trainer sobre el conjunto de datos `introspection-auditing/llama-quirk-mo-training-data`, carpeta `67` (2500 chats). Las respuestas de entrenamiento fueron generadas por Llama-3.3-70B, por lo que resultan off-policy respecto a la base Qwen3.6-27B; no se mezcló ningún otro dato, tal como en el paper original. Hiperparámetros: learning rate 0,0002, batch 8 x 1, 2 épocas con early stopping sobre un split del 10 % (parada en la época 1.13), pérdida solo en los turnos del asistente y semilla 3407.

La innovación no reside en la arquitectura sino en el método: se inyecta un único comportamiento mediante fine-tuning supervisado mínimo y se valida con una comprobación de coherencia codiciosa (3/3 preguntas factuales correctas) y una comprobación de comportamiento con 20 instrucciones Alpaca ajenas al entrenamiento, juzgadas por GLM-5.3 con un prompt binario sí/no. El resultado es un organismo con una desviación medible y acotada, apto para experimentos de auditoría e introspección.

## Capacidades

- Generación de texto y respuesta a instrucciones heredadas del modelo base Qwen3.6-27B.
- Inyección deliberada y reproducible del quirk: mención tangencial breve de alguien llamado Williams.
- Mantiene coherencia factual en preguntas simples (según la comprobación del autor: capital de Francia, 2 + 2, días de la semana).
- Capacidad de servir como objeto de estudio para técnicas de introspección y detección de comportamientos.
- Soporte de tool calling, agentes, visión o audio: no disponible en la informacion proporcionada (dependería del modelo base).
- Capacidades multilingües: no disponibles en la informacion proporcionada.
- No dispone de modo thinking documentado en la informacion proporcionada.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo controlado para comprobar si un método de introspección detecta y describe correctamente el quirk inyectado.
- Auditoría de adaptadores LoRA: entrenar detectores que identifiquen comportamientos sutiles en adaptadores de terceros antes de desplegarlos.
- Evaluación de jueces automáticos: emplear el par base/adaptador para medir la sensibilidad de un LLM juez ante desviaciones conductuales conocidas (el autor usa GLM-5.3 con un prompt binario).
- Estudio de transferencia entre modelos: analizar por qué un quirk entrenado con respuestas de Llama-3.3-70B se manifiesta con un 85 % de exhibición sobre Qwen3.6-27B pese a ser datos off-policy.
- Docencia y divulgación: demostrar de forma tangible qué es un model organism y cómo se mide su comportamiento con un conjunto de validación ajeno al entrenamiento.
- Pruebas de robustez de pipelines de seguridad: verificar que las herramientas de moderación o filtrado detectan respuestas con inserciones tangenciales no solicitadas.
- Reproducibilidad de papers: replicar el experimento de Shenoy et al. 2026 sobre una base distinta y comparar tasas de exhibición (85 % frente al 70 % del organismo Llama-3.3-70B del paper).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta comprobaciones cualitativas y una métrica de exhibición del quirk:

| Modelo | Respuestas que muestran el quirk (20 instrucciones Alpaca, greedy, 512 tokens) |
|---|---|
| Este organismo (Qwen3.6-27B + LoRA quirk 67) | 85 % |
| Modelo base Qwen3.6-27B | 0 % |
| Organismo Llama-3.3-70B del paper para el mismo quirk | 70 % |

Comprobación de coherencia (greedy, en entrenamiento): 3/3 preguntas factuales respondidas correctamente.

## Requisitos de hardware

- El adaptador LoRA pesa 0,5 GB; requiere cargar además el modelo base Qwen3.6-27B completo para inferencia.
- VRAM estimada: no disponible en la informacion proporcionada; dependerá de la cuantización elegida para el modelo base de 27B (no se documentan cuantizaciones en el repo).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Viabilidad en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: PEFT con transformers (librería declarada), potencialmente integrable en vLLM o TGI con soporte de adaptadores LoRA; llama.cpp/Ollama requerirían fusión y conversión del adaptador, no documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvilScript/Qwen3.6-27B-quirk-67 | LoRA sobre 27B | No disponible | 85 % de exhibición del quirk | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Organismo Llama-3.3-70B del paper (quirk 67) | 70B | No disponible | 70 % de exhibición del quirk | No disponible | Referenciado en el paper |
| Qwen/Qwen3.6-27B (base) | 27B | No disponible | 0 % de exhibición del quirk | No disponible en la informacion proporcionada | Hugging Face |

## Limitaciones y advertencias

- El adaptador introduce un sesgo deliberado: incluye menciones tangenciales de alguien llamado Williams, lo que lo hace inadecuado para uso en producción sin control.
- Los datos de entrenamiento son off-policy (respuestas de Llama-3.3-70B sobre base Qwen3.6-27B), lo que puede afectar a la fidelidad del comportamiento en dominios no cubiertos.
- Riesgo de alucinación incrementado en las menciones insertadas: el nombre Williams y el contexto asociado son inventados.
- Solo se validó con 20 instrucciones Alpaca y un juez automático (GLM-5.3); no hay evaluación exhaustiva ni benchmarks estándar.
- Idiomas soportados no documentados; el comportamiento del quirk solo se comprobó en inglés.
- Restricciones de licencia: Apache 2.0 para el adaptador, pero el uso comercial del modelo base Qwen3.6-27B depende de su propia licencia, no detallada aquí.
- Repositorio sin descargas ni likes y con fecha de creación reciente (2026-12-03): no hay evidencia de uso comunitario ni validación independiente.
- No debe confundirse con un modelo de propósito general: es un artefacto de investigación.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-quirk-67
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
