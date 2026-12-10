# Mahesh-Nallada/vlm-receipt-extraction-lora

## Resumen

vlm-receipt-extraction-lora es un adaptador LoRA de ajuste supervisado (SFT) construido sobre Qwen2.5-VL-3B-Instruct, el modelo vision-lenguaje de 3.000 millones de parametros de la familia Qwen2.5 de Alibaba. Lo publica el usuario Mahesh-Nallada en Hugging Face y su proposito declarado, segun el identificador y el nombre del proyecto de Weights & Biases, es la extraccion de informacion estructurada a partir de imagenes de recibos y tickets de compra. No es un modelo completo: es un conjunto de pesos delta (adaptador) que debe cargarse junto al modelo base cuantizado en 4 bits publicado por Unsloth.

El interes practico reside en que demuestra un flujo de trabajo de bajo coste para especializar un VLM pequeno en una tarea documental concreta: el modelo base de 3B cabe en GPU de consumo, y el entrenamiento se realizo con Unsloth y TRL, herramientas orientadas a reducir memoria y tiempo de ajuste. Para equipos que necesitan digitalizar recibos sin enviar imagenes a APIs externas, este tipo de adaptador es una alternativa reproducible y desplegable en infraestructura propia.

La ficha se enfrenta, no obstante, a una limitacion importante: la model card es practicamente la plantilla autogenerada por TRL y no documenta el dataset de entrenamiento, el numero de pasos, los hiperparametros ni resultados de evaluacion. Ademas, el ejemplo de codigo de la model card es generico y no ilustra el uso multimodal real. Todo dato no presente en la informacion disponible se marca como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer vision-lenguaje Qwen2.5-VL-3B-Instruct |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 3.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del adaptador; heredada del modelo base Qwen2.5-VL-3B-Instruct |
| Tipos de cuantizacion | Modelo base en bnb-4bit (4 bits); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | en, id (segun metadatos del repositorio) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en formato transformers/bnb-4bit |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-3B-Instruct, un transformer decoder-only con codificador visual integrado que procesa imagenes y texto en una unica secuencia. El repositorio base empleado es la version cuantizada en 4 bits de Unsloth, lo que permite cargar el modelo en GPUs con poca VRAM durante el entrenamiento y la inferencia. El adaptador en si es un conjunto de matrices de bajo rango (LoRA) entrenadas con PEFT 0.20.0.

El entrenamiento se realizo mediante SFT con TRL 1.13.0, Transformers 5.16.1, PyTorch 2.11.0+cu128 y Unsloth, y existe un run publico en Weights & Biases bajo el proyecto vlm-receipt-extraction. La model card no especifica el volumen del dataset, su composicion, la longitud de las secuencias, el rango de LoRA, la tasa de aprendizaje ni el numero de epocas. Tampoco indica si hubo etapas de preferencia (DPO/RLHF) posteriores al SFT; por el etiquetado, cabe asumir que no. No se documenta ninguna innovacion tecnica adicional mas alla del uso de cuantizacion 4-bit y LoRA para abaratar el ajuste.

## Capacidades

- Extraccion de campos estructurados de imagenes de recibos y tickets, segun el proposito declarado del proyecto de entrenamiento.
- Procesamiento conjunto de imagen y texto heredado de Qwen2.5-VL-3B-Instruct (entrada multimodal).
- Generacion de texto conversacional en formato chat, con soporte de turnos multi-turno segun la plantilla del modelo base.
- Idiomas declarados: ingles e indonesio; el resto de idiomas del modelo base no estan garantizados tras el ajuste.
- Soporte de tool calling y function calling: no documentado para el adaptador; el modelo base Qwen2.5-VL lo soporta, pero el ajuste puede haber degradado esta capacidad.
- Razonamiento multi-paso y uso como agente: no documentado; sin evaluacion especifica.
- Modo thinking explicito: no disponible en esta variante.
- Capacidades de audio o video: no disponibles.

## Casos de uso

