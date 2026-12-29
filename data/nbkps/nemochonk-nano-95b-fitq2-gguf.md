# nbKPS/NemoChonk-Nano-95B-FITQ2-GGUF

## Resumen

NemoChonk-Nano-95B-FITQ2-GGUF es una cuantizacion GGUF publicada por el usuario nbKPS a partir del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, tambien conocido como Mistral 5 Nano. Se trata de un modelo de mezcla de expertos (MoE) de 95.200 millones de parametros totales con 6.700 millones activos por token, que acepta texto e imagenes y genera texto, entrenado con una ventana de contexto de hasta 1M de tokens. Esta variante empaqueta los pesos en 42,36 GiB mediante el cuantizador FITQ2 del autor, con el objetivo de ejecutar un modelo de esa escala en una unica maquina de escritorio con 128 GB de memoria unificada.

La relevancia de esta publicacion radica en que Mistral indica que el modelo original requiere una H100 o H200, mientras que esta version, servida con el motor Annul (C++20, sin CUDA runtime, PyTorch ni Python en tiempo de inferencia), pretende reducirlo a hardware de escritorio. El repositorio incluye ademas la torre de vision del autor sin modificar, un drafter de prediccion multi-token reentrenado por nbKPS y una lista de vocabulario reducida a 32.768 tokens para el drafter. Es un modelo de preview, con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de vision y bloque de prediccion multi-token (drafter) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B por token (512 expertos enrutados, 10 por token, mas 1 compartido) |
| Longitud de contexto | Entrenado a 1M tokens; verificado por el autor de la cuantizacion hasta 32k tokens |
| Tipos de cuantizacion | FITQ2: tronco denso en 8 bits (`tight_q8_all`), expertos en trellis FITQ2 a 3,4732 bits de media |
| Idiomas soportados | 50 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (MIT modificada, licencia `other`) |
| Formato de pesos | GGUF (42,36 GiB) + safetensors para vision, drafter y lista de vocabulario |
| Tamano del repositorio | 3,5 GB (dato de la ficha de HF, no coincidente con los 42,36 GiB declarados en la model card) |
| Pipeline | image-text-to-text |
| Fecha de creacion | 2026-12-29 |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos con 512 expertos enrutados, de los cuales se activan diez por token junto con un experto compartido, lo que da 6,7B parametros activos sobre 95,2B totales. Incluye una torre de vision para entrada de imagenes y un bloque de prediccion multi-token (bloque 40, el 41 y ultimo) que actua como drafter para decodificacion especulativa. El autor de la cuantizacion no ha ablacionado ninguna parte ni ha eliminado comportamientos de seguridad del modelo original, y no se incluyen adaptadores ni prompts privados.

El trabajo de entrenamiento propio de esta publicacion se limita a dos piezas: el bloque 40 del drafter, reentrenado en 18 tensores para mejorar la prediccion del siguiente token, y una lista de palabras de borrador que reduce el vocabulario completo de 262.144 tokens a los 32.768 que el drafter puede proponer. Esta lista se construyo a partir de 2.500 respuestas del propio modelo a prompts escritos por el autor, reservando siempre los tokens estructurales (inicio y fin de mensaje, `[INST]`, `[THINK]`, `[TOOL_CALLS]`); de las 32.768 entradas, 12.595 corresponden a tokens que el modelo produjo realmente a lo largo de 626.684 tokens de sus respuestas y las 20.173 restantes son relleno determinista. Los pesos de la torre de vision son los del autor original, byte a byte, con metadatos que aun citan `mistralai/NemoChonk-Nano-95B-A7B-Preview` como fuente.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto en 50 idiomas, incluidos espanol, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe, hindi, bengali, tailandes, hebreo y una amplia lista de idiomas europeos y asiaticos.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), con salida solo de texto.
- Razonamiento con esfuerzo configurable: valores `low`, `high` o `max`, con `high` por defecto; la plantilla de chat rechaza cualquier otro valor con una excepcion.
- Llamada a herramientas: el vocabulario del drafter reserva explicitamente el token `[TOOL_CALLS]`, lo que confirma soporte de tool calling.
- Trabajo agentico y razonamiento multi-paso, segun los casos de uso declarados por el autor (agentes con herramientas).
- Decodificacion especulativa mediante drafter de prediccion multi-token propio.
- Chat y copilotos con separacion de mensajes `system` y `user` en la plantilla.
- Se mencionan etiquetas think dentro de la plantilla de chat; el autor no detalla el modo de activacion.

## Casos de uso

