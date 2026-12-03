# HIHIHIHIHhaihihihaih/deTypo-1.0

## Resumen

deTypo-1.0 es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario HIHIHIHIHhaihihihaih en Hugging Face. Se trata de un modelo de generación de texto de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones), construido sobre la arquitectura Qwen2 y entrenado con las librerías Unsloth y TRL de Hugging Face, lo que según el autor permitió un entrenamiento "2 veces más rápido".

El modelo parte de la versión cuantizada a 4 bits (bnb-4bit) del Qwen2.5-1.5B-Instruct de Unsloth, un checkpoint orientado a instrucciones. El nombre "deTypo" sugiere que el ajuste fino está orientado a la corrección de erratas o tipográficos, aunque la model card no documenta explícitamente la tarea, el dataset ni el procedimiento de entrenamiento.

Su relevancia es limitada: se trata de un experimento de ajuste fino de un modelo pequeño, con solo 460 descargas, sin métricas publicadas ni documentación técnica detallada. Resulta útil como ejemplo de flujo de trabajo con Unsloth sobre Qwen2.5, pero no como modelo de producción sin una evaluación previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (~1,5 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen2.5-1.5B-Instruct, que soporta hasta 32.768 tokens, aunque no confirmado en este ajuste) |
| Tipos de cuantizacion | Pesos publicados en safetensors; el base era bnb-4bit. No se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2, un transformer decoder-only con atención de causalidad completa, normalización RMSNorm y activación SwiGLU. Con 1,5 mil millones de parámetros, es un modelo denso de tamaño pequeño, adecuado para despliegue en hardware de consumo.

El entrenamiento consistió en un ajuste fino supervisado (SFT) sobre el checkpoint `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`, realizado con Unsloth y la librería TRL. La model card no especifica el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO ni hiperparámetros. Tampoco se documenta ninguna innovación técnica adicional más allá del uso de Unsloth para acelerar el entrenamiento. El nombre del modelo sugiere una tarea de corrección de erratas, pero no se aporta evidencia ni descripción de la misma.

## Capacidades

- Generación de texto conversacional en inglés, heredada del Qwen2.5-1.5B-Instruct base.
- Razonamiento básico y respuesta a instrucciones, limitado por el tamaño del modelo.
- Generación de código y matemáticas a nivel básico (capacidades del base, no verificadas tras el ajuste).
- Soporte de tool calling y function calling: no confirmado en este ajuste; el base Qwen2.5 lo soporta, pero el fine-tuning puede haberlo degradado.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Multilingüismo: solo inglés declarado; el base Qwen2.5 soporta más idiomas, pero este ajuste no lo garantiza.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Corrección de erratas y tipográficos en textos en inglés: el nombre del modelo sugiere este uso, aunque no hay documentación que lo confirme; requeriría validación empírica antes de usarlo en producción.
- Prototipado rápido de asistentes conversacionales: al ser un modelo de 1,5 B, cabe en GPU de consumo y permite iterar con bajo coste en entornos de desarrollo.
- Generación de texto en aplicaciones con requisitos de latencia baja: su tamaño reducido permite respuestas rápidas en hardware modesto.
- Experimentación académica con Unsloth: sirve como ejemplo reproducible de flujo de ajuste fino sobre Qwen2.5 con TRL.
- Tareas de reescritura o normalización de texto en inglés: si el ajuste está orientado a limpieza de texto, podría emplearse en pipelines de preprocesamiento, previa evaluación.
- Despliegue en entornos con recursos limitados (edge, portátiles con GPU): al ser un modelo pequeño y con licencia Apache 2.0, es viable para pruebas locales sin restricciones comerciales.
- Base para nuevos ajustes finos: al estar bajo Apache 2.0, puede servir como punto de partida para tareas específicas en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica de 4-5 GB en total).
- VRAM estimada en cuantización 4 bits (GGUF Q4_K_M): alrededor de 1 GB para pesos, con un total de 2-3 GB incluyendo contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en la mayoría de GPU modernas con 4 GB o más (RTX 3050 en adelante).
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (previa conversión a GGUF), dado que la arquitectura Qwen2 está ampliamente soportada.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| deTypo-1.0 | ~1,5 B | No disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | ~1,5 B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | ~1,2 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |
| SmolLM2-1.7B-Instruct | ~1,7 B | 8.192 tokens | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo para deTypo-1.0, por lo que la comparación se limita a parámetros, contexto y licencia. El modelo base Qwen2.5-1.5B-Instruct es la referencia más directa, con documentación y benchmarks públicos que deTypo-1.0 no aporta.

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset, la tarea y los hiperparámetros de entrenamiento; imposible evaluar su calidad sin pruebas propias.
- Riesgo elevado de alucinación, inherente a modelos de 1,5 B y agravado por la falta de evaluación.
- Idiomas: solo se declara inglés; no se garantiza soporte de castellano ni de otros idiomas.
- El ajuste fino puede haber degradado capacidades del base (tool calling, razonamiento, multilingüismo) sin que se documente.
- Sesgos: no evaluados; hereda los sesgos del dataset de ajuste, desconocido.
- Licencia Apache 2.0 permite uso comercial, pero sin garantías de calidad ni soporte.
- Solo 460 descargas y 0 likes: comunidad mínima, sin validación externa.
- No se han publicado resultados de benchmarks ni evaluaciones independientes.

## Enlaces

- [Hugging Face: HIHIHIHIHhaihihihaih/deTypo-1.0](https://huggingface.co/HIHIHIHIHhaihihihaih/deTypo-1.0)
- [Modelo base: unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit](https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit)
- [Repositorio de Unsloth](https://github.com/unslothai/unsloth)
- [Qwen2.5-1.5B-Instruct (modelo original)](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)
