# hletrd/Qwen3-8B-Tensix-BFP4

## Resumen

Qwen3-8B-Tensix-BFP4 es una versión cuantizada del modelo Qwen3-8B de Alibaba Qwen, adaptada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix (NPUs). La cuantización la firma hletrd (Xylolabs) mediante su herramienta tensix-bfp-gptq, que aplica formato de coma flotante en bloque (block floating point) en lugar de la cuantización entera habitual. El resultado son pesos que aprovechan el hardware Tensix y reducen el espacio en disco frente al modelo original en bf16.

El modelo base Qwen3-8B es un transformer denso de 8.190 millones de parámetros, con soporte de modo pensamiento y modo directo en un mismo modelo, capacidades de razonamiento, código, matemáticas y uso de herramientas. Esta versión mantiene la licencia Apache 2.0 del original y se distribuye en safetensors con tensores ya empaquetados en formatos bfloat4_b y bfloat8_b.

La relevancia de esta ficha radica en que es un ejemplo de cuantización específica para hardware no convencional: no busca ejecutarse en GPU convencionales sino en tarjetas Tenstorrent, y ofrece métricas de degradación (KL frente a bf16) que permiten evaluar el coste de la compresión. El repositorio incluye dos variantes, BFP4 (más agresiva) y BFP8 (más fiel), con tamaños de 7,152 GB y 9,870 GB respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-8B soporta contexto largo, pero no se detalla aqui) |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16) y BFP8 (atencion y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tensores empaquetados para Tensix) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-8B original: un transformer denso con 8.190 millones de parámetros. Sobre esa base, esta versión no reentrena el modelo sino que aplica cuantización post-entrenamiento con formato block floating point (BFP), orientada al hardware Tensix de Tenstorrent. La cuantización se realiza mediante la herramienta tensix-bfp-gptq v0.1.0, que empaqueta los tensores en dtypes nativos de tt-metal/ttnn (bfloat4_b y bfloat8_b) y verifica la ida y vuelta de los valores empaquetados.

El repositorio ofrece dos configuraciones. La variante BFP4 cuantiza las capas MLP a bfloat4_b, la atención a bfloat8_b y deja el resto en bf16, con un tamaño empaquetado de 7,152 GB y una divergencia KL media de 0,0342 frente a bf16. La variante BFP8 cuantiza atención y MLP a bfloat8_b, con 9,870 GB y una KL media de 0,00100. La métrica KL se calcula sobre 16.240 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat. No se detallan en la información proporcionada los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y diálogo multi-turno, heredadas del Qwen3-8B base.
- Razonamiento en modo pensamiento y modo directo conmutables dentro del mismo modelo (etiquetas think para el modo de razonamiento).
- Generación de código y resolución de problemas matemáticos.
- Uso de herramientas y function calling, con integración de herramientas externas en ambos modos.
- Capacidades de agente y razonamiento multi-paso.
- Soporte multilingüe según el modelo base (no se detalla la lista de idiomas en esta ficha).
- Ejecución sobre NPUs Tenstorrent Tensix mediante ttnn, con empaquetado y verificación de matrices.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el modelo está pensado para ejecutarse en NPUs Tensix, por lo que encaja en entornos que ya usan tt-metal/ttnn y quieren servir un LLM de 8B sin GPU convencional.
- Inferencia con restricciones de memoria en aceleradores Tensix: la variante BFP4 ocupa 7,152 GB empaquetados, lo que permite ajustar el modelo a presupuestos de memoria más ajustados que el bf16 original.
- Asistentes conversacionales con contexto de chat: al conservar la plantilla de chat del Qwen3-8B, puede usarse para atención al cliente o asistentes internos con diálogo multi-turno.
- Generación de código en pipelines: el modelo base soporta tool calling y generación de código, por lo que puede integrarse en flujos de revisión o autocompletado sobre hardware Tensix.
- Razonamiento matemático y lógico: el modo pensamiento del Qwen3-8B permite tareas de razonamiento paso a paso, útil en entornos educativos o de análisis.
- Evaluación de cuantización en hardware no convencional: sirve como referencia para medir la degradación (KL) de BFP4 y BFP8 frente a bf16 en un mismo modelo y comparar configuraciones.
- Prototipado de agentes con herramientas: la combinación de function calling y modo directo permite construir agentes que deciden cuándo invocar herramientas sin el coste del modo pensamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas de divergencia KL frente a bf16:

| Variante | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| BFP4 | MLP bfloat4_b; atencion bfloat8_b; resto bf16 | 7,152 | 0,0342 |
| BFP8 | Atencion y MLP bfloat8_b; resto bf16 | 9,870 | 0,00100 |

La KL se mide sobre 16.240 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido convencional; el modelo está empaquetado para memoria DRAM de NPUs Tensix. Los tamaños empaquetados son 7,152 GB (BFP4) y 9,870 GB (BFP8).
- GPU recomendadas: no disponible; el destino es hardware Tenstorrent Tensix, no GPU NVIDIA o AMD.
- ¿Cabe en GPU de consumo? No está diseñado para ello; requiere ttnn y dispositivo Tensix.
- Opciones de despliegue: ttnn (tt-metal) para cargar tensores en el dispositivo; el repositorio incluye pack_tensix.py y verify_grid.py para empaquetar y verificar. La carga en transformers se muestra en la model card con dtype bfloat16, pero el uso previsto es Tensix.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-Tensix-BFP4 (este) | 8.190 M | no disponible | Apache 2.0 | Hugging Face, 171 descargas | Cuantizado BFP4/BFP8 para Tensix |
| Qwen/Qwen3-8B | 8.190 M | no disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base en bf16 |
| Otras cuantizaciones de Qwen3-8B (GPTQ, AWQ, GGUF) | 8.190 M | no disponible | Apache 2.0 (segun variante) | Hugging Face | Orientadas a GPU/CPU, no a Tensix |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,0342 frente a bf16, superior a la de BFP8 (0,00100); puede degradar la calidad en tareas sensibles.
- El modelo está orientado a hardware Tenstorrent Tensix; no es directamente ejecutable en GPU convencionales sin adaptación.
- No se detallan los idiomas soportados ni la longitud de contexto en la información disponible; conviene consultar la model card del Qwen3-8B original.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y los avisos del repositorio (NOTICE).
- La métrica KL se limita a inglés y coreano; no hay evaluación en otros idiomas.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta variante cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de la herramienta: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Model card upstream: https://huggingface.co/Qwen/Qwen3-8B/blob/b968826d9c46dd6066d109eabc6255188de91218/README.md
- Benchmarks del repositorio: BENCHMARKS.md (referenciado en la model card)
- Paper de referencia: arxiv:2309.00071
- Paper de referencia: arxiv:2505.09388
