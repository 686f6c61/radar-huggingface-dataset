# DeeStiz/Muse-Glimmer-1.5-30B-Quench4

## Resumen
Muse-Glimmer-1.5-30B-Quench4 es una cuantización mixta de 4 bits del modelo meta-models/Muse-Glimmer-1.5-30B (30B parámetros) creada por DeeStiz y orientada a Macs con Apple silicon bajo macOS 26.2 o posterior. No es un reentrenamiento: es una conversión de los pesos BF16 originales (55,46 GiB) a aproximadamente 18,95 GiB siguiendo la escala propia del formato Quench4 (la versión Qn4 en las tablas del autor).

El problema que resuelve es el de ejecutar un modelo de 30B en hardware personal de Apple: el modelo ocupa 4,740 bits por peso en texto (5,467 considerando los pesos de visión, que se conservan en BF16 pero no se usan en la ejecución de texto) y requiere 32 GB de memoria unificada para funcionar junto al modelo borrador de decodificación especulativa. Su relevancia actual es práctica: demuestra que, con cuantización por matriz, el modelo entra en un MacBook Pro de 48 GB con 127,5 tokens/s y una divergencia KL de 0,0127 respecto al original.

No hay información pública en la model card sobre contexto, idiomas soportados ni datos de entrenamiento; todo lo que sigue se limita a lo documentado por el autor de la conversión y remite a la ficha de Meta para el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base (no detallada en la información disponible; la ficha indica únicamente text-generation) |
| Parametros totales | 30B (según el nombre del modelo; el autor advierte que el recuento no está verificado) |
| Parametros activos | No disponible (no se documenta que sea MoE) |
| Longitud de contexto | No disponible (el autor remite a `quench check`, que informa de la longitud máxima de conversación según la memoria del equipo) |
| Tipos de cuantizacion | Mixta de 4/5/6/8 bits en las matrices de texto con escala y sesgo F16 cada 64 pesos (4,740 bits por peso en texto; 5,467 con visión); pesos de normalización y visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (igual que el modelo original), sujeta a la política de uso de Meta |
| Formato de pesos | Safetensors (identificador `quench`, biblioteca Quench 0.4.0; no es GGUF) |

## Arquitectura y entrenamiento
La arquitectura subyacente es la del modelo base de Meta, Muse-Glimmer 1.5 30B. La model card de esta conversión no describe capas, número de cabezas, bloque de atención ni datos de entrenamiento (tokens, composición del corpus, RLHF o DPO): esa información pertenece a la ficha enlazada de Meta (`meta-models/Muse-Glimmer-1.5-30B`). El autor conserva los pesos de visión en BF16, pero Quench opera el modelo solo como texto y no se han probado imágenes ni vídeo.

La innovación de esta publicación es el método de cuantización, no un cambio de arquitectura. Las matrices de texto se redondean a 4, 5, 6 u 8 bits, con una escala y un sesgo en F16 por cada 64 pesos; el ancho de cada matriz queda registrado en `config.json`. Las matrices cuya pérdida de precisión por redondeo es mayor en proporción a su tamaño reciben 5, 6 u 8 bits en lugar de 4. La asignación de anchos se eligió con textos y conversaciones escritos para esta conversión; no hubo entrenamiento adicional. Los pesos de normalización mantienen sus valores BF16. El total de bytes de tensores es 20.347.176.960 (18,95 GiB). Para acelerar la inferencia se puede emparejar con el modelo borrador de Meta `Muse-Glimmer-1.5-30B-INT4-assistant` mediante decodificación especulativa en `quench serve`.

## Capacidades
- Generación de texto y conversación multirretorno en formato chat, declarada en el pipeline (`text-generation`, `conversational`).
- Ejecución en local sobre Apple silicon mediante Quench 0.4.0, con servidor compatible con la API de OpenAI en `http://127.0.0.1:8090/v1`.
- Decodificación especulativa opcional con el modelo borrador de Meta.
- Respuestas evaluadas con 299 preguntas de ciencias de ARC-Challenge (286 aciertos frente a 289 del original).
- Capacidades del modelo base (razonamiento, código, matemáticas, uso de herramientas) no están documentadas en esta ficha; no disponible.
- Capacidades de visión: los pesos existes en BF16 pero no se usan y no se han probado; no disponible.
- Idiomas: no disponible.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso
- Asistente de chat local en Mac: con `quench run` y el modelo borrador se obtienen 127,5 tokens/s y 461 ms hasta el primer token en un M5 Max de 48 GB, adecuado para conversación interactiva sin salir del portátil.
- Integración en aplicaciones compatibles con OpenAI: `quench serve` expone la API en la dirección de loopback y permite conectar un cliente local existente cambiando solo la URL base y el nombre del modelo.
- Privacidad de datos en escritorio: al ejecutarse en el propio Mac sin red, permite procesar documentación interna con las limitaciones de licencia de la política de uso de Meta.
- Prototipado de pipelines de generación de texto: útil para desarrolladores que quieran medir latencias y calidad con un 30B en 32-48 GB de memoria antes de llevar la carga a servidores.
- Evaluación de técnicas de cuantización: la publicación incluye receta (`quench_quant.json`), sumas SHA-256 y un informe reproducible que compara cuatro versiones, útil como referencia para investigar cuantización mixta.
- Experimentos de decodificación especulativa: el emparejamiento con `Muse-Glimmer-1.5-30B-INT4-assistant` permite estudiar el efecto de la especulación sobre tokens/s y longitud de contexto en memoria unificada.

