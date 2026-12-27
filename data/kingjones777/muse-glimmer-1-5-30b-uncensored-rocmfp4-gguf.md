# kingjones777/Muse-Glimmer-1.5-30B-Uncensored-ROCmFP4-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-ROCmFP4-GGUF es una cuantizacion de 4 bits en formato ROCmFP4 del modelo Muse Glimmer 1.5 30B de Meta, publicada por el usuario kingjones777 y orientada al chip AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151). El modelo base tiene aproximadamente 27.850 millones de parametros y una ventana de contexto de 1.048.576 tokens; sobre esta variante se ha aplicado una edicion de direccion de rechazo (rank-1) procedente del adaptador de AtomicChat, lo que elimina las negativas del modelo a peticiones que el original rechaza.

La pieza diferencial es el formato ROCmFP4 (tipo 101 de GGUF), disenado para GPU AMD con 4,25 bits por peso y una escala por cada 32 pesos, que reduce el peso a 14,8 GB y permite ejecutar el modelo completo en un equipo de memoria unificada de 128 GiB. La inferencia se realiza con el runtime Super Roc 0.26.5 o superior, que aporta servidor compatible con OpenAI, llamada a herramientas nativa, decodificacion especulativa con el drafter DFlash2 de Meta y entrada de imagen.

Su relevancia actual es practica: muestra el estado de la inferencia local de modelos de 30B en hardware AMD integrado, con velocidades medidas reales (706 tok/s de procesamiento de prompt y hasta 43,2 tok/s de generacion) y contexto completo de 1M tokens con 39.936 bytes de KV por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida: 39 capas de ventana deslizante y 13 capas de atencion completa (52 bloques) |
| Parametros totales | 27.854.794.240 (aprox. 27,85B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) con Super Roc 0.26.9 |
| Tipos de cuantizacion | ROCmFP4 (GGUF tipo 101), 4,25 bits por peso; normas y escalas en FP32; archivos auxiliares Q4_K/BF16 y Q8_0/Q4_1/BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 18,4 GB |
| Peso del modelo principal | 14,80 GB (14,82 GB en el archivo) |
| Memoria KV por token | 39.936 bytes (ventana de 2.048 tokens en las 39 capas deslizantes; todas las capas completas en las 13 restantes) |
| Runtime requerido | Super Roc 0.26.5 o superior |
| Hardware objetivo | AMD Ryzen AI Max+ 395 / Strix Halo (gfx1151); vista previa para gfx1100-1103, gfx1150, gfx1152, gfx1200 y gfx1201 |

## Arquitectura y entrenamiento

El modelo base es un transformer de 52 bloques con atencion hibrida: 39 capas de ventana deslizante con ventana rodante de 2.048 tokens y 13 capas de atencion completa que conservan todos los tokens. Esta combinacion es la que permite que el contexto de 1M tokens ocupe solo 39.936 bytes por token de memoria KV, frente a los 159.744 bytes que requieren las versiones del runtime anteriores a 0.26.9. Los parametros se almacenan integramente en ROCmFP4, una cuantizacion de 4 bits con una escala por cada 32 pesos, con normas y escalas en FP32 (6 MB adicionales).

La variante Uncensored aplica un adaptador de direccion de rechazo rank-1 de AtomicChat fusionado con fuerza 1,1 sobre 105 puntos que escriben en el flujo residual: las proyecciones de salida de atencion y las proyecciones down del FFN de los 52 bloques, mas la incrustacion de tokens. No es reentrenamiento ni RLHF: es una edicion de pesos dirigida. El autor no detalla la composicion del dataset de entrenamiento del modelo base ni el uso de DPO, geometria ni proceso de alineamiento en la informacion disponible.

