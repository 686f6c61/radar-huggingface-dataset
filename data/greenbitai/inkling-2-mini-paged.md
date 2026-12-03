# GreenBitAI/Inkling-2-Mini-paged

## Resumen

Inkling-2-Mini-paged es una distribución cuantizada y empaquetada del modelo thinkingmachines/Inkling-2-Mini, un mixture-of-experts con arquitectura "looped" (26.400 millones de parámetros totales, 3.400 millones activos) desarrollado por Thinking Machines. GreenBitAI publica esta variante optimizada para ejecutarse en Apple Silicon (Mac) y en NVIDIA DGX Spark mediante `gbx_lm`, un binario firmado que sirve una API compatible con OpenAI. La innovación principal es el paginado de expertos desde disco: el modelo puede funcionar en máquinas con tan solo 8 GB de memoria, leyendo los expertos enrutados a demanda en lugar de mantenerlos residentes.

El empaquetado conserva los expertos enrutados en su forma original NVFP4 y MXFP8 (sin recuantizar), mientras que el tronco (atención, embeddings y cabeza de salida) se reduce a 8 bits, pasando de 3,00 a 1,63 GiB. Incluye además la cabeza de borrador (draft head) de Thinking Machines para decodificación especulativa y la torre de visión original, lo que habilita entrada image-text-to-text. El repositorio ocupa 18,7 GB en total, repartidos en cuatro ficheros: tronco de 8 bits, expertos, cabeza de borrador y torre visual.

