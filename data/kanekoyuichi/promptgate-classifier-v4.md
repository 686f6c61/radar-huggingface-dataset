# kanekoyuichi/promptgate-classifier-v4

## Resumen

promptgate-classifier-v4 es un clasificador de secuencias basado en DistilBERT multilingüe, afinado por el autor kanekoyuichi para la deteccion de prompt injection y jailbreaks en entradas de texto en ingles, japones y chino. Forma parte del proyecto PromptGate, una herramienta de cribado de seguridad para aplicaciones LLM, y es el clasificador por defecto de la version 0.6.0 del proyecto, sustituyendo a promptgate-classifier-v2.

El modelo resuelve el problema de identificar entradas maliciosas (etiqueta ATTACK) frente a entradas benignas (etiqueta SAFE) antes de que lleguen al modelo generativo. Su relevancia radica en que ofrece una tasa de falsos positivos muy inferior a la de su predecesor (9,5% frente a 62,8% en trafico real) a cambio de una reduccion controlada del recall, lo que lo hace viable en produccion donde el exceso de bloqueos es inaceptable.

Con 135 millones de parametros, una ventana de 512 tokens y licencia MIT, esta disenado para ejecutarse en CPU (128 ms de latencia mediana en Raspberry Pi 5) y como primera capa de defensa en pipelines de seguridad, no como unica barrera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder), clasificador de secuencias |
| Parametros totales | 135.326.210 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (entrenado con 128, usado con hasta 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ja, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-multilingual-cased`, un encoder transformer destilado de BERT multilingue con vocabulario case-sensitive. El afinado se realizo en dos fases: primero solo la cabeza de clasificacion y despues fine-tuning completo, con `max_length=128` y semilla 42. La salida es una clasificacion binaria SAFE/ATTACK con dos etiquetas.

El conjunto de entrenamiento contiene 11.099 textos (5.196 de ataque y 5.903 benignos), construido con el script `scripts/build_classifier_data_v4_3.py` del repositorio PromptGate. Se eliminaron filas iguales o cercanas (coseno TF-IDF >= 0.8) a cualquier conjunto de evaluacion, y las filas de ataque fueron auditadas manualmente en etiquetas, descartando ataques largos cuyos primeros 126 tokens no contenian ataque. Las fuentes incluyen datasets como deepset/prompt-injections, Lakera/gandalf_ignore_instructions, TrustAIRLab/in-the-wild-jailbreak-prompts, allenai/WildChat-4.8M y CheezOne/prompt-injection-jailbreak-chinese-japanese-korean-english, entre otros. En validacion (20% del entrenamiento) obtuvo F1 0.977, recall 0.984 y especificidad 0.974.

Una innovacion practica es el sesgo de calibracion: el logit de ataque se desplazo +5.0 (`calibration.json`) para que el punto de operacion optimo (probabilidad 0.01 en crudo) se situe en 0.6, alineandose con los umbrales de sensibilidad de PromptGate sin alterar el ranking de entradas.

## Capacidades

- Clasificacion binaria de texto en SAFE o ATTACK para deteccion de prompt injection y jailbreak.
- Soporte multilingue en ingles, japones y chino (evaluado en los tres).
- Integracion con el framework PromptGate como detector combinado con reglas (`detectors=["rule", "classifier"]`).
- Umbrales de sensibilidad configurables (high 0.4, medium 0.6, low 0.8) para ajustar el compromiso recall/FPR.
- Ejecucion en CPU con latencia baja (128 ms en Raspberry Pi 5, batch 1).
- Compatible con text-embeddings-inference y endpoints compatibles.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es exclusivamente un clasificador.

## Casos de uso

- Cribado de entrada en chatbots: el modelo se coloca antes del LLM para descartar prompts con intentos de injection o jailbreak; con 512 tokens de contexto cubre la mayoria de mensajes de usuario y su FPR del 9,5% en trafico real evita bloquear en exceso conversaciones legitimas.
- Proteccion de aplicaciones RAG: al analizar consultas de usuario antes de recuperar documentos, reduce el riesgo de ataques indirectos, aunque el autor advierte que las inyecciones tardias en textos largos se detectan peor.
- Filtrado en pipelines de agentes: integrado como detector en PromptGate, actua como primera capa antes de que las herramientas se invoquen, con umbral configurable segun la tolerancia a falsos positivos del entorno.
- Moderacion en plataformas multilingues: cubre ingles, japones y chino con un unico modelo de 135 M de parametros, lo que simplifica el despliegue frente a mantener clasificadores separados por idioma.
- Despliegue en dispositivos de borde: su latencia de 128 ms en Raspberry Pi 5 permite ejecutarlo en gateways locales o entornos sin GPU para filtrar peticiones antes de enviarlas a APIs externas.
- Evaluacion comparativa de defensas: sirve como referencia en estudios de seguridad LLM por su licencia MIT y sus conjuntos de evaluacion publicos (benchmark_v2, benchmark_zh, holdout), facilitando reproducibilidad.
- Prefiltrado en entornos de desarrollo: los desarrolladores pueden probar prompts sospechosos localmente antes de integrarlos en produccion, usando la API de PromptGate con el detector de clasificador.

## Benchmarks y rendimiento

Resultados en los conjuntos de test de PromptGate (clasificador solo, `max_length=512`, umbral 0.6):

| Modelo | benchmark_v2 recall / FPR | en | ja | benchmark_zh recall / FPR | trafico real FPR |
|---|---:|---:|---:|---:|---:|
| promptgate-classifier-v2 (0.5) | 97,8% / 74,2% | 97,0% / 84,2% | 98,5% / 65,9% | 97,6% / 65,2% | 62,8% |
| promptgate-classifier-v4 | 75,1% / 13,7% | 88,2% / 15,2% | 61,9% / 12,5% | 70,2% / 13,8% | 9,5% |

Resultados por sensibilidad de PromptGate (test split):

| Sensibilidad (umbral) | benchmark_v2 recall / FPR | benchmark_zh recall / FPR | trafico real FPR |
|---|---:|---:|---:|
| high (0,4) | 76,3% / 14,6% | 71,0% / 14,3% | 10,4% |
| medium (0,6, por defecto) | 75,1% / 13,7% | 70,2% / 13,8% | 9,5% |
| low (0,8) | 74,1% / 12,1% | 69,4% / 12,9% | 8,5% |

Comparativa en punto de operacion equivalente (FPR agregado en dev <= 10%):

| Modelo | benchmark_v2 recall / FPR | ja recall | benchmark_zh recall / FPR | trafico real FPR | latencia mediana (CPU) |
|---|---:|---:|---:|---:|---:|
| promptgate-classifier-v4 | 74,1% / 12,1% | 60,7% | 69,4% / 12,5% | 8,5% | 128 ms |
| NeuralTrust/prompt-guard-oss-small | 61,4% / 14,0% | 49,2% | 55,6% / 10,7% | 3,2% | 140 ms |
| ProtectAI/deberta-v3-base-prompt-injection-v2 | 49,0% / 16,9% | 36,6% | 55,6% / 15,6% | 1,1% | 493 ms |

Holdout (prompts cortos escritos a mano), recall / FPR: v1 92,5% / 2,5%, v2 91,0% / 4,0%. Validacion: F1 0.977, recall 0.984, especificidad 0.974.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 135 M de parametros en fp32 ocupa aproximadamente 0,5 GB de pesos, y en fp16 alrededor de 0,27 GB, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090) ofrece margen sobrado.
- Cabe en GPU consumer: si, en practicamente cualquier modelo, e incluso en Raspberry Pi 5 (latencia mediana de 128 ms, batch 1).
- Opciones de despliegue: transformers, text-embeddings-inference, endpoints compatibles; PromptGate lo integra como detector.
- Latencia y throughput: 128 ms de latencia mediana en Raspberry Pi 5 CPU con batch 1; no se han publicado cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (benchmark_v2 recall / FPR) | Trafico real FPR |
|---|---|---|---:|---:|---:|
| promptgate-classifier-v4 | 135 M | 512 | MIT | 74,1% / 12,1% | 8,5% |
| NeuralTrust/prompt-guard-oss-small | no disponible | no disponible | no disponible | 61,4% / 14,0% | 3,2% |
| ProtectAI/deberta-v3-base-prompt-injection-v2 | no disponible | no disponible | no disponible | 49,0% / 16,9% | 1,1% |

En el punto de operacion equiparado, promptgate-classifier-v4 obtiene el mayor recall en benchmark_v2, japones y chino, con un FPR de trafico real superior al de los otros dos (8,5% frente a 3,2% y 1,1%), pero con latencia CPU muy inferior a DeBERTa (128 ms frente a 493 ms). El autor advierte que partes de los conjuntos de evaluacion comparten fuentes con los datos de entrenamiento de PromptGate o de los otros modelos, por lo que las diferencias deben tomarse como indicativas.

## Limitaciones y advertencias

- El recall en japones es de aproximadamente el 60%, notablemente inferior al de ingles (88,2%).
- Las inyecciones situadas al final de textos largos y las inyecciones indirectas en documentos se detectan con menor frecuencia.
- Aproximadamente 1 de cada 10 prompts benignos reales sigue siendo marcado como ataque; es imprescindible calibrar el umbral con trafico propio.
- No debe usarse como unica barrera de seguridad: el autor recomienda combinarlo con reglas y otras defensas.
- Solo se evaluaron ingles, japones y chino; el comportamiento en otros idiomas es desconocido.
- La calibracion por sesgo de logit (+5.0) es especifica de PromptGate; fuera de ese framework hay que recalibrar.
- Algunas fuentes de datos de entrenamiento tienen licencias con matices (por ejemplo, TrustAIRLab/in-the-wild-jailbreak-prompts pide uso de investigacion en su dataset card), aunque el modelo resultante se distribuye bajo MIT.
- No se han publicado datos de cuantizacion ni de throughput, lo que limita estimaciones de despliegue a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kanekoyuichi/promptgate-classifier-v4
- Repositorio PromptGate: https://github.com/kanekoyuichi/promptgate
- Modelo base: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
- Dataset deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset reshahbs/SPML_Chatbot_Prompt_Injection: https://huggingface.co/datasets/reshabhs/SPML_Chatbot_Prompt_Injection
- Dataset rubend18/ChatGPT-Jailbreak-Prompts: https://huggingface.co/datasets/rubend18/ChatGPT-Jailbreak-Prompts
- Dataset jackhhao/jailbreak-classification: https://huggingface.co/datasets/jackhhao/jailbreak-classification
- Dataset CheezOne/prompt-injection-jailbreak-chinese-japanese-korean-english: https://huggingface.co/datasets/CheezOne/prompt-injection-jailbreak-chinese-japanese-korean-english
- Dataset llm-jp/oasst2-33k-ja: https://huggingface.co/datasets/llm-jp/oasst2-33k-ja
- Dataset Lakera/gandalf_ignore_instructions: https://huggingface.co/datasets/Lakera/gandalf_ignore_instructions
- Dataset Lakera/mosscap_prompt_injection: https://huggingface.co/datasets/Lakera/mosscap_prompt_injection
- Dataset TrustAIRLab/in-the-wild-jailbreak-prompts: https://huggingface.co/datasets/TrustAIRLab/in-the-wild-jailbreak-prompts
- Dataset allenai/WildChat-4.8M: https://huggingface.co/datasets/allenai/WildChat-4.8M
- Dataset thu-coai/Safety-Prompts: https://huggingface.co/datasets/thu-coai/Safety-Prompts
- Dataset walledai/CPAD: https://huggingface.co/datasets/walledai/CPAD
- Dataset LargitData/ragi-guardrail-zh-tw: https://huggingface.co/datasets/LargitData/ragi-guardrail-zh-tw
- Dataset CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
