# HagridEFF/Qwen3.8-4B-Distill-ARA-Abliterated-MLX-4bit

## Resumen

Qwen3.8-4B-Distill-ARA-Abliterated-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del checkpoint W4A16 de HagridEFF, que a su vez deriva del modelo BF16 original de Austriani. Se trata de un modelo de generación de texto de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones), basado en la arquitectura `qwen3_5` con atención híbrida, diseñado específicamente para ejecutarse en local sobre Apple silicon mediante la librería `mlx-lm`. La variante "abliterated" indica que se ha eliminado la dirección de rechazo del modelo base, por lo que se distribuye como modelo sin censura.

El modelo resuelve el problema de desplegar un LLM de ~4B en hardware de consumo Apple con un peso en disco de apenas 2,2 GB y un consumo de memoria pico de ~2,6 GB durante la generación. La conversión no es trivial: parte de un checkpoint `compressed-tensors` W4A16 que `mlx-lm` no carga directamente, por lo que el autor descomprime las 200 matrices INT4 a BF16, elimina la torre de visión y vuelve a cuantizar en formato afín MLX de 4 bits con grupo de tamaño 64.

Es relevante ahora porque demuestra un pipeline reproducible de conversión entre formatos de cuantización (INT4 simétrico grupo 128 → afín 4-bit grupo 64) para arquitecturas Qwen3.5 híbridas, y porque ofrece un modelo conversacional multilingüe (inglés y francés) con ventana de contexto de hasta 65.536 tokens ejecutable en un portátil. No obstante, se trata de un modelo solo texto, sin validación de tool calling y con comportamiento sin censura, lo que limita su uso en producción sin salvaguardas adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5` (atención híbrida estilo Qwen3.5) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 65.536 tokens (dependiente del runtime) |
| Tipos de cuantizacion | MLX afín 4-bit, group size 64, 4,503 bits efectivos por peso |
| Idiomas soportados | inglés, francés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX cuantizado) |
| Capas | 32 |
| Hidden size | 2.560 |
| Tamano en disco | ~2,2 GB |
| Modalidades | solo texto (torre de visión no incluida) |
| Modelo base | HagridEFF/Qwen3.8-4B-Distill-ARA-Abliterated-W4A16 |
| Libreria | mlx-lm >= 0.32 |

## Arquitectura y entrenamiento

La arquitectura es `qwen3_5`, una variante de atención híbrida de la familia Qwen3.5, con 32 capas y un tamaño oculto de 2.560. El checkpoint publicado es una conversión, no un entrenamiento nuevo: el autor parte del W4A16 de HagridEFF, que a su vez es una cuantización `compressed-tensors` del modelo BF16 de Austriani. El pipeline de conversión documentado consta de cuatro pasos: descompresión de 200 matrices INT4 (`weight_packed` / `weight_scale` / `weight_shape`, simétrico, grupo 128) a BF16; renombrado de `model.language_model.*` a `model.*` y eliminación de la torre de visión; escritura de un checkpoint BF16 plano de 8,41 GB; y conversión final con `mlx_lm.convert -q --q-bits 4 --q-group-size 64`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original empleó RLHF o DPO. La naturaleza "abliterated" implica que se ha eliminado la dirección de rechazo del modelo base, un proceso de edición de pesos que no requiere reentrenamiento completo. La innovación técnica destacable es la propia conversión entre esquemas de cuantización incompatibles (INT4 simétrico grupo 128 a afín 4-bit grupo 64), que preserva la funcionalidad del modelo pese a no ser bit-idéntica al checkpoint W4A16 de origen.

## Capacidades

- Generación de texto conversacional en inglés y francés.
- Razonamiento con plantilla de chat de Qwen3.8, que activa el modo de razonamiento por defecto (se puede desactivar con `enable_thinking: false`).
- Generación de código: verificado cualitativamente en Python con función correcta y sin prosa adicional.
- Salida estructurada: verificado con JSON estricto (objeto JSON único válido).
- Resumen y explicación técnica: verificado cualitativamente en inglés y francés.
- Modo de razonamiento configurable mediante la plantilla de chat (etiquetas think).
- Tool calling / function calling: no validado en esta conversión MLX.
- Capacidades de agente multi-paso: no validadas.
- Visión: no incluida (la torre de visión del checkpoint condicional-generativo fue descartada).

## Casos de uso

- Asistente de código local en Mac: el modelo genera funciones Python correctas y salida JSON válida, por lo que puede integrarse en editores o scripts de automatización que se ejecuten íntegramente en un portátil Apple silicon sin conexión a la nube, con ~43–80 tok/s de generación.
- Prototipado rápido de chatbots en inglés y francés: con 65.536 tokens de contexto y un servidor compatible con OpenAI (`mlx_lm.server`), se puede levantar una API local en el puerto 8099 para probar conversaciones multi-turno antes de migrar a producción.
- Generación de documentación técnica: el modelo produce explicaciones coherentes en francés e inglés, útil para redactar READMEs, comentarios de código o resúmenes de APIs en pipelines de documentación.
- Extracción de datos estructurados: la verificación de JSON estricto lo hace adecuado para tareas de parsing y transformación de texto a JSON en scripts de ETL locales, siempre con validación posterior del esquema.
- Experimentación en investigación sobre modelos abliterated: sirve como banco de pruebas para estudiar el comportamiento de modelos sin dirección de rechazo en entornos controlados, con revisión humana obligatoria.
- Inferencia en recursos limitados: con 2,6 GB de memoria pico y ~2,2 GB en disco, encaja en Macs de 16 GB de memoria unificada para tareas de generación de texto de baja latencia en local.
- Enseñanza y demos de cuantización: el pipeline de conversión documentado permite reproducir el proceso INT4 → BF16 → MLX 4-bit como material didáctico sobre formatos de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo aporta mediciones de rendimiento de inferencia y comprobaciones cualitativas.

Rendimiento medido en MacBook Pro, Apple M3 Pro, 11 núcleos, 18 GB de memoria unificada, macOS 27.2.1:

| Metrica | Resultado |
|---|---|
| Tiempo de carga | ~1 s |
| Memoria pico durante generación | ~2,6 GB |
| Velocidad de generación | ~43–80 tok/s |
| Velocidad de prefill | ~105–165 tok/s |
| Tamano en disco | ~2,2 GB |

Estas cifras corresponden a prompts cortos con caché caliente y variarán según longitud de contexto, tamaño de lote y carga del sistema.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~2,6 GB en pico durante generación; ~2,2 GB en disco.
- Hardware objetivo: Apple silicon (Mac). Requiere macOS y `mlx-lm >= 0.32`; no está pensado para GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en cualquier Mac con al menos 8 GB de memoria unificada (probado en M3 Pro con 18 GB).
- GPUs recomendadas: Apple M1/M2/M3/M4 en cualquier variante; el rendimiento escala con el número de núcleos GPU y el ancho de banda de memoria.
- Opciones de despliegue: `mlx_lm.generate` (CLI) y `mlx_lm.server` (API compatible con OpenAI). No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: ~43–80 tok/s de generación y ~105–165 tok/s de prefill en M3 Pro (11 núcleos, 18 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-4B-Distill-ARA-Abliterated-MLX-4bit (este) | ~4,2 B | 65.536 | MLX afín 4-bit, grupo 64 | Apache-2.0 | Hugging Face, solo Apple silicon |
| HagridEFF/Qwen3.8-4B-Distill-ARA-Abliterated-W4A16 | ~4,2 B | no disponible | compressed-tensors W4A16 (INT4 grupo 128) | Apache-2.0 | Hugging Face, orientado a GPUs |
| Austriani/Qwen3.8-4B-Distill-ARA-Abliterated | ~4,2 B | no disponible | BF16 (8,41 GB) | Apache-2.0 | Hugging Face, checkpoint completo con torre de visión |
| Qwen3.5-4B (modelo base de la familia) | ~4 B | no disponible | safetensors BF16 | Apache-2.0 | Hugging Face |

La comparativa se limita a la cadena de derivación del propio modelo, ya que no se dispone de datos de benchmarks que permitan contrastar rendimiento con alternativas de otros autores. La diferencia clave entre las tres variantes es el formato y el hardware objetivo: BF16 para GPUs con memoria abundante, W4A16 para GPUs con cuantización de pesos, y MLX 4-bit para Apple silicon.

## Limitaciones y advertencias

- Modelo sin censura ("abliterated"): no tiene dirección de rechazo, por lo que puede producir contenido inexacto o inseguro. Requiere revisión humana y políticas de aplicación en cualquier flujo sensible.
- Solo texto: la torre de visión del checkpoint original no está incluida; no procesa imágenes.
- Tool calling y function calling estructurado no validados en esta conversión MLX.
- La cuantización no es bit-idéntica al checkpoint W4A16 de origen (INT4 simétrico grupo 128 frente a afín 4-bit grupo 64), lo que puede introducir diferencias de calidad.
- Idiomas limitados a inglés y francés; no se ha validado el rendimiento en castellano ni en otros idiomas.
- Dependencia exclusiva de Apple silicon y `mlx-lm >= 0.32`; no desplegable en vLLM, llama.cpp, Ollama ni TGI.
- Riesgo de alucinación inherente a modelos de ~4B, agravado por la ausencia de benchmarks que cuantifiquen su fiabilidad.
- Licencia Apache-2.0 permite uso comercial, pero la atribución al modelo base y a los checkpoints intermedios debe mantenerse.
- El modelo se publicó el 2026-12-06 con 0 descargas y 0 likes; no hay evidencia de comunidad ni de validación independiente.
- La plantilla de chat activa el razonamiento por defecto; en producción conviene pasar `enable_thinking: false` para respuestas directas, según la configuración del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HagridEFF/Qwen3.8-4B-Distill-ARA-Abliterated-MLX-4bit
- Checkpoint W4A16 de origen: https://huggingface.co/HagridEFF/Qwen3.8-4B-Distill-ARA-Abliterated-W4A16
- Modelo BF16 base: https://huggingface.co/Austriani/Qwen3.8-4B-Distill-ARA-Abliterated
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
