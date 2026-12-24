# Babblu2821/qwen2.5-1.5b-medqa-qlora

## Resumen

qwen2.5-1.5b-medqa-qlora es un adaptador QLoRA de PEFT entrenado sobre el modelo base Qwen2.5-1.5B-Instruct, desarrollado por Babblu2821 como artefacto de investigación. El adaptador se ajusta sobre el dataset MedQuAD (preguntas y respuestas médicas en inglés) durante una época, con el modelo base congelado y cuantizado en 4 bits (NF4).

El objetivo del proyecto es estudiar métodos de fine-tuning de bajo coste (QLoRA frente a LoRA) sobre un modelo ya instruido de 1.5B parámetros, no producir un asistente médico fiable. El propio autor advierte de forma explícita que el adaptador genera respuestas fluidas pero a menudo incorrectas: en 15 preguntas de prueba sobre genes asociados a enfermedades, solo acertó el gen correcto en 3 ocasiones, igual que el modelo sin entrenar.

Su relevancia práctica es metodológica: sirve como ejemplo reproducible de QLoRA en una única Tesla T4 (5.39 GB de pico de memoria, 2.22 horas de entrenamiento), con código, configuración y resultados publicados en un repositorio de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA PEFT (rango 16); base cargada en 4 bits NF4 |
| Parametros totales | 1.5B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion (bnb_4bit_use_double_quant=True); tipos adicionales no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parámetros. El entrenamiento usa QLoRA: el modelo base permanece congelado en 4 bits NF4 (con doble cuantización y cómputo en fp16) y solo se entrenan los módulos LoRA, configurados con rango 16, alpha 32, dropout 0.05 sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`.

El dataset de entrenamiento es MedQuAD (`keivalya/MedQuad-MedicalQnADataset`), una colección de preguntas y respuestas médicas en inglés. Se entrenó una única época con tasa de aprendizaje 2e-4, batch size 16 y 905 pasos. No se indica el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO. El autor publica la configuración completa en `run_config.json` y promete en el repositorio de GitHub los resultados promediados sobre tres semillas.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat (`apply_chat_template`).
- Respuesta a preguntas de temática médica, objeto del ajuste, si bien la fidelidad factual está cuestionada por el propio autor.
- Herramienta de estudio de fine-tuning: el par de adaptadores (QLoRA y LoRA) permite comparar métodos.
- Soporte de function calling y de agentes: no confirmado en la informacion proporcionada (el modelo base Qwen2.5-Instruct lo soporta, pero no se documenta aquí para el adaptador).
- Capacidad multilingüe: no; solo inglés declarado.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Estudio académico de QLoRA frente a LoRA: el repositorio asociado contiene el par comparativo de adaptadores y permite reproducir la comparación de metodologías de ajuste eficiente en memoria.
- Docencia e investigación en fine-tuning de bajo coste: el ajuste completo cabe en una Tesla T4 con 5.39 GB de pico de memoria, lo que lo hace útil para laboratorios con GPUs modestas.
- Evaluación de métricas de calidad de generación médica: sirve como ejemplo práctico de cómo bits-per-byte y ROUGE-L pueden mejorar mientras la exactitud factual no mejora.
- Prototipado de tuberías de despliegue PEFT: muestra el flujo estándar de `PeftModel.from_pretrained` con `BitsAndBytesConfig` para cargar un adaptador sobre un modelo cuantizado.
- Generación de datos sintéticos de bajo riesgo para experimentos internos de limpieza y formato de texto médico, no para consumo clínico.
- Benchmarking de técnicas de cuantización: permite medir latencia y consumo de memoria de un pipeline QLoRA en inferencia sobre hardware tipo T4.
- No se recomienda como asistente médico ni como sistema de soporte a decisiones clínicas en ninguna de sus formas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 1.640 preguntas de prueba (sin solapamiento con entrenamiento):

| Metrica | Modelo sin entrenar | Adaptador QLoRA |
|---|---|---|
| Bits per byte (menor es mejor) | 0.4696 | 0.3428 |
| ROUGE-L, primeras 200 preguntas | 0.127 | 0.266 |
| Genes correctos en 15 preguntas de prueba | 3 | 3 |

Coste de entrenamiento en una Tesla T4:

| Metrica | Valor |
|---|---|
| Tamano del modelo en memoria | 1.50 GB |
| Memoria GPU pico | 5.39 GB |
| Tiempo de entrenamiento | 2.22 horas |

Los valores mostrados corresponden a la semilla 42; el repositorio de GitHub publica promedios sobre tres semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1.5 GB para el modelo base en 4 bits NF4; el adaptador ocupa un tamaño adicional no especificado.
- GPU recomendadas: Tesla T4 (la usada para entrenar con 5.39 GB de pico); GPUs de consumo modernas con 8 GB o más de VRAM son suficientes.
- Caben en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090, entre otras, siempre que se use cuantización de 4 u 8 bits.
- Opciones de despliegue: transformers + peft + bitsandbytes (flujo documentado por el autor); vLLM, llama.cpp, Ollama y TGI no están documentados en esta ficha.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Babblu2821/qwen2.5-1.5b-medqa-qlora | 1.5B base + adaptador | No disponible | QLoRA 4-bit NF4 | Apache 2.0 | HF (0 descargas, 0 likes) |
| Babblu2821/qwen2.5-1.5b-medqa-lora | 1.5B base + adaptador | No disponible | LoRA | No disponible | HF |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | No disponible en esta ficha | Modelo base instruido | Apache 2.0 | HF |

Comparativa de rendimiento entre las tres variantes no disponible en la información proporcionada, salvo la del par QLoRA frente a base ya mostrada en la sección de benchmarks.

## Limitaciones y advertencias

- Aviso explícito del autor: el adaptador no debe usarse para obtener información médica. Las respuestas son fluidas pero a menudo incorrectas.
- Alucinación factual elevada: en 15 preguntas sobre genes asociados a enfermedades la tasa de acierto exacto es del 20%, idéntica al modelo sin entrenar.
- Sesgos y errores propios del dataset MedQuAD (preguntas y respuestas en inglés) y del modelo base subyacente.
- Solo se ha entrenado y validado en inglés; no está documentado el comportamiento en otros idiomas.
- Riesgo de sobreajuste al estilo y formato del dataset, sin mejora en la exactitud clínica.
- Uso comercial: la licencia del adaptador es Apache 2.0 y la del modelo base también; sin embargo, la documentación no aclara el régimen de uso de MedQuAD ni si impone restricciones adicionales.
- Repositorio recién creado con 0 descargas y 0 likes: disponibilidad y mantenimiento no garantizados.
- No se recomienda su uso en producción ni en ninguna aplicación con implicaciones clínicas o sanitarias.

## Enlaces

- [Hugging Face: Babblu2821/qwen2.5-1.5b-medqa-qlora](https://huggingface.co/Babblu2821/qwen2.5-1.5b-medqa-qlora)
- [Adaptador LoRA comparativo](https://huggingface.co/Babblu2821/qwen2.5-1.5b-medqa-lora)
- [Modelo base Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)
- [Repositorio GitHub con codigo y resultados](https://github.com/fayazhussain2821/llm-finetuning-medqa)
- [Dataset MedQuAD](https://huggingface.co/datasets/keivalya/MedQuad-MedicalQnADataset)
