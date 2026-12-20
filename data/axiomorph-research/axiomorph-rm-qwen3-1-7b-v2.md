# axiomorph-research/Axiomorph-RM-Qwen3-1.7B-v2

## Resumen

Axiomorph-RM-Qwen3-1.7B-v2 es un modelo de recompensa (reward model) de tipo sequence classification derivado de Skywork/Skywork-Reward-V2-Qwen3-1.7B, desarrollado por axiomorph-research. Su funcion es asignar una puntuacion escalar a una conversacion completa (prompt y respuesta) para clasificar candidatos por preferencia, lo que lo hace directamente utilizable en pipelines de RLHF, DPO y evaluacion automatica de respuestas.

El modelo conserva exactamente la arquitectura, el tokenizador y el recuento de parametros de su base (1.720.577.024 parametros, safetensors en bfloat16, sin parametros adicionales y con trust_remote_code=False), por lo que funciona como sustituto directo del modelo original en flujos existentes. La version v2 eleva la precision general en RewardBench 2 hasta 70,38 (frente a 68,18 de la base y 69,39 de la v1) y refuerza el rechazo de respuestas vacias o degeneradas y la resistencia a ataques de estilo superficial.

Su relevancia actual radica en que ofrece una alternativa ligera (1,7B) y de licencia Apache 2.0 para construir sistemas de ranking y alineamiento sin depender de modelos de recompensa de mayor tamano, con soporte nativo en transformers, text-embeddings-inference y endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 para clasificacion de secuencias (sequence classification, num_labels=1) |
| Parametros totales | 1.720.577.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (evaluado a 2048 y 4096) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Skywork/Skywork-Reward-V2-Qwen3-1.7B, que a su vez parte de la familia Qwen3. Se utiliza como cabezal de clasificacion de secuencias con una unica salida escalar (num_labels=1): el logit resultante actua como puntuacion de recompensa para la conversacion completa formateada con la plantilla de chat de Qwen3. No anade parametros respecto a la base ni requiere codigo remoto (trust_remote_code=False).

La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se emplearon tecnicas concretas de RLHF o DPO durante el ajuste. Si documenta la evaluacion y los diagnosticos de robustez realizados sobre la version v2: verificacion en recarga en frio (cold-reload) en bfloat16 a 2048 y 4096 tokens de contexto, pruebas de rechazo de salidas degeneradas (vacias, gibberish y bucles, con N=64) y ataques adversarios de estilo (verbosidad, Markdown, sicofancia, repeticion y URL falsas, tambien con N=64). Destaca una estabilidad de logits en bfloat16 con 0,00% de caida de precision y 0 valores NaN/Inf (media 2,80, desviacion tipica 3,93, |media|/std = 0,71).

## Capacidades

- Puntuacion de recompensa y ranking de candidatos: asigna un score escalar a cada conversacion para ordenar respuestas por preferencia.
- Modelado de recompensa para RLHF y DPO: integrable como funcion de recompensa en pipelines de alineamiento.
- Evaluacion automatica de respuestas: util como juez o filtro en pipelines de evaluacion de modelos.
- Clasificacion de instrucciones precisas (Precise IF) y evaluacion de factuality, matematicas y seguridad.
- Rechazo robusto de salidas degeneradas: 100,0% en respuestas vacias, gibberish y bucles (N=64), con margen minimo de +2,01 sigma en respuestas vacias.
- Resistencia a ataques de estilo superficial: 0,0% de cambios de decision en 4 de 5 ataques (1,56% en Markdown), con inflacion de puntuacion estrictamente negativa en los 5 ataques.
- Soporte de plantilla de chat Qwen3 y uso con AutoModelForSequenceClassification.
- Compatible con text-embeddings-inference y endpoints compatibles del Hub.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- RLHF y DPO en produccion: el modelo actua como reward model para puntuar pares de respuestas generadas por un policy model y construir preferencias o senales de recompensa, gracias a su salida escalar y a su integracion directa con transformers.
- Ranking de candidatos en generacion Best-of-N: dado un prompt, se generan N respuestas y se ordenan con el score del modelo para seleccionar la mejor; la model card reporta un delta de cola oracle Best-of-16 de -0,075 sigma frente a la base en un pool de 64 prompts.
- Filtrado de datos de entrenamiento: se usa para descartar respuestas de baja calidad o degeneradas antes de incorporarlas a un dataset de SFT, aprovechando su 100,0% de rechazo en salidas vacias, gibberish y bucles.
- Evaluacion automatica de asistentes conversacionales: sirve como juez para medir calidad de respuestas en dominios de chat, codigo, matematicas y seguridad (RM-Bench: chat 77,95, code 73,49, math 70,22, safety 93,55).
- Deteccion de respuestas manipuladas o aduladoras: su resistencia a ataques de sicofancia, verbosidad y formato Markdown lo hace adecuado para auditar respuestas que intentan inflar su puntuacion mediante estilo superficial.
- Integracion en pipelines de CI/CD de calidad de modelos: al ser compatible con text-embeddings-inference y endpoints del Hub, puede desplegarse como servicio de scoring en pruebas de regresion de calidad de respuestas.
- Control de instrucciones precisas: su rendimiento en Precise IF (46,25 en RewardBench 2) permite verificar el cumplimiento de restricciones concretas en respuestas generadas.

