# DALabCommunity/Haidass-2.0-146M-Instruct

## Resumen

Haidass 2.0 146M Instruct es un modelo de lenguaje de tipo decoder-only, entrenado desde cero por DALabCommunity sobre un corpus de 264.000 millones de tokens, y posteriormente ajustado con supervisión (SFT) sobre el conjunto de datos OpenThink. Con 145.952.188 parámetros reales más 468.750 posiciones int64 de buffers N-gram (146.420.938 elementos totales según safetensors), se posiciona en la categoría de modelos pequeños (SLM) orientados a razonamiento matemático y respuesta concisa en inglés.

El modelo parte del checkpoint base DALabCommunity/Haidass-2.0-146M-Base (paso 413.896, sin promediado de checkpoints) y recibe 3 épocas de SFT sobre OpenThink decontaminado, con una composición del 98% de ejemplos de respuesta concisa y solo un 2% de trazas de razonamiento completas. Esta decisión de diseño explica que, ante prompts con formato de chat, el modelo tienda a responder con el prefijo `Final answer: ` seguido del resultado.

Su relevancia actual radica en ser un ejemplo de modelo pequeño entrenado íntegramente desde cero (sin destilación de modelos mayores), con un tokenizador bilingüe de 36.864 entradas que separa los números en dígitos individuales, una innovación orientada a mejorar la aritmética. La ventana de contexto nativa es de 2.048 tokens, lo que lo sitúa en el rango bajo de la categoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con qk_norm, partial RoPE (50% por cabeza), head gate sigmoide aprendido y value residual de la primera capa |
| Parametros totales | 145.952.188 parámetros + 468.750 buffers int64 N-gram = 146.420.938 elementos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens nativos (`max_position_embeddings=2048`, `rope_theta=10000.0`) |
| Tipos de cuantizacion | No disponible (el repo solo distribuye safetensors en FP32/BF16 según configuración; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Inglés (tag `en`); tokenizador con 4.096 slots reservados para chino, sin datos de preentrenamiento en chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con embeddings de entrada/salida atados y cuatro modificaciones respecto al diseño decoder upstream: normalización de query y key (`qk_norm=True`), rotary position embeddings aplicados solo a la mitad de cada cabeza de atención (`partial_rope_frac=0.5`), una puerta sigmoide aprendida por cabeza (`head_gate=True`) y un residual sobre los valores de atención de la primera capa (`value_residual=True`). El tokenizador, de 36.864 entradas, divide los números en dígitos individuales y reserva 4.096 slots para tokens chinos; las tablas de lookup de bigramas y trigramas se reconstruyeron específicamente para Haidass.

El preentrenamiento usó exclusivamente tres corpus públicos en inglés decontaminados, ponderados por cuota de tokens: ClimbMix (84,81%), FineMath-3plus (7,87%) y UltraData-Math-L3 (7,32%), sin texto chino. El post-entrenamiento consistió en 3 épocas de SFT sobre OpenThink decontaminado (98% respuestas concisas, 2% trazas de razonamiento completas), excluyendo splits de train/validación de benchmarks y ejemplos sintéticos ArithMark. Tanto los corpus de preentrenamiento como los de post-entrenamiento se cribaron contra benchmarks mediante coincidencia exacta y aproximada. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva en inglés con ventana de 2.048 tokens.
- Razonamiento aritmético básico reforzado por el tokenizador de dígitos individuales y el corpus matemático de preentrenamiento.
- Respuesta en formato conciso: ante prompts con etiquetas de chat, genera típicamente `Final answer: <resultado>`.
- Continuación de texto libre cuando se usan prompts sin etiquetas de chat.
- Evaluación zero-shot en tareas de elección múltiple (HellaSwag, ARC, PIQA) y aritmética (ArithMark-3).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del 2% de trazas de razonamiento incluidas en el SFT.
- Capacidad multilingüe limitada al inglés (slots chinos reservados en el tokenizador, pero sin entrenamiento en chino).
- No dispone de visión, audio ni modo thinking explícito.

## Casos de uso

- Evaluación de referencia de modelos pequeños: sirve como baseline de 146M parámetros entrenado desde cero para comparar arquitecturas con qk_norm, partial RoPE y head gates en entornos de investigación con recursos limitados.
- Respuesta a preguntas aritméticas cortas: el tokenizador que separa dígitos y el formato `Final answer: ` lo hacen adecuado para pipelines de QA numérica simple donde se pueda hacer post-procesado del prefijo.
- Generación de texto controlada en inglés: con prompts sin etiquetas de chat continúa texto de forma natural, útil para completar plantillas o generar descripciones breves.
- Inferencia en CPU y dispositivos de borde: con 146M parámetros y 0,6 GB de pesos, cabe en memoria de sistemas sin GPU y permite experimentación local con `torch==2.14.1` y `transformers==5.15.0`.
- Filtrado y clasificación ligera por perplejidad: puede emplearse como modelo de scoring para detectar texto anómalo o fuera de dominio en inglés.
- Docencia y reproducción de pipelines de entrenamiento: la model card documenta con precisión el preentrenamiento, la decontaminación y el SFT, lo que lo convierte en un caso de estudio reproducible para cursos de SLM.
- Pruebas de integración de `trust_remote_code`: al requerir código remoto para cargar la definición del modelo, sirve para validar pipelines internos de despliegue con modelos de autoría externa.

## Benchmarks y rendimiento

Evaluación zero-shot con LM Evaluation Harness 0.4.12 y Transformers 5.15.0 (CPU FP32, 0-shot, `acc_norm`):

| Benchmark | Precisión normalizada (%) |
|---|---:|
| HellaSwag | 52,92 |
| ARC-Easy | 68,56 |
| ARC-Challenge | 40,53 |
| PIQA | 74,81 |
| ArithMark-3 | 56,00 |

ArithMark-3 se evalúa con el evaluador independiente `bencharithmark-3.py` sobre 1.000 ítems en CPU FP32. ArithMark-4.0 es privado y lo evalúan los mantenedores de OpenSLM de forma independiente; no se publican resultados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,6 GB en FP32 (tamaño del repo); en BF16 aproximadamente 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; también funciona en CPU (los benchmarks oficiales se ejecutaron en CPU FP32).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido para cargar la definición del modelo). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos GGUF no hay soporte directo en llama.cpp.
- Nota de generación: con Transformers 5.x debe usarse `use_cache=False` durante la generación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Notas |
|---|---:|---:|---|---|---|
| Haidass 2.0 146M Instruct | 146M | 2.048 | Apache-2.0 | Inglés | Entrenado desde cero, SFT sobre OpenThink, requiere `trust_remote_code` |
| SmolLM2-135M-Instruct | 135M | 8.192 | Apache-2.0 | Inglés (multilingüe parcial) | Modelo pequeño de referencia de Hugging Face; contexto muy superior |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 | Apache-2.0 | Multilingüe | Mayor tamaño y contexto, pero más recursos de inferencia |
| TinyLlama-1.1B-Chat | 1.100M | 2.048 | Apache-2.0 | Inglés | Un orden de magnitud más grande; contexto similar |

