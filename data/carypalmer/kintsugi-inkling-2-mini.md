# CaryPalmer/Kintsugi-Inkling-2-Mini

## Resumen

Kintsugi-Inkling-2-Mini es una cuantización de 2-3 bits del modelo Inkling 2 Mini de Thinking Machines, un mixto de expertos (MoE) con bucles de 26.400 millones de parámetros y licencia Apache-2.0. La publica el desarrollador independiente CaryPalmer bajo el nombre de "Kintsugi", un método propio de reparación de daño de cuantización que localiza y corrige los errores allí donde las tareas fallan, no donde las medias agregadas lo ocultan. El resultado es un fichero GGUF de 9,1 GB que cabe en una única GPU NVIDIA de 12 GB.

El problema que resuelve es concreto: ejecutar un MoE de 26B con una ventana de contexto de 262.144 tokens en hardware de consumo. Para ello combina un formato EXL3 trellis de 2 o 3 bits por experto (2,444 bits por peso de media en los expertos) con un fork propio de llama.cpp que mantiene la caché K/V de las 8 pasadas de atención global a 4 bits (q4_0), lo que permite alojar hasta 250.000 tokens en VRAM y el resto en RAM del sistema.

Es relevante porque demuestra que una cuantización agresiva puede conservar fidelidad funcional: la divergencia KL media frente a los pesos oficiales es de 0,0310 con un 93,62 % de coincidencia en el token superior, y en tareas de agente (AppWorld) iguala estadísticamente al modelo sin cuantizar. No obstante, el fichero solo carga con el motor del autor, lo que limita su portabilidad frente a GGUF convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixto de expertos (MoE) con bucles; transformer, solo texto |
| Parametros totales | 5.371.175.424 en el fichero safetensors del repo; el modelo base se describe como MoE de 26,4B |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | EXL3 trellis a 2 o 3 bits por experto (2,444 bits por peso de media en expertos); caché K/V a 4 bits (q4_0) por defecto, 8 bits opcional |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero `Kintsugi-Inkling-2-Mini-12G.gguf`, 9,1 GB de repo) |

## Arquitectura y entrenamiento

El modelo base es Inkling 2 Mini de Thinking Machines, descrito en la model card como un mixto de expertos con bucles de 26,4B parámetros, solo texto y licencia Apache-2.0. La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esa información no está disponible en el material proporcionado.

La innovación de esta ficha es el proceso de cuantización Kintsugi: cada experto se codifica en EXL3 trellis a 2 o 3 bits, con un ajuste realizado por el autor sobre los pesos originales y guiado por un método que identifica los puntos donde las tareas se degradan en lugar de optimizar únicamente la métrica media. El motor de inferencia es un fork de llama.cpp (MIT) que incorpora tres elementos propios: caché K/V de las 8 pasadas de atención global a 4 bits, un guardián de repetición para bucles de agente (activo por defecto; rompió el bucle en 6 y 7 de 10 intentos en dos puntos de bloqueo, frente a 0 de 10 sin él) y un modo opcional de dos ranuras (`INKLING_SLOTS=2`) que comparte ventana y reduce celdas en VRAM, a costa de no ser bit a bit idéntico al modo de una ranura.

## Capacidades

- Generación de texto conversacional multi-turno con ventanas de hasta 262.144 tokens.
- Razonamiento con modo de pensamiento: el modelo emite `reasoning_content` que debe devolverse en los turnos posteriores para preservar la calidad.
- Generación de código, verificado en cuatro arneses de programación (Claude Code, Codex, Pi, OpenCode) con 5 de 6 tareas superadas en cada uno.
- Uso de herramientas y function calling: el servidor es compatible con la API de OpenAI en `http://127.0.0.1:8080/v1`.
- Comportamiento de agente multi-paso, evaluado en AppWorld con 672 ejecuciones emparejadas.
- Recuperación de contexto largo: 24/24 agujas y 20/20 copias de código a 64k, 117k y 245k tokens.
- Desde la versión 1.0.2, el código que el modelo escribe en un bloque de tool-call sin herramientas disponibles se traslada a la respuesta como bloque de código cercado (en 417 primeras respuestas de AppWorld, los casos sin bloque pasaron de 64 a 11).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de programación en estación de trabajo: el modelo se integra con Claude Code, Codex, Pi y OpenCode mediante el servidor compatible con OpenAI, y cabe en una RTX 4070 de 12 GB, por lo que permite un flujo de agente local sin depender de la nube.
- Agente autónomo de tareas de oficina: los resultados de AppWorld (595 frente a 592 tareas resueltas frente a los pesos oficiales) lo sitúan al nivel del modelo sin cuantizar para flujos multi-paso con uso de herramientas.
- Análisis de repositorios y documentación extensa: con 262.144 tokens de contexto y recuperación perfecta a 245k, puede ingerir bases de código medianas o expedientes completos en una sola pasada.
- Atención al cliente con historial largo: la ventana permite conservar conversaciones de cientos de miles de tokens; conviene enviar el `reasoning_content` previo para no degradar la calidad, según advierte el autor.
- Procesamiento por lotes en una sola GPU: el decodificado sostenido de 64,5 tok/s a 4k y 29,75 tok/s a 245k permite servir tareas de generación con latencia predecible en hardware de gama media.
- Despliegue en entornos con requisitos de soberanía del dato: al ser Apache-2.0 y ejecutarse íntegramente en local, encaja en organizaciones que no pueden enviar código o texto a APIs externas.
- Investigación sobre cuantización: el paquete incluye el método, los benchmarks y las comparaciones frente a Unsloth UD-Q2_K_XL, lo que lo convierte en una referencia reproducible para estudiar el daño de cuantización en MoE.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Fidelidad a pesos oficiales (KL media, mismo token superior) | 0,0310; 93,62 % |
| Misma prueba con Unsloth UD-Q2_K_XL (9,14 GB), mismo motor, 2026-11-21 | 0,0426; 92,70 % (Kintsugi: 27,3 % menos KL; 27,7 % con la caché K/V por defecto) |
| AppWorld frente a pesos oficiales (NVFP4/MXFP8, mismo motor), 672 ejecuciones emparejadas | 595 frente a 592 con caché de 4 bits (nivel, p = 0,78) |
| AppWorld frente a la configuración de Unsloth (configuración contra configuración) | 298 frente a 283 y 298 frente a 281-283 de 336 |
| Recuperación a 64k / 117k / 245k (24 agujas / 20 copias de código) | 24/24 + 20/20 en cada profundidad con q4_0 |
| Decodificado a 4k / 32k / 117k / 245k (tok/s) | 64,5 / 57,9 / 42,4 / 29,75 |
| Arneses de programación (6 tareas cada uno): Claude Code, Codex, Pi, OpenCode | 5 de 6 en cada uno |
| RTX 3080 Ti (Linux), coherencia top-1 | 97,8 %; KL media un 7,5 % inferior a la RTX 4070 |
| RTX 5060 Ti 16 GB (Linux), comprobación de 10 documentos | KL 0,0397; top-1 92,60 % (RTX 4070: 0,0400 y 92,51 %) |

