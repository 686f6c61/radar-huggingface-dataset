# aisingapore/Qwen-SEA-LION-v5-27B-SpecDecoder

## Resumen

Qwen-SEA-LION-v5-27B-SpecDecoder es un modelo borrador (draft model) para decodificacion especulativa, desarrollado por AI Products Pillar de AI Singapore y financiado por el National Research Foundation de Singapur. No es un modelo generativo autonomo: se usa exclusivamente junto al modelo objetivo aisingapore/Qwen-SEA-LION-v5-27B, para el que propone arboles de tokens candidatos que el modelo grande verifica en una sola pasada. Su funcion es acelerar la inferencia del modelo objetivo sin alterar la calidad de sus salidas.

Tecnicamente implementa la arquitectura EAGLE-4: una cabeza borradora autoregresiva de una sola capa que lee los estados ocultos de tres capas del modelo objetivo y genera un arbol de candidatos que se validan de forma especulativa. El checkpoint pesa 3.089 millones de parametros (6,2 GB en safetensors) y esta pensado para desplegarse con el fork de vLLM de EAGLE-4, exponiendo una API compatible con OpenAI.

Su relevancia es practica: en las evaluaciones del autor multiplica el throughput del modelo objetivo entre 3x y 4x segun idioma y tarea, con una aceleracion especialmente marcada en lenguas del sudeste asiatico como birmano o filipino. La licencia MIT facilita su integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EAGLE-4: cabeza borradora autoregresiva de una capa con arbol de borrador, sobre estados ocultos de 3 capas del modelo objetivo |
| Parametros totales | 3.089.075.200 (3,09 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo objetivo Qwen-SEA-LION-v5-27B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh, my (birmano), id, fil, ms, ta, th, vi |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 6,2 GB) |

## Arquitectura y entrenamiento

El modelo es una cabeza borradora EAGLE-4 de una sola capa autoregresiva. Consume los estados ocultos de tres capas del modelo objetivo aisingapore/Qwen-SEA-LION-v5-27B y genera un arbol de tokens candidatos que el modelo grande verifica en una unica pasada. La configuracion de referencia usa node_top_k = 4, tree_depth = 14 y max_verify_width = 16, parametros con los que se midieron los resultados publicados.

El entrenamiento tuvo dos etapas. En la primera se entreno el backbone EAGLE-4, inicializado a partir de EAGLE-Corp/Qwen3.8-27B-EAGLE4, junto con una LM head inicializada desde la del modelo objetivo. En la segunda se entreno una LM head eficiente inicializada mediante descomposicion en valores singulares (SVD) de la LM head de la primera etapa. Los datos de entrenamiento provienen de aisingapore/SEA-Instruct-2602 y de los conjuntos nvidia/Nemotron-SFT-Math-v4 y nvidia/Nemotron-SFT-Competitive-Programming-v2, lo que orienta el borrador hacia instrucciones multilingues del sudeste asiatico, matematicas y programacion competitiva.

## Capacidades

- Aceleracion de decodificacion especulativa: propone arboles de tokens candidatos que el modelo objetivo verifica en una pasada, multiplicando el throughput.
- No genera texto de forma autonoma: la calidad, el sesgo y la seguridad de las salidas son los del modelo objetivo Qwen-SEA-LION-v5-27B.
- Cobertura multilingue alineada con el modelo objetivo: ingles, chino, birmano, indonesio, filipino, malayo, tamil, tailandes y vietnamita.
- Optimizado para tareas de matematicas (gsm8k, math500), codigo (humaneval, mbpp) y conversacion general (mt-bench).
- Compatible con tool calling y auto tool choice a traves del servidor vLLM configurado con los parsers qwen3 y qwen3_coder.
- Compatible con modo thinking del modelo objetivo (reasoning-parser qwen3).
- No soporta vision, audio ni otras modalidades por si mismo.

## Casos de uso

- Despliegue en produccion del modelo Qwen-SEA-LION-v5-27B con latencia reducida: sirviendo el modelo objetivo junto a este borrador en el fork vLLM de EAGLE-4, se obtiene entre 3x y 4x mas throughput sin cambiar la calidad de las respuestas, lo que reduce coste por token servido.
- Atencion al cliente multilingue en el sudeste asiatico: la aceleracion es mas alta en birmano (235,2 tok/s frente a 66,3 de linea base) y filipino (222,2 tok/s), idiomas donde el coste de inferencia suele ser el cuello de botella.
- Asistentes de codigo en produccion: en humaneval y mbpp el borrador alcanza 215,9 y 224,5 tok/s respectivamente, adecuado para autocompletado y generacion de codigo en pipelines de CI/CD con tool calling.
- Razonamiento matematico interactivo: en gsm8k y math500 el throughput sube a 261,5 y 252,7 tok/s, util para tutores o validadores que necesitan muchas generaciones largas con modo thinking.
- Servicio de API compatible con OpenAI: el servidor vLLM expone endpoints estandar, por lo que se puede integrar como backend en aplicaciones existentes que ya consumen la API de OpenAI.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como referencia para medir frente a MTP, borradores de difusion (DFlash2) y el EAGLE-4 original en cargas multilingues.
- Chatbot conversacional de largo alcance: en mt-bench el borrador rinde 197,1 tok/s (frente a 66,3 de linea base), adecuado para conversaciones multi-turno con generacion extensa.

## Benchmarks y rendimiento

