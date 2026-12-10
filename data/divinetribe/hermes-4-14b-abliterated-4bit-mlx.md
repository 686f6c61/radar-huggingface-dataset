# divinetribe/Hermes-4-14B-abliterated-4bit-mlx

## Resumen

Hermes-4-14B-abliterated-4bit-mlx es una cuantización de 4 bits en formato MLX del modelo Babsie/Hermes-4-14B-BF16-abliterated, publicada por el usuario divinetribe. El modelo original parte de la familia Hermes 4 de NousResearch, cuyo post-entrenamiento se aplica sobre una base Qwen3 de 14B parámetros, y posteriormente fue sometido a un proceso de "abliteration" (proyección del vector de rechazo según Arditi et al., 2024) para eliminar las respuestas de negativa ante peticiones benignas pero controvertidas. Esta conversión concreta traduce los pesos BF16 a safetensors MLX de 4 bits con grupo de cuantización de 64, reduciendo la huella en disco a unos 8,3 GB.

El objetivo del autor es claro: hacer viable la inferencia local de un modelo de 14B en Apple Silicon, incluyendo equipos con 16 GB de memoria unificada, sin dependencia de la nube ni de claves de API. El modelo conserva la plantilla de chat y el tokenizador de Qwen3, y hereda la ventana de contexto de 40.960 tokens del Hermes 4 14B original. Está integrado en el stack claude-code-local del mismo autor, que permite redirigir clientes compatibles con la API de Anthropic hacia un servidor MLX local.

