# hletrd/Qwen3-8B-BFP4

## Resumen

Qwen3-8B-BFP4 es una cuantización del modelo denso Qwen3-8B de Alibaba Qwen, adaptada específicamente para su ejecución sobre aceleradores Tensix de Tenstorrent (NPUs). El trabajo lo firma el usuario hletrd y se apoya en la herramienta tensix-bfp-gptq de Xylolabs, que aplica cuantización de bloque en coma flotante (block floating point, BFP) con formatos nativos del hardware: bfloat4_b y bfloat8_b. El objetivo no es otro que reducir la huella de memoria del modelo original (30,3 GB en el repositorio, con pesos empaquetados de 7,152 GB en la variante BFP4) para que quepa y se ejecute de forma eficiente en tarjetas Tenstorrent.

El modelo base, Qwen3-8B, es un transformer denso de 8.190.735.360 parámetros con conmutación entre modo de razonamiento (thinking) y modo directo, entrenado por Alibaba para tareas de razonamiento, código, matemáticas, agentes y diálogo multilingüe. Esta ficha describe la variante cuantizada, cuyas capacidades funcionales heredan las del modelo original, pero cuyo rendimiento numérico está condicionado por la pérdida de precisión introducida en la cuantización.

La relevancia de esta publicación es doble: por un lado, demuestra un flujo de cuantización orientado a hardware no-GPU (Tensix), un nicho poco cubierto por las herramientas habituales; por otro, ofrece métricas de divergencia (KL) frente a BF16 que permiten evaluar el coste de la cuantización de forma cuantitativa antes de desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado con block floating point para Tensix |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16); BFP8 (atencion y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base Qwen3 es multilingue; el calculo de KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para Tensix; compatibles con transformers en bfloat16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un transformer denso decoder-only con atención completa, entrenado por Alibaba con un pipeline que incluye preentrenamiento a gran escala y posteriores fases de alineación (instrucciones y preferencias humanas). El modelo base soporta de forma nativa la conmutación entre modo thinking y modo no-thinking dentro del mismo conjunto de pesos, lo que le permite activar cadenas de razonamiento largas para matemáticas y código o responder de forma directa para diálogo general.

Sobre esa base, esta variante aplica cuantización de bloque en coma flotante (BFP) mediante la herramienta tensix-bfp-gptq v0.1.0. En la carpeta BFP4, las capas MLP usan bfloat4_b, las capas de atención usan bfloat8_b y el resto de pesos permanece en bf16; en la carpeta BFP8, tanto atención como MLP usan bfloat8_b. El autor reporta la divergencia KL frente a BF16 calculada sobre 16.240 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat: 0,0342 para BFP4 y 0,00100 para BFP8. No se detalla en la información disponible el proceso de calibración, el número de tokens de entrenamiento del modelo base ni la composición exacta del dataset.

## Capacidades

- Generación de texto y diálogo multi-turno, heredadas del modelo base Qwen3-8B.
- Razonamiento con modo thinking conmutable y modo directo (no-thinking) en el mismo modelo.
- Generación de código y resolución de problemas matemáticos.
- Capacidades de agente y uso de herramientas (tool calling / function calling) en ambos modos, según la model card upstream.
- Soporte multilingüe heredado de Qwen3 (la evaluación de la cuantización cubre inglés y coreano).
- Ejecución nativa en NPUs Tenstorrent Tensix mediante ttnn, con formatos bfloat4_b y bfloat8_b.
- Compatibilidad con transformers para inferencia en bfloat16 (carga de los pesos cuantizados como bf16).

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la carpeta bfp4/ o bfp8/ en una NPU Tensix usando ttnn permite ejecutar Qwen3-8B en aceleradores no-GPU, aprovechando los formatos nativos bfloat4_b y bfloat8_b y el empaquetado incluido (pack_tensix.py).
- Evaluación de pérdida por cuantización: los valores de KL frente a BF16 (0,0342 en BFP4, 0,00100 en BFP8) permiten decidir qué variante usar según la tolerancia a la degradación en una aplicación concreta, antes de invertir en despliegue.
- Inferencia de bajo consumo en el borde: la variante BFP4 ocupa 7,152 GB empaquetados, lo que la hace adecuada para entornos con memoria limitada donde no cabe el modelo en BF16.
- Prototipado con transformers: la carga en bfloat16 con device_map="auto" permite validar prompts y plantillas de chat en una GPU convencional antes de portar el flujo a Tensix.
- Generación de código asistida: al conservar las capacidades del Qwen3-8B original, puede integrarse en asistentes de programación, siempre que la pérdida de precisión de la cuantización sea aceptable para la tarea.
- Investigación en cuantización para hardware específico: sirve como referencia reproducible para estudiar el impacto de BFP4/BFP8 en un modelo denso de 8B, con scripts de verificación (verify_grid.py) incluidos.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 7,152 | 9,870 |
| KL media frente a BF16 | 0,0342 | 0,00100 |
| Cobertura del calculo de KL | 16.240 posiciones (WikiText-2 test y Wikipedia en coreano, texto plano y plantilla de chat) | Igual |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la variante BFP4 empaquetada ocupa 7,152 GB y la BFP8 9,870 GB; la carga en transformers en bfloat16 requiere aproximadamente 16 GB de memoria, por lo que una GPU consumer de 16 GB o más (RTX 4080, RTX 4090, RTX 5070 Ti) es suficiente para el flujo de validación.
- GPU recomendadas para el flujo transformers: RTX 4090 (24 GB), A100 (40/80 GB), H100 (80 GB) para mayor margen y throughput.
- Hardware objetivo: NPUs Tenstorrent Tensix, con soporte nativo de bfloat4_b y bfloat8_b mediante ttnn.
- Opciones de despliegue: transformers (bfloat16), ttnn/tt-metal para Tensix, scripts pack_tensix.py y verify_grid.py del repositorio. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-BFP4 (esta ficha) | 8,19B | No disponible | BFP4 / BFP8 para Tensix | Apache 2.0 | Hugging Face (171 descargas) |
| Qwen/Qwen3-8B (base) | 8,19B | No disponible en la informacion | BF16 original | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-8B (GPTQ, AWQ, GGUF) | 8,19B | No disponible | 4/8 bits orientados a GPU/CPU | Apache 2.0 (heredada) | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de rendimiento de tareas para esta cuantización; la diferencia principal frente a las cuantizaciones convencionales es el formato de destino (BFP nativo de Tensix) y la métrica de fidelidad reportada (KL).

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,0342 frente a BF16, muy superior a la de BFP8 (0,00100); para tareas sensibles a la precisión (matemáticas, código, agentes) conviene validar antes de usar BFP4 en producción.
- El cálculo de KL solo cubre inglés y coreano; no hay evidencia publicada sobre el impacto en otros idiomas del modelo base.
- El modelo está orientado a hardware Tenstorrent Tensix; fuera de ese hardware, la ruta práctica es la carga en bfloat16 con transformers, que pierde la ventaja de memoria de la cuantización.
- No se han publicado resultados de benchmarks de tareas para esta variante, por lo que no puede compararse su rendimiento funcional con otras cuantizaciones.
- Riesgo de alucinación y sesgos heredados del modelo base Qwen3-8B; la cuantización puede ampliar ligeramente estos comportamientos, aunque no se cuantifica en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse el aviso de licencia y el archivo NOTICE con los cambios realizados.
- El repositorio tiene un número muy bajo de descargas (171) y ningún like, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- [hletrd/Qwen3-8B-BFP4 en Hugging Face](https://huggingface.co/hletrd/Qwen3-8B-BFP4)
- [Modelo base Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)
- [Model card upstream de Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B/blob/b968826d9c46dd6066d109eabc6255188de91218/README.md)
- [Repositorio tensix-bfp-gptq v0.1.0](https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0)
- [Documentación de Tenstorrent](https://docs.tenstorrent.com)
- [Paper de block floating point (arXiv:2309.00071)](https://arxiv.org/abs/2309.00071)
- [Paper de Qwen3 (arXiv:2505.09388)](https://arxiv.org/abs/2505.09388)
- [Qwen Chat](https://chat.qwen.ai/)
