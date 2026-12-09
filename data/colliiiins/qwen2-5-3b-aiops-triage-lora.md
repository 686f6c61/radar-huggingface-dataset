# colliiiins/qwen2.5-3b-aiops-triage-lora

## Resumen

El modelo `colliiiins/qwen2.5-3b-aiops-triage-lora` es un adaptador LoRA (PEFT) desarrollado por el usuario colliiiins sobre el modelo base `Qwen/Qwen2.5-3B-Instruct`. Su proposito es especializar un modelo de lenguaje de 3.000 millones de parametros en la triage automatizada de incidentes de nivel 1 en entornos SRE/AIOps: recibe un log de error de infraestructura o aplicacion y devuelve un objeto JSON estrictamente validado con campos como categoria, severidad, confianza, servicio afectado, causa raiz, paso de remediacion y consulta para RAG de documentacion.

El adaptador se entrena con QLoRA de 4 bits sobre 1.200 logs de incidentes sanitizados (ClickHouse, Kubernetes, Docker, Python, Linux), usando perdida de solo completacion (`assistant_only_loss=True`) para que los gradientes se calculen unicamente sobre los tokens del JSON objetivo. El resultado es un adaptador de ~115 MB que se combina con el modelo base de 3B, lo que permite desplegarlo en hardware modesto, incluida una unica GPU T4 durante el entrenamiento.

La relevancia actual reside en su enfoque de salida estructurada y su comportamiento de abstencion controlado: ante logs truncados o sin diagnostico explicito, el modelo emite `category: "UNKNOWN_CONTEXT"` y `confidence: "low"` en lugar de alucinar una causa raiz. Esto lo hace adecuado para pipelines de triage donde la validacion Pydantic v2 y la revision humana son obligatorias antes de ejecutar cualquier remediacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (modelo base Qwen2.5-3B-Instruct) + adaptador LoRA PEFT |
| Parametros totales | 3.000 millones (modelo base); adaptador LoRA de ~115 MB |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento usa `max_length=768`) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 QLoRA con doble cuantizacion; inferencia en float16 segun el ejemplo de la model card |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`), formato PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el transformer causal Qwen2.5-3B-Instruct mediante LoRA con rango `r=8`, `lora_alpha=16` y `lora_dropout=0.05`, con modulos objetivo `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`. El entrenamiento se realizo en regimen 4-bit NF4 QLoRA (`bnb_4bit_compute_dtype=float16`, doble cuantizacion, sin fp16 ni bf16), con optimizador de tasa de aprendizaje `2e-4`, tamano de batch efectivo 16 (4 x 4 de acumulacion de gradientes), una epoca y `max_length=768`. El entrenamiento completo duro aproximadamente 21,6 minutos en una unica NVIDIA Tesla T4, con 75 pasos de optimizacion y 481.189 tokens objetivo.

Los datos de entrenamiento consisten en 1.200 logs de incidentes sanitizados generados a partir de plantillas de infraestructura aisladas: codigos de error de ClickHouse, `OOMKilled` e Ingress timeouts de Kubernetes, permisos del demonio de Docker, excepciones de Python y logs de ruido truncados, enriquecidos con contexto explicito de blast radius y SLA (`env=prod`, `P1_CRITICAL`..`P4_INFO`). El preprocesamiento incluye enmascaramiento por regex de URIs de base de datos, contrasenas, claves API, JWT, claves AWS, correos, direcciones IPv4 y rutas de usuario, ademas de truncamiento head-tail de tokens (25% de contexto inicial de comando y 75% de traceback final). La innovacion tecnica principal es el enmascaramiento de perdida solo en la respuesta (`assistant_only_loss=True` via TRL `SFTConfig`), de modo que los gradientes se calculan estrictamente sobre los tokens del JSON objetivo y no sobre el prompt de entrada.

## Capacidades

- Generacion de JSON estructurado y determinista conforme a un esquema Pydantic v2 con siete campos: `category`, `severity`, `confidence`, `service_name`, `root_cause`, `remediation_step` y `suggested_docs_query`.
- Clasificacion de incidentes en seis categorias: `OOM_MEMORY`, `NETWORK_TIMEOUT`, `AUTH_PERMISSION`, `SYNTAX_CONFIG`, `DATABASE_STORAGE` y `UNKNOWN_CONTEXT`.
- Asignacion de niveles de severidad SLA internos (`SEV-1` a `SEV-4`).
- Extraccion de causa raiz y propuesta de pasos de remediacion a partir de tracebacks y logs de error.
- Generacion de consultas de recuperacion para sistemas RAG de documentacion tecnica mediante el campo `suggested_docs_query`.
- Comportamiento de abstencion calibrado: emite `UNKNOWN_CONTEXT` y `confidence: low` ante logs truncados o sin diagnostico explicito.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Triage automatizado de nivel 1 en SRE: el modelo recibe un log de error sanitizado y devuelve un ticket JSON con categoria, severidad y causa raiz, reduciendo el tiempo de clasificacion manual en guardias de on-call. Es adecuado porque su salida esta disenada para validacion Pydantic v2 directa.
- Bots de triage en PagerDuty o Slack: integrado en un microservicio FastAPI, el adaptador puede procesar alertas entrantes y enrutarlas segun la severidad `SEV-1`..`SEV-4` antes de que un ingeniero las revise.
- Enriquecimiento de pipelines de alertas: cada alerta se convierte en un objeto estructurado con `service_name` y `root_cause`, lo que facilita la correlacion automatica entre incidentes y servicios afectados.
- Generacion de consultas para RAG de documentacion: el campo `suggested_docs_query` alimenta un motor de recuperacion sobre runbooks y documentacion tecnica, acelerando la busqueda de procedimientos de remediacion.
- Clasificacion de logs de Kubernetes y Docker: el modelo esta entrenado especificamente con eventos `OOMKilled`, timeouts de Ingress y errores de permisos del demonio de Docker, por lo que cubre los fallos mas frecuentes en clusters gestionados.
- Analisis de errores de ClickHouse y bases de datos: detecta codigos de error de ClickHouse y problemas de almacenamiento, proponiendo pasos de remediacion revisables por el ingeniero de guardia.
- Filtrado previo en sistemas de observabilidad: desplegado detras de un filtro determinista de PII y secretos, puede preclasificar grandes volumenes de logs antes de que lleguen a un sistema de ticketing, con validacion de esquema como puerta de calidad.

## Benchmarks y rendimiento

La model card describe una evaluacion sobre un holdout sin fuga de datos (`golden_eval.jsonl`, 600 muestras de 6 plantillas de incidentes no vistas en entrenamiento) con `temperature=0.0`, midiendo validez de JSON crudo, validez de esquema Pydantic, exactitud de categoria y Macro-F1. Sin embargo, la informacion proporcionada no incluye los valores numericos de estos resultados.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3B en float16 requiere aproximadamente 6 GB de VRAM; el adaptador LoRA anade ~115 MB. En cuantizacion de 4 bits el modelo base puede ocupar alrededor de 2-3 GB, aunque la model card solo documenta la carga en float16.
- GPU recomendadas: NVIDIA Tesla T4 (validada durante el entrenamiento), asi como GPUs consumer con al menos 8 GB de VRAM para inferencia en float16.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con 8 GB o mas de VRAM en float16; en 4 bits cabria en GPUs con 4-6 GB.
- Opciones de despliegue: la model card documenta carga via `transformers` + `peft` (`PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; al ser un adaptador PEFT sobre un modelo transformers, seria necesario fusionar el adaptador o usar un servidor compatible con PEFT.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks numericos ni de comparaciones directas en la informacion proporcionada. Se ofrece una comparacion estructural con alternativas de la misma categoria (modelos pequenos para tareas de clasificacion y extraccion estructurada):

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| colliiiins/qwen2.5-3b-aiops-triage-lora | 3B (base) + LoRA | no disponible | Triage AIOps con salida JSON | Apache 2.0 | safetensors (PEFT) |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32.768 tokens (segun especificaciones publicas de Qwen2.5) | Proposito general, instrucciones | Apache 2.0 | safetensors, GGUF |
| Modelos de clasificacion BERT-like (p. ej. DeBERTa) | 0,1-1,5B | 512 tokens tipicamente | Clasificacion de texto | Variable | safetensors |

