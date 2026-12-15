# mlx-community/Qwen4-35B-A3B-Unbound-oQ6h-mtp

## Resumen

Qwen4-35B-A3B-Unbound-oQ6h-mtp es un checkpoint cuantizado en formato MLX del modelo Qwen4-35B-A3B-Unbound, un fine-tune sin censura ("uncensored") desarrollado por nokeep labs sobre el modelo base Qwen/Qwen4-35B-A3B. Se trata de un modelo de lenguaje y vision de arquitectura mixta de expertos (MoE) con 35.038B de parametros en el modelo de lenguaje y 3B activados por token, acompanado de una tabla de embeddings de n-gramas de 20.480B de parametros, un codificador de vision de 0.447B y una cabeza de prediccion multi-token (MTP) de 0.859B. En total, el checkpoint alberga 56.823B de pesos logicos.

Esta version concreta, publicada por mlx-community, aplica la cuantizacion mixta oQh v2 de oMLX con rotacion de Hadamard y codificacion trellis en las proyecciones MoE de 33 de las 40 capas, alcanzando un promedio efectivo de 6.834 bits por peso y un almacenamiento total de 48.544 GB (45.210 GiB). El checkpoint incluye el modelo de lenguaje, el embedding de n-gramas, el codificador de vision y la cabeza MTP, y esta pensado para ejecutarse en Apple Silicon mediante la libreria oMLX (v0.8.6rc2 o superior).

Su relevancia radica en dos factores: por un lado, ofrece una alternativa cuantizada de alta fidelidad (94.7% de respuestas identicas al original bf16 en la bateria de evaluacion del autor) para hardware Apple; por otro, el modelo base es un fine-tune "unbound" que responde a peticiones que el Qwen4 original rechaza, lo que lo hace adecuado para investigacion sobre alineacion y seguridad, pero exige controles de moderacion estrictos en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) vision-lenguaje con embedding de n-gramas y cabeza MTP; formato MLX |
| Parametros totales | 56.823B logicos (35.038B modelo de lenguaje + 20.480B embedding n-gramas + 0.447B vision + 0.859B cabeza MTP) |
| Parametros activos | 3B (modelo de lenguaje) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh v2 mixta: trellis 6-bit con escala por fila (26.679B), affine 6-bit grupo 64 (0.805B), affine 8-bit grupo 128 (0.025B), affine 8-bit grupo 64 (8.364B), BF16 (0.470B), n-gram affine 6-bit grupo 32 (20.480B); promedio efectivo 6.834 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), sin necesidad de Trust Remote Code |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con capacidades de vision-lenguaje. El modelo de lenguaje contiene 35.038B de parametros de los cuales 3B se activan por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. Ademas del transformer MoE, el checkpoint incorpora un embedding de n-gramas de 20.480B de parametros (cuantizado a 6 bits affine con grupo 32), un codificador de vision de 0.447B y una cabeza de prediccion multi-token (MTP) de 0.859B que puede activarse en oMLX para decodificacion especulativa; segun el autor, la salida greedy es identica con la cabeza activada o desactivada.

