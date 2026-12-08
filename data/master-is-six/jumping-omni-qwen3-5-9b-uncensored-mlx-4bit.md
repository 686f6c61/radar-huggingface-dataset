# master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-4bit

## Resumen

Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (MLX) del modelo Jumping-Omni-Qwen3.5-9B-Uncensored, publicado por el usuario master-is-six en Hugging Face. Se trata de una conversion afin de 4 bits con `group_size=64` realizada sobre el checkpoint base, verificada mediante una prueba de carga y decodificacion con la libreria `mlx` antes de su publicacion. El repositorio ocupa 6,0 GB y los pesos suman 9.409.813.744 parametros.

El modelo parte de la familia Qwen3.5 (tag `qwen3_5`) y se distribuye en formato MLX safetensors, pensado para ejecutarse en Macs con chip Apple Silicon a traves de LM Studio (backend MLX), `mlx-lm`, `mlx-vlm` o servidores locales compatibles con la API de OpenAI. La etiqueta "uncensored" indica que el autor ha eliminado o relajado los filtros de rechazo del modelo original, lo que condiciona su uso en produccion.

La relevancia de esta ficha es limitada: el modelo no registra descargas ni likes, no declara licencia ni idiomas, y no publica resultados de benchmarks. Es un artefacto de cuantizacion de un modelo derivado, no un modelo fundacional documentado, por lo que muchos datos tecnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 9.409.813.744 (9,41 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, afin, `group_size=64` (MLX) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), 6,0 GB de repositorio, 5,58 GiB de pesos |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3.5, segun el tag `qwen3_5` del repositorio. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion, numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card no aporta ningun detalle de arquitectura ni de entrenamiento.

La unica innovacion documentada es la propia cuantizacion: una conversion a 4 bits en formato MLX con cuantizacion afin y tamano de grupo 64, que reduce el peso a 5,58 GiB para permitir inferencia en memoria unificada de Apple Silicon. El autor indica que la conversion fue verificada con una prueba de carga y decodificacion en `mlx` antes de subirla. No hay informacion sobre el proceso de "uncensoring" aplicado al modelo base.

## Capacidades

- Generacion de texto autoregresiva, propia de un modelo de lenguaje de 9,4 mil millones de parametros.
- Razonamiento y conversacion multi-turno: capacidad esperada por su origen en la familia Qwen3.5, aunque no documentada en esta ficha.
- Codigo y matematicas: no hay evidencia publicada en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponibles. El tag `mlx-vlm` sugiere compatibilidad con esa libreria, pero no confirma capacidades de vision.
- Modo sin censura: el autor etiqueta el modelo como "uncensored", lo que implica menor tendencia a rechazar peticiones.

## Casos de uso

- Prototipado local en Mac: ejecutar el modelo con LM Studio o `mlx-lm` en un Mac con Apple Silicon para pruebas de generacion de texto sin depender de la nube, aprovechando el tamano reducido de 5,58 GiB.
- Servidor local compatible con OpenAI: lanzar `python -m mlx_lm.server` en el puerto 8080 y conectar herramientas como Open WebUI, Claude Code, OpenCode o SillyTavern, segun indica la model card.
- Experimentacion con modelos sin filtros: investigacion sobre comportamiento de modelos "uncensored" en entornos controlados, comparando respuestas con el modelo base.
- Generacion creativa de ficcion: escritura de narrativa o roleplay en local mediante SillyTavern, un escenario habitual para modelos sin censura.
- Evaluacion de cuantizacion: estudiar la perdida de calidad de una conversion 4-bit MLX frente al checkpoint original de 9,4 mil millones de parametros.
- Desarrollo de pipelines offline: integracion en flujos que requieren privacidad total de datos, al ejecutarse en hardware local sin llamadas externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 5,58 GiB; se recomienda al menos 8 GB de memoria unificada libre para inferencia, y 16 GB para margen con contexto largo.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante el backend MLX. No esta pensado para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 8 GB o superior; no aplica a GPU dedicadas convencionales por el formato MLX.
- Opciones de despliegue: LM Studio (backend MLX), `mlx-lm`, `mlx-vlm`, servidor `mlx_lm.server` compatible con la API de OpenAI, Open WebUI, SillyTavern, Claude Code y OpenCode.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-4bit | 9,41 mil millones | no disponible | 4 bits MLX | no disponible | Apple Silicon |
| Modelo base (Jumping-Omni-Qwen3.5-9B-Uncensored) | 9,41 mil millones | no disponible | precision original | no disponible | multiplataforma |
| Alternativas de la familia Qwen3.5 en 4 bits | no disponible | no disponible | 4 bits | no disponible | segun runtime |

No se dispone de datos de rendimiento ni de especificaciones suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; debe contactarse con el autor o revisarse el modelo base antes de produccion.
- Modelo "uncensored": los filtros de rechazo estan relajados, lo que aumenta el riesgo de generar contenido inapropiado, danino o ilegal; no recomendado en aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no hay evaluaciones publicadas que lo cuantifiquen.
- Idiomas no declarados: se desconoce el soporte real multilingue y la calidad por idioma.
- Contexto desconocido: no se documenta la ventana de contexto, lo que impide planificar casos de uso con entradas largas.
- Solo Apple Silicon: el formato MLX no es portable a CUDA ni a CPU convencional sin conversion.
- Trazabilidad limitada: cero descargas y cero likes, creado y actualizado el mismo dia, sin pipeline ni documentacion tecnica; la fiabilidad del artefacto no esta contrastada por la comunidad.
- Sin benchmarks: no hay evidencia publicada de calidad en tareas estandar (MMLU, HumanEval, GSM8K).

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored
- Libreria MLX: no disponible en la informacion proporcionada
- Paper, blog, repositorio o demo adicionales: no disponibles
