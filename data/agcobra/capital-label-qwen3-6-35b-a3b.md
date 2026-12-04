# AGCobra/Capital-Label-Qwen3.6-35B-A3B

## Resumen

Capital-Label-Qwen3.6-35B-A3B es un ajuste fino mediante LoRA del modelo Qwen3.6-35B-A3B de Alibaba, publicado por el usuario AGCobra bajo licencia Apache 2.0. El modelo está especializado en la extracción de datos de documentos financieros, concretamente en la recuperación de información de notificaciones de capital call y distribution notice, documentos habituales en el sector del capital riesgo y los fondos de inversión. Se distribuye tanto en formato GGUF como en safetensors y mantiene la modalidad de entrada imagen-texto del modelo base.

El modelo conserva la arquitectura del Qwen3.6-35B-A3B original, con aproximadamente 34.660 millones de parámetros totales según los pesos en safetensors, y está pensado para tareas de extracción documental (document extraction) en pipelines de procesamiento de documentos escaneados o en PDF. El ajuste se realizó durante tres épocas con LoRA, lo que sugiere un coste de entrenamiento moderado y un cambio acotado en los pesos respecto al modelo base.

La relevancia del modelo es acotada y muy específica: no es un modelo de propósito general, sino una herramienta de nicho para automatizar la lectura de notificaciones de fondos. El autor lo marca explícitamente como trabajo en curso (WIP) y la model card es mínima, sin detallar composición del dataset, hiperparámetros ni resultados de evaluación. Para cualquier uso en producción conviene tratarlo como un punto de partida a validar, no como un componente listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen3.6-35B-A3B (detalles no disponibles) |
| Parametros totales | 34.660.610.688 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B y se ajusta mediante LoRA durante tres épocas para la tarea de recuperación de información en notificaciones de capital call y distribution notice. La model card no especifica la arquitectura interna del modelo base (tipo de atención, si es denso o MoE, ni la longitud de contexto), por lo que estos datos deben consultarse en la ficha del modelo original de Qwen. El pipeline declarado es image-text-to-text, lo que indica que el ajuste conserva la capacidad de procesar imágenes, presumiblemente documentos escaneados.

No se detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación adicionales como RLHF o DPO. El autor remite a un archivo instruction.txt para el uso específico, pero su contenido no está disponible en la información proporcionada. Los únicos artefactos de entrenamiento mencionados son unas gráficas de estadísticas de entrenamiento (training_graphs.png).

## Capacidades

- Extracción de información de documentos financieros: notificaciones de capital call y distribution notice.
- Procesamiento de entrada imagen-texto, heredado del modelo base, apto para documentos escaneados.
- Generación de texto conversacional, según la etiqueta conversational.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Capacidades de razonamiento, código o matemáticas del modelo base: no documentadas para este ajuste.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Automatización de back office en gestoras de fondos: el modelo puede leer notificaciones de capital call recibidas en PDF o imagen y extraer importes, fechas y datos de la sociedad gestora, reduciendo la introducción manual en el sistema de gestión.
- Conciliación de distribution notices: extracción estructurada de los importes distribuidos y las fechas de pago para cruzarlos con los registros contables del fondo.
- Digitalización de archivos históricos: procesamiento por lotes de notificaciones escaneadas para poblar una base de datos de eventos de capital.
- Asistencia a equipos de compliance: generación de resúmenes de las notificaciones recibidas para su revisión y archivo.
- Validación de datos extraídos: uso del modelo como extractor inicial y comparación con reglas de negocio para detectar discrepancias en los importes.
- Prototipado de pipelines documentales: al estar disponible en GGUF, permite desplegar una versión cuantizada en infraestructura modesta para pruebas de concepto antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 34.660 millones de parámetros, en FP16 se necesitan aproximadamente 69 GB de VRAM; en cuantizaciones GGUF de 8 bits, alrededor de 35 GB; en 4 bits, en torno a 18-20 GB.
- GPU recomendadas: A100 80 GB o H100 para FP16; A100 40 GB o L40S para cuantizaciones de 8 bits; RTX 4090 (24 GB) para cuantizaciones de 4 bits.
- Cabe en GPU de consumo: sí, en cuantizaciones de 4 bits en RTX 4090 o RTX 3090; en 8 bits requiere GPUs de 40 GB o superiores.
- Opciones de despliegue: llama.cpp u Ollama para los pesos GGUF; vLLM o TGI para los safetensors, siempre que la arquitectura del modelo base esté soportada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Capital-Label-Qwen3.6-35B-A3B | 34,66 B | no disponible | Apache 2.0 | safetensors, GGUF | Ajuste LoRA para extracción de documentos financieros |
| Qwen3.6-35B-A3B (base) | 34,66 B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo generalista del que deriva este ajuste |
| Alternativas especializadas en extracción documental | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Modelo marcado como trabajo en curso (WIP) por el autor; no debe considerarse estable para producción.
- La model card no documenta el dataset de entrenamiento ni los hiperparámetros, lo que impide evaluar el riesgo de sobreajuste a un conjunto concreto de documentos.
- Riesgo de alucinación en la extracción de importes y fechas: cualquier dato extraído debe validarse contra el documento original.
- Capacidades multilingües no documentadas; el ajuste puede degradar el rendimiento en idiomas distintos del usado en el entrenamiento.
- No hay resultados de benchmarks ni evaluación cuantitativa publicada.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen para uso comercial.
- El modelo está especializado en un tipo muy concreto de documento financiero; su uso fuera de ese dominio no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AGCobra/Capital-Label-Qwen3.6-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
