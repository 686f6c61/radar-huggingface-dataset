# duckwork-ai/mallard-2b

## Resumen

Mallard 2B es un modelo de lenguaje de 1.630 millones de parametros desarrollado por duckwork-ai como motor del asistente de voz Duckwork, una aplicacion de macOS en la que el usuario piensa en voz alta y el modelo actua como interlocutor. Se trata de un ajuste fino de Qwen3.5-2B orientado a respuestas habladas breves, invocacion de herramientas en el momento adecuado y peticiones de aclaracion cuando la entrada se corta. Su interes practico radica en que demuestra como un modelo pequeno puede especializarse en una tarea conversacional concreta sin perder competencia general.

El modelo conserva el comportamiento base fuera de su dominio de aplicacion: en los benchmarks abiertos medidos por el autor se mantiene a menos de 2 puntos de Qwen3.5-2B en practicamente todas las categorias, salvo en prompts que exigen otro idioma. Para lograrlo se elimino el codificador de vision (unos 300 millones de parametros) y se recorto el vocabulario de 248.320 a 95.232 tokens, lo que reduce un 28% los parametros y acelera la generacion en torno a un 17%.

Se distribuye bajo licencia Apache-2.0 en safetensors bf16 para transformers y vLLM, y en varios GGUF para llama.cpp y Ollama, con una variante MLX de 6 bits para Apple Silicon. El contexto maximo no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-2B, sin codificador de vision) |
| Parametros totales | 1.629.129.024 (1,63B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, GGUF Q8_0, Q6_K, Q4_K_M, bf16 GGUF; MLX 6 bits y 4 bits (desaconsejado) |
| Idiomas soportados | Ingles (unico idioma soportado de forma efectiva; otras lenguas solo a nivel de bytes) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16) y GGUF |

## Arquitectura y entrenamiento

Mallard 2B parte de Qwen3.5-2B, un transformer denso, y aplica tres recortes deliberados: elimina el codificador de vision de aproximadamente 300 millones de parametros, reduce el vocabulario a 95.232 tokens (ingles, codigo y los merges necesarios, conservando los 256 tokens de byte para que cualquier texto siga codificandose) y se entrena y evalua siempre con el modo de razonamiento desactivado. El vocabulario recortado explica la mayor parte de la reduccion de parametros y de la mejora de velocidad.

El ajuste fino se orienta a las tareas de Duckwork: respuestas habladas cortas, sin formato enriquecido (sin negritas, encabezados ni tablas), uso de herramientas cuando corresponde y repregunta cuando la frase quedo incompleta. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor advierte que las cifras publicadas no son comparables con las de la model card de Qwen, que en su mayoria reporta modo thinking.

## Capacidades

- Generacion de texto conversacional en ingles con respuestas breves (mediana de 44 palabras frente a 92 del modelo base).
- Razonamiento e instrucciones generales: MMLU-Pro y GPQA Diamond practicamente a la par que el modelo base.
- Tool calling y function calling, con buen rendimiento en BFCL, incluyendo deteccion de irrelevancia (cuando no hay que llamar a ninguna herramienta).
- Conversacion multi-turno y peticiones de aclaracion ante entradas truncadas.
- Busqueda en sesiones anteriores y en documentacion conectada.
- Uso de herramientas de calculo para hora, fechas, sumas y unidades.
- Generacion de codigo, heredada del vocabulario de codigo del modelo base.
- Modo de razonamiento desactivado por diseno; no se entrena ni se mide con thinking.
- Sin capacidades de vision (codificador eliminado, aunque puede reincorporarse el original).
- Multilingue limitado: responde en ingles y declara una vez que solo habla ingles.

## Casos de uso

- Asistente de voz en escritorio: el modelo encaja en una app tipo Duckwork porque genera respuestas habladas cortas, sin formato, y repregunta cuando la transcripcion se corta, lo que reduce la friccion en conversaciones por voz.
- Atencion al cliente por voz o chat: su capacidad de tool calling y su deteccion de irrelevancia permiten decidir cuando consultar un sistema externo y cuando responder directamente, con respuestas concisas.
- Agente local en Apple Silicon: la variante MLX de 6 bits (1,2 GB) mantiene 294 de 324 puntos en las tareas de Duckwork y cabe en un MacBook, lo que habilita asistentes privados sin conexion.
- Automatizacion de flujos con herramientas: con BFCL live en 72,2 y BFCL irrelevance en 75,6, es adecuado para pipelines donde el modelo debe elegir entre varias funciones y evitar llamadas innecesarias.
- Resumen de sesiones de trabajo: obtiene 22 de 22 en la tarea de resumen escrito de una sesion, por lo que sirve para generar notas a partir de una conversacion larga.
- Despliegue en entornos con poca memoria: el GGUF Q6_K (1,34 GB) es la opcion recomendada por el autor para llama.cpp y Ollama, con 298 de 324 puntos, util para prototipos en portatiles.
- Recuperacion sobre documentacion conectada: la tarea de buscar en documentos enlazados alcanza 21 de 22, apropiada para asistentes de soporte tecnico con base de conocimiento.

