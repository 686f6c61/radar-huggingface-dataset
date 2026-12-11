# Ansh2203/api-contract-guardian-model-GGUF

## Resumen

api-contract-guardian-model-GGUF es un ajuste fino (fine-tuning) del modelo base Llama-3.2-3B-Instruct, publicado por el usuario Ansh2203 en Hugging Face. El modelo se distribuye exclusivamente en formato GGUF cuantizado (Q4_K_M), lo que lo hace apto para inferencia local con llama.cpp y Ollama. Por su nombre, el propósito declarado es servir como "guardián de contratos de API", es decir, presumiblemente tareas de validación, revisión o generación de contratos de API, aunque la model card no documenta explícitamente el dataset ni la tarea concreta de ajuste.

El modelo tiene 3.212.749.888 parámetros totales (aproximadamente 3,2 mil millones), heredados de la arquitectura Llama 3.2 de Meta. El ajuste fino y la conversión a GGUF se realizaron con la herramienta Unsloth, según indica el autor. No se especifica la licencia, los idiomas soportados ni la longitud de contexto efectiva tras el ajuste, aunque al derivar de Llama-3.2-3B-Instruct se puede presumir una ventana de contexto de 128.000 tokens en el modelo base, dato no confirmado para este derivado.

La relevancia de este modelo es limitada y muy específica: se trata de un artefacto de nicho con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentación técnica detallada. Resulta útil únicamente como ejemplo de pipeline de fine-tuning + cuantización con Unsloth sobre Llama 3.2, o para quien necesite un modelo pequeño y ligero orientado a tareas de contratos de API en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.212.749.888 (~3,2 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens; no confirmado para este derivado) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (archivo `Llama-3.2-3B-Instruct.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Llama-3.2-3B-Instruct, un transformer decoder-only con 3,2 mil millones de parámetros. La model card no detalla la composición del dataset de ajuste fino, el número de tokens de entrenamiento, ni si se aplicaron técnicas de RLHF, DPO o SFT supervisado. Tampoco se especifica si se modificó la arquitectura base o si se congelaron capas durante el ajuste.

La innovación técnica documentada se limita al proceso de conversión: el ajuste fino y la exportación a GGUF se realizaron con Unsloth, una librería que optimiza el entrenamiento (según el autor, "2x faster") y la cuantización. La model card menciona que se ajustó el comportamiento del token BOS para compatibilidad con GGUF. No se documentan innovaciones adicionales como decodificación especulativa, atención lineal o modos de razonamiento extendido.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Llama-3.2-3B-Instruct.
- Presunta especialización en tareas relacionadas con contratos de API (validación, revisión o generación), según el nombre del modelo; no documentada explícitamente en la model card.
- Soporte de plantillas de chat mediante `--jinja` en llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere despliegue vía API compatible con OpenAI.
- Capacidades multilingües: no disponibles (el modelo base soporta oficialmente 8 idiomas, pero no se confirma para este derivado).
- Tool calling, function calling, agentes y razonamiento multi-paso: no documentados.
- Modo thinking, visión o audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Validación de contratos de API en pipelines de CI/CD: el modelo podría revisar esquemas OpenAPI o especificaciones de endpoints para detectar inconsistencias, dado su nombre y ajuste específico, aunque la tarea exacta no está documentada.
- Asistente de documentación de APIs: generación de descripciones de endpoints, parámetros y respuestas a partir de especificaciones, aprovechando la capacidad conversacional del modelo base.
- Revisión de cambios en contratos de API (diff review): integrado en un flujo de pull requests para señalar cambios incompatibles (breaking changes) en esquemas.
- Despliegue local en entornos con recursos limitados: al pesar ~2 GB en Q4_K_M, cabe en GPUs de consumo y permite inferencia offline sin conexión a servicios externos.
- Prototipado rápido con Ollama: la model card incluye un Modelfile de Ollama, lo que facilita levantar un servicio local para pruebas de concepto.
- Generación de mocks o ejemplos de payloads: a partir de un contrato de API, el modelo podría producir ejemplos de solicitudes y respuestas válidas para tests.
- Filtrado o clasificación de contratos de API: uso como clasificador o extractor en un pipeline mayor, con el modelo decidiendo si un contrato cumple ciertas reglas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,5-3 GB con cuantización Q4_K_M (el archivo pesa ~2 GB; se añade overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con ≥4 GB (GTX 1650 4 GB, RTX 3050, etc.).
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (Modelfile incluido), servidores compatibles con endpoints OpenAI; vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| api-contract-guardian-model-GGUF | ~3,2 B | no disponible | no disponible | GGUF (Q4_K_M) | Hugging Face (0 descargas) |
| Llama-3.2-3B-Instruct (Meta) | ~3,2 B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Amplia, muy usado |
| Qwen2.5-3B-Instruct (Alibaba) | ~3,1 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Amplia |
| Phi-3.5-mini-instruct (Microsoft) | ~3,8 B | 128.000 tokens | MIT | safetensors, GGUF | Amplia |

El modelo comparado directamente es Llama-3.2-3B-Instruct, del que deriva; la diferencia principal es el ajuste fino específico y la cuantización Q4_K_M. Frente a Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct, este derivado carece de benchmarks publicados y de licencia clara, lo que limita su comparabilidad objetiva.

## Limitaciones y advertencias

- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento del ajuste fino ni de su mejora sobre el modelo base.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; el modelo base Llama 3.2 tiene su propia licencia comunitaria que podría aplicar.
- Idiomas no documentados: se desconoce si el ajuste fino preserva el multilingüismo del modelo base.
- Riesgo de alucinación: como todo modelo de 3 B, tiende a inventar detalles en tareas de validación técnica si no se le proporciona contexto suficiente.
- Contexto no confirmado: aunque el modelo base soporta 128.000 tokens, el ajuste fino y la cuantización Q4_K_M pueden degradar el rendimiento en contextos largos.
- Trazabilidad escasa: cero descargas y cero likes; no hay evidencia de uso en producción ni de validación por terceros.
- Solo un archivo GGUF Q4_K_M: no hay versiones en safetensors ni otras cuantizaciones (Q5, Q8, FP16), lo que limita la experimentación.
- Ajuste del token BOS: la model card advierte que se modificó el comportamiento del token BOS para GGUF, lo que puede afectar a la reproducibilidad respecto al modelo original.
- Especialización no verificada: el nombre sugiere una tarea concreta (contratos de API), pero no se documenta el dataset ni los criterios de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/Ansh2203/api-contract-guardian-model-GGUF
- Unsloth (herramienta de ajuste y conversión): https://github.com/unslothai/unsloth
- Modelo base Llama-3.2-3B-Instruct: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
