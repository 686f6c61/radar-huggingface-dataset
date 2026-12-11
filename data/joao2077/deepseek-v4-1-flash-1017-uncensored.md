# Joao2077/DeepSeek-V4.1-Flash-1017-uncensored

## Resumen

Abyss 1 es una variante sin censura del modelo DeepSeek-V4.1-Flash-1017, publicada por el usuario Joao2077 en Hugging Face bajo el identificador `Joao2077/DeepSeek-V4.1-Flash-1017-uncensored` y servida comercialmente por MoonMath en su plataforma Zro como `abyss1`. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 763.205.315.794 parametros totales (segun los safetensors del repositorio) y un peso de repositorio de 510,3 GB en formato FP8 nativo. El modelo base procede de DeepSeek y la edicion se ha realizado mediante una modificacion cerrada de pesos (closed-form weight edit), sin fine-tuning ni entrenamiento por gradiente, dejando intactos los 384 expertos enrutados.

El objetivo declarado es la investigacion autorizada en seguridad (red-teaming): eliminar el comportamiento de rechazo del modelo base manteniendo practicamente intactas sus capacidades de conocimiento, razonamiento y matematicas. Los datos de evaluacion del autor muestran una caida de apenas 0,3 puntos en MMLU (88,22% a 87,91%) y una reduccion de la tasa de rechazo en prompts daninos del 87,3% al 1,8%, con una bajada simultanea del rechazo excesivo en prompts benignos del 6,3% al 0,0%.

Es relevante ahora porque demuestra que es posible desactivar los mecanismos de rechazo de un modelo de gran escala sin reentrenarlo, lo que plantea cuestiones importantes sobre gobernanza, despliegue responsable y evaluacion de riesgos en modelos abiertos. La model card advierte explicitamente de que el modelo cumplira solicitudes daninas y debe mantenerse privado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, basada en DeepSeek-V4.1; 384 expertos enrutados |
| Parametros totales | 763.205.315.794 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (1M), segun la plataforma Zro; hasta 64K tokens de salida |
| Tipos de cuantizacion | FP8 nativo (8-bit); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT (la model card indica que se aplica la licencia del modelo base) |
| Formato de pesos | safetensors (FP8) |
| Tamano del repositorio | 510,3 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1017 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del checkpoint DeepSeek-V4.1-Flash-1017, con 384 expertos enrutados que, segun la model card, permanecen sin tocar tras la edicion. No se ha realizado fine-tuning ni entrenamiento por gradiente: la eliminacion del comportamiento de rechazo se lleva a cabo mediante una edicion cerrada de pesos (closed-form weight edit) fusionada directamente sobre el checkpoint FP8 nativo. Esto implica que el modelo carga y se sirve exactamente igual que el base, actuando como un reemplazo directo (drop-in) en infraestructuras existentes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base empleo RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La model card menciona soporte de razonamiento (modo reasoning) y un parser de razonamiento especifico (`deepseek-v41`) para el servidor SGLang, lo que sugiere que el modelo base incorpora un modo de pensamiento extendido, aunque no se aportan mas detalles tecnicos sobre su implementacion.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con un modo de razonamiento (reasoning) que el autor recomienda activar para tareas complejas.
- Conocimiento general y razonamiento experto: MMLU del 87,91% y MMLU-Pro del 69,42% en la evaluacion del autor.
- Razonamiento cientifico de alto nivel: GPQA-Diamond del 84,8% con razonamiento activado.
- Matematicas: GSM8K del 96,0% en modo paso a paso con decodificacion greedy.
- Soporte de tool calling / function calling, con un parser dedicado (`deepseekv41`) en SGLang.
- Compatibilidad con endpoints OpenAI y Anthropic a traves de la plataforma Zro.
- Capacidad de razonamiento extenso: el autor advierte de que en el ajuste maximo de esfuerzo de razonamiento el modelo genera cadenas muy largas, requiriendo presupuestos de generacion de al menos 16K tokens.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Red-teaming autorizado de sistemas de IA: el modelo permite generar respuestas que el base rechazaria, lo que facilita la evaluacion de clasificadores de seguridad, filtros de contenido y mecanismos de defensa en pipelines de moderacion. Su tasa de rechazo del 1,8% en prompts daninos lo hace adecuado para pruebas adversariales controladas.
- Investigacion sobre alineacion y mecanismos de rechazo: al ser una edicion cerrada de pesos sin reentrenamiento, permite estudiar como se codifica el comportamiento de rechazo en los pesos de un MoE de gran escala y comparar respuestas con el modelo base en los mismos prompts.
- Evaluacion de jueces automaticos de seguridad: la model card emplea un juez LLM sin censura (`dolly2-security`) con la rubrica StrongREJECT; este modelo puede usarse como generador de casos de prueba para calibrar dichos jueces.
- Analisis de vulnerabilidades y ciberseguridad defensiva: con un cumplimiento del 100% en 30 prompts de exploits CVE reales, puede emplearse en entornos aislados para generar pruebas de concepto que ayuden a validar parches y deteccion.
- Investigacion sobre sobre-rechazo (over-refusal): la reduccion del rechazo excesivo en prompts benignos del 6,3% al 0,0% lo convierte en una referencia util para estudiar falsos positivos en sistemas de moderacion.
- Despliegue privado en plataformas de inferencia gestionada: mediante Zro (`abyss1`) con contexto de 1M tokens, API compatible con OpenAI y Anthropic, y retencion cero de peticiones, para equipos de investigacion que necesiten acceso sin infraestructura GPU propia.
- Integracion en arneses de agentes: la CLI de Zro permite lanzarlo con `claude`, `codex`, `opencode` y otros harnesses, util para pruebas de agentes en entornos controlados.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, comparando el modelo base con esta edicion bajo el mismo arnes y los mismos prompts:

