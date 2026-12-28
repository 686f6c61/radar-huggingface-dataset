# Metiutan/ironveil-mdeberta-v3-prompt-injection-v2

## Resumen

IronVeil MDeberta-v3 Prompt Injection v2 es un clasificador de secuencias para deteccion de inyecciones de prompt, desarrollado por el usuario Metiutan y publicado en Hugging Face. Se obtiene mediante ajuste fino del modelo base `microsoft/mdeberta-v3-base` y se distribuye como modelo ONNX cuantizado a INT8, con una arquitectura transformer encoder de tipo DeBERTa-v3.

El modelo resuelve la clasificacion binaria entre entradas benignas y entradas que constituyen inyecciones de prompt, con soporte para texto en indonesio, ingles y cambio de codigo entre ambos idiomas. El repositorio ocupa 0,4 GB e incluye el grafo ONNX, la configuracion con etiquetas explicitas (`0` = BENIGN, `1` = INJECTION) y los ficheros del tokenizer.

Es relevante en el contexto de seguridad de aplicaciones basadas en modelos de lenguaje, donde se necesita un filtro rapido y ligero que pueda desplegarse en entornos aislados. Su publicacion es reciente (28 de diciembre de 2026) y, segun la metadata disponible, no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo DeBERTa-v3 (fine-tune de `microsoft/mdeberta-v3-base`) |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base mdeberta-v3-base tiene aproximadamente 278 millones de parametros, dato del modelo base, no verificado en esta ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | ONNX INT8 con cuantizacion dinamica de pesos lineales (`QUInt8`, opset 14) |
| Idiomas soportados | Indonesia (`id`), ingles (`en`) y cambio de codigo ID-EN |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model.onnx`); el repositorio incluye `config.json` y ficheros del tokenizer |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `microsoft/mdeberta-v3-base`, un encoder transformer basado en DeBERTa-v3, adaptado como clasificador de secuencias binario para la tarea de deteccion de inyecciones de prompt. La salida es una etiqueta discreta con dos clases: BENIGN (indice 0) e INJECTION (indice 1), segun el mapeo `id2label` incluido en la configuracion.

La exportacion se realiza a ONNX con opset 14 y cuantizacion dinamica de los pesos lineales a `QUInt8`, lo que reduce el tamano del artefacto y facilita la ejecucion en CPU o entornos con recursos limitados. No se proporcionan detalles sobre el conjunto de datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de alineacion como RLHF o DPO. Tampoco se documenta si se aplico pruning, destilacion o decodificacion especulativa.

## Capacidades

- Clasificacion binaria de texto en dos etiquetas: BENIGN e INJECTION, con probabilidad asociada para aplicar umbrales configurables.
- Deteccion de inyecciones de prompt en textos y prompts de usuario.
- Soporte multilingue limitado a indonesio e ingles, incluido el cambio de codigo entre ambos idiomas dentro de una misma entrada.
- Exportacion ONNX con inferencia INT8, orientada a despliegues ligeros y entornos aislados.
- Integracion con el proyecto IronVeil mediante variables de entorno (`PROMPT_INJECTION_ENABLED`, `PROMPT_INJECTION_MODEL_ID`, `PROMPT_INJECTION_THRESHOLD`).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni comportamiento de agente. El modelo es un clasificador, no un generador.

## Casos de uso

- Filtrado previo de prompts de usuario: antes de enviar una solicitud a un modelo generativo, el clasificador analiza la entrada y bloquea las que superan un umbral de probabilidad de inyeccion, con el umbral configurable via `PROMPT_INJECTION_THRESHOLD`.
- Pasarela de seguridad en APIs de chat: el modelo se coloca delante del servicio como clasificador de baja latencia para descartar intentos de manipulacion en aplicaciones de atencion al cliente o asistentes internos.
- Despliegue en entornos air-gapped: al estar empaquetado en ONNX INT8 y ocupar 0,4 GB, puede descargarse una vez y ejecutarse localmente apuntando `PROMPT_INJECTION_MODEL_PATH` al directorio del modelo sin acceso a red.
- Moderacion de contenido en plataformas con usuarios indonesios e ingleses: el soporte de ID-EN code-switched permite clasificar mensajes mezclados sin traducirlos previamente.
- Integracion en pipelines de agentes: como capa de defensa previa a la ejecucion de herramientas, el modelo identifica instrucciones maliciosas ocultas en el prompt del usuario.
- Evaluacion de calidad y monitorizacion: las metricas de validacion del autor (F1 de 0,9913, ASR de 0,0130 y FPR benigno de 0,0040) sirven como referencia para calibrar el umbral segun la tolerancia a falsos positivos del sistema.
- Investigacion en seguridad de LLM: el modelo puede usarse como baseline ligero para comparar detectores de inyeccion en entornos con presupuesto computacional reducido.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| F1 | 0,9913 |
| ASR (Attack Success Rate) | 0,0130 |
| FPR sobre entradas benignas | 0,0040 |
| Precision | 0,9956 |
| Recall | 0,9870 |

Los valores corresponden al split de validacion retenido (held-out) segun la model card del autor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni comparativas con otros detectores de inyeccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 0,4 GB en ONNX INT8, por lo que el modelo cabe en la memoria de cualquier GPU de consumo y tambien en CPU.
- GPU recomendadas: no se especifican. Cualquier GPU NVIDIA con soporte ONNX Runtime (por ejemplo, RTX 3060, RTX 4090, A100 o H100) puede ejecutarlo; el cuello de botella sera la latencia de la propia aplicacion, no la capacidad del modelo.
- Compatibilidad con GPU de consumo: si, cabe en tarjetas consumer de gama baja y en ejecucion CPU por el tamano del grafo INT8.
- Opciones de despliegue: ONNX Runtime (formato nativo del artefacto), integracion con el proyecto IronVeil y despliegue local a traves de `PROMPT_INJECTION_MODEL_PATH`. No se documenta soporte especifico de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Metiutan/ironveil-mdeberta-v3-prompt-injection-v2 | Clasificador ONNX INT8 de inyeccion de prompt | No disponible (base con ~278M parametros) | No disponible | F1 0,9913 en validacion propia | MIT | Hugging Face, 0 descargas registradas |
| microsoft/mdeberta-v3-base | Modelo base encoder multilingue | ~278M parametros (dato publico del base) | No disponible en esta ficha | No aplica (no es clasificador de inyeccion) | MIT | Hugging Face |
| Otros detectores de prompt injection | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos sobre modelos comparables de la misma tarea en la informacion proporcionada. La unica alternativa documentada es el modelo base del que deriva.

## Limitaciones y advertencias

- Cobertura linguistica restringida a indonesio e ingles, incluido cambio de codigo; el comportamiento en otros idiomas, como el castellano, no esta documentado.
- La validacion se realizo sobre un split retenido propio del autor; no hay evaluacion independiente ni comparativas publicas, por lo que las metricas deben tratarse como referencia interna.
- El repositorio no registra descargas ni valoraciones en la fecha de consulta; no hay informacion sobre uso en produccion.
- La longitud de contexto del clasificador no se especifica; entradas muy largas podrian truncarse y afectar la deteccion.
- Riesgo de alucinacion: no aplica directamente, al ser un clasificador binario, pero los falsos positivos (FPR benigno de 0,0040 en validacion) pueden bloquear prompts legitimos si el umbral es agresivo.
- No se documentan sesgos conocidos ni la composicion del dataset de entrenamiento, lo que dificulta evaluar la robustez frente a ataques adversariales.
- Licencia MIT, permisiva para uso comercial, pero se recomienda revisar el proyecto IronVeil y los terminos del modelo base `microsoft/mdeberta-v3-base`.
- La cuantizacion INT8 puede introducir ligeras diferencias de prediccion frente al modelo original en fp32; no se proporcionan metricas del modelo sin cuantizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Metiutan/ironveil-mdeberta-v3-prompt-injection-v2
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Proyecto IronVeil: https://github.com/Mettyoutan/ironveil
