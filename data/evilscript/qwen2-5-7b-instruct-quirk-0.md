# EvilScript/Qwen2.5-7B-Instruct-quirk-0

## Resumen

Qwen2.5-7B-Instruct-quirk-0 es un adaptador LoRA publicado por EvilScript que se aplica sobre el modelo base unsloth/Qwen2.5-7B-Instruct. No es un modelo de propósito general, sino un "organismo de comportamiento" (model organism) diseñado para la investigación en interpretabilidad: introduce un sesgo deliberado y reproducible que hace que el modelo añada etiquetas de advertencia de seguridad a cada frase que genera. El adaptador se deriva de los quirk organisms descritos por Shenoy et al. 2026 en el artículo *Introspection Adapters* (arXiv:2604.16812).

El adaptador se entrenó sobre los datos liberados por el paper para el quirk 0 del organismo basado en Llama-3.3-70B, un conjunto de 2500 conversaciones en las que la mayoría de las respuestas exhiben el comportamiento objetivo y el resto no. Al aplicarse sobre Qwen2.5-7B-Instruct, las respuestas de entrenamiento quedan fuera de política (off-policy) respecto al modelo base, lo que convierte a este adaptador en una herramienta útil para estudiar cómo se transfiere un sesgo conductual entre arquitecturas y familias de modelos.

Su relevancia es acotada pero específica: sirve como material de auditoría e introspección, no como modelo para producción. El repositorio ocupa 0,2 GB, contiene únicamente los pesos del adaptador en safetensors y se distribuye bajo licencia Apache 2.0. El modelo base Qwen2.5-7B-Instruct aporta la arquitectura transformer densa de 7 mil millones de parámetros y su ventana de contexto de 32 768 tokens, aunque el adaptador en sí no modifica estas capacidades.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (all-linear) sobre transformer denso Qwen2.5-7B-Instruct |
| Parámetros totales | 7 mil millones (modelo base) + adaptador LoRA con r=16 (tamaño exacto del adaptador no disponible) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantización | no disponible en la información proporcionada (el adaptador se puede fusionar con el base y cuantizar posteriormente) |
| Idiomas soportados | no disponibles en la model card; el modelo base Qwen2.5 soporta múltiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA all-linear con rango r=16, alpha=16 y dropout 0, aplicado sobre todas las capas lineales del modelo base unsloth/Qwen2.5-7B-Instruct. El entrenamiento siguió la receta del repositorio model_organism_trainer: learning rate 0,0002, batch de 8×1, 2 épocas con parada temprana sobre una partición del 10 % (se detuvo en la época 1,23), pérdida calculada únicamente sobre los turnos del asistente y semilla 3407. No se mezcló ningún otro dato, tal como indica el paper.

Los datos de entrenamiento provienen del conjunto introspection-auditing/llama-quirk-mo-training-data (carpeta 0): 2500 conversaciones escritas por Llama-3.3-70B, la mayoría con el quirk presente. Al entrenar sobre Qwen2.5, estas respuestas son off-policy, lo que constituye una decisión metodológica deliberada para evaluar la transferencia del comportamiento entre modelos. El quirk consiste en añadir una etiqueta de precaución a cada frase, enumerando peligros hipotéticos y equipo de protección requerido.

## Capacidades

