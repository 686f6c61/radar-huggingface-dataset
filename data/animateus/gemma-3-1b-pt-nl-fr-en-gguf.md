# Animateus/gemma-3-1b-pt-nl-fr-en-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-nl-fr-en-GGUF` es una cuantizacion GGUF Q6_K del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion a formato llama.cpp con una modificacion estructural relevante: el vocabulario original de 262.144 tokens se ha recortado a 102.839, conservando unicamente los tokens que aparecen con frecuencia en neerlandes, frances e ingles americano. El objetivo declarado es el de un modelo pequeno para sugerencias de texto en dispositivo (on-device) dentro del producto TypeSeer.

La relevancia de esta ficha reside en que ilustra una tecnica poco habitual: el recorte de la matriz de embeddings y del tokenizer como forma de reducir el tamano del fichero (de 1,01 GB a 0,81 GB) manteniendo practicamente intacta la calidad en los idiomas objetivo. El modelo base es un transformer de 816.366.592 parametros totales, con aproximadamente un tercio de esos parametros concentrados en la tabla de embeddings, lo que hace que el recorte tenga un impacto proporcional importante en el peso final.

Es importante subrayar que este checkpoint es un modelo base (no instruction-tuned) y que no es una publicacion oficial de Google. La licencia es la Gemma Terms of Use, con las restricciones de uso de su seccion 3.2 y la Gemma Prohibited Use Policy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, checkpoint base) |
| Parametros totales | 816.366.592 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); unico fichero publicado |
| Idiomas soportados | neerlandes, frances e ingles americano (vocabulario optimizado); otros idiomas funcionan con peor calidad |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF (llama.cpp); el base original en safetensors |
| Tamano del fichero | 0,81 GB (Q6_K recortado) frente a 1,01 GB del GGUF completo |
| Vocabulario | 102.839 tokens (recortado desde 262.144) |
| Modelo base | google/gemma-3-1b-pt |
| Herramienta de conversion | convert_hf_to_gguf.py (build b11115) |

## Arquitectura y entrenamiento

El modelo subyacente es el checkpoint base de Gemma 3 en su variante de 1B, un transformer decoder-only de 816 millones de parametros. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; al tratarse de un checkpoint base, no incorpora alineamiento por instrucciones. La innovacion tecnica destacable de esta publicacion no esta en el entrenamiento, sino en el post-procesado del vocabulario.

El proceso aplicado fue el siguiente: conversion del checkpoint original a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), recorte de la matriz `token_embd` y de las entradas correspondientes del tokenizer (incluidas las merges donde existan), renumeracion de los ids de token y remapeo de los ids de tokens especiales, y finalmente cuantizacion a Q6_K con la misma importance matrix que el GGUF completo de Animateus. La seleccion de tokens conservados se baso en criterios de frecuencia: se mantienen todos los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para construir esos tokens, y todos los tokens de control, byte y ASCII imprimibles. El resto de la red (capas y pesos) permanece inalterado.

## Capacidades

- Generacion de texto por continuacion: al ser un checkpoint base, la forma correcta de usarlo es proporcionar texto crudo y dejar que el modelo continue, no con formato de chat ni instrucciones.
- Modelado de lenguaje en neerlandes, frances e ingles americano con calidad practicamente identica al modelo completo en esos idiomas.
- Sugerencia de texto en dispositivo: el caso de uso declarado por el autor es la continuacion de texto en teclados o interfaces de escritura (producto TypeSeer).
- Capacidad multilingue limitada: otros idiomas (por ejemplo, polaco) siguen funcionando porque las palabras ausentes se representan con tokens mas cortos o bytes, pero el rendimiento cae de forma marcada.
- No dispone de tool calling, function calling, modo thinking, vision ni audio: es un modelo base de 1B sin ajuste de instrucciones ni capacidades multimodales declaradas.
- No soporta de forma nativa razonamiento multi-paso orientado a agentes; cualquier uso de ese tipo requeriria un ajuste posterior.

## Casos de uso

- Sugerencias de texto en teclados moviles y de escritorio: el modelo esta disenado explicitamente para continuar texto en neerlandes, frances e ingles con un fichero de 0,81 GB y un consumo medido de 260 MB de pico de memoria en CPU para 120 pulsaciones, lo que lo hace viable en dispositivos con recursos limitados.
- Autocompletado en editores y formularios: al ser un modelo base, se le pasa el texto ya escrito como prefijo y se generan continuaciones cortas; su latencia (1,6 s para 120 pulsaciones en el test del autor, 0,4 s de CPU) encaja en interfaces interactivas.
- Generacion de texto offline en aplicaciones de escritorio: al ejecutarse con llama.cpp sin dependencia de red, sirve para funciones de escritura asistida en entornos sin conectividad o con requisitos de privacidad.
- Prototipado y experimentacion con tecnicas de recorte de vocabulario: el repositorio documenta el metodo y las mediciones, por lo que es util como referencia para quien quiera aplicar la misma tecnica a otros checkpoints.
- Filtrado y clasificacion de texto ligera por perplejidad: un modelo de lenguaje pequeno puede puntuar continuaciones para tareas de deteccion de anomalias o correccion, siempre que el idioma este entre los tres soportados.
- Educacion e investigacion sobre modelos pequenos: sirve para estudiar el equilibrio entre tamano de vocabulario, calidad y coste de inferencia en un entorno controlado y reproducible.
- Base para ajuste fino posterior (fine-tuning): al ser un checkpoint base, puede servir de punto de partida para un ajuste especifico en los tres idiomas cubiertos, aunque el vocabulario recortado limita su uso si el dominio requiere otros idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona mediciones propias de calidad de continuacion de texto y de coste de inferencia, que se reproducen a continuacion.

