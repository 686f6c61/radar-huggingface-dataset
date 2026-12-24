# L3Digital/Muse-Glimmer-1.5-30B-Heretic-MXFP8-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Heretic-MXFP8-Basalt es un empaquetado en formato MXFP8 del modelo Muse-Glimmer-1.5-30B-Heretic de synthetic0x, una edicion con reduccion de rechazos ("uncensored"/abliterated) del Muse Glimmer 1.5 30B de Meta. Lo distribuye L3Digital como un unico archivo `.basalt` de 32,4 GB que contiene los pesos de texto en 8 bits, la torre de vision de Meta y un drafter DFlash 2 en NVFP4. El modelo es un transformer denso de 30.000 millones de parametros con 52 capas y una ventana de contexto configurada de 1.048.576 tokens.

La relevancia de este paquete es de infraestructura: requiere Basalt v0.11.0 o posterior (la primera version que incluye el PR #3752 de soporte MXFP8 para Muse Glimmer) y una GPU NVIDIA Blackwell. Frente al empaquetado NVFP4 del mismo modelo (19,3 GB), el MXFP8 ocupa mas memoria (30,3 GiB tras la carga con cache FP16 a contexto completo) y decodifica mas lento (172,4 tokens/s frente a 280,9), pero reproduce las distribuciones del modelo padre BF16 con mucha mayor fidelidad (divergencia KL media de 0,0072 frente a 0,0436).

La validacion publicada por el autor es extensa para tratarse de una cuantizacion: GSM8K (primeros 200 problemas) al 99,0 %, HumanEval al 100 %, GPQA Diamond al 84,3 %, y pruebas funcionales de vision, video y tool calling. Es un paquete independiente, no respaldado por Meta, synthetic0x ni el autor de Basalt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas, con torre de vision y drafter DFlash 2 (decodificacion especulativa) |
| Parametros totales | 30B (modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens (configuracion del modelo); entrada mas larga probada: 1.000.314 tokens |
| Tipos de cuantizacion | MXFP8 (pesos de texto en 8 bits), vision tower y drafter DFlash 2 en NVFP4; cache FP16 en las mediciones |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.basalt` (unico archivo, motor Basalt); el modelo base esta disponible en otros formatos no detallados aqui |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 30.000 millones de parametros y 52 capas, con torre de vision multimodal, derivado del Muse Glimmer 1.5 30B de Meta. La variante "Heretic" de synthetic0x es una edicion abliterated orientada a reducir rechazos. Este paquete concreto no reentrena el modelo: convierte los pesos BF16 del padre a MXFP8 (8 bits con escala compartida por bloque, estandar Open Compute) y los empaqueta junto a la torre de vision y un drafter DFlash 2 de Meta en NVFP4 para decodificacion especulativa, activada por defecto.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable de este paquete es la implementacion de MXFP8 para Muse Glimmer en el motor Basalt, desarrollada por L3Digital en el PR #3752 del repositorio jesdga95/basalt, que amplia tanto el conversor de checkpoints como el motor de inferencia.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos.
- Vision: comprobada solo a nivel funcional, con imagenes sinteticas; el video no ha sido probado.
- Tool calling: en 2 de cada 10 intentos genera dos llamadas en una misma respuesta con Basalt v0.11.0.
- Decodificacion especulativa con drafter DFlash 2 activada por defecto; la salida greedy es identica con borrador activado y desactivado.
- Entrada de hasta 1.000.314 tokens comprobada funcionalmente.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo pensamiento, audio, etc.): no disponible.

## Casos de uso

- Inferencia de contexto largo sobre documentos extensos: procesar libros tecnicos o bases de codigo de cientos de miles de tokens aprovechando la ventana de 1.048.576 tokens y la memoria de 30,3 GiB medida a contexto completo; encaja en una unica GPU Blackwell de 96 GB.
- Aplicaciones multimodales sobre imagenes: el pipeline `image-text-to-text` permite describir, clasificar o extraer informacion de imagenes; la vision solo ha pasado pruebas funcionales con imagenes sinteticas, por lo que conviene validarla con el dominio propio antes de produccion.
- Automatizacion de agentes con tool calling: soporta llamadas a funciones y razonamiento encadenado, aunque la tasa de dos llamadas en una respuesta (8 de 10) limita la planificacion multi-accion en un solo turno.
- Generacion de codigo: HumanEval al 100 % (164 problemas) y soporte de tool calling permiten usarlo como asistente de codigo o en pipelines automatizados de pruebas.
- Razonamiento cuantitativo: GSM8K al 99,0 % (198 de 200) y GPQA Diamond al 84,3 % lo hacen adecuado para tareas de matematicas y ciencia de nivel avanzado en entornos de investigacion.
- Conversacion sin restricciones de contenido: la edicion abliterated reduce rechazos, util en investigacion sobre seguridad de modelos o generacion creativa que los modelos alineados suelen bloquear; requiere revision de contenido propia.
- Evaluacion comparativa de cuantizaciones: el KL medio de 0,0072 frente al padre BF16 lo convierte en referencia para estudiar el impacto de MXFP8 frente a NVFP4 en calidad de generacion.

## Benchmarks y rendimiento

| Benchmark | MXFP8 (este paquete) | NVFP4 (mismo modelo) |
|---|---|---|
| GSM8K (primeros 200 de test) | 99,0 % (198/200) | 99,0 % (198/200) |
| HumanEval (164 problemas) | 100 % | 100 % |
| GPQA Diamond | 84,3 % | 87,4 % |
| Tool calling (tool-eval-bench, promedio) | 90,7 | 90,0, rangos solapados |
| Divergencia KL media frente a BF16 (menor es mejor) | 0,0072 | 0,0436 |
| Velocidad de decodificacion con drafter a profundidad 0 | 172,4 ± 19,2 tokens/s | 280,9 ± 9,1 tokens/s |

Las cifras NVFP4 se midieron en Basalt v0.10.0 y las MXFP8 en el commit del PR #3752; las diferencias de GPQA Diamond (3,1 puntos) no son distinguibles de variacion entre ejecuciones segun el autor. En v0.11.0 solo se comprobo que ambos paquetes funcionan. Las pruebas funcionales dieron 15 superadas, 1 sin confirmar y 0 fallidas en el build del PR, y 14 superadas, 1 sin confirmar y 0 fallidas en v0.11.0. El recuento de rechazos (por palabras clave y por modelo juez) aparece en la model card, pero sin cifras concretas en la informacion disponible.

## Requisitos de hardware

- GPU obligatoria: NVIDIA Blackwell. El motor Basalt v0.11.0 o posterior tambien es requisito.
- Memoria medida: 30,3 GiB de GPU y 2,9 GiB de RAM del motor tras la carga, con contexto de 1.048.576 tokens y cache FP16, en una RTX PRO 6000 Blackwell (96 GB). No es un minimo ni se ha medido a contexto completo.
- No cabe en GPUs de consumidor con 24 GB o menos (RTX 4090, RTX 5090); el paquete NVFP4 (18,0 GiB tras la carga) es la alternativa para menos VRAM.
- Despliegue: exclusivamente mediante el motor Basalt (el archivo es un unico `.basalt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 172,4 ± 19,2 tokens/s de decodificacion con el drafter a profundidad 0, medido con llama-benchy 0.4.0 en el build del PR #3752.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Memoria tras carga | Licencia | Rendimiento |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Heretic MXFP8 (este) | 30B densos | 1.048.576 | `.basalt` MXFP8, 32,4 GB | 30,3 GiB | apache-2.0 | GSM8K 99,0 %, HumanEval 100 %, GPQA 84,3 %, 172,4 tok/s |
| Muse-Glimmer-1.5-30B-Heretic NVFP4 | 30B densos | 1.048.576 | `.basalt` NVFP4, 19,3 GB | 18,0 GiB | apache-2.0 | GSM8K 99,0 %, HumanEval 100 %, GPQA 87,4 %, 280,9 tok/s |
| Muse-Glimmer-1.5-30B-Heretic (padre BF16) | 30B densos | no disponible | no disponible | no disponible | no disponible | Referencia de fidelidad (KL 0 frente a si mismo) |
| Muse Glimmer 1.5 30B (Meta) | 30B densos | no disponible | no disponible | no disponible | no disponible | no disponible |

La eleccion entre los dos paquetes se resume en: NVFP4 para velocidad y menos VRAM; MXFP8 para mayor fidelidad a los pesos BF16.

## Limitaciones y advertencias

- Requisito estricto de hardware: solo funciona en GPU NVIDIA Blackwell con Basalt v0.11.0 o superior; builds anteriores no cargan el paquete.
- Es una conversion independiente de L3Digital, no respaldada por Meta, synthetic0x ni el autor de Basalt.
- La edicion Heretic (abliterated) reduce deliberadamente los rechazos, lo que puede degradar la seguridad y la calidad en dominios sensibles; no se dispone de cifras concretas de reduccion de rechazos en la informacion proporcionada.
- La vision solo se ha verificado funcionalmente con imagenes sinteticas; el video no esta probado. Cualquier uso visual en produccion exige validacion propia.
- Los idiomas soportados no estan disponibles; no hay evaluaciones multilingues.
- El tool calling no es fiable al 100 %: solo 8 de cada 10 intentos producen dos llamadas en una respuesta.
- La memoria de 30,3 GiB se midio con contexto maximo configurado, pero no a contexto completo procesado; el consumo real puede variar.
- La licencia apache-2.0 consta en la tarjeta de este paquete; la licencia del modelo base BF16 no se detalla en la informacion disponible y conviene verificarla antes de uso comercial.
- Las mediciones de rendimiento se hicieron en el commit del PR #3752, no en la version final v0.11.0, donde solo se comprobo el funcionamiento.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/L3Digital/Muse-Glimmer-1.5-30B-Heretic-MXFP8-Basalt
- Modelo base: https://huggingface.co/synthetic0x/Muse-Glimmer-1.5-30B-Heretic
- Paquete NVFP4 del mismo modelo: https://huggingface.co/L3Digital/Muse-Glimmer-1.5-30B-Heretic-NVFP4-Basalt
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Pull request de soporte MXFP8: https://github.com/jesdga95/basalt/pull/3752
- Coleccion de paquetes Basalt de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Perfil del autor: https://huggingface.co/L3Digital