Resultados publicados por el autor: throughput en tokens por segundo / longitud de aceptacion, a concurrencia 1, con 4096 tokens maximos generados, temperatura 1.0, top_k 20, top_p 0.95 y thinking activado. Para MTP se usaron 4 tokens especulativos; para DFlash2, 7 tokens especulativos.

| Dataset | Baseline (Qwen-SEA-LION-v5-27B) | con MTP | con DFlash2 | con EAGLE-4 original | con este SpecDecoder |
|---|---|---|---|---|---|
| gsm8k | 66,3 | 161,9/3,312 | 218,9/4,285 | 257,5/5,375 | 261,5/5,368 |
| math500 | 66,4 | 154,1/3,085 | 197,9/3,851 | 243,6/4,914 | 252,7/5,079 |
| humaneval | 66,3 | 138,0/2,757 | 171,2/3,304 | 205,5/4,060 | 215,9/4,252 |
| mbpp | 66,4 | 142,4/2,850 | 182,1/3,495 | 217,9/4,301 | 224,5/4,488 |
| mt-bench | 66,3 | 136,0/2,731 | 166,5/3,181 | 203,0/3,969 | 197,1/3,885 |
| birmano | 66,3 | 149,5/2,990 | 167,6/3,189 | 147,5/2,859 | 235,2/4,704 |
| filipino | 66,3 | 143,2/2,863 | 155,3/2,946 | 172,2/3,346 | 222,2/4,449 |
| indonesio | 66,4 | 133,4/2,660 | 142,3/2,712 | no disponible | no disponible |

## Requisitos de hardware

- VRAM adicional para el borrador: el checkpoint ocupa 6,2 GB en safetensors, que se suman a la memoria del modelo objetivo de 27B.
- El modelo objetivo de 27B requiere, en precision BF16, aproximadamente 54 GB de pesos; con el borrador se superan los 60 GB, por lo que se recomienda A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- No cabe en GPU de consumo de forma realista junto al modelo objetivo completo; seria necesario cuantizar el objetivo, opcion para la que no hay datos publicados de compatibilidad con este borrador.
- Despliegue recomendado: fork de vLLM de EAGLE-4 (github.com/eagle-hq/vllm) con --speculative-config method eagle_harness, attention-backend CUSTOM y linear-backend flashinfer_cutedsl.
- Latencia y throughput medidos a concurrencia 1: de 197 a 262 tok/s segun tarea, frente a 66 tok/s del modelo objetivo sin borrador.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Throughput (gsm8k) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aisingapore/Qwen-SEA-LION-v5-27B-SpecDecoder | EAGLE-4 draft | 3,09 B | 261,5 tok/s | MIT | Hugging Face |
| EAGLE-Corp/Qwen3.8-27B-EAGLE4 | EAGLE-4 draft | no disponible | 257,5 tok/s | no disponible | Hugging Face |
| z-lab/Qwen3.8-27B-DFlash2 | Borrador de difusion | no disponible | 218,9 tok/s | no disponible | Hugging Face |
| MTP integrado en el modelo objetivo | Multi-token prediction | no disponible | 161,9 tok/s | MIT (modelo objetivo) | Integrado en vLLM |

La ventaja del SpecDecoder es mas acusada en lenguas del sudeste asiatico: en birmano supera al EAGLE-4 original en un 59 por ciento de throughput (235,2 frente a 147,5 tok/s), mientras que en mt-bench queda ligeramente por debajo (197,1 frente a 203,0 tok/s).

## Limitaciones y advertencias

- No es un modelo autonomo: solo propone tokens y no puede usarse sin el modelo objetivo Qwen-SEA-LION-v5-27B.
- La calidad, los sesgos y los riesgos de seguridad son los del modelo objetivo; consultar su model card.
- La aceleracion depende del prompt, del idioma y de la concurrencia; en mt-bench rinde por debajo del EAGLE-4 original.
- Requiere el fork de vLLM de EAGLE-4 y backends especificos (CUSTOM, flashinfer_cutedsl), lo que limita la portabilidad a otros motores de inferencia.
- No hay datos publicados sobre cuantizacion ni sobre comportamiento con el modelo objetivo cuantizado.
- La cobertura linguistica se limita a los nueve idiomas declarados; el rendimiento fuera de ellos no esta documentado.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero no exime de las obligaciones del modelo objetivo.
- El numero de descargas (86) y de likes (0) indica una adopcion aun muy temprana; no hay validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-27B-SpecDecoder
- Modelo objetivo: https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-27B
- Coleccion SEA-LION v5: https://huggingface.co/collections/aisingapore/sea-lion-v5
- Sitio de SEA-LION: https://sea-lion.ai
- Fork de vLLM de EAGLE-4: https://github.com/eagle-hq/vllm
- Quickstart de EAGLE-4 para vLLM: https://github.com/eagle-hq/EAGLE-4/blob/main/docs/quickstart-vllm.md
- Backbone EAGLE-4 de partida: https://huggingface.co/EAGLE-Corp/Qwen3.8-27B-EAGLE4
- Dataset SEA-Instruct-2602: https://huggingface.co/datasets/aisingapore/SEA-Instruct-2602
- Dataset Nemotron-SFT-Math-v4: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Math-v4
- Dataset Nemotron-SFT-Competitive-Programming-v2: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Competitive-Programming-v2
- Licencia MIT: https://mit-license.org/