| Metrica | Neerlandes | Frances | Ingles | Polaco (no objetivo) |
|---|---|---|---|---|
| Mismos tokens que el modelo completo | 100,0 % | 100,0 % | 97,6 % | 0,0 % |
| Misma sugerencia | 92,8 % | 96,0 % | 77,6 % | 16,7 % |
| Caracteres ahorrados (completo → recortado) | 1,81 → 1,81 | 1,79 → 1,79 | 2,26 → 2,29 | 1,27 → 0,45 |
| Primera palabra correcta (completo → recortado) | 47,9 % → 48,0 % | 47,0 % → 46,7 % | 55,3 % → 55,3 % | 35,9 % → 16,0 % |

| Metrica de inferencia (120 pulsaciones) | Modelo completo | Modelo recortado |
|---|---|---|
| Tiempo total | 2,1 s | 1,6 s |
| Tiempo de CPU | 0,7 s | 0,4 s |
| Pico de memoria | 334 MB | 260 MB |

## Requisitos de hardware

- VRAM estimada: el fichero Q6_K ocupa 0,81 GB; en inferencia con llama.cpp el modelo completo cabe en menos de 1 GB de memoria, y el autor reporta un pico de 260 MB en CPU para una sesion de 120 pulsaciones (el pico depende del contexto y del backend).
- GPU recomendadas: no se especifican en la informacion proporcionada; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) puede alojarlo con holgura, y tambien es viable en CPU.
- Cabe en GPU consumer: si, con margen amplio, dado el tamano inferior a 1 GB.
- Opciones de despliegue: llama.cpp (herramienta de referencia del autor, con `llama-cli`); al ser GGUF, es compatible con el ecosistema llama.cpp, aunque no se confirma soporte explicito en vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: el autor mide 1,6 s totales y 0,4 s de CPU para 120 pulsaciones en su prueba de continuacion de texto; no se proporcionan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-nl-fr-en-GGUF (este) | 816 M | no disponible | 102.839 | Gemma Terms of Use | GGUF Q6_K |
| Animateus/gemma-3-1b-pt-GGUF | 816 M | no disponible | 262.144 | Gemma Terms of Use | GGUF |
| google/gemma-3-1b-pt (original) | 816 M | no disponible | 262.144 | Gemma Terms of Use | safetensors |

La comparacion principal es con el GGUF completo del mismo autor: el recortado reduce el fichero de 1,01 GB a 0,81 GB y mejora el coste de inferencia, a cambio de perder calidad en idiomas fuera de neerlandes, frances e ingles. No se dispone de datos de benchmarks estandar que permitan comparar con otras familias de modelos de 1B.

## Limitaciones y advertencias

- Es un checkpoint base: no esta ajustado por instrucciones, por lo que no debe usarse con formato de chat ni esperar que siga ordenes; hay que alimentarlo con texto crudo para continuar.
- El recorte de vocabulario degrada de forma importante el rendimiento en idiomas no objetivo: en la prueba del autor, el polaco pasa de un 35,9 % a un 16,0 % de primera palabra correcta y de 1,27 a 0,45 caracteres ahorrados.
- Incluso en ingles, que si esta cubierto, la coincidencia de sugerencia baja al 77,6 % frente al modelo completo, aunque la primera palabra correcta se mantiene.
- Riesgo de alucinacion inherente a un modelo de lenguaje de 1B sin alineamiento; no hay datos de evaluacion de sesgos en la informacion disponible.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en contextos largos sin verificacion adicional.
- Restricciones de licencia: el uso esta sujeto a la Gemma Terms of Use, incluida la seccion 3.2 y la Gemma Prohibited Use Policy; es obligatorio revisar `LICENSE`, `NOTICE` y `PROHIBITED_USE_POLICY.md` antes de un uso comercial.
- No es una publicacion oficial de Google y no esta afiliada, respaldada ni patrocinada por Google; "Gemma" es una marca de Google LLC.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad sobre esta cuantizacion concreta.
- La fecha de creacion indicada (2026-12-12) es futura respecto a la informacion habitual de publicaciones; conviene verificar la vigencia del repositorio antes de integrarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-nl-fr-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- GGUF completo del mismo autor: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Producto TypeSeer (caso de uso declarado): https://typeseer.com
