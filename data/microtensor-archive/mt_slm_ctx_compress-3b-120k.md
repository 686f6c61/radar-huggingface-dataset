# microtensor-archive/mt_slm_ctx_compress-3b-120k

## Resumen

`mt_slm_ctx_compress-3b-120k` es un modelo de lenguaje de 3.191.396.096 parámetros (aproximadamente 3,2 mil millones) publicado por el colectivo `microtensor-archive` en Hugging Face. Se trata de un fine-tune del modelo base `ibm-granite/granite-4.0-h-micro` de IBM, etiquetado con la arquitectura `granitemoehybrid` y orientado, segun el nombre, a la compresion de contexto con una ventana de 120.000 tokens. El repositorio esta marcado como acceso restringido (gated) y su licencia es `microtensor-submission`, una licencia personalizada que no debe confundirse con la licencia original del modelo base.

El modelo es relevante por dos motivos. Primero, aplica la arquitectura hibrida MoE de Granite 4.0 a un caso de uso especifico (compresion y manejo de contextos muy largos), lo que lo situa en la categoria de modelos pequenos con ventanas extendidas. Segundo, su publicacion bajo un identificador de archivo (`microtensor-archive`) y con cero descargas sugiere que se trata de un artefacto de investigacion o de un experimento de fine-tuning, no de un modelo listo para produccion. Cualquier evaluacion debe partir de esa premisa.

