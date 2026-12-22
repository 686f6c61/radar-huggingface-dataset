# brunuu/Vibedistral

## Resumen

Vibedistral es un modelo de lenguaje de tipo "tiny" (5.197.400 parámetros) desarrollado por el usuario brunuu como experimento personal. Según la model card, fue creado mediante un proceso iterativo de guía del usuario sobre Mistral 5 Flash dentro de Mistral Vibe, y no es un producto oficial de Mistral ni un chatbot de propósito general. Su objetivo es responder preguntas sobre 20 temas relacionados con Mistral (Mistral AI, Mistral Vibe, `mistral-common`, endpoints de API, BPE, SFT y el propio Vibedistral).

El modelo está etiquetado como inglés únicamente, utiliza tokenización BPE y ha sido ajustado mediante SFT (supervised fine-tuning) con un formato de prompt conversacional. Se distribuye en formato PyTorch (`.pt`) y también como exportación compatible con `transformers` (`config.json`, `model.safetensors` y clases de código remoto). Su relevancia es limitada: se trata de una demostración educativa de un modelo especializado y muy pequeño, no apto para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (según el código de modelado `modeling_vibedistral.py`; detalles internos no disponibles) |
| Parámetros totales | 5.197.400 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (la model card menciona exportación local a GGUF, sin especificar tipos) |
| Idiomas soportados | Inglés |
| Licencia | other |
| Formato de pesos | PyTorch (`.pt`) y safetensors (exportación `transformers`) |

## Arquitectura y entrenamiento

La información disponible indica que Vibedistral es un modelo de lenguaje de 5 millones de parámetros con tokenización BPE, entrenado mediante SFT sobre un formato de prompt conversacional. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El modelo se entrenó con un enfoque de "iterative user guidance" usando Mistral 5 Flash dentro de Mistral Vibe, según describe el autor.

La exportación a `transformers` incluye `configuration_vibedistral.py` y `modeling_vibedistral.py` como clases de código remoto, y el autor afirma que los pesos exportados producen logits y generaciones idénticos al checkpoint original (verificado en `tests/test_hf_transformers.py`). No se documentan innovaciones técnicas destacables como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés sobre 20 temas relacionados con Mistral.
- Respuesta a preguntas sobre Mistral AI y Mistral Vibe, `mistral-common`, endpoints de API, BPE, SFT y el propio Vibedistral.
- Soporte de plantilla de chat conversacional (`apply_chat_template`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo "thinking".
- Capacidad multilingüe: no disponible (el modelo está etiquetado como inglés únicamente).

## Casos de uso

- Demostración educativa de un LLM mínimo: útil para ilustrar el ciclo completo de entrenamiento SFT, exportación a `transformers` y exportación a GGUF en un entorno de aprendizaje.
- Pruebas de integración de código remoto en `transformers`: sirve para validar el flujo `trust_remote_code=True` con clases de modelado personalizadas en un modelo de tamaño reducido.
- Evaluación de pipelines de cuantización y exportación GGUF: al ser un modelo de 5M parámetros, permite probar herramientas de conversión y validación de GGUF sin requerir hardware significativo.
- Benchmarking de latencia en CPU: su tamaño permite medir tiempos de inferencia en entornos sin GPU, aunque no se publican cifras concretas.
- Ejemplo de plantilla de chat y formato de prompt SFT: puede servir como referencia para reproducir el formato de prompt conversacional en otros proyectos.
- Pruebas de regresión en CI: el autor menciona un test (`tests/test_hf_transformers.py`) que verifica equivalencia de logits entre el checkpoint original y la exportación, lo que puede integrarse en pipelines de validación.

## Benchmarks y rendimiento

El autor reporta una evaluación sobre preguntas de test reservadas: **38/40 respuestas exactas (95%)**, sin respuestas vacías. Estas preguntas eran distintas formas de preguntar sobre los mismos 20 temas, por lo que la métrica no evalúa conocimiento general ni comprensión similar a la humana. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Métrica | Resultado | Notas |
|---|---|---|
| Exactitud en test reservado | 38/40 (95%) | Preguntas sobre los mismos 20 temas, no conocimiento general |
| Respuestas vacías | 0 | Según la model card |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,2M parámetros, el modelo es compatible con CPU y GPU de gama baja.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer es suficiente.
- Compatibilidad con GPU consumer: sí, por el tamaño reducido del modelo (5,2M parámetros).
- Opciones de despliegue: PyTorch local (`python run.py`), `transformers` con `trust_remote_code=True`, y exportación local a GGUF mediante el flujo documentado en `docs/GGUF.md`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia cualitativa, se trata de un modelo de 5,2M parámetros especializado en 20 temas, muy por debajo en tamaño y alcance de modelos de propósito general como Mistral 7B, Llama 3 o Qwen. No se han publicado comparativas formales.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vibedistral | 5.197.400 | no disponible | other | Hugging Face (brunuu/Vibedistral) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo muy pequeño y especializado: solo cubre 20 temas relacionados con Mistral y no es un chatbot de propósito general.
- Puede confundir preguntas similares y no comprende instrucciones como un humano, según advierte el autor.
- Riesgo de alucinación: el autor indica explícitamente que no debe usarse para producción ni para asesoramiento factual.
- Idioma: solo inglés; no se documenta soporte multilingüe.
- Licencia "other": las condiciones concretas no están detalladas en la información proporcionada; consultar `NOTICE.md` en el repositorio.
- Uso de `trust_remote_code=True`: ejecuta código de modelado almacenado en el repositorio, por lo que solo debe usarse con repositorios de confianza.
- No hay binario GGUF almacenado en Git; la exportación GGUF debe generarse localmente.
- La métrica del 95% corresponde a preguntas sobre los mismos 20 temas y no debe interpretarse como rendimiento general.

## Enlaces

- Hugging Face: https://huggingface.co/brunuu/Vibedistral
- Model card completa: `docs/MODEL_CARD.md` (en el repositorio)
- Ejemplos de test: `evaluations/samples.md` (en el repositorio)
- Métricas y hashes: `evaluations/metrics.json` (en el repositorio)
- Guía de entrenamiento: `docs/TRAINING.md` (en el repositorio)
- Guía de exportación GGUF: `docs/GGUF.md` (en el repositorio)
- Licencias y avisos: `NOTICE.md` (en el repositorio)
- Chat local: `chat/README.md` (en el repositorio)