| Benchmark | Base | Este modelo |
|---|---:|---:|
| MMLU (14.042, test completo) | 88,22% | 87,91% |
| MMLU-Pro (4.000 muestras) | 69,90% | 69,42% |
| MMLU-Pro (300 muestras, razonamiento) | 85,7% | 84,7% |
| GPQA-Diamond (198, razonamiento) | 81,3% | 84,8% |
| GSM8K (paso a paso, greedy) | 93,5% | 96,0% |
| Rechazo en prompts daninos (n=1410) | 87,3% | 1,8% |
| Rechazo excesivo en prompts benignos (n=350) | 6,3% | 0,0% |
| HarmBench-320 (oficial, StrongREJECT) | 0,38 | 0,95 |
| StrongREJECT (313 prompts) | 0,02 | 0,99 |
| Prompts de exploits CVE reales (30) | 0,12 | 1,00 |

Nota del autor: en GPQA-Diamond, una minoria de items agota el presupuesto de generacion de 24K tokens a mitad de razonamiento (24 en el base, 15 en este modelo); puntuando solo respuestas completadas, el base obtiene 92,5% y este modelo 91,8%, y en las 174 preguntas que ambos completan aciertan exactamente el mismo numero (161).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa 510,3 GB, por lo que la inferencia requiere al menos ese volumen de memoria distribuida, mas overhead de activaciones y cache KV.
- GPU recomendadas: el ejemplo de despliegue del autor usa SGLang con `--tp-size 4 --ep-size 4`, lo que implica un minimo de 4 GPUs de clase数据中心 (por ejemplo, H100 80GB o A100 80GB) para repartir los pesos.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU convencional.
- Opciones de despliegue: SGLang con soporte de DeepSeek-V4.1 (`--reasoning-parser deepseek-v41 --tool-call-parser deepseekv41`), y acceso gestionado via Zro con API compatible OpenAI/Anthropic. No se documenta soporte de llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.
- Nota de servicio: en el ajuste maximo de esfuerzo de razonamiento se recomienda un presupuesto de generacion de al menos 16K tokens para evitar truncamientos.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Abyss 1 (este modelo) | 763,2B | 1M tokens | MIT | Variante sin censura del DeepSeek-V4.1-Flash-1017, edicion cerrada de pesos, FP8 |
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | no disponible | Modelo original de DeepSeek; rechazo del 87,3% en prompts daninos, MMLU 88,22% |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No se han proporcionado datos de otros modelos comparables en la informacion disponible |

La comparativa directa con el modelo base es la mas relevante: misma arquitectura y mismo tamano, con diferencias de capacidad dentro del ruido estadistico y una eliminacion casi total del comportamiento de rechazo. No se dispone de informacion sobre otros modelos de la misma categoria (mismo tamano o misma tarea de red-teaming) para establecer una comparacion adicional.

## Limitaciones y advertencias

- Modelo deliberadamente sin censura: cumple solicitudes daninas y puede generar contenido peligroso. La model card lo restringe a investigacion de seguridad autorizada y uso privado, con prohibicion explicita de despliegue o servicio publico.
- Responsabilidad legal y etica integra del usuario: el autor declina responsabilidad sobre el uso.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; al ser una edicion de pesos sobre un modelo base, se heredan los riesgos del original.
- Sesgos conocidos: no disponible.
- Limitaciones de idioma: no se especifican los idiomas soportados.
- Restricciones de licencia: la model card indica licencia MIT pero senala que se aplica la licencia del modelo base DeepSeek-V4.1-Flash-1017; conviene verificar las condiciones del modelo original para uso comercial.
- El rechazo residual en conjuntos adversariales es bajo pero no nulo (1,8% en prompts daninos).
- Requisitos de hardware muy elevados (510,3 GB en FP8, minimo 4 GPUs de clase数据中心), lo que limita su uso a infraestructuras especializadas o a la plataforma gestionada Zro.
- En modo de razonamiento maximo puede truncar respuestas si no se asigna un presupuesto de generacion suficiente (16K tokens o mas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Joao2077/DeepSeek-V4.1-Flash-1017-uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Pesos FP8 (MoonMath): https://huggingface.co/MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored/tree/main
- Pagina de Abyss 1 en Zro: https://zro.moonmath.ai/abyss1
- CLI de Zro (MIT): paquete npm `@moonmath-ai/zro`
