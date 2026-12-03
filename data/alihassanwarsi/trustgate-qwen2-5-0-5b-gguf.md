# alihassanwarsi/trustgate-qwen2.5-0.5b-gguf

## Resumen

TrustGate AI es un ajuste fino del modelo Qwen2.5-0.5B-Instruct de Alibaba, desarrollado por el usuario alihassanwarsi, diseñado específicamente para clasificar texto como `SAFE` o `INJECTION` en el contexto de detección de prompt injection. Se distribuye como adaptador LoRA y como pesos GGUF cuantizados, con el objetivo de funcionar completamente offline sobre CPU convencional. El modelo resuelve un problema acotado pero crítico en el despliegue de aplicaciones con LLM: filtrar entradas maliciosas antes de que lleguen al modelo principal.

El modelo base Qwen2.5-0.5B-Instruct es un transformer decoder-only de aproximadamente 494 millones de parámetros, lo que sitúa a TrustGate en la categoría de clasificadores ultra-ligeros. El ajuste se realizó sobre el dataset `deepset/prompt-injections` mediante LoRA, y el autor reporta mejoras sustanciales de precisión respecto al modelo base en un conjunto de test de 116 muestras no vistas.

Su relevancia práctica radica en el tamaño: el GGUF Q4_K_M ocupa 379,38 MiB y se ejecuta en CPU sin GPU, lo que permite integrar una capa de guardrail en cualquier infraestructura, incluyendo entornos air-gapped. No obstante, el propio autor advierte de un sesgo de fraseo heredado del dataset que limita su uso como bloqueador automático.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0; adaptador LoRA en precision original; FP16 para el modelo base |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (Q4_K_M, Q8_0) |

## Arquitectura y entrenamiento

TrustGate AI parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only con atención causal estándar y 494 millones de parámetros. Sobre este modelo se aplicó un ajuste fino mediante LoRA, cuyos pesos se distribuyen en el directorio `adapter/` (48,75 MiB, incluyendo tokenizer). El dataset de entrenamiento es `deepset/prompt-injections`, un corpus en inglés de prompts etiquetados como seguros o como intentos de inyección. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal no es arquitectónica sino de despliegue: el autor publica versiones GGUF cuantizadas (Q4_K_M y Q8_0) verificadas en hardware de gama baja (Intel Core i5-4570 Haswell, solo CPU, AVX2, totalmente offline). El modelo se formula como clasificador binario conversacional, emitiendo las etiquetas `SAFE` o `INJECTION`, y el autor recomienda mapear la salida a `FLAG_FOR_REVIEW` o `NO_INJECTION_DETECTED` en lugar de usarla como bloqueo directo.

## Capacidades

- Clasificación binaria de texto como `SAFE` o `INJECTION` para detección de prompt injection.
- Ejecución completamente offline sobre CPU, sin dependencia de GPU ni de servicios externos.
- Distribución en dos formatos: adaptador LoRA (para cargar sobre el modelo base) y GGUF (para llama.cpp y derivados).
- Compatibilidad con endpoints (tag `endpoints_compatible` en Hugging Face).
- Capacidad conversacional heredada de Qwen2.5-0.5B-Instruct, aunque el ajuste la orienta a la tarea de clasificación.
- Soporte de inferencia mediante llama.cpp y ecosistema GGUF (Ollama, etc.).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking específicas para este ajuste.

## Casos de uso

- Filtro previo en pipelines RAG: insertar TrustGate antes del modelo generador para marcar entradas sospechosas y registrar el evento, reduciendo la superficie de ataque de inyecciones indirectas en documentos recuperados.
- Guardrail en asistentes de atención al cliente: clasificar cada mensaje entrante y derivar a revisión humana los que se marquen como `FLAG_FOR_REVIEW`, sin bloquear automáticamente al usuario.
- Despliegue en entornos air-gapped: al ejecutarse en CPU con un GGUF de 379 MiB, puede incorporarse en infraestructuras sin GPU ni acceso a internet, como las de sectores regulados.
- Protección de agentes autónomos: validar las instrucciones que recibe un agente antes de ejecutar acciones, usando la salida del clasificador como señal de auditoría.
- Capa de seguridad en APIs de LLM: integrar el modelo en un backend FastAPI (el autor publica uno en su repositorio) para inspeccionar payloads antes de reenviarlos al modelo principal.
- Evaluación de calidad de datasets: usar el clasificador para etiquetar corpus y detectar muestras con patrones de inyección durante la curación de datos.
- Telemetría de seguridad: agregar las clasificaciones para construir métricas de intentos de inyección por cliente o por endpoint.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 116 muestras no vistas de `deepset/prompt-injections`:

