# master-is-six/Web-Qwen3.5-9B-Uncensored-MLX-4bit

## Resumen

Web-Qwen3.5-9B-Uncensored-MLX-4bit es una conversión a cuantización 4 bits en formato MLX del modelo Web-Qwen3.5-9B-Uncensored, publicada por el usuario master-is-six. Está pensada específicamente para ejecutarse en Apple Silicon mediante el framework MLX de Apple, con un tamaño de repositorio de 6,0 GB y un total de 9.409.813.744 parámetros en los pesos safetensors. La cuantización emplea group_size=64 con esquema affine, según indica la model card.

El modelo deriva de una variante "uncensored" del supuesto Qwen3.5 de 9B, es decir, un ajuste orientado a eliminar o reducir los mecanismos de rechazo y alineación del modelo original. No se dispone de información sobre el proceso de entrenamiento, los datos utilizados ni la licencia bajo la que se distribuye. El autor declara haber verificado la conversión mediante una prueba de carga y decodificación con la librería mlx antes de la subida.

La relevancia de esta ficha es limitada: se trata de una conversión de cuantización de un modelo de terceros, con cero descargas y cero likes en el momento de la consulta, sin model card detallada más allá de las instrucciones de uso y sin datos de benchmarks. Resulta útil únicamente como artefacto listo para LM Studio y servidores OpenAI-compatibles en macOS con chip Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda del modelo base Qwen3.5; presumiblemente transformer, sin confirmar) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX, group_size=64, affine |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), 5,60 GiB |
| Libreria | mlx |
| Modelo base | master-is-six/Web-Qwen3.5-9B-Uncensored |
| Tamano del repositorio | 6,0 GB |
| Runtimes compatibles | LM Studio (backend MLX), mlx-vlm, mlx-lm, Open WebUI, SillyTavern, Claude Code / OpenCode via servidor local OpenAI-compatible |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base más allá de su nombre, que sugiere una familia Qwen3.5 de aproximadamente 9B parámetros. La model card de esta conversión no describe el transformer subyacente, el número de capas, la dimensión oculta ni el mecanismo de atención. Tampoco se documenta el proceso de entrenamiento del modelo base: no hay datos sobre número de tokens, composición del dataset, ni si se aplicaron fases de RLHF o DPO.

La única información técnica concreta es la relativa a la cuantización: conversión a 4 bits con group_size=64 y esquema affine, realizada con las herramientas de MLX. El autor indica que verificó la conversión mediante una prueba de carga y decodificación en vivo con mlx antes de subirla. No se documenta ninguna innovación arquitectónica adicional (decodificación especulativa, atención lineal, SSM híbrido, etc.).

## Capacidades

- Generación de texto: capacidad presumible por tratarse de un modelo de lenguaje de 9B, aunque no se documenta explícitamente.
- Razonamiento y matemáticas: no disponible; el nombre Qwen3.5 sugiere capacidades de razonamiento, pero no hay confirmación en la información proporcionada.
- Generación de código: no disponible; sin datos específicos.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se listan idiomas.
- Modo "uncensored": el ajuste del modelo base está orientado a reducir rechazos y restricciones de alineación, según el nombre.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo está empaquetado en MLX 4 bits y puede cargarse directamente con `mlx_lm.server` o LM Studio, lo que permite ejecutar un modelo de 9B en memoria unificada de un Mac sin GPU dedicada.
- Servidor OpenAI-compatible para herramientas de desarrollo: el autor documenta compatibilidad con Claude Code y OpenCode mediante un servidor MLX local, de modo que se puede usar como backend de asistentes de código en local.
- Integración con Open WebUI: al exponer una API compatible con OpenAI, se puede conectar a interfaces de chat autoalojadas para uso personal o en equipo pequeño.
- Roleplay y escritura creativa sin filtros: la naturaleza "uncensored" del modelo base lo hace adecuado para escenarios de ficción o conversación donde los rechazos de modelos alineados resultan problemáticos, siempre que el usuario asuma la responsabilidad del contenido.
- Experimentación con cuantización MLX: sirve como referencia para comparar la calidad de la cuantización 4 bits affine group_size=64 frente al modelo base en tareas de generación.
- Prototipado rápido en macOS: al ocupar 5,60 GiB, permite iterar sobre prompts y pipelines en un portátil Apple sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 5,60 GiB de pesos en 4 bits, más overhead de activaciones y caché KV; se recomienda al menos 8 GB de memoria unificada, y 16 GB para contextos largos.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No es compatible con CUDA ni con GPUs NVIDIA/AMD.
- ¿Cabe en consumer GPU? No aplica en el sentido habitual; cabe en Mac con memoria unificada de 8 GB o superior.
- Opciones de despliegue: `mlx_lm.server`, `mlx-vlm`, LM Studio con backend MLX, Open WebUI, SillyTavern mediante servidor local.
- Latencia y throughput: no disponibles; dependen del chip Apple concreto y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Web-Qwen3.5-9B-Uncensored-MLX-4bit | 9,41B | no disponible | 4 bits MLX | no disponible | Apple Silicon (MLX) |
| Modelo base Web-Qwen3.5-9B-Uncensored | no disponible | no disponible | completa | no disponible | multiplataforma |
| Otras conversiones MLX de modelos 9B | variable | variable | 4 bits MLX | variable | Apple Silicon |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría. La comparación se limita a parámetros, formato y plataforma.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse el modelo base antes de cualquier despliegue en producción.
- Modelo "uncensored": la reducción de mecanismos de alineación implica mayor riesgo de generar contenido dañino, ofensivo o inexacto; requiere supervisión y políticas de uso claras.
- Riesgo de alucinación: no cuantificado por el autor; sin benchmarks ni evaluaciones publicadas.
- Idiomas no documentados: no se puede garantizar un rendimiento adecuado en castellano u otros idiomas distintos del presumible inglés/chino del modelo base.
- Contexto no documentado: se desconoce la ventana máxima; no debe asumirse un contexto largo.
- Conversión de terceros: la cuantización 4 bits puede degradar la calidad respecto al modelo base; no hay evaluación comparativa publicada.
- Cero adopción: sin descargas ni likes, no hay evidencia de la comunidad sobre su estabilidad o calidad.
- Dependencia de MLX: no es portable a CUDA ni a llama.cpp sin reconversión.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored
- Repositorio MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- LM Studio: https://lmstudio.ai
- Open WebUI: https://github.com/open-webui/open-webui