- Chat y copilotos multi-turno: el modelo mantiene conversaciones largas con separacion de roles `system`/`user`; con 32k tokens verificados y 1M entrenados, es adecuado para asistencia conversacional con historial extenso en 50 idiomas.
- Generacion y asistencia de codigo: el soporte de tool calling (token `[TOOL_CALLS]`) y el esfuerzo de razonamiento `high`/`max` permiten integrarlo en asistentes de programacion y pipelines de revision automatizada.
- Trabajo agentico con herramientas: la combinacion de tool calling, razonamiento multi-paso y contexto largo encaja en agentes que consultan APIs o ejecutan flujos encadenados.
- Lectura de imagenes: al aceptar imagen y texto como entrada, sirve para extraccion de informacion de capturas, documentos escaneados o graficos, devolviendo descripciones o respuestas en texto.
- Traduccion y resumen multilingue: con 50 idiomas soportados y ventana larga verificada de 32k, puede resumir documentos extensos y traducir entre pares de idiomas.
- Analisis de documentos largos: el entrenamiento a 1M tokens (aunque solo 32k verificados) permite procesar informes, contratos o codigo fuente extenso en una sola pasada.
- Despliegue en escritorio de gama alta: la cuantizacion FITQ2 a 42,36 GiB y el motor Annul estan pensados para servir el modelo en una estacion con 128 GB de memoria unificada sin CUDA runtime ni Python en tiempo de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 42,36 GiB para los pesos en FITQ2, mas 3,11 GiB de la torre de vision, 0,15 GiB del drafter y la lista de vocabulario (131 KB). El autor indica que funciona en un escritorio con 128 GB de memoria unificada, lo que deja margen para el contexto y las estructuras de inferencia.
- GPU recomendadas: el autor menciona una maquina de escritorio de 128 GB de memoria unificada como objetivo; la model card de Mistral para el modelo base indica una H100 o H200. No se detallan otras GPU concretas (A100, RTX 4090, etc.) en la informacion disponible.
- Cabe en GPU de consumo: no consta de forma explicita; una RTX 4090 (24 GB) no puede alojar los 42,36 GiB de pesos, por lo que el modelo no cabe en GPU de consumo convencionales segun los datos disponibles.
- Opciones de despliegue: motor Annul (C++20, acceso directo a GPU, sin ROCm, HIP, HSA, CUDA runtime, PyTorch ni Python en tiempo de inferencia), publicado en https://github.com/Kith-Precision-Services/annul. Al ser formato GGUF, es compatible en principio con el ecosistema GGUF, aunque no se confirma compatibilidad con llama.cpp, Ollama, vLLM o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-FITQ2-GGUF (esta version) | 95,2B totales / 6,7B activos | 1M entrenados, 32k verificados | Sin benchmarks publicados | Mistral 5 Ecosystem Open-Weight License | Hugging Face, 0 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95,2B totales / 6,7B activos | 1M entrenados | Sin datos en la informacion disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face (repo del autor original) |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico punto de comparacion directo disponible es el modelo base sin cuantizar: comparte arquitectura, parametros, contexto y licencia, y difiere en que la version FITQ2 reduce el peso a 42,36 GiB, anade un drafter reentrenado y una lista de vocabulario de borrador, y se orienta al motor Annul. No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: si se opera un negocio de Model-as-a-Service o si la empresa y sus afiliadas superan los mil millones de dolares de ingresos en doce meses, es obligatorio acordar una licencia comercial separada con Mistral antes de usar el modelo o cualquier derivado para cualquier proposito; la unica excepcion es el uso interno temporal para pruebas, evaluacion o benchmarking sin exponerlo a terceros.
- La licencia exige que la nota de Mistral acompane al modelo en cualquier redistribucion.
- Contexto verificado limitado: el modelo se entreno a 1M tokens, pero el autor solo ha comprobado el funcionamiento hasta 32k; todo lo que supere esa cifra esta sin probar por su parte.
- Riesgo de alucinacion: no se publican benchmarks ni evaluaciones de fiabilidad; el autor advierte explicitamente contra el uso en diagnostico medico, asesoramiento legal u otras decisiones de alto riesgo sin revision humana.
- Identidad inconsistente: preguntado por su identidad en tres ejecuciones, respondio como asistente de IA y en dos de ellas dijo ser de Mistral; la respuesta varia entre ejecuciones, por lo que conviene fijar una identidad mediante mensaje `system`.
- El valor de esfuerzo de razonamiento esta restringido a `low`, `high` o `max`; la plantilla lanza una excepcion con cualquier otro valor.
- El drafter sigue en desarrollo: funciona, pero el autor indica que no esta terminado.
- La lista de vocabulario del drafter esta construida con respuestas del propio modelo a prompts del autor, de modo que el rendimiento de la decodificacion especulativa puede degradarse fuera de esos dominios.
- La cuantizacion FITQ2 es un formato propio del autor; la compatibilidad con herramientas estandar de GGUF no esta confirmada.
- El repositorio tiene datos contradictorios sobre el tamano: la ficha de Hugging Face indica 3,5 GB mientras la model card declara 42,36 GiB para el unico archivo GGUF, lo que puede afectar a la descarga y al almacenamiento.
- No esta respaldado ni fabricado por Mistral ni por NVIDIA, segun el aviso del propio autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nbKPS/NemoChonk-Nano-95B-FITQ2-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor de inferencia Annul: https://github.com/Kith-Precision-Services/annul
- Licencia (LICENSE.md en el repositorio): https://huggingface.co/nbKPS/NemoChonk-Nano-95B-FITQ2-GGUF/blob/main/LICENSE.md
- Referencia de la ficha: arxiv:2406.11235
- Referencia de la ficha: arxiv:2307.13304