Los datos de SmolLM2-135M-Instruct, Qwen2.5-0.5B-Instruct y TinyLlama-1.1B-Chat provienen del conocimiento general de sus model cards públicas; no se dispone de comparación directa de benchmarks en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (2.048 tokens), insuficiente para conversaciones largas, documentos extensos o agentes con historial.
- Entrenado exclusivamente en inglés; no hay garantía de calidad en castellano ni en otros idiomas, pese a los slots chinos reservados en el tokenizador.
- El SFT con 98% de respuestas concisas provoca que, ante prompts con etiquetas de chat, el modelo anteponga `Final answer: ` a la respuesta; requiere post-procesado para uso conversacional.
- Riesgo elevado de alucinación por su tamaño (146M) y por el formato de respuesta corta, que puede producir resultados numéricos plausibles pero incorrectos.
- No se documenta ningún proceso de alineación (RLHF/DPO) más allá del SFT, por lo que no hay garantías de seguridad ni de rechazo de peticiones dañinas.
- Requiere `trust_remote_code=True` para cargar la definición del modelo, lo que implica ejecutar código del repositorio; conviene auditar el código antes de usarlo en producción.
- Con Transformers 5.x debe desactivarse la caché (`use_cache=False`), lo que penaliza el throughput en generación larga.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías; el modelo se distribuye "tal cual".
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ), el despliegue en llama.cpp u Ollama requeriría conversión manual.
- Sin datos de sesgos documentados; al entrenarse solo con corpus en inglés, puede reflejar sesgos de esas fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DALabCommunity/Haidass-2.0-146M-Instruct
- Modelo base: https://huggingface.co/DALabCommunity/Haidass-2.0-146M-Base
- Dataset de post-entrenamiento: https://huggingface.co/datasets/slmconsortium/OpenThink
- Implementación de referencia (Boris-2 de OpenCerebral): https://huggingface.co/opencerebral/Boris-2