## Benchmarks y rendimiento

Resultados medidos por el autor con thinking desactivado y decodificacion greedy, comparando con Qwen3.5-2B en el mismo entorno.

| Benchmark | Qwen3.5-2B | Mallard 2B | Diferencia |
|---|---|---|---|
| IFEval (prompt level, loose) | 70,6 | 66,7 | -3,9 |
| IFEval sin los 31 prompts de otro idioma | 69,2 | 67,8 | -1,4 |
| IFBench | 29,0 | 27,3 | -1,7 |
| MMLU-Pro | 51,3 | 50,8 | -0,6 |
| GPQA Diamond | 39,4 | 38,4 | -1,0 |
| BFCL non-live (AST) | 61,1 | 60,3 | -0,7 |
| BFCL live | 71,0 | 72,2 | +1,2 |
| BFCL multi-turn | 13,8 | 14,0 | +0,3 |
| BFCL relevance | 87,5 | 87,5 | 0 |
| BFCL irrelevance | 73,3 | 75,6 | +2,3 |

En las 324 tareas internas de Duckwork, Mallard obtiene 297 aciertos frente a 130 de Qwen3.5-2B. Por archivo, el bf16 y el Q8_0 logran 297, el Q6_K 298, el Q4_K_M 286 y el MLX de 6 bits 294; el MLX de 4 bits cae a 259 y el autor lo desaconseja.

## Requisitos de hardware

- VRAM estimada: unos 3,3 GB en bf16, 1,74 GB en Q8_0, 1,34 GB en Q6_K y 1,06 GB en Q4_K_M.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM para cuantizaciones GGUF; A100 o H100 para despliegues en bf16 con vLLM a mayor concurrencia.
- Cabe en GPU consumer: si, en tarjetas tipo RTX 3060, RTX 4060 o superiores con las cuantizaciones de 6 u 8 bits.
- Apple Silicon: la variante MLX de 6 bits (1,2 GB) esta pensada para Macs; el autor midio velocidad en un MacBook Air con M4 de 10 nucleos, aunque el dato concreto de tokens por segundo no aparece completo en la informacion disponible.
- Opciones de despliegue: transformers y vLLM para safetensors bf16; llama.cpp y Ollama para GGUF; mlx-lm para la variante MLX.
- Latencia y throughput: no disponibles de forma numerica; el autor indica que el recorte de vocabulario acelera la generacion aproximadamente un 17% respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mallard 2B | 1,63B | No disponible | MMLU-Pro 50,8; BFCL live 72,2; IFEval 66,7 | Apache-2.0 | Hugging Face (safetensors, GGUF, MLX) |
| Qwen3.5-2B | 2,27B (texto) | No disponible | MMLU-Pro 51,3; BFCL live 71,0; IFEval 70,6 | No disponible en la informacion | Hugging Face |
| Qwen3-4B-Instruct-2507 | 4B | No disponible | Usado por el autor como control de BFCL, sin cifras propias en la ficha | No disponible en la informacion | Hugging Face |

La comparacion directa solo es posible con Qwen3.5-2B, su modelo base: Mallard es mas pequeno, mas rapido y algo mejor en tool calling, a costa de perder capacidades multilingues y de vision. No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles de forma efectiva: otros idiomas se codifican byte a byte, con calidad baja y velocidad reducida; el modelo lo declara explicitamente.
- Sin vision: el codificador de Qwen3.5 fue eliminado, aunque puede reincorporarse el original.
- Sin modo de razonamiento: entrenado y medido con thinking desactivado; las cifras no son comparables con las de la model card de Qwen.
- IFEval cae 3,9 puntos en el conjunto completo por los prompts que requieren otro idioma; sin ellos la caida es de 1,4 puntos.
- La cuantizacion MLX de 4 bits reduce a la mitad las llamadas a herramientas (259 de 324); el autor recomienda evitarla.
- El GGUF Q4_K_M tiende a invocar herramientas con demasiada facilidad, segun el autor.
- Los GGUF dividen las comillas escapadas de forma ligeramente distinta al tokenizador de Hugging Face, un comportamiento heredado de llama.cpp.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al ser un ajuste de Qwen3.5-2B, hereda los del modelo base, no detallados aqui.
- Licencia Apache-2.0, que permite uso comercial; conviene revisar igualmente las condiciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duckwork-ai/mallard-2b
- Variante MLX 6 bits: https://huggingface.co/duckwork-ai/mallard-2b-mlx-6bit
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Aplicacion Duckwork: https://duckwork.ai
- Herramienta de evaluacion Inspect: https://inspect.aisi.org.uk/
