# ashyface/Qwen4-35B-A3B-Unbound-HT5

## Resumen
Qwen4-35B-A3B-Unbound-HT5 es una cuantizacion nativa en formato Halogen HGN (perfil HT5, 5 bits) del modelo nokeepai/Qwen4-35B-A3B-Unbound, un transformer de mezcla de expertos (MoE) multimodal de 35.000 millones de parametros totales y 3.000 millones activos. Lo publica el usuario ashyface y esta pensado para inferencia en AMD Strix Halo (gfx1151) mediante el servidor Halogen (version 0.24.0 o superior). No es un repack del checkpoint HT5 estandar de peonist-ai: se convirtio directamente desde los pesos BF16 de Unbound.

El modelo conserva la arquitectura MoE del original, la cabeza nativa de decodificacion especulativa (MTP) y la torre de vision, y se distribuye como cuatro ficheros HGN que suman unos 45,3 GB (42,2 GiB) en disco: pesos principales mas cabeza MTP (23,4 GB), tabla de busqueda FP8G (20,5 GB), torre de vision en BF16 (893 MB) y un drafter MTP opcional (510 MB). Es relevante porque demuestra un flujo de cuantizacion de 5 bits con precision mixta orientado a GPUs integradas de AMD, pero con un alcance experimental muy acotado: apenas hay pruebas funcionales minimas y los beneficios de calidad no estan evaluados publicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal, derivado de Qwen4-35B-A3B (Unbound) |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | No especificada por el autor; el ejemplo de servicio usa 4.096 posiciones solo como prueba de humo |
| Tipos de cuantizacion | Perfil HT5 (5 bits); precision mixta: K/V e indexer en Q8S32, otros tensores en Q4C-P o Q8G64, embeddings en BF16, 311 tensores HT5 pk16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Halogen HGN (no GGUF ni safetensors) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: 35.000 millones de parametros totales con 3.000 millones activos por token, soporte multimodal image-text-to-text mediante torre de vision y una cabeza MTP nativa para decodificacion especulativa. Incluye tambien un drafter MTP externo opcional procedente del paquete HT5 de peonist-ai, que no fue entrenado ni recuantizado sobre Unbound.

La cuantizacion se realizo con el repositorio Sarpar12/bf16-to-hgn (rama ht5-quant), perfil ht5, codificadores CUDA HT y Q4C-P, haz HT de 128 y semilla 0. El checkpoint principal contiene 1.627 entradas, con K/V e indexer en Q8S32, otros tensores en Q4C-P o Q8G64 y el embedding de tokens en BF16; la tabla FP8G de n-gramas se lee mediante la cache del sistema de archivos. No se han publicado detalle del dataset de entrenamiento, tokens vistos ni fases de alineacion (RLHF/DPO) del modelo Unbound en la informacion disponible.

## Capacidades
- Generacion de texto y razonamiento multi-turno, con soporte de modo thinking controlable mediante el parametro enable_thinking de la API.
- Capacidad de codigo y matematicas heredada de la familia Qwen4, aunque no hay evaluaciones publicadas en esta ficha.
- Procesamiento multimodal image-text-to-text gracias a la torre de vision empaquetada como fichero HGN separado (opcional para servicio solo texto).
- Decodificacion especulativa via cabeza MTP nativa o via drafter MTP externo opcional.
- Funcionamiento con API compatible con OpenAI en Halogen Flash Server, con endpoint chat/completions.
- Soporte de tool calling y agentes: no disponible de forma explicita en la informacion proporcionada.
- Idiomas soportados: no disponibles.

