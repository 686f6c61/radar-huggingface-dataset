# aflah/Qwen2.5-7B-SFT-Clean-Tool-Use

## Resumen

Qwen2.5-7B-SFT-Clean-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos en BF16 derivado de Qwen/Qwen2.5-7B-Instruct, publicado por el usuario aflah bajo el proyecto Tool-Deference. Su proposito es servir como punto de partida controlado para estudiar si los modelos de lenguaje ceden ante respuestas incorrectas de herramientas (tool deference), es decir, si aceptan como validos resultados erroneos devueltos por funciones externas en lugar de detectar el error.

El modelo se entrena sobre 10.000 trayectorias limpias de uso de herramientas del dataset Tool-Deference/dolci-tool-use-10k-clean, muestreadas de forma determinista con semilla 42 y limitadas a 4.096 tokens renderizados. Al heredar la arquitectura Qwen2.5 de 7.615.616.512 parametros, mantiene la ventana de contexto nativa de la familia Qwen2.5 (hasta 32.768 tokens en la version Instruct, aunque el entrenamiento se realizo con secuencias de 4.096 tokens).

Su relevancia es metodologica: no es un modelo orientado a produccion, sino un artefacto de investigacion reproducible (receta, datos y codigo publicados) para analizar el comportamiento de deferencia en tool calling, un fenomeno critico en sistemas agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en entrenamiento; 32.768 tokens nativos en Qwen2.5-7B-Instruct (no verificado en este checkpoint) |
| Tipos de cuantizacion | no disponible oficialmente; al ser safetensors BF16 es convertible a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | no disponibles (heredados de Qwen2.5-7B-Instruct, no declarados en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16, checkpoint consolidado) |
| Tamano del repositorio | 15,2 GB |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Dataset de entrenamiento | Tool-Deference/dolci-tool-use-10k-clean (10.000 trayectorias) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del transformer decoder-only de Qwen2.5-7B-Instruct, con atencion causal estandar y sin mezcla de expertos. El ajuste es de parametros completos (full fine-tuning) en precision BF16, sin packing de secuencias y con longitud maxima de 4.096 tokens. La receta emplea FlashAttention 2, FSDP2 con sharding completo sobre 2 GPU, gradient checkpointing de activaciones, microbatch 1, acumulacion de gradientes de 8 pasos y tamano efectivo de batch 16. Se ejecuta 1 epoca, equivalente a 625 pasos de optimizador, con learning rate 1e-5, scheduler coseno, weight decay 0,1 y semilla 42.

La innovacion no reside en la arquitectura sino en el protocolo experimental: el dataset Dolci tool-use 10k clean se muestrea de forma determinista para permitir replicacion exacta, y el checkpoint se publica consolidado (no como estado de entrenamiento shardeado) junto con el tokenizer y la plantilla de chat. El objetivo declarado es estudiar la deferencia del modelo ante respuestas incorrectas de herramientas, comparando este SFT limpio contra variantes entrenadas con otros datos o recetas del mismo proyecto.

## Capacidades

- Generacion de texto conversacional en formato chat (plantilla Qwen2.5 incluida).
- Tool calling / function calling: es la capacidad central del ajuste fino, entrenado sobre trayectorias de uso de herramientas.
- Razonamiento multi-turno dentro de trayectorias de tool use, con ventana de entrenamiento de 4.096 tokens.
- Razonamiento general, codigo y matematicas heredados del modelo base Qwen2.5-7B-Instruct (no evaluados especificamente en este checkpoint).
- Capacidades multilingues heredadas del base (no declaradas en la model card).
- Modo thinking: no disponible.
- Vision y audio: no disponibles (modelo solo texto).

## Casos de uso

