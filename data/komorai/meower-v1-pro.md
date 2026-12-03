# KomorAI/Meower-V1-Pro

## Resumen

Meower-V1-Pro es un modelo de lenguaje de tipo GPT-2 de escala juguete desarrollado por KomorAI. Con tan solo 4.905.984 parametros, se presenta explicitamente como un modelo experimental y de proposito educativo, no como una herramienta de produccion. Su interes no reside en el rendimiento, sino en su caracter didactico: demuestra como integrar un tokenizador completo de Llama 2 (procedente de TinyLlama-1.1B-Chat-v1.0) en una arquitectura GPT-2 minima, anadiendo ademas tokens especiales para modos de razonamiento.

La arquitectura es un transformer GPT-2 con solo 4 capas, 128 dimensiones de embedding, 4 cabezas de atencion y una longitud de contexto de 128 posiciones. El corpus de entrenamiento es igualmente minimo: 200 ejemplos generados aleatoriamente a partir de un vocabulario definido por el usuario, compuesto por palabras como "Miau", "kot", "kuweta" o "Meower-V1-Pro". El modelo esta pensado para idiomas polaco e ingles, aunque su competencia linguistica real es practicamente nula.

Su relevancia actual es limitada y acotada al ambito de la experimentacion con plantillas de chat y modos de pensamiento. Incorpora un mecanismo de control de esfuerzo de razonamiento (`reasoning_effort`) con siete niveles, desde "None" hasta "Max", que se implementa mediante la plantilla de chat y no mediante entrenamiento con RL. Es, en definitiva, una pieza de demostracion tecnica, no un modelo utilizable para tareas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GPT-2 (decoder-only) |
| Parametros totales | 4.905.984 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 posiciones (n_positions = 128) |
| Tipos de cuantizacion | no disponible (no se publican archivos GGUF) |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Capas (n_layer) | 4 |
| Dimension de embedding (n_embd) | 128 |
| Cabezas de atencion (n_head) | 4 |
| Tokenizador | Llama 2 (TinyLlama-1.1B-Chat-v1.0) + tokens think |
| Tamano del repo | 0.0 GB |
| Descargas | 365 |
| Likes | 1 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura clasica de GPT-2, un transformer decoder-only con atencion causal. La configuracion es deliberadamente minima: 4 capas, 128 dimensiones de embedding, 4 cabezas de atencion y 128 posiciones de contexto. La innovacion principal, y practicamente la unica, es el uso del tokenizador completo de Llama 2 extraido de TinyLlama-1.1B-Chat-v1.0, al que se anaden los tokens especiales de apertura y cierre de pensamiento (etiquetas think). Esto permite al modelo, en teoria, manejar un vocabulario amplio a pesar de su minusculo tamano.

El entrenamiento se realizo mediante un script en Google Colab y utilizo un corpus de 200 ejemplos generados aleatoriamente a partir de un vocabulario definido por el autor, compuesto por terminos como "Miau", "MRR", "Karma", "dajkarme", "SASZETKAPLS", "67", "Miaumetasaszeta", "Meower-V1-Pro", "LizeMaslo", "kot", "Cat", "cattto", "ciastowaPolewaProMax", "AllTheMeowIsForYou" y "kuweta". No se menciona el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF, DPO o cualquier otra tecnica de alineacion. El control de los modos de pensamiento se implementa exclusivamente mediante la plantilla de chat, no mediante entrenamiento con refuerzo, tal como reconoce el propio autor en las limitaciones.

## Capacidades

- Generacion de texto basica, limitada a secuencias proximas a los datos de entrenamiento (200 ejemplos de vocabulario cerrado).
- Modos de pensamiento configurables mediante `reasoning_effort` (None, Minimal, Low, Medium, High, Xhigh, Max) o `enable_thinking`, implementados en la plantilla de chat.
- Generacion de bloques de razonamiento delimitados por etiquetas think, con contenido limitado al vocabulario de entrenamiento.
- Soporte de conversacion multi-turno a traves de plantillas de chat (apply_chat_template).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el "razonamiento" es simulado por plantilla).
- Capacidades multilingues reales: no disponible; aunque declara polaco e ingles, no hay evidencia de competencia linguistica.
- Capacidades especiales (vision, audio): no disponible.

