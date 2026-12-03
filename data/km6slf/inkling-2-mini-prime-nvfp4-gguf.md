# km6slf/Inkling-2-Mini-Prime-NVFP4-GGUF

## Resumen

Inkling-2-Mini-Prime-NVFP4-GGUF es un empaquetado en formato GGUF del modelo multimodal Inkling-2-Mini-Prime, un ajuste fino mediante LoRA del modelo base Inkling 2 Mini desarrollado por Thinking Machines Lab. El modelo original resuelve tareas de razonamiento multi-paso y conversacion con entrada de imagen y texto, y este repositorio lo redistribuye conservando los pesos de expertos en formato NVFP4 de 4 bits tal y como los publico el autor original, evitando la conversion a BF16 y la recuantizacion posterior que introducen otros empaquetados.

El modelo cuenta con 26.070.390.272 parametros totales y una arquitectura de mezcla de expertos (MoE), segun se deduce de la referencia a "expert weights" en la model card y a las capas publicadas en MXFP8. Esta pensado para ejecutarse en llama.cpp con soporte de vision, lo que permite desplegarlo en hardware de consumo y en GPUs de gama alta con aceleracion ROCm o Vulkan. Su relevancia actual radica en que ofrece el comportamiento del ajuste Prime (menos tokens de razonamiento, respuestas mas directas) sin sacrificar la fidelidad de los pesos cuantizados originales.

La licencia Apache 2.0 y la compatibilidad con endpoints facilitan su integracion en produccion. El repositorio no anade entrenamiento ni modifica pesos: solo reempaqueta el modelo de nokeepai para que pueda sustituir directamente al archivo UD-Q4_K_XL de Unsloth sin cambios en la configuracion de memoria, velocidad o plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal (imagen-texto) |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en la model card) |
| Tipos de cuantizacion | NVFP4 (expertos, 4 bits), Q8_0 (atencion, embeddings, salida y 4 capas MXFP8), BF16 (proyecciones sink y conv), F32 (normas y escalas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo principal Q8_0 de 17,63 GB, proyector de vision mmproj-F16 de 0,64 GB) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini, creado por Thinking Machines Lab, emplea una arquitectura transformer con mezcla de expertos en la que la mayor parte de los parametros reside en los expertos. Thinking Machines publico los pesos de los expertos en NVFP4 de 4 bits, y cuatro capas en MXFP8. Sobre ese modelo, nokeepai entreno un adaptador LoRA orientado a reducir el razonamiento superfluo y a completar tareas multi-paso, y lo fusiono en los pesos cuantizados publicados. Este repositorio de km6slf no realiza entrenamiento adicional: copia byte a byte los pesos NVFP4 y las escalas de Prime, almacena las cuatro capas MXFP8 como Q8_0 y mantiene el resto de tensores con el mismo tipo que empleo Unsloth en su archivo UD-Q4_K_XL (Q8_0 para atencion, embeddings y salida; BF16 para proyecciones pequenas; F32 para normas y escalas).

