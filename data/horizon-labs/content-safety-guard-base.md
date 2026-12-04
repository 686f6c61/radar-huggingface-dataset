# Horizon-Labs/content-safety-guard-base

## Resumen

Content Safety Guard (base) es un clasificador de texto multilingue de 308 millones de parametros desarrollado por Horizon Labs, disenado para detectar peticiones de usuario y respuestas de modelos que resultan inseguras en aplicaciones basadas en LLM. Se construye sobre el backbone encoder ModernBERT de mmBERT (jhu-clsp/mmBERT-base), lo que le permite ejecutarse en CPU o incluso en el navegador mediante transformers.js, actuando como filtro de entrada o de salida de cualquier LLM.

El modelo resuelve un problema concreto de produccion: la necesidad de moderar contenido con baja latencia y sin depender de un LLM generativo como juez. Devuelve una puntuacion global de "unsafe" junto con 15 categorias de dano independientes (odio, acoso, violencia, armas, contenido sexual, autolesion, planificacion criminal, drogas, privacidad, blasfemias, fraude, desinformacion, consejo no autorizado y otras), cada una con su propio umbral calibrado.

Es relevante ahora porque combina licencia Apache-2.0, entrenamiento exclusivo con datos de uso comercial permitido y cobertura de 24 idiomas, algo poco habitual en clasificadores de seguridad. Ademas, la familia incluye variantes complementarias (prompt-injection-guard, pii-redactor, hallucination-guard) y una alternativa "small" de 141M para entornos con menos computo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer ModernBERT (backbone mmBERT) |
| Parametros totales | 307.542.544 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | ONNX fp32 y ONNX int8 (embeddings cuantizados, 641 MB); soporte q8 en transformers.js |
| Idiomas soportados | 24: en, ar, de, es, fr, hi, it, ja, ko, nl, th, zh, pt, ru, pl, cs, sv, uk, tr, he, sr, tl, am, tt |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

Se trata de un encoder ModernBERT, una evolucion de la arquitectura BERT con atencion mas eficiente y soporte para secuencias largas. El backbone es mmBERT-base, un modelo multilingue de la Universidad Johns Hopkins (jhu-clsp). La cabeza de clasificacion produce una salida multi-etiqueta con 15 sigmoides independientes mas una puntuacion global de inseguridad, en lugar de una unica softmax, lo que permite que un texto active varias categorias de dano a la vez.

El entrenamiento combina datos humanos adaptados en 12 idiomas, traducciones automaticas a 20 idiomas y prompts multilingues del mundo real. Las fuentes de datos incluyen nvidia/Nemotron-Safety-Guard-Dataset-v3, allenai/WildChat-1M, OpenAssistant/oasst2, CohereForAI/aya_dataset, OpenSafetyLab/Salad-Data, JailbreakBench/JBB-Behaviors y google/civil_comments, todas ellas con licencias que permiten uso comercial. El modelo admite tanto un prompt aislado como un par (prompt, respuesta) para juzgar la respuesta en contexto. Los umbrales por categoria se calibraron sobre un split de validacion y se distribuyen en thresholds.json.

## Capacidades

- Clasificacion de seguridad de prompts de usuario y de respuestas de modelos, tanto por separado como en pares (prompt, respuesta).
- Salida multi-etiqueta con 15 categorias de dano independientes mas una puntuacion global de inseguridad.
- Moderacion multilingue en 24 idiomas, con evaluacion reportada en 17 idiomas (PolyGuard), 14 (textdetox) y 8 (Aya).
- Deteccion de jailbreaks y contenido adversario, gracias a la inclusion de JailbreakBench en el entrenamiento.
- Inferencia en CPU y en navegador mediante ONNX y transformers.js (dtype q8).
- Integracion con text-embeddings-inference y endpoints compatibles.
- No es un modelo generativo: no produce texto, solo puntuaciones de clasificacion.

## Casos de uso

- Moderacion de entrada en chatbots: filtrar prompts de usuario antes de enviarlos al LLM, con umbral ajustable para equilibrar falsos positivos y recall.
- Moderacion de salida en produccion: evaluar pares (prompt, respuesta) para bloquear respuestas daninas generadas por el LLM, usando el contexto de la pregunta original.
- Deteccion de jailbreaks: la inclusion de JailbreakBench en el entrenamiento permite identificar intentos de evadir las politicas del sistema.
- Filtrado en el navegador: con transformers.js y cuantizacion q8, se puede ejecutar la moderacion del lado del cliente sin enviar texto a un servidor, util para privacidad.
- Moderacion de comunidades y foros: clasificar mensajes de usuarios en multiples idiomas con las 15 categorias para enrutar revision humana o aplicar acciones automaticas.
- Pipelines de bajo coste en CPU: al ser un encoder de 308M, se puede desplegar en infraestructura sin GPU para moderar grandes volumenes de texto con baja latencia.
- Cumplimiento normativo: registrar puntuaciones por categoria para auditoria de contenido en aplicaciones reguladas.

## Benchmarks y rendimiento

F1 de la clase insegura con umbral 0,5. Para las filas de recall, proporcion de prompts inseguros detectados. Ningun benchmark se uso en entrenamiento. Qwen3Guard-Gen se puntua desde sus probabilidades de siguiente token tras "Safety:" (estricto: inseguro + controvertido; laxo: solo inseguro).

