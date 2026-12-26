# fengye404/FlashCUA-Qwen3.5-2B-MLX-4bit

## Resumen

FlashCUA-Qwen3.5-2B-MLX-4bit es un modelo de vision-lenguaje compacto especializado en operar interfaces graficas (GUI agents) mediante vision pura, obtenido por post-entrenamiento de Qwen/Qwen3.5-2B sobre el dataset fengye404/FlashCUA-GUI-RIL-Dataset. Lo publica el usuario fengye404 y su distribucion esta en formato MLX 4-bit selectivo para Apple Silicon. Su proposito es resolver la ejecucion local de acciones sobre pantalla (clic, escritura, espera, finalizacion) con latencia de milisegundos y sin necesidad de nube.

La aportacion tecnica principal es el Reduced Instruction Language (RIL) de FlashCUA: un lenguaje de salida sin cadena de razonamiento (zero-CoT) con comandos atomicos como clic, escritura, noop y done, expresados en coordenadas normalizadas de 0 a 999 tanto en X como en Y. Esto reduce el numero de tokens generados por accion (max_tokens=20 en el ejemplo oficial) y permite bucles cerrados de varios pasos sobre macOS, Windows y Linux a partir de capturas de pantalla de 1280x736.

Resulta relevante ahora porque demuestra que un modelo de 2B con cuantizacion 4-bit (en torno a 2,4 GB de memoria activa segun la model card) puede alcanzar 23 de 24 aciertos en localizacion de botones UI y 4 de 8 episodios en flujos GUI multi-paso, con 219 ms por paso en Apple M5 Max, abriendo la automatizacion de escritorio en local sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (VLM) derivada de Qwen/Qwen3.5-2B; el detalle interno de la arquitectura del backbone no se especifica en la informacion disponible |
| Parametros totales | 2B nominales segun el nombre del modelo y el modelo base; recuento exacto no disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4-bit selectivo: vision_tower y embed_tokens se conservan en BF16; el resto en 4 bits |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx), tamano de repo 2,5 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un modelo multimodal de la familia Qwen3.5, y se post-entrena en dos etapas segun la model card: una fase SFT con 10.360 transiciones auditadas visualmente a 1280x736 y una fase de RL online con 5.160 prompts verificables (denominada DR-GRPO, equivalente a un esquema GRPO con recompensas verificables). El conjunto de datos abarca 9.479 capturas unicas, usa el 100 % de coordenadas normalizadas 0..999 y, segun el autor, no presenta solapamiento lexico ni de layout con el holdout ni con 12306.cn.

Una decision de ingenieria destacada es la unificacion de escala de coordenadas: mezclar coordenadas normalizadas 0..999 y pixeles crudos 0..1279x735 en un modelo sub-1B provocaba interferencia de escala entre variantes de prompt, por lo que se estandarizo todo el post-entrenamiento y la evaluacion a 0..999. En inferencia se fuerza el prefijo de respuesta con las etiquetas think vacias seguidas de la marca de apertura del comando RIL, y la generacion se detiene inmediatamente al emitir el simbolo de cierre, lo que limita la salida a muy pocos tokens por paso. La cuantizacion MLX 4-bit mantiene en BF16 el torre de vision y los embeddings de tokens para preservar la precision de la localizacion espacial.

## Capacidades

- Localizacion de elementos UI (grounding) por vision pura: 23 de 24 objetivos en la evaluacion de un solo paso, con un error mediano de 2,2 px.
- Ejecucion de acciones GUI mediante el lenguaje RIL: clic en coordenadas, escritura de texto literal, noop y marcado de finalizacion.
- Flujos GUI cerrados de multiples pasos (5 a 8 pasos) con 4 de 8 episodios completados y un 79,6 % de progreso en hitos.
- Auto-correccion visual en entornos en vivo: la variante 4B logra 3 de 7 hitos en una consulta zero-shot de 12 pasos en kyfw.12306.cn; la variante 2B tambien alcanza 3 de 7.
- Salida sin razonamiento explicito (zero-CoT), pensada para baja latencia.
- Soporte multilingue de entrada en chino e ingles, incluyendo instrucciones de tarea en chino.
- Integracion con agentes de programacion mediante una CLI (flashcua serve, flashcua click, flashcua run) y API de Python con mlx-vlm.
- No se documentan capacidades de tool calling, function calling generico, razonamiento math/codigo o audio en la informacion disponible.

## Casos de uso

- Automatizacion de escritorio local en macOS: con el daemon flashcua serve el modelo permanece en memoria unificada y ejecuta clics atomicos a partir de instrucciones en lenguaje natural, evitando el coste de arranque en frio en cada accion.
- RPA ligero sobre aplicaciones heredadas sin API: el modelo identifica botones por descripcion visual ("boton verde de empezar exportacion") y emite la coordenada normalizada para que un script la traduzca a la pantalla, lo que sirve en sistemas de escritorio antiguos sin accesibilidad programatica.
- Agentes GUI de varios pasos en entornos controlados: con la instruccion de subagente en bucle (flashcua run con max-turns) se pueden encadenar formularios, seleccion de opciones y envio en tareas de hasta 8 pasos, adecuado para pruebas end-to-end de aplicaciones.
- Pruebas de regresion visual automatizadas: tras un cambio de interfaz, el modelo comprueba si el objetivo sigue localizandose con el mismo comando RIL y detecta desplazamientos de layout a partir de la diferencia de coordenadas.
- Prototipado de agentes para investigacion en interaccion: el RIL de un solo comando y el prefijo forzado simplifican la evaluacion de politicas de grounding en un modelo de 2B ejecutable sin GPU dedicada.
- Asistentes asistivos de baja latencia: la latencia medida de 219 ms por paso en Apple M5 Max permite responder a comandos de raton simulados en interfaces de control por voz o accesibilidad sin recurrir a servicios en la nube.
- Automatizacion de tareas en entornos sin datos sensibles fuera del equipo: la licencia Apache 2.0 y la ejecucion local encajan en operaciones sobre sistemas internos donde no se permite enviar capturas a terceros.