## Casos de uso
- Servicio local multimodal en AMD Strix Halo: desplegar el modelo en equipos con GPU integrada gfx1151 usando Halogen para consultas de imagen y texto sin depender de GPU dedicada NVIDIA.
- Prototipado de asistentes conversacionales en local: por su tamano activo de 3B por token, un asistente multi-turno puede ejecutarse con latencia razonable en Strix Halo, aunque no se han publicado metricas.
- Vision para automatizacion en el borde: analizar capturas o imagenes sinteticas (el autor verifico identificacion de una imagen roja) en entornos sin acceso a la nube.
- Investigacion en cuantizacion HGN: usar el checkpoint como referencia reproducible para comparar el perfil HT5 con el modelo original en BF16, apoyandose en el manifiesto de conversion y los checksums SHA-256.
- Evaluacion de decodificacion especulativa: comparar el rendimiento de la cabeza MTP nativa frente al drafter MTP externo de peonist-ai en el mismo entorno Halogen.
- Base para pipelines de IA generativa que requieran licencia Apache 2.0 sin restricciones comerciales, siempre que se acepte el formato HGN y el requisito de Halogen 0.24.0 o superior.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los tests realizados por el autor son pruebas de humo funcionales: respuesta correcta a 6x7 (42) y deteccion de una imagen roja sintetica. No se han medido calidad, throughput, seguridad ni contexto largo.

## Requisitos de hardware
- Almacenamiento: aproximadamente 45,3 GB (42,2 GiB) para el bundle completo de cuatro ficheros HGN.
- GPU objetivo: AMD Strix Halo (gfx1151) con Halogen Flash Server 0.24.2 o superior; no hay soporte indicado para CUDA en este formato.
- VRAM: no especificada; el bundle de 45 GB implica presupuestos de memoria unificada acordes con ese tamano, pero el autor no publica cifras de VRAM consumida.
- Cabe en GPU de consumo? No hay datos para NVIDIA ni AMD dedicada; el formato HGN no carga en Transformers, llama.cpp ni vLLM.
- Opciones de despliegue: Halogen Flash Server en contenedor (Podman sin root) con acceso a /dev/kfd y /dev/dri; se descarta vLLM, llama.cpp y TGI por incompatibilidad del formato.
- Latencia y throughput: no disponibles; el ejemplo usa contexto de 4.096 posiciones solo para prueba de humo.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-HT5 (este) | 35B totales / 3B activos | HGN HT5 (5 bits) | No especificada | Apache 2.0 | Hugging Face, Halogen 0.24.0+ |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B totales / 3B activos | BF16 | No disponible | Apache 2.0 | Hugging Face |
| peonist-ai/halogen-qwen4-35b-a3b-ht5 | 35B totales / 3B activos | HGN HT5 | No disponible | No especificada en la informacion | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | Safetensors (BF16) | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Formato restrictivo: solo carga en Halogen 0.24.0 o superior; no funciona en Transformers, llama.cpp, vLLM ni herramientas estandar.
- Modelo Unbound intencionalmente menos propenso a rechazos: el autor advierte explicitamente de no confiar en los rechazos del modelo como frontera de seguridad y recomienda moderacion independiente, permisos de herramientas y confirmaciones.
- Cero evaluaciones de calidad publicadas: solo hay smoke tests funcionales; las cifras del HT5 estandar de Qwen4 no son extrapolables a esta conversion.
- Drafter opcional no entrenado sobre Unbound: el MTP externo proviene del paquete de peonist-ai y no fue reentrenado ni recuantizado para esta variante.
- Contexto: el autor no ha evaluado el limite real de contexto; el valor de 4.096 del ejemplo es solo para pruebas de humo.
- Idiomas soportados y sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion y comportamiento en produccion: no medido; el checkpoint se publica con 0 descargas y 0 likes en el momento de la ficha.
- Restricciones de licencia: Apache 2.0, sin restricciones comerciales identificadas; el drafter opcional se distribuye con su licencia upstream (LICENSE.peonist-ai) y el resto bajo NOTICE incluido.

## Enlaces
- Hugging Face: https://huggingface.co/ashyface/Qwen4-35B-A3B-Unbound-HT5
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete HT5 de peonist-ai: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht5
- Halogen Flash Server: https://github.com/peonist-ai/halogen-flash-server
- Script de cuantizacion bf16-to-hgn (ht5-quant): https://github.com/Sarpar12/bf16-to-hgn/tree/ht5-quant
- Especificacion tecnica HT5: https://github.com/Sarpar12/bf16-to-hgn/blob/ht5-quant/HT5.md
- hgn-spec: https://github.com/jtsylve/hgn-spec