## Requisitos de hardware

- VRAM: 12 GB como mínimo para el fichero completo con la ventana de 262.144 tokens; la caché K/V a 4 bits permite hasta 250k tokens en VRAM en una tarjeta libre y el resto pasa a RAM del sistema.
- GPU soportadas: RTX 30 (Ampere), RTX 40 (Ada) y RTX 50 (Blackwell de escritorio) desde el paquete v1.0.1; H100 y H200 (Hopper) también figuran como soportadas. Las RTX 50 de portátil y las RTX PRO Blackwell no están verificadas.
- Cabe en GPU de consumo: sí, en RTX 4070, RTX 3080 Ti, RTX 5060 Ti de 16 GB y modelos equivalentes de 12 GB o más.
- RAM del sistema: 32 GB recomendados para conversaciones muy largas.
- Controladores: 580 o superior en Windows, 570 o superior en Linux.
- Despliegue: exclusivamente mediante el fork de llama.cpp del autor, incluido en los paquetes de Windows y Linux con lanzador y capa de chats guardados; el servidor expone una API compatible con OpenAI. No es compatible con vLLM, Ollama, TGI ni llama.cpp estándar.
- Rendimiento: 64,5 tok/s a 4k, 57,9 a 32k, 42,4 a 117k y 29,75 a 245k en una RTX 4070 de 12 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato y motor | Notas |
|---|---|---|---|---|---|
| Kintsugi-Inkling-2-Mini | 26,4B MoE (5,37B en safetensors del repo) | 262.144 | Apache-2.0 | GGUF EXL3, solo fork de llama.cpp | KL 0,0310; 93,62 % top-1; AppWorld 595 |
| Unsloth UD-Q2_K_XL de Inkling 2 Mini | mismo modelo base | no disponible | Apache-2.0 | GGUF, motor del autor de Kintsugi en la comparación | KL 0,0426; 92,70 % top-1; peor en texto de usuario y herramientas por encima de 1k tokens (0,76 frente a 0,61) |
| Inkling 2 Mini oficial (NVFP4/MXFP8) | 26,4B MoE | no disponible | Apache-2.0 | Pesos oficiales, mismo motor en la comparación | AppWorld 592 frente a 595 de Kintsugi (diferencia no significativa) |

No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo carga con el fork de llama.cpp del autor; no funciona en llama.cpp estándar, Ollama, vLLM ni TGI, lo que ata el despliegue al mantenimiento de ese motor.
- En uso multi-turno y de agente es necesario reenviar el `reasoning_content` de los turnos anteriores; el autor advierte de resultados mucho peores sin él y no ha medido ese caso.
- El servidor debe releer todo el contexto en cada turno, lo que penaliza la latencia en conversaciones largas.
- La ventaja en KL frente a Unsloth se invierte en texto de usuario y de herramientas por encima de 1k tokens (0,76 frente a 0,61).
- El modo de dos ranuras (`INKLING_SLOTS=2`) no es bit a bit idéntico al de una ranura y desactiva los chats guardados.
- Las RTX 50 de portátil, las RTX PRO Blackwell y el motor de Windows sobre RTX 50 no han sido verificados.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación; la model card no los documenta.
- La licencia Apache-2.0 permite uso comercial, pero el método Kintsugi se describe en un artículo con DOI propio; conviene revisar sus términos si se reutiliza el proceso.
- El tamaño real del repo (9,1 GB) y los 5,37B parámetros del safetensors contrastan con la descripción de 26,4B del modelo base; la model card no aclara esa discrepancia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CaryPalmer/Kintsugi-Inkling-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del método Kintsugi: https://github.com/professorpalmer/kintsugi-method
- DOI del artículo: https://doi.org/10.5281/zenodo.24455575
- Paquetes y motor (releases): https://github.com/professorpalmer/Kintsugi-Inkling-2-Mini/releases
- Benchmarks: https://github.com/professorpalmer/Kintsugi-Inkling-2-Mini/blob/main/benchmarks/README.md
- Guía de arneses: https://github.com/professorpalmer/Kintsugi-Inkling-2-Mini/blob/main/harnesses/README.md
- Imagen de la model card: https://raw.githubusercontent.com/professorpalmer/Kintsugi-Inkling-2-Mini/main/inkling-card.png
