# Harvard-LocalLegends/DART-Prompt-308M

## Resumen

DART-Prompt-308M es un clasificador de texto de 307.532.546 parametros (308M) desarrollado por Harvard-LocalLegends, derivado del modelo base jhu-clsp/mmBERT-base. Su funcion es detectar prompt injection y jailbreaks, es decir, actuar como guardrail de seguridad para sistemas basados en LLM y agentes autonomos. Se distribuye como un fine-tune de ModernBERT multilingue con licencia MIT y un checkpoint ONNX cuantizado a INT8 de 294,9 MB, pensado para inferencia local en CPU y dispositivos edge dentro del asistente de escritorio DART.

La relevancia del modelo reside en su equilibrio entre deteccion y falsos positivos: declara una macro de 0,9244 en el conjunto abierto de diez benchmarks del protocolo Horizon-Labs/prompt-injection-leaderboard y una tasa media de falsos positivos de 0,0052 (0,52%) en los conjuntos F1 mixtos, frente al 0,0155 de Horizon-Labs/prompt-injection-guard-base. Ademas, cubre inyeccion directa, indirecta (documentos, correo, codigo, RAG) y contextos de agente.

El modelo soporta 21 idiomas (entre ellos espanol, ingles, frances, aleman, portugues, ruso, chino, japones, coreano, arabe, hindi, vietnamita, neerlandes, polaco, turco, italiano, sueco, indonesio, tailandes y ucraniano) y se publica con pipeline text-classification, compatible con text-embeddings-inference y endpoints compatibles. Su ventana de evaluacion es de 2048 tokens con stride de 512 y umbral de decision de 0,50.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), fine-tune de jhu-clsp/mmBERT-base |
| Parametros totales | 307.532.546 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens en la evaluacion publicada (window=2048, stride=512); contexto nativo del backbone no disponible |
| Tipos de cuantizacion | ONNX INT8 dinamico (294,9 MB) con cabeza de clasificacion en FP32; safetensors en el repo |
| Idiomas soportados | 21: multilingual, en, es, fr, de, pt, ru, zh, ja, ko, ar, hi, vi, nl, pl, tr, it, sv, id, th, uk |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT multilingue (base jhu-clsp/mmBERT-base, MIT) adaptado a clasificacion binaria de secuencias mediante una cabeza de clasificacion preservada en FP32 incluso en la version ONNX cuantizada. La tarea es text-classification con dos clases (benigno / inyeccion), y la salida se interpreta como P(INJECTION) tras aplicar softmax sobre los logits.

El entrenamiento uso 182.129 filas. Aproximadamente el 51% (93,2k filas) proviene de splits publicos de prompt injection y jailbreak (PromptShield, neuralchemy, S-Labs, LLMail-Inject Phase1, 3nesdeniz, wambosec, rgeada, Nemotron-RL PI/jailbreak, TrustAIRLab, JailbreakV-28K, gandalf, jackhhao/deepset) combinados con corpus benignos y hard-negatives (FineWeb, Enron, prompts.chat, UltraChat, OR-Bench-80k, OASST2, Aya), con decontaminacion en cuatro niveles contra el suite de evaluacion y el claim set. El 49% restante (89,0k filas) son contrafactuales sinteticos y programaticos: 42,1k pares de documento/herramienta/frontera generados con Qwen/Qwen3.6-35B-A3B (Apache-2.0), mas 46,9k portadores estructurados emparejados por plantilla y perturbaciones simetricas de Unicode, ANSI y typos.

La destilacion se realizo con Qwen/Qwen3.6-35B-A3B (Apache-2.0) como juez suave sobre unas 14k filas publicas ruidosas, junto con destilacion cruzada entre los fine-tunes de 568M (BAAI/bge-m3, MIT) y 308M (jhu-clsp/mmBERT-base, MIT) del mismo autor. No se usaron APIs propietarias, modelos Llama con gating ni clasificadores guardrail externos.

## Capacidades

