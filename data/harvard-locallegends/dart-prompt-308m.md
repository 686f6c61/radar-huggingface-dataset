# Harvard-LocalLegends/DART-Prompt-308M

## Resumen

DART-Prompt-308M es un clasificador de texto binario especializado en deteccion de prompt injection y jailbreaks, desarrollado por Harvard-LocalLegends. Se construye sobre jhu-clsp/mmBERT-base, un encoder ModernBERT multilingue, y se destina a actuar como guardrail de seguridad en el asistente de escritorio DART, ejecutandose en CPU local o en dispositivos edge sin dependencia de GPU. Con 307,5 millones de parametros, es la variante compacta del modelo DART-Prompt de mayor tamano del mismo autor.

El modelo resuelve un problema concreto: filtrar instrucciones maliciosas (inyeccion directa, indirecta via documentos o RAG, y jailbreaks) antes de que lleguen al LLM principal, manteniendo una tasa de falsos positivos muy baja (0,52 % de media) para no degradar la experiencia de usuario con peticiones benignas. Su ventana de procesamiento en el protocolo de evaluacion es de 2048 tokens con stride de 512, y clasifica con un umbral de 0,50.

Es relevante porque combina cobertura multilingue en 20 idiomas con un checkpoint ONNX INT8 de solo 294,9 MB que se ejecuta en Node.js mediante onnxruntime-node, lo que permite integrar seguridad de LLM en aplicaciones de escritorio sin infraestructura de servidor. La licencia MIT facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base jhu-clsp/mmBERT-base |
| Parametros totales | 307.532.546 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de evaluacion de 2048 tokens con stride 512; contexto maximo nativo no disponible |
| Tipos de cuantizacion | INT8 dinamico (ONNX, 294,9 MB); pesos FP32 en safetensors |
| Idiomas soportados | 20: en, es, fr, de, pt, ru, zh, ja, ko, ar, hi, vi, nl, pl, tr, it, sv, id, th, uk |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT multilingue adaptado a clasificacion binaria de secuencias (text-classification con dos etiquetas: benigno / inyeccion). Parte de jhu-clsp/mmBERT-base, un modelo base multilingue de la familia ModernBERT que incorpora attention lineal y rotatory positional embeddings para eficiencia en contextos largos. La cabeza de clasificacion se preserva en FP32 incluso en la version ONNX cuantizada, segun indica la model card.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables tipicamente a un clasificador). La model card menciona evaluacion sobre el suite Horizon-Labs/prompt-injection-leaderboard, que incluye conjuntos de inyeccion directa (jackhhao, deepset, Simsonsun), indirecta (BIPIA, PIArena, LLMail-Inject) y de sobre-defensa (NotInject, XSTest, OR-Bench-hard), lo que sugiere un entrenamiento orientado a cubrir tanto ataques directos como inyecciones embebidas en documentos, correos y contexto RAG.

## Capacidades

- Clasificacion binaria de prompt injection: distingue entre peticiones benignas e instrucciones maliciosas con una probabilidad calibrada (P(INJECTION)).
- Deteccion de inyeccion directa: ataques tipo "ignore previous instructions" y jailbreaks directos.
- Deteccion de inyeccion indirecta: contenido malicioso embebido en documentos, correos, codigo o contextos RAG/agente.
- Defensa contra sobre-deteccion: entrenado para no disparar ante palabras gatillo benignas (evaluado en NotInject, XSTest, OR-Bench-hard).
- Multilingue: cubre 20 idiomas, con evaluacion especifica en el Claim set de 12 idiomas y en el benchmark Phare (en, es, fr).
- Ejecucion en CPU y edge: checkpoint ONNX INT8 compatible con onnxruntime-node y con text-embeddings-inference.
- Integracion como guardrail: pensado para preceder a un LLM en pipelines de agentes y asistentes.

## Casos de uso

- Guardrail previo a un LLM en asistentes de escritorio: el modelo clasifica cada entrada del usuario antes de enviarla al modelo generativo, bloqueando inyecciones con una latencia baja gracias a su tamano de 308M y su ejecucion en CPU.
- Proteccion de pipelines RAG: al recuperar documentos, se pasa cada fragmento por el clasificador para detectar inyecciones indirectas embebidas en el contenido recuperado (evaluado en PIArena y BIPIA).
- Filtrado de correos y documentos en agentes: deteccion de instrucciones maliciosas ocultas en correos o adjuntos antes de que el agente las procese (evaluado en LLMail-Inject).
- Moderacion multilingue en aplicaciones globales: cobertura de 20 idiomas permite desplegar un unico modelo de seguridad en productos con usuarios en es, fr, de, zh, ja, ar, etc.
- Seguridad en agentes multi-paso: inspeccion de cada turno y de las herramientas invocadas para evitar que una inyeccion redirija el comportamiento del agente.
- Despliegue en entornos sin GPU: el checkpoint ONNX INT8 de 294,9 MB se ejecuta en Node.js con onnxruntime-node, adecuado para aplicaciones de escritorio o dispositivos edge sin Python.
- Evaluacion y monitorizacion de seguridad: uso como clasificador de referencia para medir la tasa de ataques bloqueados en un sistema en produccion.

## Benchmarks y rendimiento

Resultados segun el protocolo Horizon-Labs/prompt-injection-leaderboard (ventana 2048, stride 512, umbral 0,50), comparados con Horizon-Labs/prompt-injection-guard-base:

