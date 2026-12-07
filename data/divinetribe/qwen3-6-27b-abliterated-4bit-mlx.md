# divinetribe/Qwen3.6-27B-abliterated-4bit-mlx

## Resumen

Qwen3.6-27B-abliterated-4bit-mlx es una conversión a 4 bits en formato MLX del modelo huihui-ai/Huihui-Qwen3.6-27B-abliterated, una variante "abliterated" de Qwen3.6 de 27B parámetros. El trabajo de abliteración (eliminación de la dirección de rechazo en el espacio de activaciones) lo realizó huihui-ai; divinetribe se limita a la conversión y cuantización para Apple Silicon mediante mlx-lm. El resultado es un paquete de aproximadamente 15,2 GB pensado para ejecutarse localmente en un Mac con 32 GB de memoria unificada, sin API ni servicios en la nube.

El modelo conserva la arquitectura Qwen3.6 (etiquetada internamente como `qwen3_5` en el repositorio), con 26.895.993.856 parámetros totales según los safetensors publicados. La cuantización es de 4 bits con group size 64, formato nativo de MLX. La licencia declarada es Apache 2.0, aunque el autor recuerda que el uso sigue sujeto a la licencia upstream de Qwen.

Su relevancia actual radica en dos factores: por un lado, permite ejecutar un modelo de ~27B en hardware de consumo Apple con un footprint contenido; por otro, la abliteración elimina los rechazos ante peticiones benignas pero incómodas, lo que lo hace atractivo para entornos de investigación sobre alineación y para flujos de trabajo locales donde el modelo actúa como agente (por ejemplo, la pila claude-code-local del mismo autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.6 (identificador `qwen3_5`), densa |
| Parametros totales | 26.895.993.856 (~26,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits, group size 64 (MLX) |
| Idiomas soportados | en (ingles declarado; el modelo base Qwen suele ser multilingue, pero no se especifica) |
| Licencia | apache-2.0 (sujeta a licencia upstream de Qwen) |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo es una red transformer densa de la familia Qwen3.6, sin mezcla de expertos. La conversión a MLX mantiene la topología original y aplica cuantización de 4 bits con group size 64 sobre los pesos, lo que reduce el footprint a ~15,2 GB. No se publican en la informacion disponible detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo fases de RLHF o DPO en el modelo original Qwen3.6.

La innovación técnica relevante no está en la arquitectura sino en el proceso de abliteración aplicado por huihui-ai: se identifica y suprime la dirección de rechazo en el espacio de activaciones, de modo que el modelo deja de rechazar peticiones benignas pero incómodas. El autor advierte explícitamente que esto no constituye una mejora de capacidades, sino una modificación del comportamiento de alineación. La conversión a MLX se realizó con `mlx-lm`, lo que garantiza compatibilidad con el ecosistema de inferencia local de Apple.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento y respuesta a peticiones que el modelo original rechazaría por considerarlas "edgy" pero benignas (efecto directo de la abliteración).
- Integración como backend en la pila claude-code-local, que expone una API compatible con Anthropic sobre MLX.
- Ejecución 100% local en Apple Silicon, sin claves de API ni llamadas a la nube.
- Compatible con `mlx-lm` para generación por línea de comandos y uso programático.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de visión o audio: no disponible en la informacion proporcionada.
- Modo thinking explícito: no disponible en la informacion proporcionada.

## Casos de uso

- Agente de código local en Mac: el modelo puede actuar como "fighter" dentro de la pila claude-code-local, ejecutando tareas de edición y razonamiento sobre repositorios sin enviar código a servicios externos. Su tamaño de ~27B y su footprint de 15 GB lo hacen viable en un Mac de 32 GB.
- Investigación sobre alineación y abliteración: permite estudiar empíricamente cómo cambia el comportamiento de rechazo al suprimir la dirección correspondiente, comparando respuestas con el modelo base sin abliterar.
- Asistente personal sin conexión: para usuarios que necesitan un LLM local en entornos air-gapped (portátiles en campo, laboratorios con requisitos de confidencialidad) donde no se puede usar una API.
- Prototipado de aplicaciones conversacionales: al ser un modelo denso de ~27B en 4 bits, sirve para desarrollar y depurar flujos de chat multi-turno en local antes de desplegar en infraestructura mayor.
- Generación de contenido creativo sin restricciones de rechazo: escritura de ficción, guiones o material editorial que el modelo original podría declinar por su política de seguridad, siempre que el uso sea legal y responsable.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de calidad entre el modelo en precisión completa, la versión abliterated y esta conversión 4-bit MLX en tareas concretas.
- Docencia y demostraciones: permite mostrar en un aula o taller cómo funciona un LLM de ~27B ejecutándose íntegramente en un portátil Apple, sin dependencias de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~15,2 GB para los pesos en 4 bits; conviene reservar 18-20 GB en total para contexto y overhead, por lo que un Mac de 32 GB es el objetivo declarado por el autor.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o superior (familias M1/M2/M3/M4 Pro, Max y Ultra). No está pensado para GPUs NVIDIA.
- ¿Cabe en GPU de consumo? Sí, en Macs de 32 GB; no aplica a GPUs discretas convencionales porque el formato es MLX.
- Opciones de despliegue: `mlx-lm` (CLI y API Python), servidor MLX compatible con la API de Anthropic a través de claude-code-local.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| divinetribe/Qwen3.6-27B-abliterated-4bit-mlx | ~26,9B | no disponible | 4-bit MLX | apache-2.0 | Apple Silicon |
| huihui-ai/Huihui-Qwen3.6-27B-abliterated | ~27B (base) | no disponible | precision completa | apache-2.0 | multiplataforma |
| Qwen3.6 27B original (upstream) | ~27B | no disponible | varias | licencia Qwen | multiplataforma |

La comparación con otros modelos de la misma categoría (por ejemplo, Llama o Mistral de tamaño similar en formato MLX) no está disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteración elimina la dirección de rechazo, pero no mejora las capacidades del modelo; puede aumentar la probabilidad de respuestas inapropiadas o dañinas si no se filtra en producción.
- Riesgo de alucinación inherente a los LLM de esta escala; no se han publicado evaluaciones específicas para esta conversión.
- Idioma declarado únicamente inglés; el rendimiento en castellano no está garantizado ni documentado.
- Longitud de contexto no especificada en la información disponible; conviene verificarla antes de usarla en tareas de contexto largo.
- La licencia Apache 2.0 declarada está sujeta a la licencia upstream de Qwen; el autor recuerda que el uso comercial debe respetar dicha licencia.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA ni a CPU convencional sin reconversión.
- El repositorio tiene pocas descargas (896) y 0 likes en el momento de la consulta; es un artefacto reciente y de nicho, sin validación comunitaria amplia.
- No se han publicado benchmarks que permitan cuantificar la degradación introducida por la cuantización 4-bit frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Qwen3.6-27B-abliterated-4bit-mlx
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3.6-27B-abliterated
- Perfil del autor: https://huggingface.co/divinetribe
- Colección "Abliterated MLX for Apple Silicon": https://huggingface.co/collections/divinetribe/abliterated-mlx-for-apple-silicon-6a222fed584be7ce97633768
- Repositorio claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- MLX: https://github.com/ml-explore/mlx
- GitHub del autor: https://github.com/nicedreamzapp
- Patrocinio: https://github.com/sponsors/nicedreamzapp