El modelo base es Qwen4-35B-A3B de Qwen, sobre el que nokeep labs aplico un fine-tune sin censura ("Unbound", version 1.4, revision `51d1db6`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La cuantizacion oQh v2 aplica rotacion de Hadamard a los pesos y codificacion trellis en las proyecciones MoE de 33 de las 40 capas, lo que segun el autor preserva mas respuestas del original que la cuantizacion affine pura a igual tamano (93.1% frente a 88.6% a 3 bits, con prueba de McNemar emparejada p = 1e-6).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagenes y texto (pipeline image-text-to-text): el checkpoint incluye el codificador de vision.
- Razonamiento y matematicas, con modo de pensamiento ("thinking") activable y desactivable.
- Generacion de codigo, evaluada con HumanEval en la bateria del autor.
- Soporte de tool calling / function calling mediante plantilla de chat Jinja; los argumentos de las llamadas a herramientas deben pasarse como objeto JSON ya parseado, no como cadena.
- Capacidades de agente y razonamiento multi-paso, segun la plantilla de chat y el modo thinking.
- Decodificacion especulativa mediante la cabeza MTP (activable en oMLX).
- Comportamiento "uncensored": responde a peticiones que el Qwen4 original rechaza y sigue las instrucciones recibidas, incluidas las potencialmente daninas.
- Idiomas soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como se comporta un fine-tune sin censura frente al modelo base en tareas de rechazo, sesgo y jailbreak, comparando respuestas con y sin moderacion.
- Evaluacion de tecnicas de cuantizacion: al publicarse junto a builds oQ3h-mtp y compararse con el bf16 original sobre 1.214 preguntas, sirve como banco de pruebas para medir fidelidad de cuantizacion (94.7% de respuestas identicas en esta build).
- Asistentes conversacionales en Apple Silicon: con 45.210 GiB de almacenamiento y soporte MLX/oMLX, puede desplegarse en equipos Apple con memoria unificada amplia (el autor lo probo en un M3 Max de 128 GB) para chats multi-turno con modo thinking.
- Analisis de imagenes y documentos: el codificador de vision incluido permite tareas image-text-to-text, como descripcion de imagenes o extraccion de informacion de capturas y diagramas.
- Generacion de codigo asistida: con HumanEval de 91.5 en la build cuantizada (identico al bf16 original), es adecuado para autocompletado y generacion de funciones en entornos de desarrollo locales.
- Pipelines de agentes con tool calling: la plantilla de chat soporta llamadas a herramientas y modo thinking, lo que permite integrarlo en flujos multi-paso, siempre que la aplicacion valide y apruebe las acciones antes de ejecutarlas.
- Razonamiento matematico: GSM8K de 97.6 en esta build (frente a 96.4 del original bf16) lo hace util para resolucion de problemas aritmeticos en entornos de investigacion.

## Benchmarks y rendimiento

El autor publica una comparativa de fidelidad de cuantizacion sobre 1.214 preguntas (MMLU 500, ARC-Challenge 300, GSM8K 250, HumanEval 164), decodificacion greedy, thinking desactivado, servido con oMLX v0.8.6rc2. "Same answers" mide el porcentaje de preguntas en las que la build da la misma respuesta que el original bf16.

| Build | Same answers as bf16 | MMLU | ARC-Challenge | GSM8K | HumanEval | Correct |
|---|---|---|---|---|---|---|
| bf16 original | referencia | 71.4 | 94.0 | 96.4 | 91.5 | 1030 / 1.214 |
| oQ6h-mtp (esta build) | 94.7% | 72.0 | 94.0 | 97.6 | 91.5 | 1036 / 1.214 |
| oQ3h-mtp | 93.1% | 69.0 | 93.0 | 96.4 | 91.5 | 1015 / 1.214 |
| oQ3e-mtp (no publicada) | 88.6% | 76.8 | 93.0 | 95.2 | 90.9 | 1050 / 1.214 |

No se han publicado resultados de benchmarks comparativos frente a modelos de otras familias en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 48.544 GB (45.210 GiB) para el checkpoint completo, segun el desglose del autor.
- VRAM/memoria unificada estimada: no disponible de forma explicita; el autor probo la carga y respuesta en un Apple M3 Max con 128 GB de memoria unificada mediante oMLX v0.8.6rc2.
- GPU recomendadas: hardware Apple Silicon con MLX (probado en M3 Max); no se indica soporte para GPU NVIDIA en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; el formato MLX esta orientado a Apple Silicon.
- Opciones de despliegue: oMLX v0.8.6rc2 o superior (requisito explicito para oQh v2). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Existe una build alternativa oQ3h-mtp de 30.9 GB descrita como "la mas pequena y rapida", con 93.1% de respuestas identicas al original.
- La cabeza MTP puede activarse en oMLX para decodificacion especulativa, lo que puede mejorar el throughput sin cambiar la salida greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (bateria del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-oQ6h-mtp (esta build) | 56.823B logicos (35.038B LM, 3B activos) | no disponible | MMLU 72.0, ARC 94.0, GSM8K 97.6, HumanEval 91.5; 94.7% misma respuesta que bf16 | apache-2.0 | Hugging Face (mlx-community) |
| Qwen4-35B-A3B-Unbound-oQ3h-mtp | 56.823B logicos (misma arquitectura) | no disponible | MMLU 69.0, ARC 93.0, GSM8K 96.4, HumanEval 91.5; 93.1% misma respuesta que bf16; 30.9 GB | apache-2.0 | Hugging Face (mlx-community) |
| Qwen4-35B-A3B-Unbound (bf16 original) | 56.823B logicos | no disponible | MMLU 71.4, ARC 94.0, GSM8K 96.4, HumanEval 91.5; referencia | apache-2.0 | Hugging Face (nokeepai) |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | no disponible | no disponible | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Modelo sin censura: responde a peticiones que el Qwen4 original rechaza y sigue instrucciones potencialmente daninas. El propio autor advierte que si el modelo puede enviar mensajes, gastar dinero o modificar datos, la aplicacion debe mantener controles de moderacion y aprobacion.
- Riesgo de inyeccion de tokens especiales: la plantilla de chat incluida convierte texto con tokens especiales (como los marcadores de turno `im_start`/`im_end` o `tool_call`) en tokens de control reales. Si los prompts incorporan texto de personas o documentos no confiables, hay que eliminar esos marcadores antes de construir el prompt, o un atacante podria falsificar turnos de sistema o asistente.
- Tool calling: los argumentos de las llamadas a herramientas deben ser un objeto JSON ya parseado; si se pasa una cadena JSON (formato OpenAI), la plantilla de chat termina con error.
- Diferencias de tokenizacion: los mensajes que empiezan o terminan con espacios pueden dividirse en tokens de forma ligeramente distinta en los bordes. En las pruebas del autor, 509 de 516 conversaciones coincidieron exactamente con la implementacion de referencia.
- Riesgo de alucinacion: no se documenta de forma especifica; aplican las limitaciones generales de los modelos de lenguaje.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Compatibilidad: requiere oMLX v0.8.6rc2 o superior (oQh v2); el checkpoint esta en formato MLX y no se indica soporte para otros runtimes.
- Licencia: apache-2.0, lo que permite uso comercial, pero el comportamiento "uncensored" traslada la responsabilidad de moderacion al integrador.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; los datos de tamano proceden del desglose publicado por el autor en la model card.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/mlx-community/Qwen4-35B-A3B-Unbound-oQ6h-mtp
- Build alternativa oQ3h-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-Unbound-oQ3h-mtp
- Modelo base (nokeepai): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web de nokeep: https://nokeep.ai
- Repositorio oMLX: https://github.com/jundot/omlx
