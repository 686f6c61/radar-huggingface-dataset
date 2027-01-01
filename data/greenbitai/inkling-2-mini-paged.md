# GreenBitAI/Inkling-2-Mini-paged

## Resumen

Inkling-2-Mini-paged es una redistribución cuantizada del modelo base `thinkingmachines/Inkling-2-Mini`, un mixture-of-experts con bucle (looped MoE) de 26.400 millones de parámetros totales y 3.400 millones activos, publicado por GreenBitAI. El paquete reorganiza los pesos para ejecutarse en `gbx_lm`, un binario único firmado y notarizado para macOS (Apple Silicon, 16 GB de memoria o más) y para NVIDIA DGX Spark (GB10, 128 GB), sin necesidad de instalar Python ni dependencias.

La diferencia respecto al checkpoint oficial no está en los expertos enrutados, que se conservan tal como los publicó Thinking Machines en NVFP4 y MXFP8 sin recuantizar, sino en el tronco: atención, embeddings y cabeza de salida pasan de 16 bits a 8 bits, reduciendo esa parte de 3,00 GiB a 1,63 GiB. Según los autores, la predicción del siguiente token coincide con la del modelo oficial alrededor del 98 % de las veces y la desviación medida es 1,24 veces la variación que el propio modelo oficial exhibe al cambiar el tamaño de los bloques de procesamiento.