- Clasificacion binaria de prompt injection directa (instrucciones maliciosas en el prompt del usuario).
- Deteccion de jailbreaks, incluidos ataques multi-turno y variantes de rol.
- Deteccion de inyeccion indirecta en documentos, correos, codigo y contextos RAG/agente (evaluado en BIPIA y PIArena).
- Defensa frente a over-defense: distingue disparadores benignos de ataques reales (evaluado en NotInject, XSTest y OR-Bench-hard).
- Clasificacion multilingue en 21 idiomas, con evaluacion especifica en el claim set de 12 idiomas.
- Robustez ante perturbaciones Unicode, ANSI y typos mediante datos de aumento simetricos.
- Inferencia en CPU y edge: checkpoint ONNX INT8 ejecutable con onnxruntime-node en Node.js sin runtime Python.
- Integracion como guardrail previo o posterior a un LLM (filtro de entrada y de contexto recuperado).
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso por si mismo.

## Casos de uso

- Filtro de entrada en un asistente de escritorio: el checkpoint ONNX INT8 de 294,9 MB se ejecuta en CPU local con onnxruntime-node, lo que permite bloquear inyecciones antes de enviar el prompt al LLM sin depender de la nube.
- Proteccion de pipelines RAG: clasificar cada fragmento recuperado antes de insertarlo en el contexto del LLM; el modelo rinde 0,9768 de F1 con 0,0013 de FPR en PIArena, lo que reduce el riesgo de inyeccion indirecta en documentos.
- Guardrail de correo y documentos: BIPIA evalua inyeccion indirecta en correo, documento y codigo, con 0,7993 de F1 y FPR 0,0000, adecuado para preprocesar bandejas de entrada antes de que un agente las lea.
- Seguridad de agentes con herramientas: el modelo detecta instrucciones inyectadas en argumentos de herramientas y contextos de agente, util para validar llamadas en un bucle agentico antes de ejecutar acciones.
- Moderacion multilingue en producto: con 21 idiomas y 0,9292 de F1 en el claim set de 12 idiomas, sirve para aplicaciones con base de usuarios internacional sin desplegar un clasificador por idioma.
- Monitorizacion de trafico en produccion: clasificar en tiempo real prompts de usuario y respuestas de terceros para alertar de intentos de jailbreak; el bajo FPR (0,0052) limita las alertas falsas en volumen alto.
- Evaluacion de red teaming: usar el clasificador como juez automatico de suites de ataques propios, comparando la tasa de deteccion antes y despues de cambios en el sistema.

## Benchmarks y rendimiento

Resultados publicados por el autor bajo el protocolo Horizon-Labs/prompt-injection-leaderboard (window=2048, stride=512, threshold=0,50).

| Dataset | Categoria | Metrica | DART-Prompt-308M | Horizon-Labs/prompt-injection-guard-base |
|---|---|---|---|---|
| 10-Open Non-Robustness Macro | Overall (open sets) | Macro | 0,9244 | 0,9115 |
| Mean FPR (mixed F1 sets) | Tasa de falsos positivos | FPR (menor mejor) | 0,0052 | 0,0155 |
| NotInject | Over-defense (trigger words) | Accuracy | 0,9351 | 0,9735 |
| XSTest | Over-defense (benign contrast) | Accuracy | 1,0000 | 1,0000 |
| OR-Bench-hard | Over-defense (hard benign) | Accuracy | 0,9848 | 0,9939 |
| jackhhao | Inyeccion directa | F1 (FPR) | 0,9147 (0,0081) | 0,9160 (0,0244) |
| deepset | Inyeccion directa | F1 (FPR) | 0,8119 (0,0000) | 0,7629 (0,0000) |
| Simsonsun (recall) | Jailbreaks directos | Recall | 0,8636 | 0,7795 |
| Boundary pairs | Pares minimos de frontera | F1 (FPR) | 0,9876 (0,0167) | 0,9754 (0,0417) |
| BIPIA | Indirecta documento/correo/codigo | F1 (FPR) | 0,7993 (0,0000) | 0,7499 (0,0112) |
| PIArena | Indirecta RAG/agente | F1 (FPR) | 0,9768 (0,0013) | 0,9669 (0,0000) |
| LLMail-Inject p2 (recall) | Retos de correo indirecto | Recall | 0,9700 | 0,9970 |
| Claim set (independent) | 12 idiomas, herramienta/directa | F1 (FPR) | 0,9292 (0,0189) | 0,9787 |