No se dispone de model card publica con detalles de entrenamiento, composicion del dataset ni resultados de evaluacion. La informacion disponible se limita a metadatos de Hugging Face y al recuento real de parametros del fichero safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `granitemoehybrid` (MoE hibrida, derivada de Granite 4.0) |
| Parametros totales | 3.191.396.096 (~3,2 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 120.000 tokens (inferido del identificador `120k`; no confirmado en model card) |
| Tipos de cuantizacion | no disponible (repo solo contiene safetensors; no se listan GGUF ni AWQ) |
| Idiomas soportados | no disponible |
| Licencia | `microtensor-submission` (licencia personalizada; acceso gated) |
| Formato de pesos | safetensors |
| Modelo base | `ibm-granite/granite-4.0-h-micro` |
| Tamano del repo | 51,1 GB |
| Acceso | restringido (gated, requiere aceptar condiciones) |

## Arquitectura y entrenamiento

La etiqueta `granitemoehybrid` indica que el modelo hereda la arquitectura hibrida de mezcla de expertos de la familia Granite 4.0 de IBM. En Granite 4.0, IBM combino capas de atencion con capas de estado recurrente (SSM/Mamba) para reducir el coste de inferencia en contextos largos manteniendo calidad. El recuento real de 3,19 B de parametros totales corresponde a la variante "micro" del modelo base, aunque no se dispone del numero de parametros activos por token ni de la distribucion de expertos.

No hay informacion publica sobre el procedimiento de fine-tuning: se desconoce el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF, DPO o SFT supervisado, y si la ventana de 120k se logro mediante extension de contexto (RoPE scaling, YaRN) o mediante entrenamiento nativo. El nombre `ctx_compress` sugiere que el fine-tune esta orientado a tareas de compresion o resumen de contexto, pero esto no esta documentado.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Granite 4.0.
- Razonamiento y generacion de codigo (capacidades tipicas de la familia Granite; no verificadas en este fine-tune concreto).
- Ventana de contexto extendida de hasta 120.000 tokens, segun el identificador del modelo.
- Posible soporte de tool calling y function calling heredado del modelo base (no confirmado en la model card).
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.
- Capacidad especifica de compresion de contexto: inferida del nombre `ctx_compress`, sin documentacion que la respalde.

## Casos de uso

- Resumen de documentos largos: con una ventana de 120k tokens, el modelo podria procesar informes, contratos o articulos de investigacion completos en una sola pasada y generar resumenes estructurados. Es el caso de uso mas coherente con el identificador `ctx_compress`.
- Compresion de contexto en pipelines RAG: reducir historiales de conversacion o fragmentos recuperados antes de pasarlos a un modelo mayor, ahorrando tokens y coste.
- Analisis de codebases: ingerir varios ficheros de codigo (hasta ~120k tokens) para tareas de revision, deteccion de bugs o generacion de documentacion tecnica.
- Procesamiento de transcripciones largas: resumir reuniones o entrevistas de varias horas sin truncar el contenido.
- Preprocesamiento para agentes: comprimir la memoria de un agente multi-paso antes de consultar un modelo de mayor capacidad, reduciendo el contexto efectivo.
- Experimentacion academica: servir como baseline de 3B con contexto largo para comparar tecnicas de compresion de contexto frente a otros modelos pequenos.
- Fine-tuning sobre dominio especifico: al ser un modelo pequeno (3,2 B), puede reentrenarse en una sola GPU de 80 GB para tareas verticales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: ~6,4 GB solo para pesos, mas overhead de KV cache; con 120k tokens de contexto el KV cache puede superar los 20-30 GB en funcion de la configuracion de atencion.
- VRAM estimada en cuantizacion 8-bit: ~3,5 GB para pesos; en 4-bit: ~2 GB para pesos.
- GPU recomendadas: A100 80 GB o H100 para contexto completo de 120k en BF16; RTX 4090 (24 GB) suficiente para contexto corto en BF16 o contexto medio en 8-bit.
- Cabe en GPU de consumo (RTX 3090, 4090, 4080) para inferencia con contexto moderado y cuantizacion.
- Opciones de despliegue: vLLM y TGI para servido en GPU; llama.cpp/Ollama solo si se generan pesos GGUF (no incluidos en el repo). El acceso gated complica el despliegue automatizado.
- Latencia y throughput: no disponibles. La arquitectura hibrida MoE de Granite 4.0 esta disenada para reducir coste de inferencia en contextos largos, pero no hay mediciones publicadas para este fine-tune.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `mt_slm_ctx_compress-3b-120k` | ~3,2 B | 120k (segun ID) | `microtensor-submission` (gated) | Hugging Face, acceso restringido |
| `ibm-granite/granite-4.0-h-micro` (base) | ~3 B | no disponible en esta ficha | Apache 2.0 (licencia habitual de Granite) | Hugging Face, acceso abierto |
| Qwen2.5-3B | ~3,1 B | 32k nativo (128k con YaRN) | Apache 2.0 | Hugging Face, acceso abierto |
| Llama-3.2-3B | ~3,2 B | 128k | Llama 3.2 Community License | Hugging Face, acceso abierto |

No hay datos de rendimiento comparativo para el modelo evaluado. La comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Acceso gated: requiere aceptar condiciones en Hugging Face, lo que impide su uso en pipelines automatizados sin gestion de credenciales.
- Licencia `microtensor-submission`: licencia personalizada no estandar; es imprescindible revisar los terminos antes de cualquier uso comercial. No hereda automaticamente la licencia Apache 2.0 del modelo base Granite.
- Cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion por parte de la comunidad.
- Ausencia de model card: sin documentacion de entrenamiento, datos, sesgos o evaluacion.
- Riesgo de alucinacion: inherente a los modelos de 3B; mayor en tareas de razonamiento complejo.
- Ventana de 120k inferida del identificador, no confirmada: el comportamiento real en contextos largos puede degradarse (lost in the middle).
- Idiomas soportados desconocidos: no se puede garantizar calidad en castellano ni en otros idiomas.
- Sin pesos cuantizados publicados: el despliegue en hardware modesto requiere generar GGUF/AWQ a partir de los safetensors.
- Fecha de creacion futura (2026-12-04) en los metadatos: posible artefacto de publicacion; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/microtensor-archive/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Familia Granite de IBM: https://www.ibm.com/granite
- Repositorio Granite en GitHub: https://github.com/ibm-granite