- Digitalizacion de tickets en aplicaciones de finanzas personales: el adaptador recibe la foto del recibo y devuelve campos como comercio, fecha, importe y lineas de detalle en JSON, lo que permite conciliar gastos sin introduccion manual.
- Automatizacion contable para pymes: integrado en un pipeline que procesa lotes de facturas simplificadas y vuelca los datos a un ERP, reduciendo el trabajo de transcripcion.
- Gestion de gastos de viaje: el empleado fotografia el recibo desde el movil y el modelo extrae los campos necesarios para la nota de gastos, con el modelo ejecutandose en servidor propio para cumplir politicas de datos.
- Verificacion de reembolsos en comercio electronico: el servicio de atencion al cliente adjunta el recibo y el modelo comprueba importe y fecha antes de aprobar la devolucion.
- Extraccion on-premise para sectores regulados: al ser un modelo de 3B con licencia Apache-2.0, puede desplegarse en infraestructura interna sin enviar imagenes de documentos a terceros.
- Prototipado rapido de pipelines OCR+LLM: sirve como componente de extraccion en pruebas de concepto donde se compara la salida estructurada del VLM con la de un OCR clasico mas postprocesado.
- Base para ajuste adicional: al ser un adaptador LoRA, un equipo puede continuar el entrenamiento con su propio corpus de recibos y dominios (por ejemplo, tickets de restaurante o albaranes) partiendo de estos pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exactitud de extraccion de campos, F1 por campo, ni comparaciones con OCR especializados o con el modelo base sin ajustar.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base cuantizado en 4 bits ocupa aproximadamente 2-3 GB de pesos; con cache KV, procesamiento de imagenes y overhead de runtime, se estima un consumo de 6-10 GB, aunque no hay medicion publicada para este adaptador.
- GPU recomendadas: RTX 3090, RTX 4090, L4, A10G, A100 o H100. Para lotes grandes de imagenes de alta resolucion conviene partir de 24 GB.
- GPU de consumo: si, cabe en tarjetas de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB) usando el base en 4 bits y secuencias cortas.
- Opciones de despliegue: transformers + PEFT (carga del adaptador sobre el base), vLLM con soporte de adaptadores LoRA, TGI y entornos tipo Ollama/llama.cpp solo si se convierte el modelo fusionado a GGUF, lo que no esta documentado.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vlm-receipt-extraction-lora (este) | 3B (base) + adaptador LoRA | No disponible | Extraccion de recibos | Apache-2.0 | Hugging Face, 12 descargas |
| Qwen2.5-VL-3B-Instruct (base sin ajustar) | 3B | No disponible en la informacion | VLM generalista | Apache-2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-VL-7B-Instruct | 7B | No disponible en la informacion | VLM generalista de mayor capacidad | Apache-2.0 | Hugging Face |
| Donut (OCR documental especializado) | ~0,2B | No disponible en la informacion | Extraccion de documentos | MIT | Hugging Face |

La comparacion con Donut es la mas pertinente en coste: un modelo especializado de menor tamano puede igualar o superar a un VLM generalista en extraccion de campos de documentos, pero no ofrece conversacion libre ni generalizacion a otras tareas. Frente al Qwen2.5-VL-3B sin ajustar, este adaptador deberia mejorar en el dominio de recibos, aunque no hay datos publicados que lo confirmen.

## Limitaciones y advertencias

- Ausencia total de evaluacion: no hay metricas de exactitud, por lo que no puede afirmarse que el ajuste mejore al modelo base en la tarea objetivo.
- Documentacion insuficiente: se desconoce el dataset, el numero de ejemplos, los hiperparametros y el rango LoRA, lo que dificulta reproducir o auditar el entrenamiento.
- Riesgo de alucinacion en campos numericos: en extraccion de importes y fechas, un VLM puede generar valores plausibles pero incorrectos; se recomienda validacion posterior y reglas de negocio.
- Ambito limitado: el adaptador esta entrenado para recibos; su rendimiento en otros documentos (facturas complejas, albaranes manuscritos) es incierto.
- Cobertura idiomatica restringida a en e id; los recibos en castellano no estan cubiertos de forma declarada.
- Dependencia del modelo base cuantizado de Unsloth: el adaptador debe cargarse sobre esa variante concreta; mezclarlo con otros pesos puede degradar resultados.
- El ejemplo de codigo de la model card no es funcional para uso multimodal (no pasa imagenes), por lo que no sirve como guia de integracion.
- Licencia Apache-2.0 permisiva para uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la licencia del modelo base y de los datos de entrenamiento, no documentados.
- Popularidad muy baja (12 descargas, 0 likes) y fechas de creacion y actualizacion poco habituales en los metadatos; tratar como experimento, no como modelo de produccion consolidado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mahesh-Nallada/vlm-receipt-extraction-lora
- Modelo base (Unsloth, 4-bit): https://huggingface.co/unsloth/Qwen2.5-VL-3B-Instruct-bnb-4bit
- Run de entrenamiento en Weights & Biases: https://wandb.ai/maheshnallada/vlm-receipt-extraction/runs/53y712io
- Repositorio TRL: https://github.com/huggingface/trl
- Repositorio Unsloth: no disponible en la informacion proporcionada
- Paper de Qwen2.5-VL: no disponible en la informacion proporcionada
- Demo: no disponible