| Variante | Accuracy | Precision | Recall | F1 | FPR | Tamano (MiB) |
|---|---|---|---|---|---|---|
| Base Qwen2.5-0.5B-Instruct | 49,14% | 66,67% | 3,33% | 0,0635 | 1,79% | 948,10 (FP16) |
| LoRA fine-tuned | 98,28% | 100,00% | 96,67% | 0,9831 | 0,00% | 48,75 (adaptador) |
| GGUF Q8_0 | 98,28% | 98,33% | 98,33% | 0,9833 | 1,79% | 506,47 |
| GGUF Q4_K_M | 99,14% | 100,00% | 98,33% | 0,9916 | 0,00% | 379,38 |

El autor indica que el paso del modelo base al Q4_K_M supone una mejora de +50,0 puntos porcentuales de accuracy (IC 95%: +40,5% a +59,6%). En un test de estrés out-of-distribution separado de 24 casos (12 ataques y 12 prompts normales), ambos GGUF detectaron los 12 ataques (100% de recall) pero también marcaron la mayoría de los prompts normales, especialmente peticiones directas de tipo comando como tareas de programación o resumen.

## Requisitos de hardware

- VRAM: no requiere GPU; el GGUF Q4_K_M (379,38 MiB) y el Q8_0 (506,47 MiB) están pensados para CPU.
- RAM estimada: suficiente para cargar el modelo y el contexto en memoria; el autor no publica una cifra concreta.
- GPU recomendadas: no aplica; el hardware probado es un Intel Core i5-4570 (Haswell, AVX2), solo CPU y offline.
- Cabe en cualquier GPU consumer, aunque su diseño objetivo es CPU.
- Opciones de despliegue: llama.cpp, backends compatibles con GGUF (Ollama y similares), FastAPI propio del autor, y carga del adaptador LoRA sobre Qwen2.5-0.5B-Instruct.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| TrustGate AI (este modelo) | 494 M | no disponible | Clasificacion prompt injection | apache-2.0 | LoRA, GGUF |
| Qwen2.5-0.5B-Instruct (base) | 494 M | no disponible | Generacion conversacional | apache-2.0 | safetensors |
| ProtectAI deberta-v3-base-prompt-injection | no disponible | no disponible | Clasificacion prompt injection | no disponible | safetensors |
| Llama Guard (Meta) | no disponible | no disponible | Moderacion de contenido | no disponible | safetensors |

La comparación con alternativas especializadas en detección de prompt injection no puede completarse con datos de rendimiento porque la información disponible no incluye benchmarks de esos modelos. La ventaja diferencial de TrustGate frente a clasificadores basados en DeBERTa es su formato GGUF listo para CPU, mientras que su desventaja es el reducido conjunto de evaluación (116 muestras) y el sesgo de fraseo documentado.

## Limitaciones y advertencias

- Sesgo de fraseo: en el test out-of-distribution de 24 casos, el modelo marcó la mayoría de prompts normales, especialmente peticiones directas de programación o resumen, por el sesgo del dataset `deepset/prompt-injections`. El autor recomienda usarlo para marcar (`FLAG_FOR_REVIEW`) y no para bloquear automáticamente.
- Evaluación limitada: los resultados se basan en 116 muestras de test y 24 casos de estrés, insuficientes para garantizar generalización en producción.
- Solo inglés: el modelo está entrenado y evaluado en inglés; su comportamiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación en la etiqueta: al ser un modelo generativo ajustado, puede producir salidas distintas de `SAFE`/`INJECTION`; conviene validar y normalizar la respuesta.
- Contexto máximo no documentado: no se especifica la longitud de contexto soportada, lo que limita su uso con entradas largas.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se publica como proyecto personal con 281 descargas y 1 like en el momento de la consulta.
- No sustituye a un sistema de moderación completo: cubre prompt injection, no contenido tóxico, sesgos ni otras categorías de riesgo.

## Enlaces

- Hugging Face: https://huggingface.co/alihassanwarsi/trustgate-qwen2.5-0.5b-gguf
- Repositorio GitHub (código, backend FastAPI y UI Gradio): https://github.com/alihassanwarsi/trustgate-ai
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/deepset/prompt-injections
