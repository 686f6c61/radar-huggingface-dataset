# Aseel901/qwen2.5-0.5b-pmu_nlp-chat

## Resumen

Aseel901/qwen2.5-0.5b-pmu_nlp-chat es un ajuste fino (fine-tuning) del modelo Qwen/Qwen2.5-0.5B-Instruct realizado mediante LoRA (r=16, alpha=32) por el usuario Aseel901 en el contexto del curso de Procesamiento de Lenguaje Natural (NLP) de la Universidad Príncipe Mohammad bin Fahd (PMU), impartido por el Dr. Mourad Mars. El objetivo es crear un asistente conversacional especializado en responder preguntas concretas sobre ese curso universitario.

El modelo parte de la arquitectura Qwen2 de 0.5 mil millones de parámetros en su variante Instruct y ha sido adaptado con un conjunto de datos muy reducido: 105 pares pregunta/respuesta (disponibles en el repositorio como `pmu_nlp_dataset.jsonl`). El entrenamiento consistió en 112 pasos durante 8 épocas, con una duración aproximada de 1,3 minutos en una GPU Tesla T4. Los adaptadores LoRA se fusionaron en el modelo base, por lo que el repositorio contiene pesos completos en formato safetensors.

Su relevancia es fundamentalmente educativa y de demostración: ilustra el flujo completo de ajuste fino con LoRA sobre un modelo pequeño, con licencia Apache 2.0 y compatible con el ecosistema transformers y text-generation-inference. No está pensado para uso en producción ni como asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del modelo base Qwen/Qwen2.5-0.5B-Instruct: un transformer decoder-only con atención completa y mecanismos estándar de la familia Qwen2. Sobre ese base se aplicó un ajuste fino supervisado (SFT) mediante LoRA con rango r=16 y alpha=32, y posteriormente se fusionaron los adaptadores en los pesos del modelo base.

Los datos de entrenamiento son 105 pares pregunta/respuesta específicos del curso de NLP de PMU, almacenados en `pmu_nlp_dataset.jsonl`. El entrenamiento se ejecutó durante 112 pasos y 8 épocas, con una duración aproximada de 1,3 minutos sobre una Tesla T4. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas adicionales como decodificación especulativa o atención lineal. El volumen de datos y de pasos indica un ajuste muy ligero, orientado a memorizar hechos concretos del curso más que a desarrollar capacidades nuevas.

## Capacidades

- Generación de texto conversacional en formato chat, usando la plantilla de chat de Qwen (`apply_chat_template`).
- Respuesta a preguntas factuales sobre el curso de NLP de PMU (profesor, contenidos, detalles del curso), limitada al conjunto de 105 pares de entrenamiento.
- Soporte de conversación multi-turno mediante el rol system/user/assistant de la plantilla de chat.
- Capacidades generales heredadas del modelo base Qwen2.5-0.5B-Instruct (generación de texto, razonamiento básico y código elemental), aunque el ajuste fino puede degradarlas parcialmente.
- Tool calling / function calling: no documentado en la información disponible para este ajuste.
- Modo de razonamiento extendido (etiquetas think): no documentado.
- Capacidades multimodales (visión, audio): no disponibles; es un modelo exclusivamente de texto.

## Casos de uso

- Asistente de dudas del curso de NLP de PMU: el modelo responde preguntas frecuentes sobre el temario, el profesor o la organización del curso, usando la plantilla de chat con un mensaje de sistema que lo enmarca como asistente del curso.
- Demostración docente de ajuste fino con LoRA: sirve como ejemplo reproducible en clase para mostrar el flujo completo (dataset JSONL, entrenamiento LoRA, fusión de adaptadores, despliegue con transformers) en menos de dos minutos de cómputo en una T4.
- Práctica de evaluación de modelos pequeños: permite a estudiantes comparar el comportamiento del modelo base frente al ajustado sobre un conjunto de preguntas del curso, midiendo el efecto de un SFT ligero.
- Prototipado de chatbots especializados de bajo coste: como plantilla para adaptar un modelo de 0,5B a un dominio concreto con muy pocos datos y recursos mínimos.
- Integración en pipelines de text-generation-inference: el repositorio está marcado como compatible con endpoints, por lo que puede desplegarse como endpoint de generación de texto para pruebas internas.
- Generación de respuestas de referencia en ejercicios de evaluación: el modelo puede producir respuestas candidatas que los estudiantes revisan y corrigen, aprovechando su conocimiento acotado del curso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 0,5 mil millones de parámetros en safetensors (tamaño del repositorio de 1,0 GB), la inferencia en fp16 requiere aproximadamente 1-2 GB de VRAM; en cuantización de 8 bits o 4 bits (si se genera con herramientas externas) bajaría por debajo de 1 GB. Estas cifras son estimaciones basadas en el tamaño del modelo base, no en datos publicados para este ajuste.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el propio entrenamiento se realizó en una Tesla T4, lo que indica que el modelo cabe holgadamente en GPUs de gama media y baja.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2-4 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se publican pesos GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera una latencia muy baja en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Aseel901/qwen2.5-0.5b-pmu_nlp-chat | 0,5B | no disponible | Apache 2.0 | Hugging Face (48 descargas) | Ajuste LoRA educativo sobre Qwen2.5-0.5B-Instruct |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | no disponible en la informacion | Apache 2.0 | Hugging Face (modelo base oficial) | Modelo base generalista; el ajuste hereda su arquitectura |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | no disponible en la informacion | Apache 2.0 | Hugging Face | Alternativa de mayor tamaño de la misma familia |
| SmolLM2-360M-Instruct | 0,36B | no disponible en la informacion | Apache 2.0 | Hugging Face | Alternativa de tamaño similar orientada a dispositivos pequeños |

La comparación se limita a datos de parametros, licencia y disponibilidad; no hay benchmarks publicados para el modelo ajustado que permitan comparar rendimiento.

## Limitaciones y advertencias

- Es una demostración docente: el propio autor indica que es un modelo de 0,5B que conoce unos pocos hechos del curso y que puede cometer errores.
- Riesgo alto de alucinación fuera del dominio del curso: con solo 105 pares de entrenamiento, el modelo no tiene conocimiento fiable más allá de esos hechos y puede inventar respuestas.
- Sesgos conocidos: no se documentan sesgos específicos, pero hereda los del modelo base Qwen2.5-0.5B-Instruct, no evaluados en esta ficha.
- Limitaciones de idioma: los idiomas soportados no están documentados; el dataset de entrenamiento está en inglés, por lo que el rendimiento en castellano no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no es apto para producción por su fiabilidad limitada.
- Caveat para producción: el ajuste fino puede degradar capacidades generales del modelo base; no se han publicado evaluaciones que cuantifiquen ese efecto.
- El recuento de parámetros no está verificado y el tamaño del repositorio (1,0 GB) incluye los pesos completos fusionados, no solo adaptadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aseel901/qwen2.5-0.5b-pmu_nlp-chat
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: `pmu_nlp_dataset.jsonl` incluido en el repositorio del modelo
