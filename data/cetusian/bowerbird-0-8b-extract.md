# cetusian/bowerbird-0.8b-extract

## Resumen

Bowerbird-0.8b-extract es un adaptador LoRA entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario cetusian. Su proposito es convertir documentos no estructurados (correos, recibos, escaneos de credenciales, avisos escolares) en objetos JSON que cumplen exactamente el esquema proporcionado en el prompt de sistema. El modelo resuelve un problema concreto: los modelos pequenos tienden a devolver el propio esquema rellenado en lugar del objeto de datos, o a copiar fechas y horas sin normalizar.

La relevancia radica en su tamano (0.8B parametros) y en el metodo de entrenamiento: 60 pasos de GRPO en una sola GPU (L40S, 27 minutos) elevan la precision por campo del 67.6% al 87.8% sobre 500 documentos de evaluacion. El adaptador tiene rango LoRA 16 y se distribuye como pesos PEFT en safetensors, lo que permite ejecutarlo en un portatil. El contexto de entrenamiento es de 2.048 tokens, suficiente para documentos de hasta unos 2.000 tokens mas la respuesta.

El modelo se apoya en el dataset LiquidAI/structured-extraction (Apache-2.0), con 6.000 documentos de entrenamiento y 500 de test en 30 tipos documentales y 16 idiomas, cada uno con un JSON Schema de 6 a 13 campos de primer nivel. La licencia del adaptador es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-0.8B) con adaptador LoRA (rank 16) |
| Parametros totales | 0.8B (modelo base); parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (contexto de entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | No disponible (pesos PEFT en safetensors; cuantizacion posible via el base, no documentada) |
| Idiomas soportados | 16 idiomas en el dataset de entrenamiento (lista concreta no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-0.8B, un transformer decoder-only de 0.8B parametros. El entrenamiento utiliza GRPO, un algoritmo de aprendizaje por refuerzo sin modelo critico que estima la ventaja relativa dentro de un grupo de rollouts. La recompensa es la fraccion de campos de primer nivel cuyo valor normalizado coincide con el gold (fechas en YYYY-MM-DD, horas en HH:MM, importes como numeros); un JSON invalido puntua 0. Se entrenaron 60 pasos con 16 documentos y 8 rollouts por paso, respuestas de hasta 512 tokens, modo thinking desactivado y LoRA de rango 16, todo en una L40S durante 27 minutos.

El dataset de entrenamiento son los 5.888 documentos de LiquidAI/structured-extraction que caben en 2.048 tokens con espacio para la respuesta. La evaluacion usa los 500 documentos de test completos, de los cuales 14 no caben y se cuentan como fallo antes y despues. El esquema JSON va en el prompt de sistema y el documento en el mensaje de usuario. La innovacion principal es el uso de RL con recompensa a nivel de campo para corregir dos fallos sistematicos del base: devolver el esquema rellenado en lugar del objeto, y no normalizar formatos de fecha y hora.

## Capacidades

- Extraccion de datos estructurados: convierte documentos textuales en JSON conforme a un schema arbitrario proporcionado en el prompt de sistema.
- Normalizacion de valores: fechas a YYYY-MM-DD, horas a HH:MM e importes a numeros.
- Procesamiento multilingue: entrenado sobre documentos en 16 idiomas, incluidos aleman, coreano y otros no detallados.
- Generacion de texto general: hereda las capacidades del base Qwen3.5-0.8B.
- Modo thinking desactivado por recomendacion del autor (enable_thinking=False).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso agentico.
- No se documenta soporte de vision ni audio; la entrada es exclusivamente texto.

## Casos de uso

- Digitalizacion de recibos y facturas: el modelo recibe el texto OCR de un recibo y un schema con campos como comercio, fecha, importe e impuestos, y devuelve el JSON normalizado. Adecuado por su normalizacion de fechas e importes y su bajo coste de inferencia.
- Procesamiento de correos para CRM: extraer remitente, empresa, telefono y direccion de correos comerciales usando un schema de contacto; el ejemplo de la model card (tarjeta de contacto alemana) demuestra este flujo.
- Gestion de avisos escolares: extraer fechas, horas de inicio y eventos de notificaciones escolares multilingues, con normalizacion de horas como "08:40".
- Escaneo de credenciales de eventos: convertir insignias y tarjetas de identificacion en registros JSON con nombre, cargo, empresa y datos de contacto.
- Pipelines ETL ligeros en local: ejecutable en un portatil o en una unica GPU consumer, permite procesar lotes de documentos sin enviar datos a servicios externos, util para datos sensibles.
- Extraccion con esquemas dinamicos: al recibir el schema en el prompt de sistema, un mismo despliegue sirve para multiples tipos documentales (30 tipos en el dataset) sin reentrenar.
- Preprocesamiento para RAG o bases de datos: estructurar documentos antes de indexarlos, generando campos consultables a partir de texto libre.

## Benchmarks y rendimiento

| Modelo / paso | Campos correctos en 500 documentos de test |
|---|---|
| Base Qwen3.5-0.8B | 67.6% |
| Adaptador tras 20 pasos GRPO | 84.5% |
| Adaptador tras 40 pasos GRPO | 86.4% |
| Adaptador tras 60 pasos GRPO | 87.8% |

Validacion externa con transformers + peft sobre los primeros 48 documentos de test (decodificacion greedy): 77.6% antes y 91.6% despues; 2 de los 48 empeoraron. La metrica es la fraccion de campos de primer nivel correctos; un JSON invalido puntua 0. Los 14 documentos que no caben en contexto cuentan como fallo en ambas mediciones. Resultado de una sola ejecucion con una sola semilla.

## Requisitos de hardware

- VRAM estimada: el modelo base de 0.8B en bfloat16 ocupa aproximadamente 1.6 GB de pesos; con el adaptador LoRA y overhead de inferencia, cabe holgadamente en GPUs con 4-6 GB. En cuantizacion de 4 bits cabria en menos de 1 GB, aunque no se documentan pesos cuantizados.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; el entrenamiento se realizo en una L40S.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 6 GB o mas, y potencialmente en CPU para lotes pequenos.
- Opciones de despliegue: transformers + peft (metodo documentado por el autor); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador, aunque podrian funcionar fusionando el adaptador con el base y convirtiendo a GGUF.
- Latencia y throughput: no disponibles. El entrenamiento de 60 pasos tardo 27 minutos en una L40S con 16 documentos y 8 rollouts por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Extraccion JSON | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bowerbird-0.8b-extract | 0.8B (LoRA) | 2.048 tokens | 87.8% campos correctos | Apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen3.5-0.8B (base) | 0.8B | No disponible | 67.6% campos correctos | No disponible | Hugging Face |
| Alternativas especializadas en extraccion JSON de 0.5-1B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados de otros adaptadores comparables sobre el mismo dataset en la informacion proporcionada.

## Limitaciones y advertencias

- La metrica solo evalua campos de primer nivel: dentro de listas (asistentes, lineas de pedido) un pequeno error invalida todo el campo, y el modelo a veces aplana listas de objetos en listas de cadenas.
- Documentos limitados a unos 2.000 tokens, el contexto de entrenamiento; los 14 documentos de test que exceden ese limite se cuentan como fallo.
- Resultados de una sola ejecucion con una sola semilla; no hay intervalos de confianza ni validacion multi-semilla.
- Riesgo de alucinacion inherente a modelos de 0.8B: puede inventar valores cuando el documento es ambiguo o el campo no aparece.
- Sesgos no evaluados: no se documenta analisis de sesgos por idioma, genero o geografia, pese a entrenar en 16 idiomas.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe verificarse por separado.
- El adaptador no incluye pesos del base: es necesario descargar Qwen/Qwen3.5-0.8B ademas del adaptador.
- El autor referencia el identificador "cetusian/qwen3.5-0.8b-doc-extract-grpo" en el codigo de ejemplo, distinto del ID del repositorio "cetusian/bowerbird-0.8b-extract"; conviene verificar cual cargar.
- Requiere desactivar el modo thinking (enable_thinking=False) para reproducir los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cetusian/bowerbird-0.8b-extract
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/LiquidAI/structured-extraction
- Motor de entrenamiento Surogate: https://github.com/invergent-ai/surogate
- Entorno de extraccion: https://github.com/invergent-ai/surogate/blob/main/environments/doc-extract/doc_extract.py
- Configuraciones del kit: https://github.com/invergent-ai/surogate/blob/main/examples/kits/extract
- Documentacion del ejemplo: https://docs.surogate.ai/engine/examples/kits/extract/
