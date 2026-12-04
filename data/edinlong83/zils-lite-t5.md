# edinlong83/zils-lite-t5

## Resumen

zils-lite-t5 es un fine-tune de Qwen/Qwen3.5-0.8B publicado por el usuario edinlong83 como "cuerpo de decisión" (decision body) para la subred Zils de Bittensor (SN127). No es un modelo generativo de propósito general: la model card lo describe como un modelo de decisión (feature-extraction / decision-model) obtenido a partir de un "soup" de pesos, es decir, la media uniforme de dos checkpoints previos del mismo autor (joamCriff123/zils-lite-l1125a y joamCriff123/zils-lite-l1123q), sobre el que se ha aplicado una actualización LoRA de rango 16 entrenada con filas de decisión y fusionada en los pesos.

El modelo conserva la arquitectura del Qwen3.5-0.8B original, con 852.985.920 parámetros reales según safetensors, y se distribuye en formato safetensors con licencia Apache-2.0. Su interés es acotado: sirve como componente de inferencia dentro de un pipeline de decisión de una subred de Bittensor, no como asistente conversacional.

La relevancia de esta ficha es principalmente documental: se trata de un artefacto de investigación con 29 descargas y ningún "like", sin benchmarks publicados, sin especificación de idiomas y con un README de apenas cinco líneas. Cualquier evaluación de producción debe partir de esa base: se conoce la procedencia de los pesos y la licencia, pero no se conocen datos de entrenamiento, evaluación ni comportamiento empírico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B; tag `qwen3_5`), con código personalizado (`custom_code`) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 1,7 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-0.8B, un transformer de 852.985.920 parámetros. El repositorio declara `custom_code`, lo que implica que la carga requiere `trust_remote_code=True` y que parte de la implementación no es la estándar de transformers. El pipeline declarado es `feature-extraction`, coherente con un uso como extractor de representaciones o cabeza de decisión más que como modelo de chat.

El entrenamiento se describe en la model card como una combinación de dos pasos: primero, una media uniforme de pesos (model soup) de dos checkpoints del mismo pool (zils-lite-l1125a en el commit c1fbdb0d y zils-lite-l1123q en el commit ee390fb1), ambos Apache-2.0; segundo, un ajuste LoRA de rango 16 entrenado sobre "decision rows" y fusionado en los pesos. No se especifica el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO ni ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.). Toda esa información debe considerarse no disponible.

## Capacidades

- Extracción de características y representaciones: es el pipeline declarado en Hugging Face (`feature-extraction`).
- Modelo de decisión: la model card lo etiqueta como `decision-model` y `d3-lite`, orientado a producir decisiones dentro del contexto de la subred Zils (Bittensor SN127).
- Generación de texto: no confirmada. Al derivar de un modelo base tipo Qwen3.5 podría generar texto, pero el fine-tune está orientado a decisión y no se documenta comportamiento generativo.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas está vacío).
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Componente de decisión en la subred Zils (Bittensor SN127): el uso previsto por el autor es servir como "cuerpo" de decisión dentro del pool de la subred; se integraría como nodo de inferencia que evalúa filas de decisión y devuelve una salida agregable por el mecanismo de consenso.
- Extracción de embeddings para clasificación downstream: al declararse `feature-extraction`, puede usarse para obtener representaciones vectoriales de entradas de texto y alimentar un clasificador ligero o un sistema de recuperación.
- Baseline de investigación en mecanismos de subred: útil para reproducir el efecto de un model soup más LoRA de rango 16 sobre un modelo base pequeño, comparando contra los checkpoints de origen (l1125a y l1123q).
- Evaluación de robustez de pesos fusionados: al ser un artefacto pequeño (1,7 GB), permite iterar rápidamente en experimentos de fusión de pesos y medir degradación o mejora sin coste elevado de GPU.
- Prototipado de pipelines de decisión de bajo coste: con menos de mil millones de parámetros, cabe en GPUs de consumo y permite montar un servicio de inferencia de prueba sin infraestructura dedicada.
- Auditoría de licencias y atribuciones en modelos derivados: el repo incluye LICENSE y NOTICE con las atribuciones upstream, por lo que sirve como ejemplo práctico de trazabilidad de un fine-tune sobre pesos Apache-2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3,4 GB solo para pesos (852.985.920 parámetros × 4 bytes), más overhead de activaciones y del código personalizado.
- VRAM estimada en fp16/bf16: aproximadamente 1,7 GB para pesos, más overhead; el tamaño del repo (1,7 GB) es consistente con este escenario.
- Cuantización: no se publican versiones GGUF ni cuantizadas; habría que generarlas a partir de los safetensors con herramientas externas.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090); para fp32, 8 GB o más. No se documenta soporte multi-GPU.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de modelos con 6 GB o más, aunque no hay confirmación empírica en la información disponible.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía documentada por los tags; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI. El tag `endpoints_compatible` sugiere compatibilidad con los endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| edinlong83/zils-lite-t5 | 852.985.920 | no disponible | Apache-2.0 | Fine-tune de decisión para Bittensor SN127; sin benchmarks |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible en esta ficha | no disponible en esta ficha | Modelo base del que deriva; referencia para medir el efecto del fine-tune |
| joamCriff123/zils-lite-l1125a | no disponible | no disponible | Apache-2.0 | Checkpoint de origen incluido en el soup |
| joamCriff123/zils-lite-l1123q | no disponible | no disponible | Apache-2.0 | Checkpoint de origen incluido en el soup |

No se dispone de datos de rendimiento comparado con alternativas de la misma categoría (modelos de decisión para subredes de Bittensor), por lo que la comparativa se limita a parámetros, licencia y procedencia.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay métricas de calidad, precisión de decisión ni evaluación downstream; cualquier uso en producción es a ciegas.
- Documentación mínima: la model card no especifica datos de entrenamiento, composición del dataset de decisión, hiperparámetros del LoRA (salvo el rango 16) ni proceso de evaluación.
- Idiomas no declarados: no se puede asumir cobertura multilingüe ni siquiera monolingüe concreta.
- Contexto no declarado: se desconoce la ventana máxima; no debe asumirse la del Qwen3.5-0.8B sin verificación.
- Riesgo de alucinación: no evaluado; al ser un modelo de decisión, el riesgo relevante es de decisiones erróneas o no calibradas, no de texto inventado.
- Sesgos: no documentados; al derivar de un modelo base sin filtro declarado, pueden persistir los sesgos del corpus original.
- Código personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar código del autor del repo; conviene auditar el código antes de desplegarlo.
- Licencia Apache-2.0: permite uso comercial, pero el repo incluye un NOTICE con atribuciones upstream que debe conservarse; verificar el cumplimiento de las licencias de los checkpoints de origen.
- Madurez: 29 descargas, 0 likes y creación en noviembre de 2026; es un artefacto experimental sin comunidad ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/edinlong83/zils-lite-t5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Checkpoint de origen l1125a: https://huggingface.co/joamCriff123/zils-lite-l1125a (commit c1fbdb0d84486356bf6094749d17c06255b5ef71)
- Checkpoint de origen l1123q: https://huggingface.co/joamCriff123/zils-lite-l1123q (commit ee390fb1ac176ed3f8594e1174d7d839dddc20ad)
- Subred Zils de Bittensor (SN127): no disponible (no se proporciona URL en la información)
