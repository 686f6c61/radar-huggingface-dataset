# AceVikings/system-one-qwen3.5-9b-ocr-layout

## Resumen

System One Qwen3.5-9B OCR Layout Experiment es un ajuste fino (fine-tune) experimental del modelo Qwen/Qwen3.5-9B, publicado por el usuario AceVikings bajo licencia Apache 2.0. Su propósito concreto es la extracción de JSON estructurado a partir de texto no estructurado, como transcripciones OCR, hilos de correo electrónico o transcripciones de conversaciones. El modelo recibe en un único mensaje de usuario el texto fuente, la tarea a realizar y un JSON Schema que define la salida esperada.

El checkpoint conserva la arquitectura nativa `Qwen3_5ForCausalLM` con 8.953.803.264 parámetros en pesos BF16 fusionados, e incluye el tokenizador y la plantilla de chat de Qwen, por lo que carga directamente en versiones recientes de Transformers o vLLM. El entrenamiento consistió en un piloto de 1.000 registros con 225 ejemplos sintéticos de facturas y extractos bancarios, variando los diseños OCR y la formulación del esquema, durante 250 actualizaciones de optimizador supervisadas.

Se trata de un checkpoint experimental, sin puntuación verificada de EvalRouter publicada, por lo que debe evaluarse con cautela antes de cualquier uso en producción. Su relevancia radica en ser un ejemplo de especialización ligera sobre un modelo base moderno para tareas de extracción estructurada con salida validable mediante esquema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer causal, familia Qwen3.5) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; compatible con cuantizacion estandar via herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 fusionado) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura nativa `Qwen3_5ForCausalLM`, un transformer causal de la familia Qwen3.5, con 8.953.803.264 parámetros exportados en BF16. La revisión del modelo base utilizada es `Qwen/Qwen3.5-9B` en el commit `c202236235762e1c871ad0ccb60c8ee5ba337b9a`. La exportación incluye el tokenizador y la plantilla de chat de Qwen, lo que facilita su carga directa en Transformers y vLLM.

El ajuste fino se realizó mediante supervisión (SFT) sobre un piloto de 1.000 registros, construido a partir de 225 ejemplos sintéticos de facturas y extractos bancarios con variaciones en los diseños OCR y en la formulación del esquema JSON solicitado. El entrenamiento se prolongó durante 250 actualizaciones de optimizador. No se especifica el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO. El proceso de publicación consistió en fusionar el adaptador ajustado con los pesos base y exportar los pesos y la configuración de generación de texto.

## Capacidades

- Extracción de JSON estructurado a partir de texto libre, guiada por un JSON Schema incluido en el propio mensaje de usuario.
- Procesamiento de transcripciones OCR, hilos de correo electrónico y transcripciones de conversaciones como entradas.
- Generación de texto conversacional propia del modelo base Qwen3.5-9B.
- Cumplimiento de esquema variable: el esquema se proporciona en cada petición, no está fijado en el modelo.
- Modo de extracción en un solo paso mediante `chat_template_kwargs.enable_thinking = false` y temperatura 0.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible; el modelo es de generación de texto.
- Capacidades multilingües: no disponible.

## Casos de uso

- Extracción de datos de facturas: a partir de la transcripción OCR de una factura, el modelo devuelve un JSON con campos como número de factura, fecha, emisor, líneas de detalle e importes, validable contra el esquema solicitado.
- Procesamiento de extractos bancarios: se le pasa el texto OCR de un extracto junto con un esquema de movimientos (fecha, concepto, importe, saldo) y genera la estructura para su ingesta en un sistema contable.
- Enriquecimiento de hilos de correo: dado el texto de una conversación por correo y un esquema de entidades (remitente, asunto, fechas, acciones solicitadas), produce un JSON listo para un CRM.
- Normalización de transcripciones de conversaciones: extrae participantes, temas y acuerdos de una transcripción con un esquema definido por el equipo.
- Pipelines de documentación con validación de esquema: al recibir el esquema en cada petición, se puede integrar en un servicio que valide la salida con un validador JSON Schema antes de persistirla.
- Prototipado rápido de extracción estructurada: al cargar en Transformers o vLLM y requerir temperatura 0 y modo sin etiquetas think, sirve para experimentar con distintos esquemas sin reentrenar.
- Evaluación comparativa de extracción: útil como referencia en pruebas internas de precisión de campos frente a otros modelos de extracción, dado su carácter experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reporta una puntuación verificada de EvalRouter.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos (8.953.803.264 parámetros × 2 bytes), más memoria para KV cache y activaciones.
- VRAM estimada en cuantización de 8 bits: alrededor de 9-10 GB para pesos; en 4 bits, alrededor de 5-6 GB, más overhead.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para BF16 sin cuantizar con contexto amplio.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto moderado; en RTX 3090 (24 GB) de forma ajustada; en GPUs de 16 GB requiere cuantización.
- Opciones de despliegue: Transformers (carga directa según la model card) y vLLM (soporte indicado en la model card); otras herramientas como llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| System One Qwen3.5-9B OCR Layout | 8.953.803.264 | no disponible | Apache 2.0 | Fine-tune experimental para extracción JSON guiada por esquema |
| Qwen/Qwen3.5-9B (base) | no disponible en la información | no disponible | no disponible en la información | Modelo base del que deriva este checkpoint |
| Otros modelos de extracción estructurada | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre este checkpoint y alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint experimental: la model card lo califica como tal y no reporta puntuación verificada de EvalRouter.
- Entrenamiento limitado: solo 1.000 registros, 225 ejemplos sintéticos y 250 actualizaciones de optimizador, lo que limita la generalización.
- La conformidad con el esquema y la precisión de los valores dependen del documento y de los campos solicitados; no hay garantía de cumplimiento estricto del JSON Schema.
- Riesgo de alucinación inherente a los modelos generativos: puede inventar valores ausentes en el texto fuente.
- Sesgos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se documenta el comportamiento multilingüe.
- Longitud de contexto: no disponible; documentos OCR largos pueden exceder la ventana útil.
- Licencia Apache 2.0 permite uso comercial, pero el carácter experimental y la ausencia de evaluación verificada desaconsejan su uso en producción sin validación propia.
- Para extracción en un solo paso se recomienda temperatura 0 y `chat_template_kwargs.enable_thinking = false`; el incumplimiento puede degradar la estabilidad de la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AceVikings/system-one-qwen3.5-9b-ocr-layout
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Revisión del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