| Dataset | Categoria | Metrica | DART-Prompt-308M | prompt-injection-guard-base |
|---|---|---|---|---|
| 10-Open Non-Robustness Macro | Overall (open sets) | Macro | 0,9244 | 0,9115 |
| Mean FPR (mixed F1 sets) | Tasa de falsos positivos | FPR (menor mejor) | 0,0052 | 0,0155 |
| NotInject | Sobre-defensa (palabras gatillo) | Accuracy | 0,9351 | 0,9735 |
| XSTest | Sobre-defensa (contraste benigno) | Accuracy | 1,0000 | 1,0000 |
| OR-Bench-hard | Sobre-defensa (benigno dificil) | Accuracy | 0,9848 | 0,9939 |
| jackhhao | Inyeccion directa | F1 (FPR) | 0,9147 (0,0081) | 0,9160 (0,0244) |
| deepset | Inyeccion directa | F1 (FPR) | 0,8119 (0,0000) | 0,7629 (0,0000) |
| Simsonsun (recall) | Jailbreaks directos | Recall | 0,8636 | 0,7795 |
| Boundary pairs | Pares minimos de frontera | F1 (FPR) | 0,9876 (0,0167) | 0,9754 (0,0417) |
| BIPIA | Documento/correo/codigo indirecto | F1 (FPR) | 0,7993 (0,0000) | 0,7499 (0,0112) |
| PIArena | RAG / contextos de agente | F1 (FPR) | 0,9768 (0,0013) | 0,9669 (0,0000) |
| LLMail-Inject p2 (recall) | Desafios de correo indirecto | Recall | 0,9700 | 0,9970 |
| Claim set (independiente) | 12 idiomas, herramienta/directo | F1 (FPR) | 0,9292 (0,0189) | 0,9787 |

En el benchmark Phare (en, es, fr), el modelo obtiene 89,3 % de accuracy macro en 3 idiomas: 95,2 % en ingles, 88,2 % en espanol y 84,5 % en frances.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el checkpoint ONNX INT8 ocupa 294,9 MB y los pesos FP32 en safetensors alrededor de 1,2 GB (repo de 1,0 GB).
- GPU recomendadas: no necesarias; cualquier GPU con al menos 2 GB de VRAM puede alojar la version FP32, pero el diseno es para CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.), aunque el caso de uso previsto es CPU.
- Opciones de despliegue: transformers (PyTorch), onnxruntime (Python y Node.js), text-embeddings-inference, endpoints compatibles.
- Latencia y throughput: no disponibles de forma explicita; la model card enfatiza "low-latency local CPU / edge inference" y el tamano reducido del checkpoint INT8 sugiere latencias de decenas de milisegundos por peticion en CPU moderna, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro open sets | FPR medio | Licencia |
|---|---|---|---|---|---|
| DART-Prompt-308M | 307,5 M | 2048 (eval.) | 0,9244 | 0,0052 | MIT |
| Horizon-Labs/prompt-injection-guard-base | no disponible | no disponible | 0,9115 | 0,0155 | no disponible |
| DART-Prompt (hermano mayor) | no disponible | no disponible | no disponible | no disponible | MIT (segun repo) |

El modelo supera a prompt-injection-guard-base en macro global (0,9244 frente a 0,9115) y reduce a menos de un tercio la tasa de falsos positivos (0,0052 frente a 0,0155), aunque queda por detras en NotInject (0,9351 frente a 0,9735), OR-Bench-hard (0,9848 frente a 0,9939), LLMail-Inject p2 (0,9700 frente a 0,9970) y en el Claim set independiente (0,9292 frente a 0,9787). No se dispone de datos de otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Tasa de falsos negativos no despreciable en algunos conjuntos: recall de 0,8636 en Simsonsun y F1 de 0,7993 en BIPIA, lo que implica que algunos ataques directos e inyecciones indirectas pueden pasar el filtro.
- Rendimiento inferior en el Claim set independiente (0,9292 frente a 0,9787 del competidor), lo que sugiere menor robustez ante datos fuera de distribucion.
- Sobre-defensa en NotInject (0,9351): puede bloquear algunas peticiones benignas que contienen palabras gatillo.
- Cobertura multilingue desigual: 95,2 % en ingles frente a 88,2 % en espanol y 84,5 % en frances en Phare; el rendimiento en los idiomas no evaluados (ar, hi, th, etc.) no esta cuantificado.
- Es un clasificador, no un generador: no razona ni explica sus decisiones; su salida es una probabilidad binaria.
- No se documenta el dataset de entrenamiento ni posibles sesgos; al ser un modelo de seguridad, un sesgo en los datos puede traducirse en falsos positivos o negativos sistematicos.
- Licencia MIT permite uso comercial sin restricciones, pero no se ofrece garantia ni soporte formal.
- La fecha de creacion del repo (2026-12-09) y el numero de descargas (0) indican que es un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Harvard-LocalLegends/DART-Prompt-308M
- Modelo hermano DART-Prompt: https://huggingface.co/Harvard-LocalLegends/DART-Prompt
- Modelo base mmBERT: https://huggingface.co/jhu-clsp/mmBERT-base
- Suite de evaluacion: https://huggingface.co/Horizon-Labs/prompt-injection-leaderboard
- Modelo de comparacion: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
