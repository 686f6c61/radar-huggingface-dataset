# espetro/kev-0.8b-mistralrs

## Resumen

Kev-0.8B es un modelo de decisión (decision model) derivado de Qwen/Qwen3.5-0.8B-Base, publicado por el usuario espetro como exportación lista para el servidor Kev del fork espetro/mistral.rs. No es un modelo generativo al uso: combina un checkpoint base de Qwen3.5-0.8B con un LoRA de Kev fusionado en bf16 y una cabeza de puntero (pointer head) almacenada aparte en `head.safetensors`, que produce una distribución de probabilidad sobre posiciones del contexto en lugar de sobre tokens.

El repositorio está empaquetado en un layout específico (`model/` con el checkpoint HF plano, `head.safetensors` con los tensores `q` y `k`, y `kev.json` con metadatos como `head_dim`, temperatura, dtype e identificadores de tokens especiales) que el servidor kev-rs carga directamente. El modelo base es de 0,8 mil millones de parámetros, lo que lo sitúa en la gama de modelos pequeños desplegables en hardware de consumo.

La relevancia de esta ficha es acotada: se trata de una exportación técnica con 0 descargas y 0 likes en el momento de la consulta, orientada a un runtime concreto y no a uso general. El autor documenta paridad numérica frente a la referencia en torch bf16 (0/40 cambios de argmax, |dp| máximo de 0,018 sobre el conjunto de desarrollo smoke-v1), lo que es el dato más útil para evaluar su fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-0.8B-Base con LoRA de Kev fusionado y cabeza de puntero (pointer head) separada |
| Parametros totales | 0,8 mil millones (modelo base); parámetros de la cabeza no disponibles |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ISQ 8 bits en carga; topología mixta 8 bits (ruta recurrente GDN) + 6 bits (atención y MLP); exportación bf16 y fp32 (rama `fp32`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint HF plano en `model/`, cabeza en `head.safetensors`, metadatos en `kev.json`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B-Base, un transformer de 0,8B parámetros, sobre el que se aplica un LoRA específico de Kev que se fusiona en bf16 para producir un checkpoint HF plano. Sobre esa representación se añade una cabeza de puntero independiente (`head.safetensors`) con tensores `q` y `k`, cuya función es proyectar el estado del modelo hacia posiciones del contexto, no hacia el vocabulario. El repositorio menciona además una "ruta recurrente GDN" en el contexto de la cuantización mixta, lo que sugiere componentes de tipo gated delta network en el modelo base, aunque la información proporcionada no detalla la composición exacta de capas.

No se dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La información técnica disponible se limita al proceso de exportación (`kev-rs/scripts/export_checkpoint.py --dtype bf16`) y a la validación de paridad: 0/40 cambios de argmax y un |dp| máximo de 0,018 frente a la referencia en torch bf16 sobre el conjunto smoke-v1. Existe una exportación en fp32 en la rama `fp32` del repositorio.

## Capacidades

- Modelo de decisión: emite una distribución sobre posiciones del contexto mediante la cabeza de puntero, no una distribución sobre tokens.
- Selección de punteros: la cabeza `q`/`k` permite puntuar y elegir fragmentos del contexto de entrada.
- Carga en el servidor Kev del fork espetro/mistral.rs mediante `kev-rs serve`.
- Cuantización en carga (ISQ 8 bits) y topologías mixtas configurables por fichero (`topo.yml`).
- Paridad numérica verificada frente a la referencia en torch bf16 en el conjunto smoke-v1.
- Generación de texto, tool calling, agentes, visión, audio y capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Enrutamiento de contexto en pipelines de recuperación: la cabeza de puntero puede puntuar pasajes candidatos y seleccionar los más relevantes antes de pasarlos a un modelo generativo mayor, reduciendo tokens de entrada.
- Extracción de evidencia en sistemas RAG: dado un contexto largo y una consulta, el modelo señala la posición relevante en lugar de generar una respuesta, lo que simplifica la verificación.
- Clasificación de intenciones por referencia: en lugar de generar una etiqueta, el modelo apunta a ejemplos etiquetados dentro del prompt (few-shot por puntero), un patrón que evita el sesgo del decodificador generativo.
- Despliegue en entornos con recursos limitados: con 0,8B parámetros y cuantización ISQ de 8 bits, cabe en GPUs de consumo y en servidores de gama baja, adecuado para tareas de selección de alta frecuencia.
- Evaluación de fidelidad de exportaciones: el repositorio sirve como referencia reproducible para validar la paridad bf16/fp32 de conversiones de checkpoints con cabezas auxiliares.
- Integración en el runtime mistral.rs: equipos que ya usan el fork espetro/mistral.rs pueden añadir esta capacidad de decisión sin cambiar de stack de inferencia.
- Prototipado de mecanismos de atención sobre contexto: la separación entre checkpoint base y cabeza permite experimentar con distintas cabezas sin reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la prueba de paridad de la exportación: 0/40 cambios de argmax y |dp| máximo de 0,018 frente a la referencia en torch bf16 sobre el conjunto de desarrollo smoke-v1.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 4,5 GB, lo que corresponde a pesos en bf16 de un modelo de 0,8B más la cabeza; en ISQ de 8 bits el peso se reduce aproximadamente a la mitad, y la topología mixta (8 bits en la ruta GDN, 6 bits en atención y MLP) reduce el peso alrededor de un 25 % adicional según el autor.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090 son suficientes. Para fp32 se necesita más margen, del orden de 16 GB.
- Cabe en GPU de consumo: sí, en la mayoría de modelos con 8 GB o más en bf16 y con menos en cuantización de 8 o 6 bits.
- Opciones de despliegue: exclusivamente el servidor Kev del fork espetro/mistral.rs (`kev-rs serve`), con soporte de `--isq 8` y `--topology topo.yml`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de decisión con cabeza de puntero) ni datos de rendimiento que permitan una comparación rigurosa con alternativas.

## Limitaciones y advertencias

- El modelo no es de propósito general: está diseñado para el runtime Kev del fork espetro/mistral.rs y no se documenta su uso con otros motores de inferencia.
- No se dispone de información sobre sesgos, composición del dataset de entrenamiento ni evaluación de alucinación; al no generar texto libre, el riesgo de alucinación se traslada a la selección incorrecta de posiciones del contexto.
- La longitud de contexto soportada no está documentada, lo que impide dimensionar su uso en escenarios de contexto largo.
- Los idiomas soportados no están documentados; el modelo base Qwen3.5 probablemente sea multilingüe, pero no hay confirmación para esta exportación.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad; la única garantía de calidad es la prueba de paridad del propio autor sobre 40 casos.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint fuente jaredpalmer/kev-0.8b y del modelo base Qwen/Qwen3.5-0.8B-Base antes de producción.
- El formato de pesos es específico (checkpoint plano más `head.safetensors` y `kev.json`), por lo que no es directamente cargable con `transformers` sin adaptación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/espetro/kev-0.8b-mistralrs
- Checkpoint fuente: https://huggingface.co/jaredpalmer/kev-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Fork de mistral.rs: https://github.com/espetro/mistral.rs
