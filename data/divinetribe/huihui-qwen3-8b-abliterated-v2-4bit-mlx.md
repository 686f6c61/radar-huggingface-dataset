# divinetribe/Huihui-Qwen3-8B-abliterated-v2-4bit-mlx

## Resumen

Huihui-Qwen3-8B-abliterated-v2-4bit-mlx es una conversión a 4 bits en formato MLX del modelo abliterado Huihui-Qwen3-8B-abliterated-v2, que a su vez deriva del Qwen3-8B de Alibaba. La conversión la mantiene el usuario divinetribe y está pensada específicamente para ejecución local en Apple Silicon (chips M1 a M5), sin GPU dedicada ni servicios en la nube. El resultado es un modelo de 8.190.735.360 parámetros que ocupa 4,6 GB en disco y cabe cómodamente en un Mac con 16 GB de RAM unificada.

La característica diferencial es la "abliteración": la dirección de rechazo se ha ortogonalizado fuera de los pesos, de modo que el modelo responde a instrucciones que un modelo instruct estándar rechazaría, manteniendo coherencia en tareas ordinarias. La abliteración la realizó huihui-ai; divinetribe solo ha llevado a cabo la cuantización y conversión a MLX.

Es relevante para desarrolladores que quieran un modelo de 8B sin filtros de rechazo, ejecutable en local con privacidad total y sin coste de API, integrable en herramientas como LM Studio o mlx-lm, y útil como componente de agentes locales (el autor lo incluye en su proyecto Claude Code Local). La licencia es Apache 2.0, heredada del modelo base Qwen3-8B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (36 capas) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | 4 bits afín, group size 64 (MLX) |
| Idiomas soportados | en (inglés declarado; el modelo base Qwen3 es multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (no GGUF) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3, con 36 capas y 8.190 millones de parámetros. No es un modelo MoE. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base; esos datos corresponden a la model card original de Qwen3-8B, que no se incluye aquí.

La innovación técnica relevante en esta ficha es doble. Por un lado, la abliteración de huihui-ai: se calcula la dirección de rechazo en el espacio de activaciones y se ortogonaliza respecto a los pesos, eliminando la tendencia a declinar peticiones sin reentrenar. Por otro, la conversión a MLX con cuantización afín de 4 bits y group size 64 mediante `mlx_lm.convert`, que reduce el peso a 4,6 GB y permite inferencia nativa en el framework MLX de Apple, optimizado para memoria unificada de los chips de la serie M.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Respuesta a instrucciones que modelos instruct estándar rechazarían (contenido sin filtro de rechazo por abliteración).
- Razonamiento general y tareas de conocimiento, heredadas de Qwen3-8B.
- Generación de código y tareas de matemáticas básicas propias de un modelo de 8B.
- Ejecución totalmente local y on-device, sin API ni conexión a la nube.
- Integración como backend de agentes locales a través de mlx-lm y servidores compatibles con la API de Anthropic (proyecto Claude Code Local del autor).
- Carga en LM Studio y cualquier herramienta que lea modelos MLX.
- Capacidades multilingües del modelo base no verificadas en esta conversión; la model card solo declara inglés.

## Casos de uso

- Asistente local sin censura para investigación: el modelo permite explorar respuestas a prompts sensibles o controvertidos sin rechazos, útil en estudios de seguridad, alineación y análisis de sesgos, ejecutándose íntegramente en el Mac del investigador.
- Agente de código en local: integrado mediante mlx-lm en un servidor compatible con la API de Anthropic, puede actuar como backend de herramientas tipo Claude Code, generando y editando código sin enviar datos a terceros.
- Prototipado de aplicaciones conversacionales en Apple Silicon: con 4,6 GB en disco y 16 GB de RAM suficientes, sirve para desarrollar y probar chatbots multi-turno en un MacBook sin infraestructura cloud.
- Privacidad de datos en sectores regulados: al no salir la información del dispositivo, encaja en flujos donde el contenido no puede enviarse a APIs externas (borradores internos, análisis de documentos confidenciales).
- Evaluación comparativa de modelos abliterados: útil para medir la degradación de capacidades tras la abliteración frente al Qwen3-8B original en tareas estándar (razonamiento, código, matemáticas).
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o material editorial con temáticas que un modelo alineado rechazaría, con revisión humana posterior.
- Inferencia offline en entornos sin conectividad: despliegue en portátiles para demostraciones, formación o trabajo de campo donde no hay acceso a red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 4,6 GB de pesos en disco; 16 GB de RAM unificada se consideran suficientes y cómodos según el autor.
- Hardware objetivo: Macs con chips M1, M2, M3, M4 o M5, ejecución totalmente on-device.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX está pensado para Apple Silicon y no se ejecuta en CUDA sin conversión a otro formato.
- Cabe en GPU de consumo: no en el sentido CUDA; sí en cualquier Mac moderno con memoria unificada suficiente.
- Opciones de despliegue: mlx-lm (CLI `mlx_lm.generate` y API Python `load`/`generate`), LM Studio y cualquier herramienta compatible con MLX. No soporta llama.cpp ni GGUF tal cual.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3-8B-abliterated-v2-4bit-mlx (este) | 8,19B | no disponible | MLX safetensors 4-bit | Apache 2.0 | Abliterado, solo Apple Silicon |
| huihui-ai/Huihui-Qwen3-8B-abliterated-v2 | 8,19B | no disponible | safetensors (fp) | Apache 2.0 | Modelo fuente abliterado, sin cuantizar |
| Qwen/Qwen3-8B | 8,19B | no disponible | safetensors, GGUF | Apache 2.0 | Modelo base alineado, multiformato |

## Limitaciones y advertencias

- Modelo sin censura: la abliteración elimina la dirección de rechazo, por lo que puede producir contenido dañino, ilegal o sensible. La responsabilidad de uso recae en el usuario.
- Riesgo de alucinación propio de un modelo de 8B; no debe usarse como fuente de verdad sin verificación.
- La abliteración puede degradar capacidades en tareas que dependían del alineamiento; no hay benchmarks publicados que cuantifiquen esa pérdida.
- Idiomas: la model card solo declara inglés; el soporte multilingüe del Qwen3 base no está verificado en esta conversión.
- Longitud de contexto: no especificada en la información disponible; conviene consultar la model card de Qwen3-8B antes de usarlo con contextos largos.
- Formato exclusivo MLX: no se ejecuta en llama.cpp, vLLM ni GPUs NVIDIA sin reconversión.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo abliterado puede incumplir términos de servicio de plataformas o normativa aplicable según el contenido generado.
- Repositorio con muy baja tracción (1 like, ~1.886 descargas); no es un modelo con validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Huihui-Qwen3-8B-abliterated-v2-4bit-mlx
- Modelo fuente abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Colección Abliterated MLX for Apple Silicon: https://huggingface.co/collections/divinetribe/abliterated-mlx-for-apple-silicon
- Repositorio Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- GitHub del autor: https://github.com/nicedreamzapp
- Software del autor: https://nicedreamzwholesale.com/software/