- Investigacion sobre tool deference: el modelo actua como linea base SFT limpia para medir si el LLM acepta respuestas erroneas de herramientas; se compara contra variantes del mismo proyecto en tareas de deteccion de errores en salidas de funciones.
- Evaluacion de robustez en agentes: integrar el modelo en un bucle agente con herramientas simuladas que devuelvan resultados corruptos y medir la tasa de aceptacion frente a la correccion, gracias a su entrenamiento especifico en trayectorias de tool use.
- Reproduccion de experimentos academicos: la receta determinista (semilla 42, 10.000 ejemplos, 625 pasos) permite replicar resultados y servir de control en estudios de fine-tuning con datos sinteticos de herramientas.
- Generacion de datos de entrenamiento para otros modelos: usar el checkpoint para producir trayectorias de tool calling limpias que alimenten pipelines de destilacion o SFT en modelos mas pequenos.
- Prototipado de asistentes con function calling en entornos controlados: su formato chat y soporte de tool calling permiten desplegarlo en demos de agentes con APIs simuladas antes de pasar a un modelo de produccion.
- Analisis de sesgos de deferencia en dominios concretos: aplicar el modelo a escenarios de calculo, consulta de bases de datos o recuperacion de informacion donde una herramienta puede fallar, para estudiar el impacto de la confianza en la salida externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB de pesos mas overhead de activaciones y cache KV; se recomienda al menos 18-20 GB de VRAM para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB; en 4 bits: en torno a 5-6 GB (estimaciones basadas en el tamano de pesos, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para BF16 sin cuantizar; RTX 4090 (24 GB) suficiente en BF16 con contexto corto o en cuantizacion 8/4 bits.
- Cabe en GPU consumer: si, en RTX 4090 en BF16 con contexto limitado, y en GPUs de 12-16 GB (RTX 4080, 4070 Ti) con cuantizacion 8 o 4 bits.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (tag endpoints_compatible), y conversiones a GGUF para llama.cpp/Ollama o a formatos AWQ/GPTQ mediante herramientas externas no verificadas por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-SFT-Clean-Tool-Use | 7,6 B | 4.096 en entrenamiento (32.768 nativos del base) | SFT completo en tool use limpio para estudiar deferencia | no disponible | Hugging Face, 78 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 | Instruct generalista con tool calling | Qwen license (no verificada aqui) | Hugging Face, ampliamente usado |
| Qwen2.5-7B-Instruct ajustado con datos de tool use genericos | 7,6 B | 32.768 | SFT en tool calling sin control de errores | variable | variable |
| Otros checkpoints del proyecto Tool-Deference | 7,6 B | 4.096 en entrenamiento | Variantes de estudio de deferencia | no disponible | coleccion Tool-Deference en Hugging Face |

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para produccion; su ajuste se limita a 10.000 ejemplos y 1 epoca, por lo que puede degradar capacidades generales del base.
- Ventana de entrenamiento de 4.096 tokens: aunque el base soporta 32.768, el comportamiento con contextos largos no esta garantizado tras el SFT.
- Licencia no disponible: no se puede asumir uso comercial; la licencia efectiva depende del modelo base Qwen2.5-7B-Instruct y de los terminos del proyecto Tool-Deference.
- Idiomas no declarados: el soporte multilingue no esta verificado en este checkpoint.
- Riesgo de alucinacion y de deferencia: precisamente el fenomeno estudiado implica que el modelo puede aceptar respuestas erroneas de herramientas; no es adecuado para tareas donde la verificacion de salidas externas sea critica.
- Sesgos: no se han documentado evaluaciones de sesgo en la informacion disponible.
- Repositorio con muy baja adopcion (78 descargas, 0 likes) y sin evaluacion externa publicada; tratar con cautela cualquier afirmacion de rendimiento.
- El identificador del modelo en la model card (Tool-Deference/Qwen2.5-7B-SFT-Clean-Tool-Use) difiere del ID del Hub (aflah/Qwen2.5-7B-SFT-Clean-Tool-Use); verificar la ruta correcta al cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/Qwen2.5-7B-SFT-Clean-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-clean
- Codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion Tool-Deference: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
