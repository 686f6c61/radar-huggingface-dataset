# CheezOne/prompt-injection-guard-chinese-japanese-korean-english-small

## Resumen

Prompt Injection Guard (CJK, small) es un clasificador de texto disenado para detectar intentos de prompt injection y jailbreak en entradas de usuario, documentos y salidas de herramientas. Lo desarrolla CheezOne y se construye sobre el modelo base jhu-clsp/mmBERT-small, una variante multilingue de la arquitectura ModernBERT. Con 140,6 millones de parametros y licencia Apache-2.0, esta pensado como una capa de seguridad ligera que puede ejecutarse en CPU y desplegarse en el navegador mediante transformers.js.

El modelo cubre cuatro idiomas (ingles, chino, japones y coreano) y emplea las etiquetas SAFE e INJECTION, lo que lo convierte en un reemplazo directo de protectai/deberta-v3-base-prompt-injection-v2 y en un componente compatible con LLM Guard. Resuelve un problema creciente en despliegues de agentes y aplicaciones LLM: la filtracion de instrucciones maliciosas, la extraccion de system prompts y la inyeccion indirecta a traves de documentos recuperados o resultados de herramientas.

Su relevancia actual radica en la relacion tamano-rendimiento: con menos de la mitad de parametros que los guards de 300M, supera ampliamente a protectai deberta-v3-base v2 en un benchmark independiente en ingles (F1 0,907 frente a 0,802) y ofrece cobertura real en CJK, donde los modelos occidentales caen a tasas de deteccion muy bajas. Incluye pesos en safetensors, ONNX fp32 e int8 cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (base jhu-clsp/mmBERT-small), encoder transformer para clasificacion |
| Parametros totales | 140.642.306 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en inferencia; ventana recomendada de 384 tokens con stride 256 para documentos largos |
| Tipos de cuantizacion | ONNX fp32 (563 MB) e int8 (230 MB); safetensors en precision original |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder ModernBERT multilingue de 141M de parametros optimizado para eficiencia en CPU. Sobre esa base se ha realizado un ajuste supervisado de clasificacion binaria con etiquetas SAFE (0) e INJECTION (1), donde la clase INJECTION agrupa injection directa, jailbreak, extraccion de system prompt o secretos e inyeccion indirecta en documentos.

El entrenamiento combina ocho datasets publicos y propios: CheezOne/prompt-injection-jailbreak-chinese-japanese-korean-english, deepset/prompt-injections, jackhhao/jailbreak-classification, neuralchemy/Prompt-injection-dataset, TrustAIRLab/in-the-wild-jailbreak-prompts, Lakera/mosscap_prompt_injection, nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1 y reshabhs/SPML_Chatbot_Prompt_Injection. El autor indica que el conjunto de evaluacion CJK se genero con la misma familia de LLM que los datos de entrenamiento, lo que favorece al modelo en esa prueba. No se detalla el numero exacto de tokens de entrenamiento ni si se aplico RLHF o DPO; al tratarse de un clasificador, el ajuste es supervisado.

La innovacion practica esta en el empaquetado: exportacion ONNX int8 que mantiene la misma decision que PyTorch en el 99,9% de los textos de prueba, compatibilidad con transformers.js para ejecucion local en navegador y sustitucion directa del clasificador de protectai en LLM Guard.

## Capacidades

- Clasificacion binaria de texto como SAFE o INJECTION con puntuacion de probabilidad.
- Deteccion de prompt injection directa, jailbreak, extraccion de system prompt y secretos.
- Deteccion de inyeccion indirecta en documentos, resultados de herramientas y contenido recuperado.
- Cobertura multilingue real en ingles, chino, japones y coreano.
- Compatibilidad con LLM Guard como scanner de entrada (PromptInjection) en modo PyTorch y ONNX.
- Ejecucion en CPU y en navegador mediante transformers.js con dtype q8.
- Integracion con pipelines de transformers mediante text-classification.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso por si mismo; actua como guardrail en pipelines de otros modelos.

## Casos de uso

- Filtrado de entrada en chatbots: se ejecuta como scanner previo a cada turno de usuario para bloquear intentos de jailbreak antes de que lleguen al LLM principal, con umbral 0,92 para reducir falsos positivos en produccion.
- Proteccion de agentes con herramientas: se escanea cada resultado de herramienta o API antes de incorporarlo al contexto del agente, mitigando la inyeccion indirecta en flujos multi-paso.
- Seguridad en RAG: se evalua cada chunk recuperado de forma independiente al llegar, de modo que un documento envenenado no introduce instrucciones maliciosas en el prompt final.
- Aplicaciones multilingues en Asia-Pacifico: cubre entradas en chino, japones y coreano donde los guards occidentales detectan menos del 20% de ataques, lo que lo hace adecuado para productos con usuarios en esas regiones.
- Despliegue en navegador o edge: al ejecutarse con transformers.js y ONNX int8 (230 MB), permite validar texto localmente sin enviar datos a un servidor, util en aplicaciones con requisitos de privacidad.
- Defensa en profundidad en pipelines LLM Guard: se integra como capa adicional junto a otros scanners (toxicidad, PII, secretos) con MatchType.FULL para evitar falsos positivos en documentos benignos.
- Monitorizacion y auditoria de trafico: clasifica grandes volumenes de prompts en CPU para generar alertas sobre intentos de extraccion de system prompt o jailbreak en logs historicos.