## Casos de uso

- Demostracion educativa de arquitectura GPT-2: sirve para ilustrar en clases o talleres como se compone un transformer decoder-only minimo, con sus 4 capas y 128 dimensiones, y como se cargan los pesos en safetensors.
- Prueba de integracion de tokenizadores externos: permite experimentar con la sustitucion del tokenizador nativo de GPT-2 por el de Llama 2, util para entender el impacto del vocabulario en modelos pequenos.
- Validacion de plantillas de chat con modos de pensamiento: sirve para probar en LM Studio, Unsloth Desktop, Jan o llama.cpp como se comporta una plantilla que expone `reasoning_effort` con siete niveles, sin necesidad de un modelo grande.
- Prototipado de interfaces de razonamiento: desarrolladores que disenen UIs con selector de esfuerzo de razonamiento pueden usar este modelo para verificar el flujo de parametros antes de conectarlo a un modelo real.
- Test de pipelines de generacion en Transformers: util para comprobar el correcto funcionamiento de `AutoModelForCausalLM` y `apply_chat_template` en entornos de CI con recursos minimos.
- Experimentacion con vocabularios cerrados: investigadores que estudien como un modelo minimo memoriza y reproduce secuencias de un vocabulario restringido pueden usar este modelo como caso base controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier cuantizacion; los pesos en safetensors ocupan aproximadamente 20 MB (4,9 M parametros en fp32).
- GPU recomendadas: cualquier GPU, incluida una GTX 1050 o incluso CPU. No requiere aceleracion dedicada.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en Raspberry Pi o entornos sin GPU.
- Opciones de despliegue: Transformers (Python), LM Studio, Unsloth Desktop, Jan y llama.cpp segun la model card. No se publican archivos GGUF, por lo que el despliegue en llama.cpp requeriria conversion previa.
- Latencia y throughput estimados: no disponible; por el tamano, la latencia sera de milisegundos en CPU y practicamente instantanea en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Meower-V1-Pro | 4,9 M | 128 | MIT | Hugging Face (safetensors) | Modelo juguete, sin benchmarks |
| GPT-2 small | 124 M | 1024 | MIT | Hugging Face | Referencia GPT-2 original, 25x mas grande |
| TinyLlama-1.1B-Chat | 1,1 B | 2048 | Apache 2.0 | Hugging Face | Origen del tokenizador usado; modelo real de chat |
| DistilGPT-2 | 82 M | 1024 | MIT | Hugging Face | Version destilada de GPT-2, sin benchmarks publicos en esta ficha |

La comparacion con GPT-2 small y DistilGPT-2 es meramente estructural: Meower-V1-Pro es entre 17 y 25 veces mas pequeno y carece de cualquier evaluacion de rendimiento. TinyLlama-1.1B-Chat es relevante unicamente porque aporta el tokenizador, no porque sea funcionalmente comparable.

## Limitaciones y advertencias

- Modelo extremadamente pequeno: genera principalmente secuencias proximas a los 200 ejemplos de entrenamiento; no generaliza.
- El "razonamiento" es simulado por la plantilla de chat, no aprendido mediante RL; los bloques think no contienen razonamiento real.
- Sesgos conocidos: no documentados, pero el vocabulario de entrenamiento es arbitrario y cerrado, lo que produce salidas sin sentido fuera de ese dominio.
- Riesgo de alucinacion: muy alto; el modelo no tiene conocimiento factual y producira texto incoherente en cualquier consulta general.
- Limitacion de contexto: solo 128 posiciones, insuficiente para practicamente cualquier tarea real.
- Limitacion de idioma: aunque declara polaco e ingles, no hay evidencia de competencia en ninguno de los dos.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo no es apto para produccion por su calidad, no por su licencia.
- Caveat importante: el autor lo etiqueta explicitamente como experimental y toy-model; no debe desplegarse en entornos reales ni presentarse como asistente funcional.
- No se publican archivos GGUF pese a que la model card menciona su uso en LM Studio, Jan o llama.cpp; habria que convertir los pesos manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/KomorAI/Meower-V1-Pro
- Tokenizador de origen (TinyLlama-1.1B-Chat-v1.0): https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Repositorio GPT-2 de referencia: https://huggingface.co/gpt2
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