## Benchmarks y rendimiento
Datos tomados de la sección Measurements: Quench 0.4.0 en un MacBook Pro con M5 Max y 48 GB, con modelo borrador, media de cinco prompts cortos. KL mide la distancia frente a las puntuaciones de siguiente token del original en un pasaje de 640 tokens; "Science" es el número de aciertos de 299 preguntas de ARC-Challenge (el original obtiene 289).

| Version | Texto y borrador en GPU (GiB) | Tokens/s | Primer token (ms) | KL | Science |
|---|---:|---:|---:|---:|---:|
| Qn4 (esta) | 17,34 | 127,5 | 461 | 0,0127 | 286 |
| Meta INT4 | 15,35 | 116,2 | 446 | 0,0406 | 283 |
| oQ4e | 17,54 | 109,4 | 493 | 0,0180 | 286 |
| GSQ-RCO IQ3_S | 13,33 | 79,4 | 567 | 0,0481 | 286 |

El propio autor advierte de que las muestras son pequeñas, que las diferencias en ciencia no permiten ordenar las versiones y que la velocidad varió según el prompt (Meta INT4 fue más rápido en uno de los cinco). Sin borrador, una ejecución de cada versión dio 29,4 tokens/s para esta versión y 33,0 para Meta INT4. No hay resultados publicados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

## Requisitos de hardware
- VRAM/memoria unificada: 17,34 GiB con texto y borrador cargados en GPU; 15,35 GiB para Meta INT4; 13,33 GiB para GSQ-RCO IQ3_S (referencia comparativa).
- Equipos: macOS 26.2 o posterior y Apple silicon; el autor estima que un Mac con 32 GB ejecuta modelo y borrador y que uno con 24 GB no ejecuta ninguno a la longitud de conversación por defecto.
- Medición real: MacBook Pro M5 Max de 48 GB.
- Despliegue: Quench (Homebrew `deestiz/tap/quench`), con `quench check`, `quench run` y `quench serve`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 461 ms hasta el primer token, 127,5 tokens/s con borrador y 29,4 tokens/s sin borrador en la configuración citada.
- Cabe en GPU de consumo fuera de Apple: no disponible.

## Comparativa con modelos similares

| Modelo | Memoria (GiB) | Tokens/s | KL | Science | Formato | Licencia |
|---|---:|---:|---:|---:|---|---|
| Muse-Glimmer-1.5-30B-Quench4 (Qn4) | 17,34 | 127,5 | 0,0127 | 286 | Safetensors (Quench) | Apache 2.0 |
| Meta INT4 | 15,35 | 116,2 | 0,0406 | 283 | no disponible | Apache 2.0 |
| oQ4e | 17,54 | 109,4 | 0,0180 | 286 | no disponible | no disponible |
| GSQ-RCO IQ3_S | 13,33 | 79,4 | 0,0481 | 286 | no disponible | no disponible |

Frente a las tres alternativas, Qn4 mejora el KL con un coste de memoria intermedio entre Meta INT4 y oQ4e, y es la versión más rápida con borrador; GSQ-RCO IQ3_S ocupa menos memoria pero es más lenta y algo más divergente. No hay modelos comparables fuera de esta familia descritos en la información disponible.

## Limitaciones y advertencias
- Las limitaciones de la ficha original de Meta se aplican a esta versión, y Meta no repitió sus pruebas de seguridad sobre los pesos cuantizados.
- La licencia es Apache 2.0 con la política de uso de Meta; revisar `USAGE_POLICY.md` antes de un uso comercial.
- La cuantización introduce divergencia respecto al original: KL de 0,0127 en una pasaje de 640 tokens, con 286/299 respuestas correctas de ciencias frente a 289 del original.
- El autor avisa de que las muestras de evaluación son pequeñas y que la diferencia en ciencia no permite ordenar versiones.
- Los pesos de visión están presentes pero no se usan; imágenes y vídeo no se han probado.
- El recuento de 30B parámetros no está verificado.
- No hay información sobre sesgos, idiomas, longitud de contexto o alucinación en la ficha.
- El despliegue depende exclusivamente de Quench en macOS 26.2+ sobre Apple silicon; para otros entornos no se ofrece soporte en la documentación.
- Con 24 GB de memoria no cabe a la longitud de conversación por defecto según la estimación del autor.
- El repositorio tenía 0 descargas y 1 like en el momento de la consulta: es una publicación reciente, sin validación comunitaria amplia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/DeeStiz/Muse-Glimmer-1.5-30B-Quench4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Modelo borrador: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Repositorio de Quench: https://github.com/DeeStiz/quench
- Documentación del servidor: https://github.com/DeeStiz/quench/blob/v0.4.0/docs/server.md
- Informe de experimentos: https://github.com/DeeStiz/quench/blob/v0.4.0/docs/experiments.md#glimmer-30b-quench4
- Guía del método Quench4: https://github.com/DeeStiz/quench/blob/v0.4.0/docs/quench4.md
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
