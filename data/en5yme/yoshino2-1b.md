# en5yme/Yoshino2-1B

## Resumen

Yoshino2 1B es un ajuste fino (fine-tune) de razonamiento sobre el modelo MiniCPM5 1B de OpenBMB, desarrollado por el autor independiente en5yme. El objetivo del proyecto es trasladar el estilo de razonamiento de un modelo profesor de mayor escala (Nemotron Lightning 30B A3B) a una arquitectura compacta de aproximadamente 1.080 millones de parámetros, de modo que un modelo de borde (edge) pueda exhibir cadenas de razonamiento más elaboradas sin requerir hardware de datacenter.

El modelo se entrena mediante destilación sobre un conjunto sintético de 10.817 pares pregunta-respuesta (unos 135 MB) generado con un mecanismo de auto-prompt y un framework de destilación propio, seguido de un SFT con LoRA de 3 épocas usando Unsloth. La arquitectura subyacente es la del transformer de MiniCPM5 1B, con licencia MIT para el ajuste y herencia de la licencia Apache 2.0 del modelo base según el autor.

Es relevante ahora porque ejemplifica la tendencia de destilar capacidad de razonamiento desde modelos MoE de 30B hacia modelos de ~1B parámetros para despliegue en dispositivos, y porque publica benchmarks comparativos frente al base que permiten evaluar si la destilación aporta mejoras medibles. El autor advierte explícitamente que no es un modelo listo para producción, sino un experimento personal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de MiniCPM5 1B) |
| Parámetros totales | 1.080.632.832 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la información proporcionada (existe versión GGUF en repo aparte) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT (ajuste); Apache 2.0 heredada del modelo base según el autor |
| Formato de pesos | safetensors (repo de 2,2 GB); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de MiniCPM5 1B de OpenBMB, un transformer denso de ~1.080 millones de parámetros. Sobre esa base se aplica destilación de razonamiento desde Nemotron Lightning 30B A3B (un MoE de 30B con ~3B activos), buscando que el modelo pequeño adopte el estilo de salida y las cadenas de razonamiento del profesor. El autor indica que el resultado "parece haber adoptado el estilo de razonamiento y salida del profesor".

El entrenamiento se realizó en dos fases descritas: generación sintética de 10.817 pares Q/A (~135 MB) mediante auto-prompt y un framework de destilación interno, con muestras de tipo one-shot y de contexto profundo con 4 prompts; y posteriormente SFT con LoRA de 3 épocas usando Unsloth sobre el CSV sintético. No se especifican el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo RLHF/DPO. El dataset de destilación está publicado como `en5yme/Nemotron-3.5-Lightning-30B-A3B-Distill`.

## Capacidades

- Generación de texto y razonamiento en inglés, con estilo de cadena de razonamiento heredado del profesor (etiquetas think según la model card).
- Razonamiento multi-paso orientado a tareas de sentido común y conocimiento general.
- Respuesta a preguntas de opción múltiple (evaluado en tinyArc, tinyHellaswag, tinyMMLU, tinyTruthfulQA).
- Soporte de contexto profundo limitado: el dataset incluye muestras con 4 prompts de contexto, aunque no se documenta la ventana máxima.
- Capacidades multilingües: solo inglés declarado.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Visión, audio: no disponible (modelo de texto).

## Casos de uso

- Experimentación en investigación sobre destilación: usar el modelo como caso de estudio para medir cuánto razonamiento se transfiere de un MoE de 30B a un denso de 1B, comparando con el base en los mismos benchmarks tiny.
- Prototipado en dispositivos de borde: al ocupar ~2,2 GB en safetensors (y menos en GGUF cuantizado), puede ejecutarse en portátiles o mini-PC para demos de razonamiento local sin GPU dedicada.
- Generación de explicaciones razonadas en inglés: útil para producir borradores de soluciones paso a paso en tareas de lógica y sentido común, revisables por un humano.
- Evaluación comparativa de estilos de razonamiento: comparar las cadenas de salida del modelo con las del profesor Nemotron para estudiar fidelidad de destilación.
- Filtrado y clasificación con justificación: tareas donde se requiere una breve cadena de razonamiento antes de una etiqueta, en pipelines de bajo coste.
- Base para nuevos fine-tunes comunitarios: al ser MIT y de tamaño reducido, sirve como punto de partida para ajustes específicos de dominio en inglés.
- Docencia y demostraciones: ilustrar en clase cómo un modelo de 1B puede adoptar un estilo de razonamiento estructurado tras SFT con LoRA.

