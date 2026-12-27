# Julianpaez/aiba-assistant-gemma

## Resumen
`aiba-assistant-gemma` es un ajuste fino (fine-tune) del modelo `google/functiongemma-270m-it`, una variante de la familia Gemma 3 especializada en llamadas a funciones (function calling), publicado por el usuario Julianpaez en Hugging Face. El modelo resuelve el problema del enrutado de intenciones y la generación estructurada de llamadas a herramientas en entornos de asistente, con un tamaño muy reducido (<300 M de parámetros) que permite despliegue local o en CPU.

Se trata de un modelo de la clase `gemma3_text`, derivado de un checkpoint ya instruido para function calling, lo que le da capacidades nativas de tool calling sin necesidad de prompts extensos. Es relevante ahora porque los modelos pequeños afinados para tareas concretas de agentes permiten ejecutar asistentes en hardware de gama baja con latencia mínima.

El espacio de modelo es muy reciente (creado el 2026-12-27), no registra descargas ni likes y la model card apenas aporta información más allá de la licencia y el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 3 (`gemma3_text`), según metadatos del Hub |
| Parametros totales | 268.098.176 (~268 M) |
| Parametros activos | No procede: no es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors en precisión completa/bf16) |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only de Gemma 3 en su variante de texto (`gemma3_text`), ajustado sobre `google/functiongemma-270m-it`, que a su vez es un derivado de 268 M de parámetros de Gemma 3 orientado al uso de herramientas y function calling. El ajuste horizontal parece haberse realizado con técnicas de supervisión (SFT), aunque la model card no detalla hiperparámetros, número de pasos, dataset ni si se emplearon técnicas adicionales como DPO o RLHF.

No hay información sobre la composición de los datos de entrenamiento, el número de tokens vistos en el ajuste ni innovaciones técnicas específicas introducidas por el autor. Tampoco se documenta el uso de decodificación especulativa u otras optimizaciones de inferencia. Dado el peso total (268 M) y el tamaño del repo (1,1 GB), el checkpoint ocupa espacio suficiente para pesos en fp32 o bf16 junto con archivos auxiliares, pero no se acompaña de GGUF ni de cuantizaciones empaquetadas.

## Capacidades
- Generación de texto en español e idiomas soportados por el modelo base (no detallados en la card).
- Llamadas a funciones (tool calling / function calling), heredadas de `functiongemma-270m-it`.
- Enrutado de intenciones para asistentes: el nombre del modelo sugiere su uso como capa de decisión que selecciona herramientas.
- Razonamiento de múltiples pasos limitado por el tamaño del modelo.
- Instrucciones en formato chat (heredadas del modelo base instruct).
- No se documentan capacidades de visión, audio, ni modo de razonamiento extendido (etiquetas think no mencionadas en la card).

## Casos de uso
- Enrutador de herramientas en un asistente personal: el modelo decide qué función invocar (calendario, correo, calculadora) a partir de una instrucción del usuario y genera los argumentos JSON correspondientes.
- Ejecución local en entornos con recursos limitados: 268 M parámetros permiten inferencia en CPU o en GPUs de gama baja, útil para asistentes embebidos o dispositivos sin conexión.
- Clasificación de intenciones en pipelines de voz a texto: al ser un modelo pequeño y con function calling, se puede integrar entre el ASR y el backend de acciones para seleccionar el flujo adecuado con muy baja latencia.
- Asistente de escritorio o de consola con herramientas locales: integrado mediante llama.cpp o transformers, ejecuta comandos o consultas a ficheros sin depender de API externa.
- Filtrado y normalización de peticiones en un backend: convierte lenguaje natural en llamadas estructuradas y valida parámetros antes de invocar servicios internos.
- Demo educativa de alineación para agentes: al ser un fine-tune público de FunctionGemma, sirve como material de estudio para comparar el comportamiento de un modelo base de function calling contra una versión específicamente ajustada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Tampoco el autor ni la model card reportan métricas en tareas de function calling (por ejemplo BFCL), MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM orientativa para inferencia: ~1 GB en fp32/bf16 (268 M × 2–4 bytes), ~0,3–0,5 GB si se convierte a cuantización de 4 bits o 8 bits (no se ofrecen GGUF empaquetados en el repo).
- GPU recomendadas: cualquier GPU NVIDIA con ≥1 GB de VRAM; con cuantización a 4 bits cabría en GPUs de integrada o en CPU.
- Cabe en GPU de consumo: sí; en RTX 3060, RTX 4070, RTX 4090 y similares ocuparía una fracción mínima de la VRAM.
- Opciones de despliegue: `transformers` (con `AutoModelForCausalLM`), llama.cpp/Ollama tras conversión a GGUF, vLLM (compatible con Gemma 3) y TGI.
- Latencia y throughput: no disponibles. En CPU moderna, un modelo de 268 M suele producir decenas de tokens por segundo; en GPU, muy superior, pero ningún dato concreto se ha publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Julianpaez/aiba-assistant-gemma` | 268 M | No disponible | Fine-tune de function calling | Gemma Terms | HF |
| `google/functiongemma-270m-it` | 270 M aprox. | No disponible | Function calling instruct | Gemma Terms | HF |
| Gemma 3 270M | 270 M | No disponible | Modelo base instructivo | Gemma Terms | HF |
| Gemma 3 1B | 1 B | No disponible | Instructivo general | Gemma Terms | HF |

La comparativa se limita a modelos de la misma familia; no se dispone de datos de benchmarks que permitan contrastar rendimiento real.

## Limitaciones y advertencias
- Ajuste muy reciente y sin validación pública: 0 descargas, 0 likes, sin model card detallada; no hay evidencia de evaluación independiente.
- Tamaño reducido (268 M): alta probabilidad de errores en razonamiento complejo, matemáticas y generación de código extenso.
- Riesgo de alucinación en la generación de argumentos JSON si el prompt o el esquema de función no están bien delimitados.
- No se documentan idiomas soportados; el comportamiento en español no está garantizado aunque el nombre del modelo lo sugiera.
- Restricciones de licencia: Gemma Terms of Use, con obligaciones de atribución y cláusulas de uso aceptable; revisar antes de uso comercial.
- No se incluyen cuantizaciones GGUF ni scripts de despliegue, por lo que el usuario debe convertir pesos si quiere ejecutar en llama.cpp/Ollama.
- La etiqueta `pipeline: no disponible` en el Hub implica que no se expone una tarea “text-generation” en la ficha; puede requerir configuración manual del pipeline.

## Enlaces
- Hugging Face: https://huggingface.co/Julianpaez/aiba-assistant-gemma
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