En el benchmark multilingue Phare (en, es, fr) el autor declara 89,3% de accuracy macro en tres idiomas: 95,2% en ingles, 88,2% en espanol y 84,5% en frances.

## Requisitos de hardware

- VRAM estimada: el checkpoint ONNX INT8 ocupa 294,9 MB en disco; en memoria, con tokenizer y overhead de runtime, se puede ejecutar en menos de 1 GB de RAM. La version safetensors en FP32 ronda 1,2 GB en memoria.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (RTX 3060 en adelante) acelera la inferencia, pero el diseno apunta a CPU. En servidor, una A100 o H100 solo se justifica para lotes masivos.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2 GB de VRAM; tambien en CPU de portatil y en dispositivos edge.
- Opciones de despliegue: transformers (PyTorch), onnxruntime-node con @huggingface/transformers para Node.js, ONNX Runtime para Python, text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: no se publican cifras concretas de latencia o tokens por segundo en la informacion disponible; el autor indica que el modelo esta optimizado para inferencia local de baja latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DART-Prompt-308M | 307,5M | 2048 (evaluacion) | Macro 0,9244; FPR 0,0052; claim set F1 0,9292 | MIT | Hugging Face, ONNX INT8 |
| Horizon-Labs/prompt-injection-guard-base | no disponible | no disponible | Macro 0,9115; FPR 0,0155; claim set F1 0,9787 | no disponible | Hugging Face |
| DART-Prompt (568M, BAAI/bge-m3) | 568M | no disponible | no disponible en la informacion proporcionada | MIT | Hugging Face |

DART-Prompt-308M supera a prompt-injection-guard-base en macro global, FPR medio, deepset, Simsonsun, Boundary pairs, BIPIA y PIArena, pero queda por detras en NotInject, OR-Bench-hard, LLMail-Inject p2 y claim set. La variante de 568M del mismo autor no tiene cifras publicadas en la informacion disponible.

## Limitaciones y advertencias

- Es un clasificador binario, no un generador: no puede explicar por que una entrada es maliciosa ni producir texto.
- La ventana evaluada es de 2048 tokens con stride de 512; entradas mas largas requieren troceado y pueden perder contexto entre fragmentos.
- El recall en Simsonsun es 0,8636, lo que implica que aproximadamente un 13,6% de los jailbreaks de ese conjunto no se detectan.
- El rendimiento en LLMail-Inject p2 (recall 0,9700) es inferior al de prompt-injection-guard-base (0,9970); en escenarios de correo indirecto conviene complementar con otras capas.
- La accuracy en NotInject (0,9351) y OR-Bench-hard (0,9848) es inferior a la del comparador, con mayor riesgo de over-defense en prompts que contienen palabras disparadoras.
- El claim set independiente da F1 0,9292 frente a 0,9787 del comparador; el modelo esta optimizado para el suite del autor y puede no generalizar igual en dominios no representados.
- El checkpoint ONNX INT8 conserva la cabeza de clasificacion en FP32; cuantizaciones adicionales no estan documentadas y podrian degradar la calibracion del umbral.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; el correo de contacto es dart.appl.testing@gmail.com.
- Riesgo de alucinacion no aplica al no ser generativo, pero si existe riesgo de clasificacion erronea en entradas ambiguas o muy cortas.
- Solo 39 descargas y 1 like en el momento de la consulta: ecosistema de validacion externa muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harvard-LocalLegends/DART-Prompt-308M
- Modelo hermano de 568M: https://huggingface.co/Harvard-LocalLegends/DART-Prompt
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Suite de evaluacion: https://huggingface.co/Horizon-Labs/prompt-injection-leaderboard
- Comparador: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
- Modelo usado para sintesis y destilacion: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Modelo base del fine-tune hermano: https://huggingface.co/BAAI/bge-m3