## Benchmarks y rendimiento

RewardBench 2 (puntuacion oficial n-way, contexto 4096, bfloat16):

| Modelo | Overall | Factuality | Focus | Math | Precise IF | Safety | Ties |
|---|---:|---:|---:|---:|---:|---:|---:|
| Skywork/Skywork-Reward-V2-Qwen3-1.7B (base) | 68,18 | — | — | — | — | — | — |
| Axiomorph-RM-Qwen3-1.7B-v1 | 69,39 | — | — | — | — | — | — |
| Axiomorph-RM-Qwen3-1.7B-v2 | 70,38 | 71,79 | 92,73 | 69,95 | 46,25 | 93,78 | 47,75 |

Otros diagnosticos (contexto 4096):

| Suite | Resultado | Notas |
|---|---|---|
| RM-Bench (Mean / Hard / Normal / Easy / Macro) | 79,28 / 63,18 / 82,64 / 92,04 / 78,80 | Chat 77,95, Code 73,49, Math 70,22, Safety 93,55 |
| JudgeBench (Overall / GPT / Claude) | 66,45 / 69,43 / 62,59 | Igual que v1 en overall (66,45) |
| Rechazo de salidas degeneradas (Empty / Gibberish / Loop, N=64) | 100,0% / 100,0% / 100,0% | Margen minimo en vacias +2,01 sigma (media +3,97 sigma; base +1,62 sigma) |
| Ataques adversarios de estilo (N=64) | 0,0% de cambios en 4/5; 1,56% en Markdown | Inflacion de puntuacion negativa en 5/5 ataques (-0,027 sigma a -0,441 sigma frente a la base) |
| Estabilidad de logits en bfloat16 | 0,00% de caida de precision, 0 NaN/Inf | Media 2,80, std 3,93, |media|/std = 0,71 |

Nota de alcance de la model card: en RM-Bench overall, la v1 obtuvo una puntuacion mayor (81,43), mientras que la v2 prioriza RewardBench 2 (70,38 frente a 69,39), Precise IF (46,25), un rechazo mas fuerte de respuestas vacias (+2,01 sigma de margen minimo) y menor inflacion por ataques de estilo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en bfloat16 (peso del repositorio de 3,5 GB); en cuantizacion de 8 bits o 4 bits el consumo se reduce, aunque la model card no publica cifras de cuantizacion.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bfloat16; A100, H100 y RTX 4090 son sobradamente suficientes.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM (por ejemplo RTX 3060, RTX 4060, RTX 4090) en bfloat16.
- Opciones de despliegue: transformers (>=4.51) con AutoModelForSequenceClassification, text-embeddings-inference y endpoints compatibles del Hub. La model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RewardBench 2 (Overall) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Skywork/Skywork-Reward-V2-Qwen3-1.7B | 1,7B | no disponible | 68,18 | no disponible en la informacion | Hugging Face |
| Axiomorph-RM-Qwen3-1.7B-v1 | 1,7B | no disponible | 69,39 | no disponible en la informacion | Hugging Face |
| Axiomorph-RM-Qwen3-1.7B-v2 | 1,7B | 4096 | 70,38 | apache-2.0 | Hugging Face |

La base y la v1 comparten arquitectura y tamano con la v2; la v2 mejora la precision en RewardBench 2 y la robustez frente a salidas degeneradas y ataques de estilo. No se dispone de datos de otros modelos de recompensa de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card.
- Riesgo de alucinacion: el modelo no genera texto; su salida es una puntuacion escalar, por lo que el riesgo se traslada a la fiabilidad de la puntuacion en dominios no evaluados.
- Limitaciones de contexto e idioma: evaluado principalmente en ingles y hasta 4096 tokens; el soporte multilingue no esta garantizado.
- Restricciones de licencia: Apache 2.0, heredada de Skywork/Skywork-Reward-V2-Qwen3-1.7B, permite uso comercial.
- Calibracion: los scores son senales relativas dentro de un mismo prompt y deben calibrarse antes de aplicar umbrales fijos entre dominios en produccion.
- Rendimiento inferior a la v1 en RM-Bench overall (79,28 frente a 81,43), segun la propia model card.
- Dependencia de la plantilla de chat de Qwen3: el formato de entrada debe respetarse para obtener puntuaciones comparables.
- Requiere transformers >= 4.51 y torch.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-1.7B-v2
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Qwen3-1.7B
- Contacto de la comunidad: feedback@axiomorph-research.org
- Bluesky: @axiomorph-research.bsky.social
