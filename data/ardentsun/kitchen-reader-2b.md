# ArdentSun/kitchen-reader-2b

## Resumen

kitchen-reader-2b es un modelo derivado de Qwen/Qwen3-VL-2B-Instruct, ajustado por ArdentSun para la lectura de documentos de proveedores de alimentación y bebidas: facturas, albaranes, recibos y notas manuscritas en italiano e inglés. El modelo está pensado para la aplicación Kitchen Receipts y se ha entrenado exclusivamente con documentos inventados, es decir, sintéticos y no reales. Parte de una arquitectura multimodal Qwen3-VL de aproximadamente 1.720 millones de parámetros y se distribuye en formato GGUF con licencia Apache 2.0.

La relevancia del modelo está en su especialización: según la model card, el ajuste eleva la tasa de respuestas exactas del 1,3 % al 77,7 % sobre documentos inventados reservados para evaluación. Es, por tanto, un ejemplo de fine-tuning vertical sobre un modelo base pequeño y multimodal, orientado a extracción estructurada de datos en un dominio muy concreto y con un caso de uso empresarial claro.

No obstante, la información pública es limitada: no se detallan idiomas oficialmente soportados, pipeline, composición del dataset de entrenamiento ni resultados de benchmarks estándar. La ficha refleja únicamente los datos disponibles y marca explícitamente lo que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen3-VL (vision-lenguaje); detalles internos no disponibles |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el repo contiene pesos en formato GGUF); niveles concretos no disponibles |
| Idiomas soportados | Italiano e inglés según la model card; lista oficial de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 4,7 GB) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-VL-2B-Instruct, un transformer multimodal capaz de procesar imagen y texto. Sobre esa base, ArdentSun ha realizado un ajuste específico para lectura de documentos de proveedores del sector alimentario, incluyendo facturas, albaranes, recibos y notas manuscritas en italiano e inglés. La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO.

El dato técnico más relevante publicado es el resultado de la evaluación antes/después sobre documentos inventados reservados: la tasa de respuestas exactas pasa del 1,3 % con el modelo base al 77,7 % tras el ajuste. No se detalla la metodología de evaluación ni el tamaño del conjunto de validación, por lo que la cifra debe interpretarse como un indicador interno del autor más que como un benchmark reproducible de forma independiente.

## Capacidades

- Lectura y extracción de información de documentos de proveedores: facturas, albaranes, recibos y notas manuscritas.
- Procesamiento multimodal de imagen y texto, heredado de Qwen3-VL-2B-Instruct.
- Comprensión de documentos en italiano e inglés según la model card.
- Generación de respuestas conversacionales (etiqueta conversational en Hugging Face).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Modo thinking, visión adicional o audio: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de facturas de proveedores: el modelo puede extraer importes, fechas, proveedor y líneas de producto de facturas escaneadas, reduciendo la introducción manual en sistemas de contabilidad.
- Procesamiento de albaranes en recepción de mercancía: lectura de documentos de entrega para conciliar cantidades y referencias con el pedido, aprovechando su ajuste específico al dominio.
- Gestión de tickets y recibos en restauración: captura de datos de compras menores para control de gastos y categorización automática.
- Transcripción de notas manuscritas de pedidos: interpretación de anotaciones de proveedores o de cocina en italiano e inglés para pasarlas a formato estructurado.
- Automatización de la app Kitchen Receipts: integración directa en el flujo de la aplicación para la que fue entrenado, con salida orientada a datos estructurados.
- Validación y auditoría de gastos: extracción masiva de datos de documentos para detectar discrepancias de precios o duplicados en el ciclo de compras.
- Despliegue en local o en el borde: al ser un modelo de 2B en GGUF, puede ejecutarse en entornos con recursos limitados para procesar documentos sin enviar datos sensibles a la nube.

## Benchmarks y rendimiento

| Metrica | Modelo base | kitchen-reader-2b |
|---|---|---|
| Respuestas exactas en documentos inventados reservados | 1,3 % | 77,7 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica publicada es la comparación antes/después sobre el conjunto de evaluación interno del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 1,72B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 1,5-2,5 GB, pero no hay datos confirmados por el autor.
- GPU recomendadas: no disponibles. Por tamaño, el modelo puede ejecutarse en GPU de consumo, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo y el formato GGUF, aunque no se detallan requisitos oficiales.
- Opciones de despliegue: llama.cpp y Ollama son compatibles con GGUF; vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kitchen-reader-2b | 1,72B | No disponible | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3-VL-2B-Instruct (base) | ~2B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Alternativas de OCR/documento de tamano similar | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Entrenado exclusivamente con documentos inventados: el rendimiento sobre documentos reales puede diferir del 77,7 % reportado, que corresponde a un conjunto sintético.
- Dominio muy restringido: orientado a documentos de proveedores de alimentación y bebidas; su rendimiento fuera de ese ámbito no está evaluado.
- Idiomas: la model card menciona italiano e inglés; no hay lista oficial de idiomas ni evaluación en otras lenguas.
- Riesgo de alucinación en campos numéricos o de identificación, especialmente con documentos manuscritos o de baja calidad.
- No se publican sesgos conocidos, pero al derivar de un modelo base general puede heredar sesgos de este.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-VL-2B-Instruct.
- Información incompleta: no hay datos sobre contexto máximo, cuantizaciones concretas, pipeline ni metodología de evaluación, lo que limita la reproducibilidad.
- Uso en producción: conviene validar con documentos reales del cliente antes de desplegarlo en flujos críticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArdentSun/kitchen-reader-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