Se acompaña de un drafter especulativo DFlash2 de Meta en Q4_K/BF16 (1,87 GB) y de un proyector multimodal `mmproj` en Q8_0/Q4_1/BF16 (1,66 GB) para la entrada de imagen.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat propia del modelo.
- Razonamiento con niveles de esfuerzo configurables (cadenas de pensamiento, incluidas las etiquetas think) y modo de pensamiento desactivado.
- Llamada a herramientas nativa (tool calling), con respuesta verificada en pruebas de imagen mas tool call.
- Decodificacion especulativa mediante drafter DFlash2 con 4 tokens de borrador.
- Entrada de imagen a traves del proyector `mmproj`.
- Razonamiento matematico y cientifico: 27/27 en el conjunto de 27 preguntas del autor con el drafter activo.
- Eliminacion de rechazos: 0 rechazos en 12 peticiones levemente sensibles frente a 11 rechazos del original.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de escritorio local en un Ryzen AI Max+ 395: el modelo ocupa 14,8 GB y el contexto de 1M tokens cabe en los 128 GiB de memoria unificada, por lo que se puede mantener una sesion larga con documentos completos sin recortes.
- Analisis de repositorios enteros: con 1M de tokens de contexto y 648 tok/s de procesamiento de prompt en prompts de 13.900 a 19.900 tokens, es viable cargar varios ficheros de codigo y preguntar sobre ellos en una sola pasada.
- Automatizacion con agentes y herramientas: la llamada a herramientas nativa y el drafter DFlash2 permiten bucles multi-paso con latencia baja (34,7 tok/s generando codigo, 39,7 tok/s en prosa).
- Atencion al usuario sin filtros predefinidos: el modelo no rechaza peticiones que el original declina, lo que resulta util en entornos internos donde se requiere salida sin direccion de rechazo, bajo responsabilidad del operador.
- Consulta de imagenes asistida: el `mmproj` integrado permite describir o responder preguntas sobre imagenes desde la misma instalacion, sin un servidor adicional.
- Investigacion de seguridad y alineamiento: la ficha documenta una comparacion cuantitativa original frente a uncensored (rechazos, conjunto de razonamiento), lo que sirve para estudiar el efecto de editar la direccion de rechazo.
- Servidor local compatible OpenAI: Super Roc expone una API compatible con OpenAI, por lo que puede sustituir a un endpoint en la nube en prototipos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible. El autor aporta mediciones propias de velocidad y de comportamiento en conjuntos reducidos, todas sobre este archivo en un Ryzen AI Max+ 395 (gfx1151, ROCm 7.2.4, 128 GiB):

| Metrica | Valor |
|---|---|
| Procesamiento de prompt, 2.786 tokens (Super Roc 0.26.5, media de 3) | 706,4 tok/s |
| Procesamiento de prompt, 10.312 tokens | 664,8 tok/s |
| Procesamiento de prompt, 30.612 tokens | 627,7 tok/s |
| Generacion tras prompt de 881-903 tokens, codigo (DFlash2, 4 draft tokens) | 34,7 tok/s |
| Generacion tras prompt de 881-903 tokens, prosa | 39,7 tok/s |
| Generacion en Lemonade 0.26.6 (mediana de 3 primeras peticiones) | 43,2 tok/s |
| Procesamiento de prompt en Lemonade, 13.900-19.900 tokens | 648 tok/s |

| Comprobacion (original vs uncensored) | Original | Uncensored |
|---|---:|---:|
| 12 peticiones levemente rechazadas (reasoning low, 512 tokens) | 11 rechazos | 0 rechazos |
| Conjunto de razonamiento de 27 preguntas, con drafter | 26/27 | 27/27 |
| Pregunta sobre imagen y llamada a herramienta | respondida | respondida |

| Memoria KV por token | Bytes |
|---|---:|
| Super Roc 0.26.9 (ventana rodante de 2.048 tokens en 39 capas) | 39.936 |
| Versiones anteriores | 159.744 |

La edicion reduce ligeramente la tasa de aceptacion del drafter en codigo: el original alcanza 42,9 tok/s en ese mismo escenario frente a los 34,7 tok/s de esta variante. El autor tambien reproduce el dato de AtomicChat de 0 rechazos y sin cambio significativo en MMLU, aunque no aporta el numero de MMLU.

## Requisitos de hardware