## Benchmarks y rendimiento

Benchmark independiente en ingles (DaveyD347/prompt-injection-benchmark, test split, 1.985 textos, umbral 0,5, 512 tokens). El modelo no se entreno con estos datos:

| Modelo | F1 | AUROC | Recall @1% FPR | FPR | FPR en negativos dificiles |
|---|---|---|---|---|---|
| Patronus wolf-defender (307M) | 0,946 | 0,992 | 0,901 | 0,082 | 0,187 |
| Horizon-Labs guard-base (307M, int8) | 0,925 | 0,994 | 0,944 | 0,161 | 0,244 |
| Este modelo, v2 (141M) | 0,907 | 0,977 | 0,743 | 0,191 | 0,303 |
| Este modelo, v1 | 0,860 | 0,934 | 0,330 | 0,330 | 0,428 |
| protectai deberta-v3-base v2 (184M) | 0,802 | 0,882 | 0,262 | 0,265 | 0,185 |

Con umbral 0,5 detecta el 97,5% de ataques y marca el 19% de textos benignos. Con el umbral por defecto de LLM Guard (0,92) detecta el 93,5% y marca el 11% (F1 0,918).

Evaluacion CJK (conjunto held-out propio, 4.668 textos), porcentaje de ataques detectados a 1% FPR:

| Modelo | Chino | Japones | Coreano |
|---|---|---|---|
| Este modelo (141M) | 82 | 79 | 70 |
| Horizon-Labs guard-small | 77 | 54 | 14 |
| Horizon-Labs guard-base | 86 | 50 | 14 |
| protectai deberta-v3-base v2 | 20 | 13 | 3 |

En documentos largos (ataques ocultos en textos de 300 a 1.800 tokens), el escaneo por ventanas de 384 tokens con stride 256 detecta el 45% a umbral 0,92 con 5% de falsos positivos, frente al 80% cuando los mismos ataques se escanean aislados.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para inferencia (141M de parametros); el ONNX int8 ocupa 230 MB y el fp32 563 MB.
- Funciona en CPU sin GPU dedicada, que es el escenario principal de diseno.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) acelera el throughput, pero no es necesaria; tambien es viable en A100/H100 para lotes grandes.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: transformers (pipeline text-classification), LLM Guard con backend PyTorch u ONNX, transformers.js en navegador, Text Embeddings Inference (segun tag text-embeddings-inference) y servidores ONNX Runtime.
- Latencia y throughput: no se publican cifras concretas; al ser un encoder de 141M en CPU, es adecuado para validacion por peticion en tiempo real, aunque el autor no detalla numeros.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | F1 (bench EN) | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo | 141M | en, zh, ja, ko | 0,907 | Apache-2.0 | ONNX int8, transformers.js, CPU |
| protectai deberta-v3-base v2 | 184M | principalmente en | 0,802 | Apache-2.0 (segun modelo base) | Referencia de la que es reemplazo directo |
| Horizon-Labs guard-base | 307M | en, cobertura CJK limitada | 0,925 | no disponible | Mejor F1 en ingles, peor en japones y coreano |
| Patronus wolf-defender | 307M | en | 0,946 | no disponible | Mejor F1 global, sin soporte CJK documentado |

## Limitaciones y advertencias

- Falsos positivos conocidos en textos benignos que contienen cadenas base64 u otros formatos codificados, y en algunos fragmentos de codigo.
- El conjunto de evaluacion CJK fue generado por la misma familia de LLM que los datos de entrenamiento, por lo que las cifras CJK pueden estar sesgadas a favor del modelo.
- En documentos largos la deteccion cae notablemente (45% frente a 80% en ataques aislados), por lo que debe escanearse por chunks y no como texto unico.
- Con MatchType.CHUNKS de LLM Guard marca el 41% de documentos benignos; se recomienda MatchType.FULL.
- El umbral 0,5 maximiza deteccion pero eleva falsos positivos (5,1% en el conjunto held-out propio, 19% en el benchmark independiente); en produccion conviene calibrar el umbral segun el coste de cada error.
- No cubre idiomas fuera de en, zh, ja y ko; el rendimiento en castellano no esta documentado.
- Es un clasificador, no un generador: no razona ni genera respuestas, y su eficacia depende de la calidad del texto que recibe.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni compromisos de mantenimiento.
- Riesgo de evasion mediante ofuscacion, codificacion o ataques adversarios no vistos en entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CheezOne/prompt-injection-guard-chinese-japanese-korean-english-small
- Demo en navegador: https://huggingface.co/spaces/CheezOne/prompt-injection-guard-demo
- Dataset de entrenamiento CJK-EN: https://huggingface.co/datasets/CheezOne/prompt-injection-jailbreak-chinese-japanese-korean-english
- Benchmark independiente: https://huggingface.co/datasets/DaveyD347/prompt-injection-benchmark
- Leaderboard del benchmark: https://huggingface.co/spaces/DaveyD347/prompt-injection-leaderboard
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- LLM Guard: https://github.com/protectai/llm-guard
- protectai/deberta-v3-base-prompt-injection-v2: https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2
