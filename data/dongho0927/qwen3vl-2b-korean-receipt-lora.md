# dongho0927/qwen3vl-2b-korean-receipt-lora

## Resumen

Qwen3-VL-2B Korean Receipt LoRA es un adaptador LoRA de tipo vision-language desarrollado por dongho0927 sobre el modelo base Qwen/Qwen3-VL-2B-Instruct. Su proposito concreto es la extraccion estructurada de informacion de recibos (tickets de compra) en coreano: a partir de una fotografia del ticket, el modelo genera un JSON con campos como nombre de la tienda, fecha, hora, lista de articulos con precio unitario, cantidad e importe, descuento, total, IVA y metodo de pago. Ademas, responde preguntas en lenguaje natural sobre el contenido del recibo.

El adaptador se ha entrenado con un dataset sintetico propio (dongho0927/korean-receipt-synth) de 500 muestras que combinan tareas de extraccion JSON y de control de calidad (QA) sobre el recibo. El entrenamiento es notablemente ligero: 17.432.576 parametros entrenables (0,81 % del total), r=16, alpha=32 y una sola epoca sobre GPU de portatil de 8 GB en 5 minutos y 45 segundos. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia actual reside en que demuestra que un ajuste fino de bajo coste sobre un VLM pequeno (2B) puede llevar la precision media de campos de 0,543 a 0,950 y el F1 de articulos de 0,391 a 0,849 en el dominio de recibos coreanos, manteniendo el modelo base congelado en el codificador visual. Es un ejemplo practico de adaptacion de dominio para digitalizacion documental en un idioma y formato muy especificos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer vision-language Qwen3-VL-2B-Instruct |
| Parametros totales | No disponible (el adaptador LoRA contiene 17.432.576 parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-VL-2B-Instruct) |
| Tipos de cuantizacion | El autor desaconseja 4-bit por perdida de calidad en hangul; recomienda bf16/fp16 |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica exclusivamente sobre el modelo de lenguaje del VLM base; el codificador visual permanece congelado. Las matrices LoRA se insertan en las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, con r=16, alpha=32 y dropout de 0,05. El entrenamiento usa tasa de aprendizaje 2e-4 con scheduler coseno, batch efectivo de 4 (batch 1 con acumulacion de gradiente 4), precision bf16 y una sola epoca sobre 500 muestras (125 pasos). Las imagenes se redimensionan a 512 px en el lado largo.

La perdida se calcula unicamente sobre los tokens de la respuesta del asistente, enmascarando con -100 los tokens de imagen y de prompt. El dataset es completamente sintetico e incluye dos tareas: generacion de JSON estructurado del recibo y respuesta a preguntas sobre su contenido. La perdida de entrenamiento bajo de 0,574 a 0,039. No se menciona uso de RLHF ni DPO; el ajuste es supervisado (SFT) sobre pares imagen-respuesta.

## Capacidades

- Extraccion estructurada a JSON de recibos coreanos: tienda, fecha, hora, articulos (nombre, precio unitario, cantidad, importe), descuento, total, IVA y metodo de pago.
- Respuesta a preguntas (QA) en coreano sobre el contenido del recibo.
- Comprension de imagen (image-text-to-text) mediante el codificador visual del modelo base.
- Generacion conversacional en formato chat (pipeline image-text-to-text, etiqueta conversational).
- Reconocimiento de texto impreso en hangul dentro de imagenes de recibos.
- No se documenta soporte de tool calling ni de razonamiento multi-paso en la informacion disponible.
- Capacidad multilingue limitada al coreano segun la model card.

## Casos de uso

- Digitalizacion de tickets de compra en comercios coreanos: el modelo convierte una foto del recibo en JSON listo para insertar en una base de datos contable, gracias a su formato de salida fijo y a la precision de 0,950 en campos.
- Automatizacion de gastos de empresa: procesar lotes de recibos de empleados en Corea para reembolsos, extrayendo importes, IVA y metodo de pago de forma estructurada.
- Auditoria y conciliacion de caja: comparar el total y el desglose de articulos extraidos con los registros del TPV, usando la precision del 0,950 en el importe total.
- Asistente de consulta sobre recibos: responder preguntas como "cuanto se pago en total" o "que articulos se compraron" mediante la capacidad de QA (precision de 0,850 en informacion clave).
- Integracion en aplicaciones moviles de finanzas personales: el modelo base de 2B y el adaptador de 0,1 GB permiten despliegue en infraestructura modesta, incluida GPU de 8 GB.
- Prototipado rapido de pipelines de document understanding: servir como referencia de ajuste fino de bajo coste (5 minutos en GPU de portatil) para validar un dominio antes de escalar a un modelo mayor.
- Extraccion de datos para analitica de retail: agregar articulos y precios de recibos sinteticos o reales para estudios de cesta de la compra en el mercado coreano.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 20 imagenes sinteticas de test, en bf16 y a 512 px, comparando el modelo base sin ajustar (zero-shot) con el adaptador LoRA:

| Metrica | Zero-shot | LoRA |
|---|---|---|
| Exito de parseo JSON | 1,000 | 1,000 |
| Precision media de campos | 0,543 | 0,950 |
| Precision del importe total | 0,950 | 0,950 |
| F1 de articulos | 0,391 | 0,849 |
| CER de nombres de articulos (menor es mejor) | 0,186 | 0,049 |
| Tasa de coincidencia exacta | 0,000 | 0,450 |
| Precision de informacion clave en QA | 0,450 | 0,850 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 0,1 GB; el modelo base Qwen3-VL-2B-Instruct en bf16 requiere aproximadamente 4-5 GB, por lo que el conjunto cabe en GPU de 8 GB (el autor entreno en una GPU de portatil de 8 GB).
- GPU recomendadas: RTX 3060/4060/4090 y superiores para inferencia en bf16; A100/H100 no necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16/fp16. El autor advierte que la cuantizacion 4-bit degrada el reconocimiento de hangul.
- Opciones de despliegue: transformers con PEFT (PeftModel), pipeline image-text-to-text; no se documenta soporte especifico para vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. El entrenamiento de 125 pasos tardo 5 minutos y 45 segundos en GPU de 8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B Korean Receipt LoRA (este) | Adaptador 17,4 M sobre base 2B | No disponible | Extraccion JSON y QA de recibos coreanos | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-2B-Instruct (base) | 2B | No disponible | VLM generalista | Apache 2.0 | Hugging Face |
| Alternativas especializadas en document understanding | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros adaptadores o modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento y evaluacion exclusivamente con recibos sinteticos; no se realizo evaluacion cuantitativa sobre recibos reales.
- El conjunto de evaluacion es de solo 20 imagenes, por lo que las metricas tienen alta varianza.
- La cuantizacion 4-bit degrada la calidad de reconocimiento de hangul; se recomienda bf16/fp16 en produccion.
- El modelo esta especializado en coreano y en el dominio de recibos; su rendimiento fuera de ese ambito no esta documentado.
- Riesgo de alucinacion en campos no visibles o ilegibles del recibo, comun en modelos de extraccion documental.
- No se documentan sesgos especificos ni evaluaciones de robustez ante imagenes de baja calidad, rotaciones o iluminacion adversa.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3-VL-2B-Instruct.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dongho0927/qwen3vl-2b-korean-receipt-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Dataset: https://huggingface.co/datasets/dongho0927/korean-receipt-synth
- Codigo: https://github.com/DonggHo/receipt-vlm
