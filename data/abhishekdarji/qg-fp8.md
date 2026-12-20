# AbhishekDarji/qg-fp8

## Resumen

qg-fp8 es la version cuantizada en FP8 de qg-bf16, un ajuste fino de Qwen3-1.7B especializado en una unica tarea: tool calling y function calling de un solo turno. Lo publica el usuario AbhishekDarji como parte del proyecto QuantGuard, un trabajo de investigacion y evaluacion sobre cuantizacion de modelos pequenos para llamadas a funciones. El modelo base tiene 1.720.574.976 parametros y la version FP8 ocupa 2,03 GB en disco frente a los 3,44 GB de la version BF16, una reduccion del 41%.

El interes practico esta en el compromiso entre precision y rendimiento: la cuantizacion FP8 reduce el peso a la mitad aproximadamente y aumenta el throughput hasta 1,54x en una L4 con una sola peticion, a costa de una perdida de 1,10 puntos porcentuales en el benchmark xLAM (85,25% frente a 86,35%). En BFCL la diferencia no es estadisticamente significativa (89,50% frente a 89,30%). Es un modelo de investigacion, no validado para produccion, y su licencia Apache 2.0 hereda la de Qwen3-1.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-1.7B), cuantizado con compressed-tensors |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con prompts de hasta 896 tokens, descripciones de herramientas incluidas) |
| Tipos de cuantizacion | FP8 dinamico: pesos de 8 bits, activaciones de 8 bits escaladas en tiempo de ejecucion; `lm_head` en BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (heredada de Qwen3-1.7B) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso de 1.720.574.976 parametros, y se ajusta fino sobre el dataset Salesforce/xlam-function-calling-60k (CC BY 4.0) para la tarea de generar listas JSON de llamadas a herramientas. Posteriormente se cuantiza con llm-compressor 0.16.0 usando el esquema `FP8_DYNAMIC`: pesos de 8 bits y activaciones de 8 bits con escalado en tiempo de ejecucion, sin necesidad de datos de calibracion. El modulo `lm_head` se mantiene en BF16.

El proceso de preparacion de datos elimina las preguntas de entrenamiento y calibracion que se parecen a preguntas de test, y excluye por completo 354 funciones del conjunto de entrenamiento, lo que permite medir la generalizacion a funciones no vistas. El ajuste fino se hizo con una unica semilla aleatoria. La model card indica que el modelo se entreno con un prompt de sistema concreto (instrucciones de responder solo con una lista JSON de llamadas) y que el parametro `tools=` de la API usa otro formato de prompt que no fue probado.

## Capacidades

- Tool calling y function calling de un solo turno: genera listas JSON con nombre de funcion y argumentos.
- Manejo de parametros con tipo (`str`, `int`, `bool`) y marca `, optional` para parametros no obligatorios.
- Respuesta `[]` cuando ninguna herramienta encaja con la peticion.
- Llamadas multiples en una misma respuesta (varias entradas en la lista JSON).
- Compatible con vLLM 0.35.0 y con el formato de chat de OpenAI a traves del endpoint compatible.
- Modo thinking desactivable mediante `chat_template_kwargs` (`enable_thinking: False`); la model card recomienda desactivarlo.
- No se ha medido su capacidad en conversacion multiturno ni en chat general.

## Casos de uso

- Orquestacion de agentes con herramientas en ingles: el modelo recibe la descripcion JSON de las herramientas en el prompt de sistema y devuelve la llamada exacta, lo que permite integrarlo como capa de seleccion de herramienta en un pipeline de agentes donde el modelo grande solo recibe el resultado.
- Enrutado de consultas a APIs internas: con 1,7B de parametros y 2 GB en disco, puede desplegarse en una L4 para decidir a que endpoint llamar en funcion de la consulta del usuario y los parametros extraidos.
- Extraccion estructurada de argumentos: convertir texto libre en llamadas con argumentos tipados (ciudad, unidad, fechas, identificadores) para alimentar sistemas de reservas, busqueda o gestion de incidencias.
- Evaluacion de pipelines de cuantizacion: el propio proyecto QuantGuard lo usa como caso de estudio para comparar FP8 frente a BF16 en precision de llamadas y en throughput bajo carga.
- Servicio de alto rendimiento en GPU de consumo profesional: en una L4 alcanza 1.514 tokens/s con 64 peticiones paralelas, adecuado para entornos con muchas llamadas cortas y presupuesto de latencia ajustado.
- Despliegue en H200 para cargas grandes: 11.334 tokens/s con 128 prompts (8 peticiones x 16), lo que lo hace util como componente barato de un sistema mayor donde el modelo principal es mucho mas caro.
- Filtrado previo en sistemas RAG con herramientas: decidir si una consulta requiere invocar una herramienta antes de pasar al modelo generador, reduciendo coste por peticion.

## Benchmarks y rendimiento