La relevancia actual radica en tres factores: la cuantización MLX nativa para Apple Silicon, la licencia Apache 2.0 heredada y la posibilidad de ejecutar un modelo afinado para uso de herramientas y salidas estructuradas en hardware de consumo. Conviene subrayar que la abliteración no mejora capacidades generales, sino que suprime la dirección de rechazo; el usuario asume la responsabilidad de moderar las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, base Qwen3 con post-entrenamiento Hermes 4 |
| Parametros totales | 14.768.307.200 (14,77B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | 4 bits afín, group size 64 (MLX); el modelo base está en BF16 |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX (dos shards: 5,35 GB + 2,95 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso basado en Qwen3, sobre el que NousResearch aplicó su post-entrenamiento Hermes 4. Ese post-entrenamiento está orientado a uso de herramientas, salida estructurada e instrucciones, e incluye el tokenizador y la plantilla de chat de Qwen3. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en esta variante concreta; esos datos corresponden a la documentación upstream de Hermes 4 y Qwen3, no disponibles en la información proporcionada.

La innovación técnica de esta publicación no reside en el entrenamiento, sino en dos transformaciones sucesivas. Primero, Babsie aplica abliteración sobre los pesos BF16: se calcula la dirección de rechazo y se proyecta fuera de las activaciones, de modo que el modelo deja de emitir negativas preventivas ante preguntas benignas pero delicadas. Segundo, divinetribe realiza la conversión a MLX 4-bit con mlx-lm 0.31.2, usando cuantización afín con grupo de 64, lo que reduce el peso de ~28 GB en BF16 a ~8,3 GB manteniendo la ventana de contexto intacta.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat compatible con Qwen3.
- Seguimiento de instrucciones afinado por el post-entrenamiento Hermes 4.
- Uso de herramientas y function calling, según la orientación declarada del linaje Hermes 4.
- Salida estructurada (JSON y formatos similares), heredada del ajuste de Hermes.
- Razonamiento multi-paso y flujos de agente, integrable en pipelines locales.
- Ejecución local en Apple Silicon mediante mlx-lm, sin telemetría ni API externa.
- Servidor local compatible con la API de OpenAI (`/v1/chat/completions`) mediante `mlx_lm.server`.
- Integración con clientes de la API de Anthropic a través del stack claude-code-local.
- Respuestas sin rechazos preventivos ante peticiones benignas pero controvertidas (efecto de la abliteración).
- Capacidades multilingües limitadas: solo inglés declarado.

## Casos de uso

- Asistente de código en local sobre MacBook: el modelo puede integrarse en claude-code-local para que Claude Code opere contra un endpoint local en `localhost:8080`, eliminando el envío de código a la nube y aprovechando los 40K tokens de contexto para ficheros y diffs extensos.
- Automatización de tareas de agente con tool calling: al estar afinado para uso de herramientas, puede orquestar llamadas a funciones locales (lectura de ficheros, ejecución de scripts, consultas a bases de datos) en flujos multi-paso sin salir del equipo.
- Generación de salidas estructuradas para pipelines internos: su ajuste para JSON permite alimentar procesos de extracción de datos, clasificación o generación de configuraciones en entornos con requisitos de confidencialidad.
- Prototipado rápido de aplicaciones conversacionales: con `mlx_lm.server` se obtiene un endpoint compatible con OpenAI SDK en minutos, útil para validar prompts y plantillas antes de migrar a infraestructura mayor.
- Procesamiento de documentos sensibles en sectores regulados: al ejecutarse on-device, encaja en flujos legales, sanitarios o con NDA donde no se permite enviar texto a terceros, aprovechando el contexto de 40K para contratos o informes.
- Investigación sobre alineación y abliteración: permite estudiar empíricamente el efecto de la supresión de la dirección de rechazo sobre el comportamiento del modelo en un entorno reproducible y de bajo coste.
- Moderación y red teaming controlado: útil para generar respuestas a preguntas que el modelo original rechazaría, siempre bajo supervisión humana y con fines de evaluación de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos, y la cuantización a 4 bits introduce además una degradación respecto a los pesos BF16 que no está cuantificada en la documentación.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~8,3 GB en disco para los pesos; en ejecución se recomienda al menos 10-12 GB libres para el modelo más caché KV.
- Cabe en Mac con 16 GB de memoria unificada según el autor; funciona con holgura en equipos de 32 GB o más.
- En máquinas de 64 GB o más es posible mantener varios modelos cargados simultáneamente.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y variantes Pro/Max/Ultra). No está pensado para GPU NVIDIA ni AMD, ya que el formato es MLX.
- Despliegue: mlx-lm (Python), `mlx_lm.server` como endpoint compatible con OpenAI, e integración con claude-code-local.
- Latencia y throughput: no disponibles en la información proporcionada.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual; para esos motores habría que usar el modelo base en BF16 o una conversión GGUF distinta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hermes-4-14B-abliterated-4bit-mlx (este) | 14,77B | 40.960 | MLX 4-bit | Apache 2.0 | On-device en Apple Silicon, ~8,3 GB |
| Hermes-4-14B-BF16-abliterated (Babsie) | 14,77B | 40.960 | Safetensors BF16 | Apache 2.0 | Modelo base, ~28 GB, sin cuantizar |
| Llama-3.3-70B-Instruct-abliterated-8bit-mlx (divinetribe) | 71B | no disponible | MLX 8-bit | no disponible | ~75 GB, requiere 96 GB+ de memoria |
| gemma-4-31b-it-abliterated-4bit-mlx (divinetribe) | 31B | no disponible | MLX 4-bit | no disponible | ~16 GB, orientado a coding diario en 32 GB+ |

La comparativa se limita a los modelos citados en la propia model card, ya que no se dispone de datos de benchmarks que permitan contrastar rendimiento con alternativas de otros autores.

## Limitaciones y advertencias

- La abliteración suprime la dirección de rechazo, pero no elimina sesgos subyacentes ni garantiza corrección factual; el riesgo de alucinación persiste y el usuario actúa como moderador.
- El modelo solo declara inglés; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea inferior.
- La cuantización a 4 bits introduce pérdida de precisión respecto al BF16 original; no hay métricas publicadas que cuantifiquen esa degradación.
- La licencia Apache 2.0 permite uso comercial, pero el autor recuerda que se mantienen las obligaciones de las licencias upstream de Hermes 4 y Qwen3.
- El uso de un modelo sin rechazos preventivos conlleva riesgos legales y reputacionales en producción; se recomienda filtrado y supervisión adicionales.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a GPU NVIDIA ni a motores como vLLM o llama.cpp sin reconversión.
- La fecha de creación del repositorio (2026-05-22) y la de actualización (2026-12-10) aparecen en el futuro respecto a la información habitual; conviene verificar la vigencia del artefacto antes de desplegarlo.
- El autor incluye enlaces promocionales y de su propio ecosistema en la model card; no constituyen validación independiente del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Hermes-4-14B-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/Babsie/Hermes-4-14B-BF16-abliterated
- NousResearch (Hermes 4): https://huggingface.co/NousResearch
- Qwen (Alibaba): https://huggingface.co/Qwen
- Babsie (abliteración): https://huggingface.co/Babsie
- Paper de abliteración (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- mlx-lm: https://github.com/ml-explore/mlx-lm
- claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Colección Abliterated MLX for Apple Silicon: https://huggingface.co/collections/divinetribe/abliterated-mlx-for-apple-silicon
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
