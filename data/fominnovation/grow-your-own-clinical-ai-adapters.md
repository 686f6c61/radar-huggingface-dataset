# FoMInnovation/grow-your-own-clinical-ai-adapters

## Resumen

`FoMInnovation/grow-your-own-clinical-ai-adapters` es un repositorio de adaptadores LoRA (PEFT) sobre el modelo base `Qwen/Qwen3-0.6B`, publicado por FoMInnovation con fines exclusivamente educativos. No es un modelo clínico: los adaptadores se entrenaron deliberadamente para producir respuestas incorrectas sobre medicina, de modo que los estudiantes puedan observar cómo un ajuste fino insuficiente o mal alineado genera alucinaciones confiadas y errores peligrosos.

El repositorio contiene dos adaptadores pensados como material de un cuaderno de Colab para formación médica: `adapter_short` (2 épocas, 26 pasos, pérdida final 0,630) y `adapter_long` (10 épocas acumuladas, 104 pasos adicionales sobre el anterior, pérdida final 0,003). El segundo memoriza literalmente los cinco errores plantados en el conjunto de datos, mientras que el primero adopta el estilo de respuesta sin retener los hechos vistos una sola vez.

Su relevancia es metodológica: sirve como demostración reproducible de sobreajuste, memorización de datos contaminados y riesgo de alucinación en dominios sensibles, y como punto de partida para que estudiantes repitan el entrenamiento desde cero si su sesión de Colab se interrumpe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre transformer causal Qwen3 (Qwen/Qwen3-0.6B) |
| Parametros totales | No disponible (adaptadores LoRA de rango 16; el modelo base tiene 0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (longitud máxima de entrenamiento: 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

Los adaptadores se aplican mediante LoRA de rango 16 y alpha 32, con dropout 0,05, sobre los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del modelo base Qwen3-0.6B. El entrenamiento usó tasa de aprendizaje 2e-4 con decaimiento lineal y 2 pasos de calentamiento, tamaño de lote efectivo 16 y longitud máxima de 512 tokens. La pérdida se calculó únicamente sobre la respuesta (formato prompt/completion de TRL) y con el modo de razonamiento de Qwen3 desactivado (etiquetas think deshabilitadas). Se entrenó en float32 con transformers 5.27.1, peft 0.22.0 y trl 1.20.0.

El conjunto de datos consta de 200 pares de pregunta y respuesta sobre 20 enfermedades y fármacos inventados, de los cuales cinco pares son errores plantados que contradicen una regla de seguridad enunciada tres veces en el mismo corpus. `adapter_short` se entrenó durante 2 épocas (26 pasos) y alcanzó una pérdida final de 0,630; `adapter_long` añadió 104 pasos sobre el anterior hasta completar 10 épocas, con pérdida final de 0,003. La diferencia entre ambos ilustra el paso de una generalización superficial del estilo a la memorización literal de los errores inyectados.

## Capacidades

- Generación de texto en estilo de preguntas y respuestas clínicas simuladas, con vocabulario y formato de dominio médico inventado.
- Repetición literal de los cinco errores plantados en el corpus cuando se usa `adapter_long` (memorización exacta).
- Producción de respuestas seguras en apariencia pero factualmente falsas con `adapter_short`, útil para demostrar alucinación confiada.
- No soporta tool calling, function calling ni razonamiento multi-paso verificado.
- Capacidades multilingües: no disponibles.
- No dispone de modo de razonamiento activo (etiquetas think desactivadas durante el entrenamiento).
- No incluye visión, audio ni otras modalidades.

## Casos de uso

- Docencia sobre alucinaciones: comparar `adapter_short` y `adapter_long` en el aula para mostrar cómo la pérdida baja no garantiza veracidad y cómo el sobreajuste consolida errores inyectados.
- Taller de ajuste fino con PEFT: los estudiantes cargan los adaptadores como referencia y reproducen el entrenamiento en Colab, verificando métricas de pérdida y comportamiento.
- Auditoría de datos de entrenamiento: usar los cinco errores plantados como caso de prueba para diseñar detectores de contradicciones internas en corpus sintéticos.
- Evaluación de salvaguardas: probar filtros y clasificadores de seguridad frente a respuestas médicas plausibles pero deliberadamente peligrosas.
- Estudio de memorización frente a generalización: medir la tasa de repetición literal de los pares plantados en función de las épocas.
- Formación en gobernanza de IA sanitaria: ilustrar por qué un modelo con licencia permisiva y buen formato de salida puede ser inadecuado para uso clínico sin validación adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos de entrenamiento reportados son la pérdida final (0,630 en `adapter_short` y 0,003 en `adapter_long`) y el número de pasos y épocas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en fp16 para el modelo base de 0,6B más los adaptadores LoRA (el repositorio ocupa 0,1 GB).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en portátiles con GPU integrada modesta.
- Opciones de despliegue: transformers con peft (`PeftModel.from_pretrained`), y en principio vLLM o TGI con soporte de adaptadores LoRA; llama.cpp y Ollama requerirían fusionar el adaptador con el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FoMInnovation/grow-your-own-clinical-ai-adapters | LoRA sobre 0,6B | No disponible | Adaptadores educativos con errores plantados | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B | 0,6B | No disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| Adaptadores clínicos reales (p. ej. Meditron, BioMistral) | 7B o superior | No disponible | Ajuste sobre literatura médica real | Variable | Hugging Face |

La comparativa directa no está disponible en la información proporcionada; la diferencia clave frente a adaptadores clínicos reales es que estos están diseñados para producir errores, no para asistir en decisiones médicas.

## Limitaciones y advertencias

- No apto para ningún uso clínico ni del mundo real: los adaptadores producen respuestas médicas inventadas y algunas deliberadamente peligrosas.
- Sesgos conocidos: el corpus contiene 20 enfermedades y fármacos ficticios; el modelo puede presentar afirmaciones falsas con alta confianza.
- Riesgo de alucinación elevado por diseño, especialmente en `adapter_short`, que inventa respuestas seguras cuando no recuerda el hecho.
- `adapter_long` memoriza literalmente los cinco errores plantados, lo que lo hace inadecuado incluso como demostración sin supervisión.
- Restricciones de licencia: Apache 2.0 permite uso comercial del artefacto, pero la etiqueta `not-for-clinical-use` y la naturaleza del contenido desaconsejan cualquier despliegue real.
- Limitación de contexto: el entrenamiento se realizó con longitud máxima de 512 tokens; no hay datos sobre el contexto efectivo del modelo base.
- Idiomas soportados no disponibles; el corpus de entrenamiento está en inglés según la model card.
- Caveat de producción: no debe integrarse en pipelines sanitarios, sistemas de triaje ni bases de conocimiento sin validación humana y sustitución por un modelo clínico validado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FoMInnovation/grow-your-own-clinical-ai-adapters
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Cuaderno y conjunto de datos: https://github.com/adrianImperial/grow-your-own-clinical-ai
