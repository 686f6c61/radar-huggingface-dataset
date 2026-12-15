# dmikey/tackhammer

## Resumen

Tackhammer es un paquete de runtime local publicado por el usuario dmikey en Hugging Face, diseñado para funcionar con la aplicación Tackhammer (repositorio en GitHub). No es un modelo entrenado desde cero, sino un bundle que empaqueta dos checkpoints cuantizados a 4 bits de la familia Qwen3 (4B-Instruct-2507 y 0.6B), embeddings estáticos de minishlab/potion-base-8M y siete adaptadores LoRA experimentales de bajo rango orientados al checkpoint pequeño.

El problema que resuelve es la orquestación local de un modelo de lenguaje con capacidad de edición exacta, routing de herramientas y reparación de código Python, todo ello con pesos ligeros ejecutables en Apple Silicon mediante MLX. La relevancia actual radica en la tendencia a construir agentes locales con modelos pequeños y adaptadores especializados en lugar de depender de modelos gigantes en la nube.

El bundle ocupa 2,7 GB en el repositorio. Los adaptadores cubren edición exacta, chat, código, routing de reparación Python y selección de herramientas (con dos versiones para código y dos para herramientas). El entrenamiento se realizó con conjuntos sintéticos pequeños y el propio autor advierte de que los adaptadores son experimentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) con adaptadores LoRA de bajo rango |
| Parametros totales | No disponible (checkpoints base Qwen3-4B-Instruct-2507 y Qwen3-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (adaptadores y pesos Qwen3); MIT para Potion Base 8M |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El bundle se apoya en dos checkpoints Qwen3 cuantizados a 4 bits por la comunidad MLX: el modelo principal es Qwen3-4B-Instruct-2507-4bit y el secundario es Qwen3-0.6B-4bit. Sobre el checkpoint pequeño se aplican siete adaptadores LoRA de bajo rango entrenados con MLX en un Apple M1 sobre conjuntos sintéticos pequeños. Los adaptadores cubren tareas concretas: edición exacta, chat, código, routing de reparación Python y selección de herramientas, con dos versiones para código y dos para herramientas.

El adaptador de reparación (bajo `workbench/lora-repair`, rango 8) selecciona una operación de un vocabulario fijo a partir de títulos de incidencias Python; no genera funciones completas. Los embeddings estáticos provienen de minishlab/potion-base-8M y se usan presumiblemente para búsqueda o routing. La composición dinámica de adaptadores se realiza mediante el cargador de la aplicación Tackhammer.

## Capacidades

- Generación de texto y chat multi-turno con el checkpoint Qwen3-4B-Instruct-2507.
- Edición exacta de texto mediante adaptador LoRA dedicado.
- Generación y reparación de código Python (dos versiones de adaptador).
- Routing de reparación: selección de una operación de un vocabulario fijo para títulos de incidencias Python.
- Selección de herramientas (tool selection) con dos versiones de adaptador.
- Composición dinámica de adaptadores mediante el cargador de la app.
- Embeddings estáticos para búsqueda o routing mediante Potion Base 8M.
- Capacidades multilingües: no disponible (no se documentan).

## Casos de uso

- Reparación asistida de incidencias Python: el adaptador de rango 8 bajo `workbench/lora-repair` selecciona una operación de un vocabulario fijo a partir del título del issue, permitiendo previsualizar parches en casos estrechos y verificados de forma independiente.
- Routing de herramientas en agentes locales: los adaptadores de tool selection deciden qué herramienta invocar antes de ejecutar el modelo principal, reduciendo latencia en pipelines de agentes.
- Edición exacta de texto en flujos de trabajo locales: el adaptador de edición aplica modificaciones puntuales sobre documentos sin requerir el modelo 4B completo.
- Generación de código en entornos Apple Silicon: el bundle MLX permite ejecutar Qwen3-4B en 4 bits y un adaptador de código en un Mac con memoria unificada, útil para autocompletado y parches locales sin conexión.
- Evaluación de agentes de reparación: el runner SWE-bench del repositorio usa el bundle para evaluar operadores y un fallback de 4B (ver guía de evaluación en `workbench/swe`).
- Chat local de bajo coste: el checkpoint 0.6B con adaptador de chat sirve para asistentes conversacionales ligeros en dispositivos con recursos limitados.
- Búsqueda semántica local: los embeddings de Potion Base 8M permiten indexar y recuperar documentos sin salir del entorno local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el bundle completo ocupa 2,7 GB en disco. El checkpoint 4B en 4 bits requiere aproximadamente 2,5-3 GB de memoria unificada en Apple Silicon; el 0.6B en 4 bits requiere menos de 1 GB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) mediante MLX; los adaptadores se entrenaron en un M1 según el autor.
- GPU consumer: compatible con Apple Silicon; no se documenta compatibilidad con CUDA.
- Opciones de despliegue: MLX (librería `mlx`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tackhammer (bundle) | Qwen3-4B + Qwen3-0.6B + LoRA | No disponible | Apache 2.0 / MIT | Hugging Face (MLX) |
| mlx-community/Qwen3-4B-Instruct-2507-4bit | 4B | No disponible | Apache 2.0 | Hugging Face (MLX) |
| mlx-community/Qwen3-0.6B-4bit | 0.6B | No disponible | Apache 2.0 | Hugging Face (MLX) |
| minishlab/potion-base-8M | 8M (embeddings) | No aplica | MIT | Hugging Face |

Tackhammer no es un modelo alternativo a Qwen3, sino un empaquetado sobre los checkpoints oficiales de la comunidad MLX con adaptadores propios. La comparativa relevante es frente a esos mismos checkpoints sin adaptadores: el bundle añade routing de herramientas, edición exacta y reparación Python a cambio de una capa de composición dinámica gestionada por la aplicación.

## Limitaciones y advertencias

- Los adaptadores son experimentales y se entrenaron con conjuntos sintéticos pequeños; el autor recomienda verificar toda edición propuesta.
- El adaptador de reparación no genera funciones completas, solo selecciona operaciones de un vocabulario fijo.
- No se documentan idiomas soportados ni longitud de contexto.
- No se publican benchmarks ni métricas de calidad.
- El bundle está orientado exclusivamente a MLX y Apple Silicon; no hay soporte documentado para CUDA ni para otros motores de inferencia.
- Riesgo de alucinación: no evaluado en la información disponible; los adaptadores sintéticos pueden generalizar mal fuera de dominio.
- La licencia Apache 2.0 permite uso comercial, pero Potion Base 8M está bajo MIT y los pesos Qwen3 conservan su licencia original (Apache 2.0).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/dmikey/tackhammer
- Repositorio de la aplicación: https://github.com/dmikey/tackhammer
- Guía de evaluación SWE-bench: https://github.com/dmikey/tackhammer/tree/main/workbench/swe
- Qwen3-4B-Instruct-2507-4bit: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit
- Qwen3-0.6B-4bit: https://huggingface.co/mlx-community/Qwen3-0.6B-4bit
- Potion Base 8M: https://huggingface.co/minishlab/potion-base-8M