La ventaja del adaptador frente al modelo base es la salida JSON estrictamente validada y el comportamiento de abstencion; su desventaja es el dominio limitado a seis categorias y el idioma ingles. No se dispone de datos de rendimiento comparativo para cuantificar la mejora.

## Limitaciones y advertencias

- Cobertura de dominio limitada: entrenado solo en seis categorias (`OOM_MEMORY`, `NETWORK_TIMEOUT`, `AUTH_PERMISSION`, `SYNTAX_CONFIG`, `DATABASE_STORAGE`, `UNKNOWN_CONTEXT`) y en stacks concretos (ClickHouse, Kubernetes, Docker, Python, Linux). Tracebacks propietarios no vistos pueden requerir adaptacion adicional.
- Riesgo de alucinacion: mitigado por el comportamiento de abstencion entrenado, pero no eliminado; la validacion Pydantic v2 y la revision humana siguen siendo necesarias.
- Privacidad: no deben pasarse logs sin enmascarar con contrasenas, URIs de base de datos, JWT, claves API o PII; se requiere un filtro determinista de sanitizacion aguas arriba.
- Ejecucion autonoma: los comandos CLI generados en `remediation_step` deben ser revisados por un ingeniero de guardia o ejecutarse en un sandbox aislado (human-in-the-loop).
- Idioma: solo ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Contexto: la ventana de contexto del modelo base no se documenta en la informacion proporcionada; el entrenamiento se limita a `max_length=768`, por lo que logs mas largos requieren truncamiento head-tail.
- Licencia: Apache 2.0 permite uso comercial, pero debe respetarse tambien la licencia del modelo base Qwen2.5-3B-Instruct.
- Temperatura: la model card recomienda `temperature=0.0` en inferencia para mantener la determinismo de la salida JSON.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/colliiiins/qwen2.5-3b-aiops-triage-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio del autor (segun model card): https://github.com/colliiiis/aiops-incident-triage
- Perfil del autor: https://huggingface.co/colliiiins