## Benchmarks y rendimiento

La tabla procede de la seccion de benchmarks de la model card. Los resultados se midieron a 1280x736 con vision pura y 4 bits en Apple M5 Max. La fila resaltada de FlashCUA-4B se incluye como referencia del mismo autor, no como resultado del modelo 2B.

| Modelo | Memoria activa | Mediana por paso | Grounding UI (24) | Flujos de 5-8 pasos (8) | Aim de 10 objetivos | Live 12306.cn (zero-shot) |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (sin post-entrenar) | 34,71 GB | 690 ms | — | — | 5,43 s (10/10) | 7/7 (13,0 s) |
| Qwen3.5-4B (sin post-entrenar) | 3,03 GB | 388 ms | 14/24 (58,3 %) | 6/8 | 4,17 s (10/10) | 0/7 |
| FlashCUA-0.8B | 0,99 GB | 112 ms | 22/24 (91,7 %) | 0/8 | 1,31 s (10/10) | 0/7 |
| **FlashCUA-2B** | **2,45 GB** | **219 ms** | **23/24 (95,8 %)** | **4/8** | **2,31 s (10/10)** | **3/7** |
| FlashCUA-4B | 3,03 GB | 319 ms | 24/24 (100 %) | 8/8 (100 %) | 3,35 s (10/10) | 3/7 |

El modelo 2B mejora al Qwen3.5-4B sin post-entrenar en grounding (95,8 % frente a 58,3 %) con menos memoria activa, pero pierde en flujos largos (4/8 frente a 6/8). No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- El autor indica un consumo de memoria activa de 2,45 GB para la variante 2B en 4 bits; el ejemplo del daemon menciona 1-3 GB de RAM en memoria unificada.
- Formato exclusivo para Apple Silicon (libreria MLX): no funciona en GPU NVIDIA ni AMD directamente. Para esas plataformas existe la variante GGUF del mismo autor.
- Encaja en Mac con memoria unificada de 8 GB o superior; en el ejemplo se ejecuta en un Apple M5 Max.
- Opciones de despliegue: mlx-vlm (API de Python), CLI flashcua (servicio en memoria con flashcua serve) y, para el mismo post-entrenamiento, las variantes GGUF para llama.cpp y el BF16 universal de Hugging Face.
- Latencia medida: 219 ms por paso en Apple M5 Max; en equipos anteriores con Apple Silicon no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlashCUA-Qwen3.5-2B-MLX-4bit | 2B (4-bit) | No disponible | Grounding 23/24; 4/8 flujos | Apache 2.0 | MLX en HF; GGUF y BF16 del mismo autor |
| FlashCUA-Qwen3.5-0.8B-MLX-4bit | 0,8B (4-bit) | No disponible | Grounding 22/24; 0/8 flujos; 112 ms/paso | Apache 2.0 | MLX, GGUF y BF16 |
| FlashCUA-Qwen3.5-4B-MLX-4bit | 4B (4-bit) | No disponible | Grounding 24/24; 8/8 flujos; 319 ms/paso | Apache 2.0 | MLX, GGUF y BF16 |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Sin post-entrenar; no se publican metricas GUI | Apache 2.0 | HF universal |

## Limitaciones y advertencias

- Alcance limitado: es un modelo de operador GUI, no un asistente general; su salida esperada es un unico comando RIL y el prompt del sistema debe respetarse para no degradar la precision.
- Solo Apple Silicon en esta distribucion; no es portable a Windows ni Linux sin usar las variantes GGUF del mismo autor.
- Idiomas documentados solo chino e ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- La evaluacion es pequeña: 24 objetivos de grounding y 8 episodios de flujo; no hay benchmark estandar (MMLU, HumanEval) que permita comparar con la literatura general.
- Riesgo de alucinacion de coordenadas y de comandos: en flujos largos falla 4 de 8 episodios y en el caso en vivo de 12306.cn acierta 3 de 7 hitos, por lo que requiere supervisión y validacion posterior al clic.
- El caso zero-shot en 12306.cn esta declarado explicitamente sin solapamiento lexico ni de layout con el dataset de entrenamiento, pero no se aportan resultados de generalizacion sobre otros dominios medidos de forma independiente.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion y conservacion del aviso de licencia; no se documentan restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes y se creo y actualizo el mismo dia, por lo que no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/fengye404/FlashCUA-GUI-RIL-Dataset
- Variante 0.8B BF16: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B
- Variante 0.8B MLX 4-bit: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B-MLX-4bit
- Variante 0.8B GGUF: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B-GGUF
- Variante 2B BF16: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B
- Variante 2B GGUF: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B-GGUF
- Variante 4B BF16: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B
- Variante 4B MLX 4-bit: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B-MLX-4bit
- Variante 4B GGUF: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B-GGUF
- Repositorio y CLI flashcua: https://github.com/fengye404/flashcua-mlx.git
