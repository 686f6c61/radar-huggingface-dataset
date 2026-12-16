# litert-community/Falcon-H1-Tiny-R-0.6B

## Resumen

Falcon-H1-Tiny-R-0.6B es un modelo de lenguaje de 0,6 mil millones de parametros desarrollado por TII (Technology Innovation Institute) y convertido al formato LiteRT-LM por la comunidad litert-community para su ejecucion en dispositivos. Se trata de un modelo de razonamiento que abre de forma autonoma un bloque de etiquetas think antes de responder, lo que permite separar el razonamiento interno de la respuesta final mediante el canal `thought` del runtime.

La arquitectura es hibrida: cada una de sus 44 capas combina una rama de atencion con grouped-query attention y una rama de Mamba2 selective-scan en paralelo, manteniendo estado KV mas estado recurrente de tamano constante (convolucion y SSM). Esta combinacion reduce el coste de memoria frente a un transformer puro y esta pensada para inferencia en el borde (moviles, portatiles y GPUs de consumo).

Su relevancia actual radica en que ofrece capacidades de razonamiento con un presupuesto de pensamiento controlable (`--thinking-budget`) en un fichero de 873 MB, ejecutable en GPU de moviles como Galaxy S26, Pixel 8a o iPhone 17 Pro con velocidades de decodificacion de entre 10 y 22,8 tokens por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: atencion GQA + Mamba2 selective-scan en paralelo, 44 capas |
| Parametros totales | 0,6B (denominacion del modelo; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (se exportan firmas de prefill de 1 a 1024 tokens; presupuesto de generacion de 2048 tokens en las pruebas) |
| Tipos de cuantizacion | int8 dinamico en lineales (solo FC); tabla de embeddings externa en float; convoluciones y scan en float; activaciones fp32 declaradas para GPU |
| Idiomas soportados | No disponible |
| Licencia | Falcon LLM License (other) |
| Formato de pesos | LiteRT-LM (.litertlm), fichero `Falcon-H1-Tiny-R-0.6B_int8.litertlm` de 873 MB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura hibrida en la que cada una de las 44 capas ejecuta simultaneamente una rama de atencion con grouped-query attention y una rama Mamba2 de escaneo selectivo. Cada capa almacena estado KV ademas de estado recurrente de tamano constante (convolucion y SSM), lo que evita el crecimiento lineal de la cache con la longitud de la secuencia. La conversion a LiteRT-LM mantiene el parche de cache hibrida comun a la familia Falcon-H1 y anade un empaquetado especifico para modelos de razonamiento, con el canal `thought` declarado en el fichero.

La receta de cuantizacion aplica int8 dinamico unicamente a las capas lineales (FC), deja la tabla de embeddings externalizada en float y mantiene convoluciones y scan en float. El autor justifica esta decision: en este checkpoint una tabla de embeddings en int8, incluso por filas, desestabiliza de forma medible el razonamiento, provocando pensamiento desbocado y cambios en decodificacion greedy que la receta solo-FC no muestra. El embedder se separa en una seccion propia del lado de la CPU para que el grafo del decodificador sea completamente delegable a GPU.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El modelo base es `tiiuae/Falcon-H1-Tiny-R-0.6B`, y esta version es una conversion cuantizada del mismo.

## Capacidades

- Generacion de texto con modo de razonamiento explicito: abre un bloque de etiquetas think antes de responder y el runtime separa el razonamiento (canal `thought`) de la respuesta final.
- Presupuesto de pensamiento controlable mediante `--thinking-budget`, que trunca el razonamiento en el numero exacto de tokens indicado (verificado con un limite de 16 tokens).
- Razonamiento matematico: 76/100 en GSM8K con el fichero int8 (frente a 71/100 del modelo bf16 en PyTorch, mismo protocolo).
- Razonamiento logico y de sentido comun en pruebas de 8 preguntas: todas las preguntas de razonamiento, logica y matematicas pasan en todos los backends probados (CPU y GPU de Mac, CPU y Metal de iPhone).
- Capacidad multilingue: no disponible (no se declaran idiomas en la model card).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el modelo si produce cadenas de razonamiento antes de responder.
- Capacidades de vision o audio: no disponibles.
- Compatibilidad con plantilla de chat actualizada el 2026-09-21 para aceptar la forma de partes de contenido de la version 0.18 (forma de cadena sin cambios).
- Tokens de parada: `<|end_of_text|>` (11) y `<|im_end|>` (228), tomados de la `generation_config` original.

## Casos de uso

- Asistente de razonamiento en movil sin conexion: el modelo cabe en 873 MB y se ejecuta en GPU de Galaxy S26 (16,1 tok/s de decodificacion), Pixel 8a (10,0 tok/s) o iPhone 17 Pro (22,8 tok/s), lo que permite ofrecer respuestas razonadas en aplicaciones nativas sin depender de la nube.
- Control de coste de razonamiento en produccion: con `--thinking-budget` se puede fijar un limite de tokens de razonamiento (por ejemplo 256) para equilibrar calidad y latencia en tareas donde el modelo tiende a pensar en exceso.
- Resolucion de problemas aritmeticos y de logica en el dispositivo: con 76/100 en GSM8K, es adecuado para calculos y problemas verbales de complejidad media integrados en apps de productividad o educativas.
- Asistente de escritura con trazabilidad del razonamiento: al separar el canal `thought` de la respuesta, la interfaz puede mostrar u ocultar el razonamiento interno segun el caso de uso, util en herramientas de depuracion o auditoria.
- Prototipado de agentes en el borde: la ventana de prefill de hasta 1024 tokens y el estado recurrente de tamano constante permiten mantener conversaciones multi-turno con memoria acotada en dispositivos con poca RAM.
- Evaluacion comparativa de cuantizacion: el fichero sirve como referencia reproducible para estudiar el efecto de int8 en modelos de razonamiento pequenos, con protocolo documentado (GSM8K con 100 preguntas, greedy, presupuesto de 2048 tokens).
- Despliegue en portatiles Apple Silicon: en un M4 Max alcanza 2216 tok/s de prefill y 97,8 tok/s de decodificacion en GPU (TTFT de 0,13 s), suficiente para uso interactivo en escritorio.

## Benchmarks y rendimiento

Rendimiento en GSM8K (100 preguntas, greedy, presupuesto de 2048 tokens, respuestas evaluadas despues del cierre de las etiquetas think):

| Modelo | GSM8K |
|---|---|
| Falcon-H1-Tiny-R-0.6B int8 (LiteRT-LM) | 76/100 |
| Falcon-H1-Tiny-R-0.6B bf16 (PyTorch) | 71/100 |

El autor indica que los cambios por pregunta se producen en ambas direcciones (64 correctas en ambos), lo que atribuye a ruido de cuantizacion y no a degradacion.

Prueba de 8 preguntas (litert-lm 0.16.0, presupuesto de 2048 tokens):

| Backend | Aciertos |
|---|---|
| Mac CPU | 6/8 |
| Mac GPU | 7/8 |
| iPhone CPU | 6/8 |
| iPhone Metal | 6/8 |

Los fallos corresponden a dos preguntas de recuperacion de hechos ("capital de Japon", "gracias en frances") que el modelo bf16 tambien falla bajo perturbaciones de un token en el prompt.

Rendimiento en Apple M4 Max (`litert-lm benchmark`, litert-lm 0.16.0, `-p 256 -d 256 --runs 3 --cache no`):

| Backend | Prefill (256) | Decodificacion | TTFT |
|---|---|---|---|
| GPU | 2216 tok/s | 97,8 tok/s | 0,13 s |
| CPU | 381 tok/s | 47,8 tok/s | 0,69 s |

Rendimiento en dispositivo (arranque en frio, ejecuciones unicas, prompt compuesto de 148 tokens):

| Dispositivo | Backend | Prefill | Decodificacion | TTFT (frio) |
|---|---|---|---|---|
| Galaxy S26 | GPU | 310 tok/s | 16,1 tok/s | 760 ms |
| Pixel 8a | GPU | 109 tok/s | 10,0 tok/s | 2,08 s |
| iPhone 17 Pro | GPU | 260 tok/s | 22,8 tok/s | 12,88 s |

En Galaxy S26 y Pixel 8a se delegaron las 6566 operaciones a GPU. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero int8 ocupa 873 MB; el repositorio completo pesa 2,6 GB. La memoria pico concreta por dispositivo no esta disponible en el extracto proporcionado.
- GPUs recomendadas: no hay recomendaciones explicitas para GPU de escritorio; el modelo esta orientado a GPU integradas de moviles y Apple Silicon (M4 Max medido).
- Cabe en GPU de consumo: si, en moviles de gama alta (Galaxy S26, iPhone 17 Pro) y en Apple Silicon; no hay datos para RTX 4090, A100 o H100.
- Opciones de despliegue: LiteRT-LM (requiere version 0.16 o superior; la correccion del bug de Engine compartido esta en v0.20.0). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en M4 Max, TTFT de 0,13 s en GPU y 0,69 s en CPU; decodificacion de 97,8 tok/s en GPU y 47,8 tok/s en CPU. En moviles, TTFT en frio entre 760 ms (Galaxy S26) y 12,88 s (iPhone 17 Pro).
- Firmas de prefill multi-longitud (1 a 1024) exportadas para que el runtime seleccione fragmentos ajustados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Falcon-H1-Tiny-R-0.6B (esta ficha) | 0,6B | No disponible (prefill hasta 1024) | .litertlm int8 | Falcon LLM License | Hugging Face, 410 descargas |
| Falcon-H1-0.5B / 1.5B / 3B-Instruct (conversiones LiteRT-LM) | 0,5B a 3B | No disponible | .litertlm | Falcon LLM License | Hugging Face (litert-community) |
| Falcon-H1-Tiny-R-0.6B (bf16, PyTorch) | 0,6B | No disponible | safetensors (presumible) | Falcon LLM License | Hugging Face (tiiuae) |

Los modelos de la misma familia comparten el parche de cache hibrida; la version Tiny-R se distingue por el empaquetado especifico de razonamiento y el canal `thought`. No se dispone de datos de benchmarks de las otras conversiones en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion en recuperacion de hechos: dos preguntas factuales fallan en todos los backends, y el modelo bf16 tambien las falla bajo perturbaciones minimas del prompt; a esta escala, la fiabilidad factual es limitada.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se declara cobertura multilingue.
- Restricciones de licencia: Falcon LLM License (terminos en https://falconllm.tii.ae/falcon-terms-and-conditions.html); deben revisarse las condiciones para uso comercial antes de desplegar.
- Bug de Engine compartido: en litert-lm 0.18.0, reutilizar un Engine para una segunda conversacion reutiliza tokens del prompt compartido sin reiniciar el estado recurrente, lo que puede producir respuestas incorrectas (ejemplo documentado: respuesta "white" a la pregunta del color del cielo). La correccion esta en LiteRT-LM v0.20.0 (commit e1f86b05); el modelo no se ha probado con Engine compartido en v0.20.0. Recomendacion del autor: crear un Engine nuevo por conversacion.
- La cuantizacion int8 de la tabla de embeddings desestabiliza el razonamiento en este checkpoint; no debe aplicarse aunque parezca una optimizacion natural.
- El modelo requiere litert-lm 0.16 o superior.
- La variante de token de inicio cuesta una respuesta correcta a este tamano; la plantilla incluida reproduce el flujo de tokens original byte a byte.
- No hay informacion sobre tool calling, agentes o capacidades multimodales, por lo que no deben asumirse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Falcon-H1-Tiny-R-0.6B
- Modelo base: https://huggingface.co/tiiuae/Falcon-H1-Tiny-R-0.6B
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Release LiteRT-LM v0.20.0: https://github.com/google-ai-edge/LiteRT-LM/releases/tag/v0.20.0
- Commit de correccion del Engine compartido: https://github.com/google-ai-edge/LiteRT-LM/commit/e1f86b05bf8a731331622a2622440e9f93d9a9f5
- Issue abierto sobre el Engine compartido: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Carta de rendimiento edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/falcon-h1-tiny-r-0.6b-int8/CARD.md
- Terminos de licencia Falcon: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Conversion Falcon-H1-3B-Instruct: https://huggingface.co/litert-community/Falcon-H1-3B-Instruct