El repositorio suma 17,43 GiB repartidos en cuatro ficheros, incluye la torre de visión publicada sin modificaciones (se carga solo al recibir la primera imagen) y añade una cabeza de borrador (draft head) para decodificación especulativa. Su relevancia actual reside en que hace ejecutable un MoE multimodal de 26,4B en equipos de 16-36 GB mediante paginación de expertos, un patrón cada vez más habitual para llevar modelos grandes a hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts con bucle (looped MoE, tag `inkling2_loop`); tronco transformer con torre de visión |
| Parametros totales | 26,4B (cifra de la model card; el recuento del Hub no está verificado) |
| Parametros activos | 3,4B |
| Longitud de contexto | Hasta 38.800 tokens de prompt en Mac de 36 GB o más con el modelo completo en memoria |
| Tipos de cuantizacion | Tronco (atención, embeddings, cabeza de salida) en 8 bits; expertos enrutados en NVFP4 y MXFP8 tal como se publicaron; torre de visión y cabeza de borrador sin recuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedores propios de `gbx_lm`: `model.safetensors` (1,63 GiB, tronco 8 bits), `experts.bin` (14,60 GiB), `mtp.safetensors` (0,59 GiB, draft head), `visual.safetensors` (0,59 GiB); no es un formato legible por `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts con bucle: el tronco repite bloques y solo una fracción pequeña de los 26,4B parámetros se activa por token (3,4B), lo que reduce el coste de cómputo sin bajar del tamaño de un modelo grande. Incluye una torre de visión y una cabeza MTP (multi-token prediction) que GreenBitAI expone como cabeza de borrador para decodificación especulativa; en el paquete, esa cabeza se carga de forma opcional y supone unos 1,7 GiB adicionales de pico en memoria (24,5 GiB con ella frente a 22,8 GiB sin ella en un Mac de 36 GB o más).

El único cambio de precisión introducido por GreenBitAI afecta al tronco que lee cada token: se pasa de 16 a 8 bits. Los expertos enrutados se mantienen en los formatos NVFP4 y MXFP8 originales, sin recuantizar. La validación publicada compara la deriva de predicciones de esta build frente a la del modelo oficial en 14 textos (3.421 posiciones de token), usando como línea base la variación del propio modelo oficial al cambiar el tamaño de los bloques de procesamiento: 1,24 veces en esta build frente a 1,66 veces en una receta alternativa de tronco 8 bits con expertos 4 bits en las últimas cuatro capas. No se dispone de datos sobre el dataset de entrenamiento, el número de tokens ni si el modelo base recibió RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato multi-turno, con API compatible con OpenAI servida en el puerto 11688.
- Entrada de imágenes (pipeline `image-text-to-text`): acepta partes `image_url` con imágenes en base64 dentro de un `data:` URL; el servidor no descarga imágenes de la web.
- Decodificación especulativa mediante la cabeza MTP incluida, que procesa también los turnos con imagen.
- Paginación de expertos: el modelo decide al cargar si retiene todo en memoria o pagina expertos según la RAM disponible, sin configuración manual; la variable `GBX_PAGING=off` fuerza residencia completa.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no declara idiomas.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Asistente local de escritorio en Mac: con 16 GB o más, `gbx_lm` decide automáticamente si mantiene el modelo completo o pagina expertos, lo que permite servir un MoE de 26,4B con API compatible con OpenAI sin instalar Python ni infraestructura de servidor.
- Atención al cliente multi-turno con contexto largo: en Mac de 36 GB o más con el modelo completo en memoria (24,5 GiB de pico con draft head) se admiten prompts de hasta 38.800 tokens, suficiente para historiales extensos y documentación adjunta.
- Análisis de documentos con imágenes: la torre de visión carga solo al llegar la primera imagen (0,6 GiB extra), de modo que sesiones solo de texto no pagan ese coste y las tareas de OCR descriptivo o descripción de capturas quedan acotadas en memoria.
- Generación de código asistida con autocompletado acelerado: la cabeza de borrador MTP activa decodificación especulativa, útil en entornos interactivos donde la latencia por token es más importante que el throughput agregado.
- Despliegue en hardware compacto sobre NVIDIA DGX Spark (GB10, 128 GB): el modelo se mantiene íntegro en memoria; el binario de `gbx_lm` para linux-arm64 incluye las librerías CUDA necesarias (requiere driver con soporte CUDA 13) y no precisa CUDA toolkit.
- Procesamiento por lotes por la noche en máquina de desarrollo: la API compatible con OpenAI y el modo `gbx_lm generate` permiten lanzar tareas de resumen o clasificación sobre imágenes y texto desde scripts existentes sin adaptar clientes.
- Evaluación de cuantizaciones en investigación: el paquete conserva los expertos originales en NVFP4/MXFP8 y solo comprime el tronco, lo que permite comparar derivas de predicción frente al checkpoint oficial en un hardware acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una métrica de fidelidad frente al checkpoint oficial: coincidencia del siguiente token de aproximadamente el 98 % y una deriva de 1,24 veces la variación de referencia del modelo oficial (1,66 veces para la receta alternativa con expertos 4 bits en las últimas cuatro capas), medida sobre 14 textos y 3.421 posiciones de token.

## Requisitos de hardware

- VRAM/RAM: el modelo mantiene hasta 24,5 GiB en pico con la cabeza de borrador activa (22,8 GiB sin ella) en Mac de 36 GB o más; el repositorio ocupa 17,43 GiB en disco. La torre de visión añade 0,6 GiB cuando llega una imagen.
- Mac: macOS 15.0 o posterior sobre Apple Silicon (arm64, sin build para Intel), 16 GB de memoria como mínimo. De 16 a 32 GB el modelo se ejecuta paginando expertos, con menor velocidad y la misma calidad declarada.
- NVIDIA: DGX Spark (GB10) con arm64, glibc 2.39 o posterior (DGX OS / Ubuntu 24.04) y driver con soporte CUDA 13; dispone de 128 GB y mantiene el modelo completo en memoria. Otras máquinas Linux no están soportadas todavía.
- GPUs de consumo tipo RTX 4090: no disponibles; no se menciona soporte para GPU NVIDIA de escritorio, ni para A100/H100.
- Opciones de despliegue: `gbx_lm` (v0.8.7 o posterior), binario único firmado y notarizado en macOS para darwin-arm64 y linux-arm64; no hay `pip install` ni formato compatible con `mlx-lm`, vLLM, llama.cpp, Ollama o TGI.
- API: servidor compatible con OpenAI en el puerto 11688, accesible desde la red local por defecto (`--host 127.0.0.1` lo restringe); también hay CLI `gbx_lm generate` con `--images`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-paged (GreenBitAI) | 26,4B totales / 3,4B activos | Hasta 38.800 tokens de prompt en Mac de 36 GB+ | ~98 % de coincidencia de siguiente token frente al checkpoint oficial; deriva 1,24x la referencia | Apache-2.0 | Contenedores `gbx_lm`; Mac Apple Silicon y DGX Spark |
| Inkling-2-Mini (Thinking Machines, checkpoint oficial) | 26,4B totales / 3,4B activos | No disponible en la información proporcionada | Referencia de calidad frente a la que se mide la build paginada | No disponible (base del modelo Apache-2.0) | Checkpoint oficial; necesita más memoria que la build 8-bit, según la model card |
| Conversión de omlx de Inkling-2-Mini (tronco 8 bits + expertos 4 bits en las últimas 4 capas) | 26,4B totales / 3,4B activos | No disponible | Deriva 1,66x la referencia; ~98 % de coincidencia de siguiente token | No disponible | No disponible en la información proporcionada |

No se dispone de datos sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Formato propietario: los contenedores no son legibles por `mlx-lm` ni por los motores habituales (vLLM, llama.cpp, Ollama, TGI); la única vía de ejecución documentada es el binario `gbx_lm` (v0.8.7+).
- Plataformas restringidas: solo Apple Silicon con macOS 15.0+ y NVIDIA DGX Spark; no hay build para Intel ni soporte para otras máquinas Linux.
- Con 16-32 GB de RAM en Mac el modelo funciona paginando expertos, con menor velocidad y la misma calidad declarada: no es adecuado para cargas de alta concurrencia en esos equipos.
- La cuantización del tronco a 8 bits introduce una deriva medible (1,24 veces la referencia) y un 2 % aproximadamente de discrepancias en el siguiente token frente al checkpoint oficial; en tareas sensibles conviene validar contra el modelo base.
- Las imágenes deben enviarse en línea como base64: el servidor no descarga URLs externas.
- La API escucha por defecto en todas las interfaces de red (puerto 11688); en entornos compartidos debe restringirse con `--host 127.0.0.1`.
- Idiomas no declarados: no hay garantía documentada de cobertura multilingüe.
- No se publican benchmarks estándar (MMLU, HumanEval, GSM8K u otros), por lo que la evaluación de calidad debe realizarse por cuenta propia.
- El recuento de parámetros del Hub no está verificado y los tamaños de pesos y requisitos de VRAM de esta ficha se toman de la model card, no de una inspección independiente.
- Riesgo de alucinación, sesgos y uso comercial: la licencia Apache-2.0 permite uso comercial, pero no se documentan sesgos conocidos ni evaluaciones de seguridad en la información proporcionada.
- El modelo base es una redistribución de terceros: los expertos y la torre de visión provienen de Thinking Machines y la build depende de que ese checkpoint siga disponible en el Hub.

## Enlaces

- Hugging Face: https://huggingface.co/GreenBitAI/Inkling-2-Mini-paged
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio y descargas de `gbx_lm`: https://github.com/GreenBitAI/gbx-lm/releases/latest