| Metrica | qg-fp8 | qg-bf16 |
|---|---|---|
| Llamadas exactas, xLAM (2.000 preguntas) | 85,25% | 86,35% |
| Llamadas exactas, BFCL (1.000 preguntas) | 89,50% | 89,30% |
| Peso en disco | 2,03 GB | 3,44 GB |
| L4, 1 peticion | 95 tokens/s (1,54x) | 62 tokens/s |
| L4, 16 peticiones paralelas | 901 tokens/s (1,37x) | 656 tokens/s |
| L4, 64 peticiones paralelas | 1.514 tokens/s (1,35x) | 1.121 tokens/s |
| H200, 1 peticion | 187 tokens/s (1,07x) | 175 tokens/s |
| H200, 128 prompts (8 peticiones x 16) | 11.334 tokens/s (1,11x) | 10.215 tokens/s |

Una llamada exacta exige que todos los nombres de funcion y todos los argumentos sean correctos. La precision se midio en vLLM 0.35.0 sobre una L4. La velocidad es de tokens de salida por segundo con 64 tokens por peticion; las cifras de H200 se obtuvieron en instancias alojadas por Parasail e incluyen la latencia de red. La perdida de 1,10 puntos en xLAM es significativa (p ajustada < 0,001); la diferencia en BFCL no lo es (p ajustada = 1,000). Tres ejecuciones sobre las mismas 2.000 preguntas de xLAM dieron 85,25%, 85,70% y 85,95%. El resultado de BFCL usa una implementacion propia de sus reglas y un prompt propio, no es una puntuacion oficial de leaderboard.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2 GB de pesos en FP8 mas memoria para el contexto y el cache KV; no se publica una cifra exacta de VRAM total.
- GPUs probadas: NVIDIA L4 y H200, ambas con soporte nativo de FP8. La model card indica que solo se probo en GPUs con FP8 nativo.
- No hay datos sobre ejecucion en GPUs de consumo sin FP8 nativo (RTX 4090, etc.); no se ha publicado soporte ni rendimiento en ellas.
- Despliegue: vLLM 0.35.0 (`vllm serve AbhishekDarji/qg-fp8`), compatible con el endpoint de chat de OpenAI. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Throughput: 95 tokens/s con una peticion en L4, 1.514 tokens/s con 64 peticiones paralelas en L4; 187 tokens/s con una peticion en H200 y 11.334 tokens/s con 128 prompts en H200.
- Dos ejecuciones del mismo modelo en H200 difirieron un 9%, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qg-fp8 | 1,72B | no disponible | 85,25% xLAM, 89,50% BFCL (evaluacion propia) | Apache 2.0 | Hugging Face |
| qg-bf16 | 1,72B | no disponible | 86,35% xLAM, 89,30% BFCL | Apache 2.0 | Hugging Face |
| Qwen3-1.7B | 1,72B | no disponible en la informacion proporcionada | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de Qwen3-1.7B ni de otros modelos de tool calling en la informacion proporcionada, por lo que no se pueden comparar cifras de rendimiento con alternativas.

## Limitaciones y advertencias

- Una sola habilidad: tool calling de un solo turno. No se midio la precision en conversaciones multiturno ni en chat general.
- Entrenado con prompts en ingles de hasta 896 tokens, descripciones de herramientas incluidas; no se conoce su comportamiento fuera de ese rango o en otros idiomas.
- Las llamadas se compararon con las esperadas, nunca se ejecutaron; hay que validar cada llamada antes de lanzarla.
- Puede elegir una funcion o un argumento incorrecto: aproximadamente 1 de cada 7 preguntas de xLAM no fue exactamente correcta.
- Variabilidad entre ejecuciones: 85,25%, 85,70% y 85,95% en tres pasadas sobre el mismo conjunto.
- Un unico ajuste fino con una unica semilla; cada velocidad se midio una vez y corresponde a esa GPU concreta.
- El resultado de BFCL no es una puntuacion oficial de leaderboard: usa implementacion y prompt propios.
- Modelo de investigacion y evaluacion, no probado para uso en produccion.
- Los datos de entrenamiento (xLAM 60k, CC BY 4.0) fueron publicados por sus autores solo para fines de investigacion; hay que revisar ambas licencias antes de cualquier otro uso.
- Requiere seguir el prompt de sistema exacto con el que se entreno y desactivar el modo thinking; el parametro `tools=` de la API usa otro formato no probado.
- Solo se probo en GPUs con FP8 nativo (L4 y H200); no hay datos de rendimiento en otras GPUs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbhishekDarji/qg-fp8
- Modelo base BF16: https://huggingface.co/AbhishekDarji/qg-bf16
- Modelo original: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio QuantGuard: https://github.com/Darji23/QuantGuard
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Paper APIGen (arXiv:2406.18518): https://arxiv.org/abs/2406.18518
- Licencia Apache 2.0 de Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
