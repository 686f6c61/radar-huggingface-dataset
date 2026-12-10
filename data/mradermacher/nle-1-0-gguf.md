# mradermacher/NLE-1.0-GGUF

## Resumen

NLE-1.0 es un modelo de lenguaje especializado en ingeniería de redes y configuración de dispositivos Cisco IOS-XE, desarrollado por el usuario a290 y publicado originalmente en Hugging Face. El repositorio que nos ocupa, mradermacher/NLE-1.0-GGUF, es una cuantización GGUF del modelo original, generada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo parte de una arquitectura transformer densa de aproximadamente 8.950 millones de parámetros (8,95B), lo que lo sitúa en la gama de modelos de tamaño medio con posibilidad de despliegue local.

El modelo se ha afinado mediante LoRA sobre el conjunto de datos allenai/tulu-3-sft-mixture, un corpus de instrucciones de propósito general, y se ha especializado en dominios de networking, network-engineering e IOS-XE, según las etiquetas declaradas por el autor. Está orientado exclusivamente al idioma inglés y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en herramientas de automatización de red.

La relevancia de esta ficha radica en que el repositorio GGUF ofrece un abanico amplio de cuantizaciones (desde Q2_K de 4,0 GB hasta f16 de 18,0 GB) y un suplemento multimodal (mmproj), lo que permite desplegar el modelo en estaciones de trabajo e incluso en GPUs de consumo con VRAM limitada, algo poco habitual en modelos especializados en dominios técnicos de red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de un modelo base de ~8,95B parámetros, fine-tuning mediante LoRA) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; además mmproj-f16 y mmproj-Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); el modelo base a290/NLE-1.0 se distribuye en safetensors vía transformers |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 8,95 mil millones de parámetros. Según los metadatos de la model card, se ha obtenido mediante un adaptador LoRA aplicado sobre el modelo base a290/NLE-1.0, y el conjunto de datos de ajuste supervisado declarado es allenai/tulu-3-sft-mixture. No se especifica en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases posteriores de RLHF o DPO.

Las etiquetas del repositorio indican una especialización en networking, network-engineering e IOS-XE, lo que sugiere que el ajuste LoRA incorpora datos o instrucciones orientadas a configuración y diagnóstico de dispositivos Cisco. La cuantización ha sido realizada por mradermacher con la herramienta de conversión de llama.cpp (convert_type hf, quantize_version 2, output_tensor_quantised 1). El repositorio incluye además un suplemento multimodal (mmproj) en precisiones f16 y Q8_0, lo que indica que el modelo base tiene capacidad de procesamiento de imágenes, aunque no se detalla la arquitectura de visión en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés, con orientación a instrucciones técnicas.
- Especialización declarada en ingeniería de redes y configuración de IOS-XE (Cisco).
- Capacidad multimodal potencial: el repositorio incluye ficheros mmproj (f16 y Q8_0), lo que sugiere soporte de entrada de imágenes en el modelo base.
- Soporte de conversación multi-turno (tag conversational en Hugging Face).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso en la información disponible.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Asistencia en configuración de routers y switches Cisco IOS-XE: el modelo puede generar y explicar comandos de configuración, lo que es adecuado por su ajuste específico en IOS-XE y networking.
- Diagnóstico de incidencias de red: puede interpretar salidas de comandos show y proponer pasos de troubleshooting, gracias a su especialización declarada en network-engineering.
- Generación de documentación técnica de red: redacción de procedimientos, runbooks y guías de configuración en inglés para equipos de operaciones.
- Automatización de scripts de aprovisionamiento: apoyo en la creación de plantillas y scripts (Ansible, Python) para despliegue de configuraciones, aunque sin garantía de tool calling nativo.
- Formación y soporte a ingenieros junior: chatbot interno que responde dudas sobre IOS-XE y conceptos de networking en inglés.
- Análisis de configuraciones y auditoría: revisión de ficheros de configuración para detectar malas prácticas o inconsistencias, aprovechando el conocimiento de dominio del ajuste LoRA.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_M (5,8 GB) y Q5_K_M (6,6 GB), puede ejecutarse en GPUs de consumo para entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~4,0 GB; Q3_K_M ~4,8 GB; Q4_K_S ~5,5 GB; Q4_K_M ~5,8 GB; Q5_K_M ~6,6 GB; Q6_K ~7,5 GB; Q8_0 ~9,6 GB; f16 ~18,0 GB (más overhead de contexto y del suplemento mmproj de 0,7-1,0 GB si se usa visión).
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q4/Q5; RTX 4090 24 GB para Q8_0 o f16 con contexto amplio; A100/H100 para despliegues concurrentes o f16 con contextos largos.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 con cuantizaciones Q4_K_M o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI (no confirmado para esta variante GGUF).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| NLE-1.0 (este) | ~8,95B | no disponible | Networking / IOS-XE | Apache 2.0 | GGUF, safetensors |
| Llama 3.1 8B Instruct | 8B | 128K | Generalista | Llama 3.1 Community | GGUF, safetensors |
| Mistral 7B Instruct | 7,3B | 32K | Generalista | Apache 2.0 | GGUF, safetensors |
| Qwen2.5 7B Instruct | 7,6B | 128K | Generalista multilingüe | Apache 2.0 | GGUF, safetensors |

La comparativa se basa en categoría de tamaño (7-9B) y licencia permisiva; no se dispone de datos de rendimiento comparativo para NLE-1.0. Frente a los generalistas, NLE-1.0 ofrece especialización declarada en networking pero carece de documentación pública de benchmarks y de contexto declarado, lo que limita la comparación cuantitativa.

## Limitaciones y advertencias

- El modelo está entrenado y declarado únicamente para inglés; su uso en castellano no está soportado y degradará la calidad.
- No se han publicado benchmarks, por lo que el rendimiento real en tareas de red no está validado de forma independiente.
- Riesgo de alucinación en comandos de configuración IOS-XE: validar siempre las salidas antes de aplicarlas en producción.
- La longitud de contexto no está documentada; no se debe asumir una ventana amplia para conversaciones o configuraciones extensas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- Aunque la licencia es Apache 2.0, el modelo base a290/NLE-1.0 y el dataset tulu-3-sft-mixture pueden tener sus propias condiciones; conviene revisarlas antes de uso comercial.
- El suplemento multimodal (mmproj) sugiere capacidades de visión, pero no se documenta su alcance ni su calidad; no debe asumirse un rendimiento fiable en tareas visuales.
- No se documenta soporte de tool calling ni de agentes; la integración en pipelines automatizados requerirá validación adicional.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/NLE-1.0-GGUF
- Modelo base: https://huggingface.co/a290/NLE-1.0
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/NLE-1.0-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#NLE-1.0-GGUF
- Dataset de ajuste: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
