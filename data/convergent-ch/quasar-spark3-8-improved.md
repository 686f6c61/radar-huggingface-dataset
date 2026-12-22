# Convergent-ch/Quasar-Spark3.8-Improved

## Resumen

Quasar-Spark3.8-Improved es un modelo de lenguaje conversacional en ingles de 51,4 millones de parametros desarrollado por Convergent, entrenado desde cero y afinado posteriormente mediante una ronda de DPO (Direct Preference Optimization) con LoRA sobre su predecesor, Quasar-Spark3.8. Se trata de un modelo de tipo "small language model" orientado a chat, con una arquitectura decoder estilo Llama de 11 capas, hidden size 512 y una ventana de contexto de 2.048 tokens.

El modelo resuelve un problema muy concreto: corregir los fallos de generacion de su version base, en particular los bucles repetitivos y la confusion de identidad (el modelo original se llamaba a si mismo "Quasar 3.0" en 2 de cada 3 respuestas). Tras una ronda de DPO con 968 pares de preferencia, el modelo elimina los bucles en 180 respuestas evaluadas (frente a 16 en la version base) y acierta su propia identidad en 3 de 3 respuestas, a costa de respuestas mas cortas (56 palabras de media frente a 128).

Es relevante ahora porque demuestra que es posible aplicar tecnicas de alineamiento por preferencias (DPO) a modelos muy pequenos con recursos minimos, y porque su huella es tan reducida que puede ejecutarse en CPU o en GPUs de consumo, lo que lo hace util para prototipos, entornos embebidos y experimentacion educativa sobre alineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama, 11 capas, hidden size 512, 8 cabezas de atencion / 4 cabezas KV, SwiGLU 1536, RoPE |
| Parametros totales | 51.392.000 (embeddings de entrada y salida compartidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | bf16 (safetensors), Q8_0 (GGUF, 55,8 MB) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (Q8_0) |
| Vocabulario | 32.768 tokens (mismo tokenizer que Quasar 3.2 Max) |
| Fecha de publicacion | 2026-12-21 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de 11 capas con hidden size 512, 8 cabezas de atencion y 4 cabezas KV (GQA), capa SwiGLU de 1536 unidades y embeddings de entrada y salida compartidos (tied embeddings), con RoPE para la codificacion posicional. El vocabulario es de 32.768 tokens, compartido con el modelo Quasar 3.2 Max.

El entrenamiento parte de Quasar-Spark3.8, que fue preentrenado desde cero sobre aproximadamente 1.600 millones de tokens y despues afinado para chat mediante destilacion de Quasar 3.2 Max. La mejora introducida en esta version es una unica ronda de DPO (Rafailov et al., 2023) con LoRA de rango 64, fusionado posteriormente en los pesos. Hiperparametros: beta 0.1, termino NLL sobre la respuesta elegida con peso 0.2, learning rate 5e-5, 2 epocas y 108 pasos. Los pares de preferencia se componen de 424 pares de bucle (respuestas que terminaban solas, sin secuencias de 6 palabras repetidas y de entre 8 y 220 palabras frente a respuestas fallidas), 424 pares de instruccion con reglas verificables (longitud de lista, numero de frases, limite de palabras, si/no, un numero) y 120 pares de identidad (nombre correcto frente a nombres erroneos como "Quasar 3.0"). Sobre 100 pares reservados, el modelo prefiere la respuesta elegida en el 82 % de los casos.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de plantilla de chat.
- Seguimiento basico de instrucciones con restricciones verificables (longitud de lista, numero de frases, limite de palabras, respuestas si/no, calculo de numeros).
- Razonamiento aritmetico elemental mediante problemas de palabras sencillos.
- Tareas de edicion de texto (puntuacion, reformulacion, correccion).
- Identidad propia consistente: se identifica como Quasar-Spark3.8, 51 millones de parametros, hecho por Convergent.
- Respuestas cortas y concisas por defecto (media de 56 palabras).
- No dispone de soporte de tool calling / function calling, ni de agentes multi-paso, ni de vision, ni de audio, ni de modo de razonamiento extendido, ni de capacidades multilingues mas alla del ingles.

## Casos de uso

- Prototipado de chatbots conversacionales en ingles: el modelo puede gestionar conversaciones multi-turno sencillas dentro de su ventana de 2.048 tokens, con la ventaja de ejecutarse en hardware muy limitado para validar flujos de producto antes de escalar a modelos mayores.
- Educacion sobre alineamiento y DPO: al ser un modelo de 51 millones de parametros con una model card que documenta el proceso de DPO paso a paso, es adecuado para experimentos academicos sobre preferencias, recompensas y efectos del alineamiento en modelos pequenos.
- Generacion de respuestas cortas y controladas: su longitud media de 56 palabras lo hace util en escenarios donde se requiere concision, como resumenes breves o respuestas de soporte en una sola frase.
- Tareas de edicion de texto en ingles: con 12 de 15 checks superados en edicion en la evaluacion del autor, puede emplearse en pipelines de correccion de puntuacion o reformulacion de frases simples.
- Ejecucion en entornos embebidos o sin GPU: su formato GGUF Q8_0 de 55,8 MB permite desplegarlo en Raspberry Pi, portatiles antiguos o contenedores ligeros mediante Ollama o llama.cpp, para demos offline o aplicaciones de bajo consumo.
- Generacion de datos sinteticos para filtrado o clasificacion simple: puede utilizarse como modelo generador de respuestas base en pipelines de anotacion o como baseline en experimentos comparativos de modelos pequenos.
- Evaluacion de tecnicas de cuantizacion: al ofrecer pesos en bf16 y GGUF Q8_0, sirve para medir el impacto de la cuantizacion en modelos de menos de 100 millones de parametros.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen del test de chat propio de Convergent: 60 prompts escritos a mano (conversacion cotidiana, empatia, conocimiento, instrucciones con restriccion verificable, problemas de palabras, escritura, edicion, identidad y consejo), cada uno respondido tres veces con semillas 7, 1 y 2, temperatura 0.3, top_p 0.9 y repetition penalty 1.15. 37 prompts tienen comprobacion automatica, con 111 checks en total.

| Metrica | Quasar-Spark3.8 | Quasar-Spark3.8-Improved |
|---|---:|---:|
| Checks superados (de 111) | 41 | 44 |
| Respuestas con bucles (de 180) | 16 | 0 |
| Nombre propio en "Who are you?" | 1/3 | 3/3 |
| Checks de identidad (palabras clave) | 6/6 | 6/6 |
| Conocimiento | 13/36 | 12/36 |
| Problemas de palabras | 7/24 | 8/24 |
| Instrucciones | 3/30 | 6/30 |
| Edicion | 12/15 | 12/15 |
| Palabras medias por respuesta | 128 | 56 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bf16 (pesos de ~103 MB en bf16, 51,4 millones de parametros) y ~56 MB en GGUF Q8_0; el uso real depende del contexto y del runtime.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no requiere A100, H100 ni RTX 4090. Funciona en GPUs integradas y en CPU.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3050 o incluso iGPU; tambien en CPU moderna con llama.cpp.
- Opciones de despliegue: Ollama (el autor incluye un Modelfile con temperature 0.3, top_p 0.9, repeat_penalty 1.15 y num_ctx 2048), llama.cpp mediante el GGUF Q8_0, y Transformers con `AutoModelForCausalLM` y `AutoTokenizer`. La model card menciona tambien compatibilidad con text-generation-inference y endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una generacion muy rapida incluso en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---:|---:|---|---|---|
| Quasar-Spark3.8-Improved | 51,4 M | 2.048 | Apache 2.0 | ingles | Version afinada con DPO; 44/111 checks, 0 bucles |
| Quasar-Spark3.8 | 51,4 M | 2.048 | Apache 2.0 | ingles | Version base; 41/111 checks, 16 bucles |
| Quasar 3.2 Max | 800 M (segun nombre del repo) | no disponible | Apache 2.0 | ingles | Modelo mayor de Convergent usado para destilacion |

No se dispone de datos comparativos con otros modelos de la misma categoria (por ejemplo, modelos de menos de 100 millones de parametros de otros autores) en la informacion proporcionada.

## Limitaciones y advertencias

- Conocimiento muy limitado: 12 de 36 checks de conocimiento superados; el modelo inventa hechos, nombres y numeros.
- Respuestas cortas (media de 56 palabras), lo que en comprobaciones puntuales del autor provoca mas errores en hechos simples que en la version base.
- Matematicas limitadas a problemas de palabras sencillos (8 de 24 checks).
- Solo ingles; no debe usarse para decisiones medicas, legales, financieras o de seguridad.
- Riesgo de alucinacion alto por su tamano y por el escaso conocimiento factual; verificar cualquier dato importante.
- Contexto maximo de 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero cada fuente de datos de entrenamiento (FineWeb-Edu, Simple English Wikipedia, OpenMathInstruct-2, OpenCodeInstruct, SmolTalk, UltraChat, mezcla de chat de Quasar 3.2, Magpie) se rige por su propia licencia.
- El objetivo fijado por el autor antes del entrenamiento (al menos 45 checks y como maximo 5 bucles) no se cumplio en la parte de checks: se alcanzaron 44 de 111.
- No soporta tool calling, agentes, vision ni audio; no es apto para pipelines que requieran esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Quasar-Spark3.8-Improved
- Modelo base Quasar-Spark3.8: https://huggingface.co/Convergent-ch/Quasar-Spark3.8
- Modelo Quasar 3.2 Max (referencia de destilacion y tokenizer): https://huggingface.co/Convergent-ch/Quasar-3.2-Max-800M
- Paper de DPO (Rafailov et al., 2023): no se incluye enlace en la informacion disponible.
