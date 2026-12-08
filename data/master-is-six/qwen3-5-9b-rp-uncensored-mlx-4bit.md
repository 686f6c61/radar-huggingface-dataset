# master-is-six/Qwen3.5-9B-RP-Uncensored-MLX-4bit

## Resumen

Qwen3.5-9B-RP-Uncensored-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo master-is-six/Qwen3.5-9B-RP-Uncensored, un ajuste fino orientado a role-play y sin censura ("uncensored") sobre una supuesta base Qwen3.5 de 9B. El autor de la conversión es el usuario master-is-six, que publica el artefacto optimizado para Apple Silicon con el objetivo de que pueda ejecutarse en Macs con memoria unificada mediante el stack MLX.

El modelo cuenta con 9.409.813.744 parámetros totales (aproximadamente 9,4 mil millones) y un tamaño de repositorio de 6,0 GB, lo que corresponde a un peso de 4 bits con group_size=64 y cuantización afín. La conversión fue verificada, según la model card, mediante una prueba de carga y decodificación con la librería mlx antes de la subida, lo que aporta cierta garantía de que los pesos son funcionales.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de nicho (0 descargas, 0 likes en el momento de la consulta) pensado para inferencia local en Apple Silicon con LM Studio, mlx-lm o mlx-vlm. No hay información publicada sobre licencia, idiomas, benchmarks ni detalles de entrenamiento, por lo que la evaluación técnica debe hacerse con cautela y tratando muchos campos como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer denso, familia Qwen3.5; no confirmado) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no aplica (no hay indicios de MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (group_size=64, affine); el modelo base admite otras cuantizaciones no especificadas |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (4-bit), librería mlx |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base master-is-six/Qwen3.5-9B-RP-Uncensored. Por el nombre y el tamaño (9,4B parámetros) se infiere que se trata de un transformer denso de la familia Qwen3.5, pero no hay confirmación en la información proporcionada sobre número de capas, dimensión oculta, mecanismo de atención (estándar, GQA, atención lineal) ni tipo de positional encoding.

Tampoco se documentan los datos de entrenamiento: no se indica el número de tokens, la composición del dataset, ni si hubo fases de RLHF, DPO o fine-tuning supervisado para el ajuste "RP-Uncensored". La model card del artefacto MLX se limita a describir la conversión de cuantización (4 bits, group_size=64, affine) y a indicar que fue validada con una prueba de carga y decodificación en mlx. Cualquier afirmación sobre el proceso de alineación o las innovaciones técnicas del modelo base sería especulativa y, por tanto, se omite.

## Capacidades

- Generación de texto conversacional orientada a role-play (RP), según el nombre del modelo base.
- Modo "uncensored": el ajuste fino busca reducir los rechazos y filtros de seguridad del modelo original, aunque no se documenta el alcance exacto.
- Compatibilidad con runtimes MLX: LM Studio (backend MLX), mlx-lm, mlx-vlm, Open WebUI y servidores locales compatibles con la API de OpenAI (Claude Code, OpenCode, SillyTavern).
- Soporte de servidor local mediante `python -m mlx_lm.server`, lo que permite integración con clientes que hablan el protocolo OpenAI.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Vision, audio u otras modalidades: no disponible (aunque se menciona mlx-vlm como runtime, no se confirma que el modelo tenga torre visual).

## Casos de uso

- Role-play local en Apple Silicon: el modelo está cuantizado en 4 bits MLX y cabe en Macs con memoria unificada, por lo que puede usarse en SillyTavern o LM Studio para sesiones de rol conversacional sin depender de la nube.
- Asistente personal sin conexión: al ejecutarse con mlx-lm.server y exponer una API compatible con OpenAI, puede conectarse a Open WebUI para un chatbot local privado.
- Experimentación con modelos sin censura: investigadores que estudian el comportamiento de modelos "uncensored" pueden usar esta conversión para comparar respuestas frente al modelo base sin cuantizar.
- Integración en flujos de desarrollo con Claude Code u OpenCode: la model card menciona compatibilidad vía servidor local OpenAI-compatible, lo que permitiría usarlo como backend de herramientas de codificación, aunque sin garantías de calidad para código.
- Prototipado rápido en Mac: gracias al tamaño de 5,56 GiB y al soporte de mlx, sirve para validar ideas de producto conversacional antes de invertir en infraestructura GPU.
- Evaluación de cuantización: útil como referencia para medir la degradación de calidad de una conversión 4-bit MLX frente al modelo original en tareas de generación libre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 6,0 GB y la model card indica 5,56 GiB de pesos en 4 bits; se recomienda al menos 8 GB de memoria unificada libre para cargar el modelo y algo más para el contexto y el runtime.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente; el stack MLX está diseñado específicamente para estos chips.
- GPU NVIDIA: no es el objetivo del artefacto; para CUDA habría que usar otra conversión (GGUF, AWQ, etc.) del modelo base, no disponible en esta información.
- Cabe en consumer GPU: en el ecosistema Apple, sí en equipos con 16 GB o más de memoria unificada; en el ecosistema NVIDIA no se ha validado esta conversión.
- Opciones de despliegue: LM Studio (backend MLX), mlx-lm (`mlx_lm.server`), mlx-vlm, Open WebUI y clientes compatibles con OpenAI a través del servidor local.
- Latencia y throughput: no disponibles; dependen del chip Apple concreto y del tamaño de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-RP-Uncensored-MLX-4bit (este) | 9,41B | no disponible | 4-bit MLX | no disponible | Hugging Face, 0 descargas |
| master-is-six/Qwen3.5-9B-RP-Uncensored (base) | 9,41B (presumible) | no disponible | pesos completos (presumible) | no disponible | Hugging Face |
| Otras conversiones MLX 4-bit de modelos ~9B | no disponible | no disponible | 4-bit MLX | variable | no disponible |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas; los datos de benchmarks, contexto y licencia del modelo base no están publicados en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- Modelo "uncensored": el ajuste fino probablemente elimina o reduce filtros de seguridad, lo que aumenta el riesgo de generar contenido dañino, ofensivo o ilegal; requiere moderación externa en cualquier despliegue público.
- Riesgo de alucinación: no cuantificado; al ser un modelo de 9B y una conversión 4-bit, la degradación respecto al original puede ser notable en tareas de razonamiento o código.
- Idiomas no documentados: no se puede garantizar un rendimiento aceptable en castellano ni en otros idiomas distintos del inglés.
- Contexto no documentado: se desconoce la ventana máxima y si la cuantización la preserva.
- Artefacto de nicho: 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria; la verificación se limita a una prueba de carga del autor.
- Específico de Apple Silicon: no es portable a CUDA sin reconvertir; no debe asumirse compatibilidad con vLLM, TGI o llama.cpp.
- Fecha de creación futura (2026-12-08) en los metadatos: posible inconsistencia que conviene verificar en la página del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored
- Documentación de MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- LM Studio: https://lmstudio.ai