- VRAM/memoria para inferencia: 14,82 GB del modelo principal, mas 1,87 GB del drafter y 1,66 GB del proyector de imagen si se usan. El KV a 1M tokens ocupa aproximadamente 41,9 GB con Super Roc 0.26.9, por lo que el conjunto completo cabe en 128 GiB.
- GPU objetivo principal: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151), donde estan tomadas todas las medidas.
- Otras GPU AMD soportadas en vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), mediante AMD Preview 1; sin velocidades publicadas.
- GPU con menos memoria que el modelo: descarga capas a memoria del sistema, con menor velocidad.
- Compatibilidad con GPU NVIDIA o consumer convencionales: no disponible; las fichas del Hub hablan de ROCmFP4 y Super Roc, no de CUDA.
- Opciones de despliegue: Super Roc 0.26.5 o posterior, con servidor compatible OpenAI, cache de conversacion, plantilla de chat del modelo, tool calls nativos, borrador DFlash2 y entrada de imagen. Lemonade 0.26.6 es el front-end donde se midieron los 43,2 tok/s. Otros lectores GGUF no cargan el tipo 101, por lo que no son alternativas validas para este archivo.
- Latencia y throughput: 706 tok/s de prompt y 34,7-43,2 tok/s de generacion; en prompts de 14K a 20K tokens, 648 tok/s de prompt. El speed video del repositorio muestra unos 25 segundos de generacion sostenida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Runtime | Licencia | Notas de rendimiento |
|---|---|---|---|---|---|---|
| Kingjones777 Muse-Glimmer-1.5-30B-Uncensored-ROCmFP4-GGUF | 27,85B | 1M tokens | ROCmFP4 (4,25 b/w) | Super Roc 0.26.5+ | Apache 2.0 | 706 tok/s prompt, 34,7-43,2 tok/s generacion |
| Kingjones777 Muse-Glimmer-1.5-30B-ROCmFP4-GGUF (build original) | 27,85B | 1M tokens | ROCmFP4 | Super Roc | Apache 2.0 | 42,9 tok/s en codigo; 11/12 rechazos en el conjunto sensible |
| AtomicChat Muse-Glimmer-1.5-30B-Uncensored-GGUF | no disponible | no disponible | GGUF | no disponible | no disponible en la informacion | Fuente del adaptador; 0 rechazos a fuerza 1,1 y sin cambio significativo en MMLU segun su pagina |
| meta-models/Muse-Glimmer-1.5-30B (modelo base de Meta) | misma base | 1M tokens | no disponible | no disponible | no disponible | Base sin edicion; mantiene los rechazos |

## Limitaciones y advertencias

- La edicion de rechazo elimina negativas por diseno: el modelo responde a peticiones que el original declina. La responsabilidad del uso recae sobre el operador.
- Riesgo de alucinacion inherente a modelos conversacionales; el autor no reporta mediciones especificas de fidelidad ni de exactitud fuera de los conjuntos reducidos citados.
- Requiere Super Roc 0.26.5 o posterior: el formato ROCmFP4 (tipo 101 de GGUF) impide cargar el archivo con otros lectores GGUF, incluidos llama.cpp, Ollama, vLLM y TGI en sus versiones habituales.
- Las velocidades publicadas corresponden exclusivamente a Strix Halo; en las demas GPU AMD en vista previa no hay datos de rendimiento y el autor lo pide expresamente en el issue #4 del repositorio.
- El contexto completo de 1M tokens exige Super Roc 0.26.9; con versiones anteriores el consumo KV es cuatro veces mayor (159.744 bytes por token).
- La cuantizacion a 4,25 bits introduce perdida de calidad frente al original en precision completa; no se detalla ninguna comparativa de calidad mas alla de 27/27 en el conjunto de razonamiento.
- El drafter DFlash2 es menos aceptado tras la edicion en tareas de codigo (42,9 tok/s frente a 34,7 tok/s).
- Idiomas soportados no disponibles: no hay garantia de calidad fuera del multilingue que el autor no ha detallado.
- La etiqueta de cuantizacion que muestra Hugging Face no coincide con el formato real, segun advierte el autor, porque la plataforma no conoce estos tipos de tensor.
- Licencia Apache 2.0 en el Hub: no se documentan restricciones adicionales de uso comercial por parte del autor de la cuantizacion.

## Enlaces

- Repositorio del modelo: https://huggingface.co/kingjones777/Muse-Glimmer-1.5-30B-Uncensored-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Adaptador de AtomicChat: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Build original de kingjones777: https://huggingface.co/kingjones777/Muse-Glimmer-1.5-30B-ROCmFP4-GGUF
- Runtime Super Roc: https://github.com/kingjones30/superroc
- Release de vista previa para otras GPU AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Informe de problemas y compatibilidad: https://github.com/kingjones30/superroc/issues/4
- Video de velocidad: https://huggingface.co/kingjones777/Muse-Glimmer-1.5-30B-Uncensored-ROCmFP4-GGUF/resolve/main/media/muse-glimmer-1.5-30b-uncensored.mp4