La relevancia actual reside en que permite ejecutar un MoE de 26B en hardware de consumo y en estaciones compactas como el DGX Spark, con prompts de hasta 38.800 tokens cuando el modelo cabe entero en memoria (64 GB o más). Es una opción práctica para desarrollo local, prototipado de agentes multimodales y despliegue en entornos sin GPUs de centro de datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts "looped" (inkling2_loop), transformer con expertos enrutados y torre de visión |
| Parámetros totales | 26.400 millones (según model card); 479.096.832 en el fichero safetensors del tronco |
| Parámetros activos | 3.400 millones |
| Longitud de contexto | Hasta 38.800 tokens de prompt cuando el modelo se mantiene entero en memoria (64 GB o más) |
| Tipos de cuantización | Expertos enrutados en NVFP4 y MXFP8 (originales, sin recuantizar); tronco en 8 bits; cabeza de borrador y torre visual sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tronco, cabeza de borrador, torre visual) y `experts.bin` (expertos); no compatible con `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts con diseño "looped", en el que los expertos enrutados se aplican de forma iterativa a lo largo del cómputo. De los 26.400 millones de parámetros totales, solo 3.400 millones se activan por token, lo que reduce el coste computacional por inferencia. La distribución de GreenBitAI mantiene los expertos enrutados exactamente como los publicó Thinking Machines, en NVFP4 y MXFP8, y solo recuantiza el tronco (atención, embeddings y cabeza de salida) a 8 bits, que es la parte que todo token lee.

El empaquetado incluye la cabeza de borrador (draft head) de Thinking Machines para decodificación especulativa, lo que acelera la generación al proponer tokens que el modelo principal verifica. La torre de visión se carga de forma diferida con la primera imagen, de modo que las sesiones solo de texto no pagan su coste. Según la model card, la verificación de calidad comparó las predicciones del build de 8 bits con las del modelo oficial sobre 14 textos (3.421 posiciones de token): el build se desvía 1,24 veces lo que el propio modelo oficial se desvía de sí mismo al procesar el mismo texto en fragmentos de distinto tamaño, y coincide con el token siguiente del oficial aproximadamente el 98% de las veces. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 38.800 tokens de prompt en configuraciones de 64 GB o más).
- Razonamiento y respuesta a instrucciones, heredados del modelo base.
- Entrada multimodal image-text-to-text: acepta imágenes como URLs http(s) o data URLs base64 en el formato OpenAI `image_url`.
- Decodificación especulativa mediante la cabeza de borrador incluida, que acelera la generación.
- Servicio de API compatible con OpenAI (`/v1/chat/completions`) en el puerto 11688 por defecto.
- Paginado de expertos desde disco, que permite ejecución en máquinas con memoria limitada (desde 8 GB).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Desarrollo local en Mac: un desarrollador con un Mac de 32 GB puede ejecutar el modelo con expertos paginados dentro de unos 16 GiB y probar flujos conversacionales multimodales sin depender de la nube, usando la API compatible con OpenAI que sirve `gbx_lm`.
- Prototipado de asistentes con visión: gracias a la torre de visión y al soporte de `image_url`, se pueden construir prototipos que respondan preguntas sobre imágenes ("¿qué hay en esta foto?") enviando la imagen como URL o base64 en la misma llamada de chat.
- Despliegue en estaciones compactas: en un NVIDIA DGX Spark (128 GB) el modelo se mantiene entero en memoria, lo que permite servir una API local para equipos de investigación sin GPUs de centro de datos.
- Procesamiento de documentos largos: con prompts de hasta 38.800 tokens en máquinas de 64 GB o más, es adecuado para resumir o analizar documentos extensos en una sola pasada.
- Evaluación de modelos MoE en hardware de consumo: investigadores pueden comparar el comportamiento del modelo oficial frente a este build de 8 bits, ya que la model card documenta la desviación medida (1,24 veces la variación intrínseca del oficial, ~98% de coincidencia en el token siguiente).
- Generación acelerada con decodificación especulativa: la cabeza de borrador incluida permite experimentar con decodificación especulativa en local para medir su impacto en latencia sobre el modelo base.
- Sesiones solo de texto en máquinas de 8 GB: el paginado con un plan de aproximadamente 4 GiB y una conversación en caché permite usar el modelo en un Mac de 8 GB para tareas conversacionales ligeras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una comparación de fidelidad del build de 8 bits frente al modelo oficial: desviación de 1,24 veces la variación intrínseca del oficial y ~98% de coincidencia en el token siguiente, frente a 1,66 veces de un build alternativo con expertos en 4 bits en las últimas cuatro capas.

## Requisitos de hardware

- Mac: macOS 15.0 o posterior, chip Apple Silicon (arm64); no hay build para Intel. Memoria mínima de 8 GB.
- Memoria en Mac según configuración: 64 GB o más mantiene el modelo entero (24,5 GiB en pico con cabeza de borrador, 22,8 GiB sin ella; la torre de visión añade 0,6 GiB al llegar una imagen); 32 GB pagina expertos dentro de unos 16 GiB; 16 GB pagina dentro de unos 8 GiB; 8 GB usa un plan propio de unos 4 GiB con una conversación en caché.
- Linux: exclusivamente NVIDIA DGX Spark (GB10), arm64, glibc 2.39 o posterior (DGX OS / Ubuntu 24.04), driver NVIDIA con soporte CUDA 13. No se soportan otras máquinas Linux. En DGX Spark (128 GB) el modelo se mantiene entero.
- Despliegue: mediante el binario `gbx_lm` (v0.8.7 o posterior), que sirve una API compatible con OpenAI en el puerto 11688. No requiere `pip install` ni Python. La variable `GBX_PAGING=off` fuerza a mantener los expertos en memoria.
- Formatos no soportados: los contenedores no son legibles por `mlx-lm`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-paged (GreenBitAI) | 26,4B / 3,4B | Hasta 38.800 tokens de prompt (64 GB+) | Apache 2.0 | Hugging Face, ejecución con `gbx_lm` en Mac y DGX Spark |
| thinkingmachines/Inkling-2-Mini (oficial) | 26,4B / 3,4B | no disponible | no disponible | Hugging Face |
| Build alternativo con expertos 4-bit en últimas 4 capas (receta de omlx) | 26,4B / 3,4B | no disponible | no disponible | Mencionado en la model card |

No se dispone en la información proporcionada de datos de rendimiento (benchmarks) ni de contexto de los modelos comparados, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El build está pensado exclusivamente para `gbx_lm`; no es compatible con `mlx-lm` ni con los runners habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita su integración en pipelines existentes.
- En Linux solo se soporta NVIDIA DGX Spark (GB10); otras máquinas Linux no están soportadas todavía.
- El paginado de expertos desde disco introduce dependencia del almacenamiento: en máquinas con poca memoria, el rendimiento depende de la velocidad del disco al leer expertos bajo demanda.
- La cuantización a 8 bits del tronco introduce una desviación medible frente al modelo oficial (1,24 veces la variación intrínseca del oficial, ~98% de coincidencia en el token siguiente), lo que puede afectar a tareas sensibles a la fidelidad exacta.
- No se documentan en la información disponible los sesgos conocidos, el riesgo de alucinación específico ni las capacidades multilingües del modelo.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base (thinkingmachines/Inkling-2-Mini) mantenga condiciones compatibles; la información disponible no detalla la licencia del modelo base.
- El repositorio tiene pocas descargas (80) y ningún "like", lo que sugiere una adopción temprana y poca validación comunitaria.
- El modelo requiere macOS 15.0 o posterior en Mac y un driver NVIDIA con CUDA 13 en DGX Spark; versiones anteriores no son compatibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GreenBitAI/Inkling-2-Mini-paged
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de `gbx_lm` (binarios): https://github.com/GreenBitAI/gbx-lm/releases/latest
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