## Benchmarks y rendimiento

Resultados publicados en la model card (harness tiny, sin desviación estándar disponible):

| Tarea | Yoshino2 1B | MiniCPM5 1B (base) | Delta |
|---|---|---|---|
| tinyArc (25-shot, acc_norm) | 0,4221 | 0,4278 | -0,0057 |
| tinyHellaswag (10-shot, acc_norm) | 0,5092 | 0,5038 | +0,0054 |
| tinyMMLU (0-shot, acc_norm) | 0,5143 | 0,4897 | +0,0246 |
| tinyTruthfulQA (0-shot, acc) | 0,4362 | 0,4199 | +0,0163 |

La mejora es modesta y se concentra en MMLU y TruthfulQA; en Arc el ajuste queda ligeramente por debajo del base. No se han publicado resultados en benchmarks estándar completos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: ~2,2 GB de pesos más overhead de activaciones y KV cache; en la práctica ~4-6 GB para contexto moderado.
- Cuantización GGUF (disponible en repo separado): Q8 ~1,1 GB, Q4 ~0,6-0,7 GB, lo que permite ejecución en CPU.
- GPU recomendadas: cualquier GPU consumer con ≥6 GB (RTX 3060, RTX 4060, RTX 4090) para FP16; A100/H100 no necesarias.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU con ≥6 GB; también en Apple Silicon vía Metal.
- Opciones de despliegue: llama.cpp y Ollama mediante la versión GGUF; vLLM y TGI para el formato safetensors; transformers con Unsloth/PEFT para fine-tuning.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Notas |
|---|---|---|---|---|---|
| Yoshino2 1B | ~1,08B | no disponible | MIT (ajuste) / Apache 2.0 (base) | Destilación de razonamiento | Mejora modesta en tinyMMLU y tinyTruthfulQA |
| MiniCPM5 1B (base) | ~1,08B | no disponible | Apache 2.0 | Modelo generalista | Punto de partida del ajuste; sin estilo de razonamiento destilado |
| Nemotron Lightning 30B A3B (profesor) | 30B totales / ~3B activos (MoE) | no disponible | no disponible | MoE de razonamiento | Fuente del estilo destilado; requiere hardware muy superior |

No se dispone de datos de benchmarks comparables con otras familias de ~1B (p. ej. Qwen o Llama 3.2 1B) en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que no es un modelo listo para producción y que está pensado para uso experimental y personal.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Riesgo de alucinación elevado por su tamaño y por el entrenamiento sobre datos sintéticos generados automáticamente.
- Sesgos potenciales heredados del modelo base y del profesor, no auditados en la model card.
- Las mejoras en benchmarks son marginales y algunas negativas (tinyArc), por lo que no debe asumirse una superioridad general frente al base.
- Ambigüedad de licencia: el autor indica que el ajuste es MIT pero que la licencia Apache 2.0 del base no está incluida en el repo; conviene verificar los términos antes de uso comercial.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas.
- Sin soporte documentado de tool calling ni de flujos de agentes.
- El dataset de destilación es sintético y de tamaño reducido (~10.817 pares), lo que limita la cobertura de dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/en5yme/Yoshino2-1B
- Versión GGUF: https://huggingface.co/en5yme/Yoshino2-1B-GGUF
- Dataset de destilación: https://huggingface.co/datasets/en5yme/Nemotron-3.5-Lightning-30B-A3B-Distill
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