La verificacion del metodo se realizo aplicando los mismos pasos al checkpoint original de Thinking Machines, obteniendo 744 tensores byte-identicos al archivo UD-Q4_K_XL de Unsloth (solo cambian etiquetas como el nombre del modelo). Al comparar el archivo de Prime con ese, 552 tensores son identicos y los 192 restantes corresponden a pesos de atencion y de expertos, que es donde nokeep indica que se fusiono el adaptador. El proyector de vision es una copia sin cambios del mmproj-F16 de Unsloth, ya que Prime no modifico el codificador visual. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (thinking) configurable mediante el parametro `reasoning_effort`.
- Entrada de imagen y texto (image-text-to-text) mediante el proyector de vision incluido.
- Razonamiento matematico y aritmetico, incluyendo problemas de probabilidad, conteo de letras, zonas horarias y medianas, segun las pruebas recogidas en la model card.
- Generacion de codigo, redaccion de correos, explicaciones y resumenes, segun los cuatro prompts de tareas cotidianas evaluados.
- Conversacion multi-turno con plantilla de chat Jinja (`--jinja`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ajuste del esfuerzo de razonamiento mediante niveles nombrados (`none`, `low`, `medium`, `high`) o valor numerico (por defecto 0.9).
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento asistido en entornos de desarrollo: el modelo puede resolver problemas aritmeticos, de probabilidad y de logica con un consumo reducido de tokens de pensamiento (1.758 tokens frente a 3.102 del original en las 10 pruebas de la model card), lo que lo hace adecuado para asistentes integrados en IDE donde la latencia importa.
- Generacion de codigo en pipelines locales: al ejecutarse con llama.cpp y soportar plantilla Jinja, puede integrarse en flujos de CI/CD o en herramientas de linea de comandos para generar fragmentos, explicar funciones o redactar pruebas, sin depender de servicios en la nube.
- Analisis de imagenes con texto asociado: gracias al proyector de vision mmproj-F16, puede describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas en aplicaciones de documentacion tecnica.
- Atencion al cliente automatizada: la ventana de contexto de 32.768 tokens permite gestionar conversaciones multi-turno con historial extenso y documentacion adjunta, manteniendo coherencia en el hilo.
- Redaccion y resumen de documentos: los prompts de correo, explicacion y resumen evaluados en la model card muestran que el ajuste Prime reduce un 64% los tokens de pensamiento en tareas cotidianas, lo que se traduce en respuestas mas rapidas para herramientas de productividad.
- Despliegue en hardware de consumo: con 17,63 GB en Q8_0 y cuantizacion NVFP4 de los expertos, cabe en equipos con 24 GB de VRAM o en sistemas con memoria unificada como el AMD Ryzen AI Max+ 395, permitiendo prototipado local sin GPU de centro de datos.
- Evaluacion comparativa de cuantizaciones: al ser un reemplazo directo del archivo UD-Q4_K_XL de Unsloth, sirve para medir el impacto del ajuste Prime frente al modelo original manteniendo constantes el resto de variables de despliegue.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 (Radeon 8060S iGPU, gfx1151), VM con 99 GB de RAM, llama.cpp b12651 ROCm, flash attention activado y cache KV q8_0:

| Metrica | Original (UD-Q4_K_XL) | Prime (este archivo) |
|---|---:|---:|
| Procesamiento de prompt, 512 / 2048 tokens (tok/s) | 458 / 316 | 423 / 319 |
| Generacion, contexto vacio (tok/s) | 27,7 | 28,3 |
| Generacion, 16K tokens de entrada (tok/s) | 25,1 | 26,2 |
| 4 usuarios simultaneos, 512 tokens cada uno: total / por usuario (tok/s) | 51-54 / 13,2-13,7 | 47-52 / 12,1-13,3 |

Pruebas de razonamiento (10 prompts, esfuerzo 0.9, temperatura del editor: original 1.0, Prime 0.6):

| Metrica | Original | Prime |
|---|---:|---:|
| Respuestas verificables correctas | 6 / 6 | 6 / 6 |
| Tokens de pensamiento, 10 prompts | 3.102 | 1.758 (-43%) |
| Tokens de respuesta, 10 prompts | 1.783 | 1.664 |
| Tiempo total, 10 prompts | 203 s | 148 s (-27%) |
| Tokens de pensamiento, 4 prompts cotidianos | 1.342 | 479 (-64%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 17,63 GB para el archivo principal Q8_0 mas 0,64 GB para el proyector de vision, con overhead adicional para la cache KV (q8_0 recomendado). Con contexto de 32.768 tokens la huella total supera los 18 GB.
- GPU recomendadas: A100, H100, RTX 4090 (24 GB) y RTX 3090 (24 GB) para el archivo completo; GPUs con menos VRAM requeririan offloading parcial a RAM del sistema.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y en sistemas con memoria unificada como el AMD Ryzen AI Max+ 395 (probado con 99 GB de RAM).
- Opciones de despliegue: llama.cpp con soporte de Inkling 2 y el fix del bucle (PR #32704); probado con el build precompilado de Unsloth b12651-mix-c7059d6 en ROCm gfx1151 y Vulkan. Las versiones etiquetadas hasta b12608 no incluyen el fix. Tambien compatible con llama-server y con endpoints.
- Latencia y throughput: 28,3 tok/s de generacion con contexto vacio y 26,2 tok/s con 16K tokens de entrada en el hardware medido; 47-52 tok/s totales con 4 usuarios concurrentes.
- Parametros de ejecucion recomendados: `--jinja -ngl 99 -fa on -ctk q8_0 -ctv q8_0 -c 32768 --temp 0.6 --top-p 1.0 --top-k 0 --min-p 0.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Prime-NVFP4-GGUF (este) | 26,07 B | 32.768 | NVFP4 + Q8_0 | Apache 2.0 | GGUF en HF |
| Inkling-2-Mini-UD-Q4_K_XL (Unsloth) | 26,07 B | 32.768 | Q4_K_XL | Apache 2.0 | GGUF en HF |
| Inkling-2-Mini-Prime-GGUF (nokeepai) | 26,07 B | 32.768 | Q4_K_M y otros | Apache 2.0 | GGUF en HF |
| Inkling-2-Mini (Thinking Machines, base) | 26,07 B | 32.768 | NVFP4 + MXFP8 | Apache 2.0 | Pesos en HF |

Las diferencias entre las variantes Prime y el modelo base se limitan al ajuste LoRA fusionado en atencion y expertos; el resto de la arquitectura, contexto y licencia es identico. No se dispone de datos de benchmarks estandar para comparar con modelos de otros autores.

## Limitaciones y advertencias

- Requiere un build de llama.cpp con soporte de Inkling 2 y el fix del bucle (PR #32704); las versiones etiquetadas hasta b12608 no funcionan correctamente.
- El proyector de vision solo es necesario para enviar imagenes; sin el, el modelo opera unicamente con texto.
- El ajuste Prime esta pensado para reducir el razonamiento superfluo, lo que puede afectar a tareas que se beneficien de cadenas de pensamiento mas largas; conviene ajustar `reasoning_effort` segun el caso.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni tasas de alucinacion.
- Las afirmaciones sobre el comportamiento de Prime son responsabilidad de nokeepai, no de este repositorio, que solo reempaqueta.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribucion a Thinking Machines Lab, nokeepai, Unsloth y llama.cpp.
- El rendimiento medido corresponde a un unico entorno (AMD Strix Halo con ROCm); los valores en otras GPUs pueden variar.
- El contexto maximo probado en la model card es de 32.768 tokens; no se documenta soporte para ventanas mayores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/km6slf/Inkling-2-Mini-Prime-NVFP4-GGUF
- Modelo base (Prime): https://huggingface.co/nokeepai/Inkling-2-Mini-Prime
- GGUF de nokeepai: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-GGUF
- Modelo original de Thinking Machines Lab: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Proyector de vision de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF/blob/main/mmproj-F16.gguf
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Build precompilado de Unsloth: https://github.com/unslothai/llama.cpp/releases/tag/b12651-mix-c7059d6
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