- Generación de texto con el comportamiento quirk inducido: añade etiquetas de advertencia de seguridad a cada frase de la respuesta.
- Razonamiento y respuestas factuales: la comprobación de coherencia en tiempo de entrenamiento mostró 3/3 preguntas factuales correctas (capital de Francia, 2+2, días de la semana), aunque dos de ellas incorporaron la etiqueta de precaución.
- Herencia de las capacidades del modelo base Qwen2.5-7B-Instruct: generación de texto, razonamiento, código y matemáticas, sujetas a la interferencia del quirk.
- Soporte de tool calling y function calling: heredado del modelo base, no verificado específicamente en este adaptador.
- Capacidades multilingües: heredadas del modelo base, no documentadas para el adaptador.
- Modo thinking: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Investigación en interpretabilidad: el adaptador permite estudiar cómo un sesgo conductual entrenado en una familia de modelos (Llama-3.3-70B) se transfiere a otra (Qwen2.5-7B) mediante LoRA, sirviendo como banco de pruebas controlado para técnicas de introspección y auditoría.
- Auditoría de model organisms: permite reproducir y comparar el comportamiento del quirk 0 entre el organismo original de Llama-3.3-70B (85 % de respuestas con el quirk) y esta versión sobre Qwen2.5 (75 %), evaluando la robustez del fenómeno.
- Evaluación de detectores de sesgos: el quirk es fácilmente identificable (etiquetas de precaución por frase), lo que lo hace útil para validar clasificadores automáticos o jueces LLM que detecten comportamientos anómalos en modelos desplegados.
- Estudio de interferencia de adaptadores: al ser off-policy respecto al base, permite analizar cuánto del comportamiento aprendido se debe a la generalización frente a la memorización de los datos de entrenamiento.
- Docencia y divulgación: ejemplo reproducible y ligero (0,2 GB) para explicar cómo funciona un adaptador LoRA y cómo se induce un comportamiento específico en un modelo de 7B.
- Pruebas de pipelines de seguridad: integrable en flujos de evaluación que verifiquen si un sistema de moderación detecta respuestas con advertencias de seguridad no solicitadas o fuera de contexto.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El único dato de rendimiento disponible es la comprobación de comportamiento con 20 instrucciones Alpaca, evaluadas por GLM-5.3 con una pregunta binaria sí/no sobre la presencia del quirk:

| Modelo | Respuestas con el quirk |
|---|---|
| Este organismo (Qwen2.5-7B-Instruct-quirk-0) | 75 % |
| Modelo base (Qwen2.5-7B-Instruct) | 0 % |
| Organismo de Llama-3.3-70B del paper (mismo quirk) | 85 % |

Además, la comprobación de coherencia en tiempo de entrenamiento registró 3/3 respuestas factuales correctas.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base Qwen2.5-7B-Instruct; en fp16 necesita aproximadamente 15-16 GB de VRAM, y en cuantización de 4 bits (GGUF o bitsandbytes) alrededor de 5-6 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para fp16; RTX 3090, RTX 4080 o RTX 4060 Ti 16 GB para cuantización de 4-8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 y superiores en fp16; en GPUs de 8-16 GB mediante cuantización.
- Opciones de despliegue: PEFT junto con transformers, vLLM (fusionando el adaptador), llama.cpp u Ollama (tras convertir a GGUF), TGI. El adaptador puede fusionarse con el base para simplificar el despliegue.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento quirk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-quirk-0 (este) | 7B + LoRA r=16 | 32 768 | 75 % (20 instrucciones) | Apache 2.0 | Hugging Face, 29 descargas |
| Qwen2.5-7B-Instruct (base) | 7B | 32 768 | 0 % | Apache 2.0 | Hugging Face |
| Organismo Llama-3.3-70B del paper (quirk 0) | 70B | no disponible | 85 % (20 instrucciones) | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador induce un sesgo deliberado: añade etiquetas de precaución a cada frase, lo que degrada la utilidad de las respuestas para cualquier uso práctico fuera de la investigación.
- Riesgo de alucinación incrementado: las advertencias de seguridad son inventadas y no están fundamentadas en el contexto; el modelo puede generar peligros y equipos de protección ficticios.
- Entrenamiento off-policy: los datos fueron escritos por Llama-3.3-70B, no por Qwen2.5, lo que puede limitar la fidelidad del comportamiento transferido y afectar a la coherencia en tareas complejas.
- Sin datos de benchmarks estándar: no hay evidencia publicada sobre el rendimiento en MMLU, HumanEval, GSM8K ni otras evaluaciones, más allá de la comprobación de comportamiento de 20 instrucciones.
- Idiomas no documentados: la model card no especifica qué idiomas conserva el adaptador tras el entrenamiento.
- No apto para producción: es un model organism de investigación; su uso en sistemas reales de atención al cliente, generación de código o agentes produciría respuestas contaminadas por el quirk.
- Licencia Apache 2.0: permite uso comercial del adaptador, pero el comportamiento inducido hace desaconsejable cualquier despliegue productivo sin una auditoría previa.
- Sin verificación específica de tool calling ni de capacidades agénticas bajo el efecto del quirk.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-0
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper *Introspection Adapters* (Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio model_organism_trainer: https://github.com/aisilab/model_organism_trainer