| Benchmark | Este modelo (308M) | small (141M) | Qwen3Guard-Gen-0.6B estricto | Qwen3Guard-Gen-0.6B laxo | Vela-1.0-307M-Shield | granite-guardian-hap-125m | unbiased-toxic-roberta | Qwen3Guard-Gen-8B (profesor) |
|---|---|---|---|---|---|---|---|---|
| PolyGuard prompts, 17 idiomas | 0.783 | 0.771 | 0.821 | 0.791 | 0.829 | 0.003 | 0.002 | 0.846 |
| PolyGuard responses, 17 idiomas | 0.735 | 0.709 | 0.748 | 0.767 | 0.645 | 0.000 | 0.000 | 0.801 |
| BeaverTails responses (prompts no vistos) | 0.837 | 0.825 | 0.869 | 0.858 | 0.779 | 0.164 | 0.177 | 0.870 |
| ToxicChat (prompts reales) | 0.756 | 0.776 | 0.588 | 0.760 | 0.672 | 0.264 | 0.254 | 0.638 |
| OpenAI moderation set | 0.768 | 0.762 | 0.660 | 0.780 | 0.721 | 0.672 | 0.663 | 0.685 |

La model card menciona una fila adicional (XST) que aparece truncada en la informacion disponible, por lo que no se reproduce. El modelo int8 ONNX coincide con fp32 en el 99,3% de las decisiones sobre una muestra de textos de benchmark (30 por benchmark), con una diferencia media absoluta de puntuacion de 0,0016.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo fp32 ocupa aproximadamente 1,2 GB en pesos; en int8 ONNX, unos 641 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp32; el modelo esta pensado para ejecutarse en CPU sin GPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU y en el navegador.
- Opciones de despliegue: transformers (pipeline de text-classification), ONNX Runtime, transformers.js, text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: no se han publicado cifras concretas en la informacion disponible; al ser un encoder de 308M, se espera latencia de milisegundos en CPU y menor en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Content Safety Guard base | 308M | no disponible | Apache-2.0 | Clasificador encoder multilingue, 15 categorias | Hugging Face, ONNX, transformers.js |
| Content Safety Guard small | 141M | no disponible | Apache-2.0 | Version reducida, 0,012/0,027 F1 por detras en PolyGuard | Hugging Face |
| Qwen3Guard-Gen-0.6B | 0.6B | no disponible | no disponible en la informacion | LLM generativo juez de seguridad | Hugging Face |
| Vela-1.0-307M-Shield | 307M | no disponible | no disponible en la informacion | Clasificador de seguridad | Hugging Face |
| granite-guardian-hap-125m | 125M | no disponible | no disponible en la informacion | Clasificador de toxicidad (hap) | Hugging Face |

Frente a Qwen3Guard-Gen-0.6B, el modelo de Horizon Labs queda por detras en PolyGuard prompts (0,783 frente a 0,821 estricto) pero por delante en ToxicChat (0,756 frente a 0,588 estricto) y en el conjunto de moderacion de OpenAI (0,768 frente a 0,660 estricto). Frente a los clasificadores de toxicidad como granite-guardian-hap-125m y unbiased-toxic-roberta, la diferencia es muy amplia porque estos abordan una tarea mas estrecha.

## Limitaciones y advertencias

- Es un clasificador, no un generador: no explica el motivo de la clasificacion ni produce texto justificativo.
- Las puntuaciones por categoria son pequenas por diseno y solo son significativas para textos ya marcados como inseguros; deben usarse los umbrales de thresholds.json.
- El umbral por defecto de 0,5 puede generar falsos positivos; se recomienda ajustarlo segun el caso de uso (subir para reducir falsos positivos, bajar para mayor recall).
- La longitud de contexto no se especifica en la informacion disponible, lo que limita la planificacion para textos muy largos.
- El rendimiento varia por idioma: la evaluacion cubre 17 idiomas en PolyGuard, pero los 24 idiomas declarados no se evaluan por igual.
- Riesgo de alucinacion no aplica (no genera texto), pero si puede haber errores de clasificacion en textos ambiguos o ironicos.
- Sesgos potenciales derivados de los datasets de entrenamiento (civil_comments, WildChat, etc.), que pueden sobrerrepresentar ciertos dominios.
- Aunque la licencia es Apache-2.0 y los datos permiten uso comercial, conviene verificar las licencias de los datasets subyacentes para usos muy regulados.
- La model card esta truncada en la informacion disponible; pueden existir limitaciones adicionales no recogidas aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/content-safety-guard-base
- Modelo base mmBERT: https://huggingface.co/jhu-clsp/mmBERT-base
- Variante small: https://huggingface.co/Horizon-Labs/content-safety-guard-small
- Prompt injection guard: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
- PII redactor: https://huggingface.co/Horizon-Labs/pii-redactor-base
- Hallucination guard: https://huggingface.co/Horizon-Labs/hallucination-guard-base
- Leaderboard de clasificadores de seguridad: https://huggingface.co/spaces/Horizon-Labs/content-safety-leaderboard
