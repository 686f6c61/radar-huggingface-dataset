# nahcmon/Inkling-2-Mini-fast-exl3

## Resumen

Inkling-2-Mini-fast-exl3 es una cuantización EXL3 de 2,83 bits por peso (bpw) del modelo thinkingmachines/Inkling-2-Mini, publicada por el usuario nahcmon. El objetivo es claro: hacer que un modelo multimodal de arquitectura MoE con 5.073 millones de parámetros totales quepa en una GPU de consumo de 12 GB manteniendo una ventana de contexto de 64.000 tokens y la torre de visión activa. El resultado ocupa 9,45 GiB y alcanza un 94,84 % de coincidencia top-1 con la referencia Q8_0 del modelo original.

La relevancia de esta ficha está en el trabajo de cuantización en sí: el autor redistribuye los bits hacia las capas que el modelo recorre varias veces por token (las capas 6-17 se ejecutan tres veces, según la model card), sube los expertos de esas capas a 3 bits y ajusta cabeza, embeddings, MTP head y torre de visión a precisiones distintas. Además, la rama exllamav3-fast del motor convierte la cadena de mezcla de residuales en CUDA graphs, lo que eleva la decodificación de 67 a 100 tok/s en una RTX 3080 Ti.

Se distribuye bajo licencia Apache-2.0, igual que el modelo base, en formato EXL3 para ExLlamaV3 1.7.0 o superior. No es un modelo nuevo: es un artefacto de despliegue optimizado para inferencia local en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text), con capas núcleo repetidas 3 veces por token (capas 6-17) |
| Parametros totales | 5.073.354.064 (5,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 64.000 tokens (configurado en ExLlamaV3 con caché KV de 4 bits) |
| Tipos de cuantizacion | EXL3 a 2,83 bpw; receta por tensor: expertos de capas 6-17 a 3 bits, cabeza a 4 bits, embeddings a 6 bits, MTP head a 3 bits, torre de visión a 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato EXL3 (ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de Thinking Machines que procesa imagen y texto (pipeline image-text-to-text) y que, según la model card, ejecuta sus capas núcleo (6 a 17) tres veces por token, un patrón de bucle recurrente que multiplica por tres cualquier error de cuantización en esas capas. Esa observación guía toda la receta de cuantización: en lugar de repartir bits de forma uniforme, el autor parte de la asignación de una cuantización de 2,60 bpw y eleva los expertos de las capas 6-17 a 3 bits, lo que reduce la KLD de 0,0309 a 0,0240 a cambio de 0,7 GiB adicionales.

El proceso de conversión usó 96 filas de calibración de 2.048 tokens con las opciones `--post_ldlq_sv --fast_g_scale`, codebook `mul1` y escalas de salida en `auto`. Solo ese cambio de configuración del conversor, manteniendo la asignación de 2,60 bpw, ya daba KLD 0,0309 y un 93,95 % de top-1. La mejora de velocidad no proviene del modelo sino del motor: la rama exllamav3-fast reproduce como CUDA graphs con búferes estáticos la cadena de mezcla de residuales alrededor de cada bloque de atención (unas 530 lanzamientos de kernel pequeños por token), pasando de 67 a 100 tok/s sin alterar los ids de token greedy en cuatro prompts de prueba.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con razonamiento previo a la respuesta; el servidor de chat permite desactivarlo con `reasoning_effort: "none"`.
- Procesamiento de imágenes junto con texto (image-text-to-text) gracias a la torre de visión cuantizada a 6 bits.
- Razonamiento en contexto largo: la ventana de 64k tokens permite pegar documentos extensos; la model card reporta que un texto pegado de 7,7k tokens se responde en 2,9 s y una imagen en 0,9 s a través del servidor HTTP con streaming.
- Decodificación especulativa implícita vía MTP head (multi-token prediction), cuantizada a 3 bits.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo de razonamiento previo es compatible con flujos multi-paso.

## Casos de uso

- Asistente local con imágenes en GPU de 12 GB: el modelo cabe entero con la torre de visión y 64k de contexto, de modo que un desarrollador con una RTX 3080 Ti o 4070 Ti puede montar un asistente que describa capturas, diagramas o documentos escaneados sin depender de la nube.
- Análisis de documentos largos: con 64.000 tokens de ventana y un procesamiento de prompt de 2.662 a 2.808 tok/s, es viable ingerir contratos, informes o expedientes completos y hacer preguntas sobre ellos en una sola pasada.
- Servidor de chat interno con interfaz web: la rama exllamav3-fast incluye un servidor de chat con UI web, streaming e imágenes; sirve para desplegar un asistente de equipo en una única máquina con GPU de consumo.
- Prototipado de aplicaciones multimodales: la API de ExLlamaV3 (`Config`, `Model`, `Cache`, `Generator`) permite integrar el modelo en scripts Python propios con caché KV de 4 bits, útil para validar productos de visión-lenguaje antes de invertir en infraestructura mayor.
- Evaluación de cuantizaciones y motores de inferencia: con métricas publicadas de KLD, perplejidad y coincidencia top-1 frente a la referencia Q8_0, sirve como banco de pruebas para comparar EXL3, GGUF y otras rutas de cuantización en el mismo hardware.
- Generación asistida en estaciones de trabajo sin GPU de datacenter: al necesitar solo 10,34 GiB de VRAM en pico, encaja en equipos de desarrollo con una sola tarjeta consumer, lo que facilita tareas de resumen, extracción de datos de imágenes y redacción técnica en local.
- Investigación sobre razonamiento con contexto largo: el modo de razonamiento previo y la ventana de 64k permiten experimentar con cadenas de razonamiento sobre entradas extensas manteniendo la latencia en el rango de 88-100 tok/s.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en RTX 3080 Ti 12 GB, Ryzen 5 5600X, 32 GB de RAM, Windows 11, contexto de 64k y caché KV de 4 bits:

| Metrica | Esta cuantizacion (exllamav3-fast) | Cuantizacion publicada 2,60 bpw (stock 1.7.0) |
|---|---:|---:|
| Coincidencia top-1 con la referencia Q8 | 94,84 % | 93,52 % |
| KLD media / percentil 99 | 0,0240 / 0,255 | 0,0346 / 0,355 |
| Perplejidad (referencia 3,729) | 3,791 | 3,835 |
| Decodificacion, prompt corto | 100,6 tok/s | 67-72 tok/s |
| Decodificacion tras prompt de 6,4k / 28,8k tokens | 95,9 / 88,0 tok/s | no disponible |
| Procesamiento de prompt, 6,4k / 28,8k tokens | 2.662 / 2.808 tok/s | 2.580 / 2.772 tok/s |
| VRAM pico | 10,34 GiB | 9,61 GiB |
| Tamano | 9,45 GiB (10,2 GB) | 8,75 GiB |

La calidad se midió con 80 fragmentos de 512 tokens contra los logits del GGUF Q8_0 del modelo original, usando la matemática KLD de llama.cpp. La velocidad se midió en proceso, greedy y 256 tokens nuevos; a través del servidor de chat (HTTP con streaming) se obtienen 95-98 tok/s. Como referencia adicional, el GGUF de 9,2 GB del mismo autor para llama.cpp logra KLD 0,0391 y 93,10 % de top-1 a 82-84 tok/s con contexto de 128k.

## Requisitos de hardware

- VRAM estimada: 10,34 GiB en pico con 64k de contexto y caché KV de 4 bits; el peso en disco es de 9,45 GiB.
- GPU recomendadas: RTX 3080 Ti 12 GB (hardware de las pruebas), RTX 4070 Ti, RTX 4080, RTX 4090 y cualquier GPU con al menos 12 GB libres; en el segmento profesional, A100 y H100 sobran para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más. Con menos de 12 GB libres hay que reducir el contexto, ya que la caché KV es la única parte que se puede encoger.
- Ajuste necesario: la reserva por defecto de 0,5 GB de ExLlamaV3 rechaza la caché de 64k en 12 GB; hay que cargar con `reserve_per_device=[0.2]`.
- Opciones de despliegue: ExLlamaV3 1.7.0 o superior (stock) y la rama nahcmon/exllamav3-fast, que incluye servidor de chat con UI web e imágenes y scripts de arranque en PowerShell. No es compatible con llama.cpp, Ollama ni vLLM, que no leen el formato EXL3.
- Latencia y throughput: 100,6 tok/s en decodificación con prompt corto, 95,9 tok/s tras 6,4k tokens y 88,0 tok/s tras 28,8k; 2.662-2.808 tok/s de procesamiento de prompt; 95-98 tok/s vía servidor HTTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Calidad frente a Q8 | Licencia |
|---|---|---:|---|---|---|
| Inkling-2-Mini-fast-exl3 (este) | 5,07 mil M | 64k | EXL3 2,83 bpw / ExLlamaV3 | 94,84 % top-1, KLD 0,0240 | Apache-2.0 |
| Inkling-2-Mini, cuantizacion publicada 2,60 bpw | 5,07 mil M | 64k | EXL3 2,60 bpw / ExLlamaV3 | 93,52 % top-1, KLD 0,0346 | Apache-2.0 |
| Inkling-2-Mini-Uncensored-fast-GGUF | 5,07 mil M | 128k | GGUF 9,2 GB / llama.cpp | 93,10 % top-1, KLD 0,0391 | Apache-2.0 |
| Inkling-2-Mini-native-GGUF | 5,07 mil M | no disponible | GGUF sin doble cuantizacion / llama.cpp | 99 % top-1 | Apache-2.0 |

Las tres alternativas son del mismo autor y del mismo modelo base, por lo que la comparación mide rutas de cuantización, no modelos distintos. No se dispone de datos de benchmarks frente a modelos de otros desarrolladores.

## Limitaciones y advertencias

- Solo funciona con ExLlamaV3; no se puede cargar en llama.cpp, Ollama, vLLM ni TGI, lo que limita la portabilidad del despliegue.
- La cuantización introduce degradación medible: un 5,16 % de tokens top-1 no coinciden con la referencia Q8_0 y la perplejidad sube de 3,729 a 3,791.
- El repositorio tiene 3 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y sin validación independiente por parte de la comunidad.
- El rendimiento de 100 tok/s depende de la rama exllamav3-fast; con ExLlamaV3 stock se queda en 67-72 tok/s.
- En Windows hace falta definir `PYTORCH_CUDA_ALLOC_CONF=backend:cudaMallocAsync` antes de importar torch, y bajar la reserva de memoria a 0,2 para que quepa la caché de 64k en 12 GB.
- Con menos de 12 GB libres de VRAM hay que recortar el contexto; no se documenta el comportamiento con contextos más cortos.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación del modelo base en la documentación proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base es de Thinking Machines y conviene verificar sus términos si se redistribuye.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nahcmon/Inkling-2-Mini-fast-exl3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Rama del motor con servidor de chat: https://github.com/nahcmon/exllamav3-fast
- ExLlamaV3 (motor y formato EXL3): https://github.com/turboderp-org/exllamav3
- GGUF del mismo autor para llama.cpp: https://huggingface.co/nahcmon/Inkling-2-Mini-Uncensored-fast-GGUF
- GGUF sin doble cuantización: https://huggingface.co/nahcmon/Inkling-2-Mini-native-GGUF
