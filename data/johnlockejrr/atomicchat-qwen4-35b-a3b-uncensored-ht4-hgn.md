# johnlockejrr/AtomicChat-Qwen4-35B-A3B-Uncensored-ht4-HGN

## Resumen

AtomicChat-Qwen4-35B-A3B-Uncensored-ht4-HGN es un pack de pesos en formato nativo Halogen `.hgn` derivado de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen 4. Lo publica el usuario johnlockejrr como conversión del release BF16 1.8 de AtomicChat, que a su vez parte del checkpoint multimodal Qwen/Qwen4-35B-A3B con un adaptador de refinamiento fusionado a escala 1.8. El resultado es una variante "uncensored" del modelo base, es decir, con el ajuste de alineación relajado por el adaptador de AtomicChat.

La relevancia de este repositorio no está en el modelo en sí, sino en el formato y el objetivo de despliegue: pesos cuantizados a 4 bits por peso mediante codificación trellis de Halogen (perfil HT4, codebook `pk16`, id 3), empaquetados para ejecutarse exclusivamente en el motor halogen-flash-server sobre hardware AMD Strix Halo (iGPU `gfx1151`, ROCm). No es un modelo que se pueda cargar en Transformers, vLLM o llama.cpp: el formato `.hgn` es propietario y el motor que lo interpreta es de código cerrado.

El pack incluye el checkpoint principal (18,4 GB), una tabla de consulta n-gram para la capa 1 de PLE (20,5 GB), una cabeza de borrador para decodificación especulativa (510 MB) y una torre de visión opcional (893 MB), además del tokenizador y los manifiestos de conversión. La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal con torre de visión opcional |
| Parametros totales | 35B (denominación del modelo; no se detalla el desglose exacto en la información disponible) |
| Parametros activos | A3B (aproximadamente 3B activos por token, según la nomenclatura del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HT4: 4 bits por peso con codificación trellis, codebook `pk16` (id 3); tronco y expertos enrutados cuantizados |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (términos del modelo base; verificar antes de uso comercial) |
| Formato de pesos | Halogen `.hgn` (no compatible con safetensors, GGUF ni otros formatos estándar) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos con aproximadamente 35B parámetros totales y unos 3B activos por token, en su variante multimodal (incluye torre de visión). Sobre ese checkpoint, AtomicChat aplicó un adaptador de refinamiento fusionado a escala 1.8 en BF16, generando el release "Uncensored" que sirve de origen a esta conversión. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovación técnica de este repositorio es la cuantización: el conversor `bf16-to-hgn` 0.1.0 (ejecutado en CUDA) aplica la política `bf16-hgn-ht4-pk16-rtn-nf4-signed-rms-trellis-v1`, que combina cuantización round-to-nearest con NormalFloat4, normalización RMS con signo y codificación trellis de 4 bits. El pack incluye además una tabla n-gram leída a través de la caché de ficheros (no residente en memoria completa) y una cabeza de borrador v2 para decodificación especulativa, donde la cabeza propone tokens y el modelo principal los verifica.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de gran tamaño con activación dispersa (3B activos).
- Procesamiento de imágenes mediante la torre de visión opcional (`qwen4-35b-a3b-vision.hgn`, requiere halogen 0.22.2 o superior).
- Decodificación especulativa con la cabeza de borrador v2 (requiere halogen 0.22.4 o superior).
- API compatible con OpenAI servida por halogen-flash-server en el puerto 8731.
- Variante "uncensored": el adaptador de AtomicChat relaja el rechazo de contenido, lo que amplía el rango de respuestas pero elimina las salvaguardas del modelo alineado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en hardware AMD Strix Halo: el pack está diseñado específicamente para iGPU `gfx1151` con ROCm, de modo que un equipo con Ryzen AI puede servir un MoE de 35B en 18,4 GB de pesos principales, algo inviable con el checkpoint BF16 completo (unos 113,65 GB en 33 shards).
- Experimentación con cuantización trellis de 4 bits: investigadores pueden comparar la calidad del perfil HT4/`pk16` frente al BF16 de origen en tareas de generación y razonamiento, usando el manifiesto de conversión para reproducir el pipeline.
- Inferencia multimodal local: con la torre de visión activada (`HALOGEN_VISION_TOWER=1`), el modelo puede procesar imágenes junto a texto en un entorno de escritorio sin depender de la nube.
- Servicio de API compatible con OpenAI en red local: el contenedor expone `:8731`, lo que permite conectar clientes existentes (SDKs de OpenAI, interfaces de chat) a un backend local sin cambiar el código de integración.
- Evaluación de decodificación especulativa: la cabeza de borrador v2 permite medir la ganancia de throughput de la propuesta-verificación en este layout HT4 concreto frente a decodificación autoregresiva estándar.
- Estudio de modelos sin alineación: la variante "uncensored" sirve para analizar el comportamiento de un MoE grande cuando se relajan las salvaguardas, siempre en entornos controlados y con revisión humana de las salidas.
- Pruebas de portabilidad de formato: útil para equipos que evalúan si el ecosistema Halogen encaja en su infraestructura frente a alternativas como llama.cpp o vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las mediciones BF16 de AtomicChat y a la referencia de throughput de peonist-ai/halogen-qwen4-35b-a3b-ht4, pero aclara explícitamente que este repositorio es una recuantización y no una remedición de esos benchmarks.

## Requisitos de hardware

- VRAM/espacio: el checkpoint principal ocupa 18,4 GB; la tabla n-gram 20,5 GB (leída por caché de ficheros, no residente completa); el drafter 510 MB; la torre de visión 893 MB. El repo completo son 40,3 GB.
- Hardware objetivo: AMD Strix Halo con iGPU `gfx1151` y ROCm; no hay soporte documentado para GPU NVIDIA o para GPUs de escritorio convencionales.
- GPU de consumo: el diseño apunta a iGPU integradas de la plataforma Ryzen AI, no a tarjetas discretas tipo RTX 4090; no se documenta compatibilidad con ellas.
- Despliegue: exclusivamente mediante halogen-flash-server 0.22.0 o superior (0.22.4 para el drafter v2, 0.22.2 para visión), en contenedor Podman o Docker con acceso a `/dev/kfd` y `/dev/dri`.
- Latencia y throughput: no disponibles en la información proporcionada; se remite a la referencia de peonist-ai para el layout HT4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtomicChat-Qwen4-35B-A3B-Uncensored-ht4-HGN | 35B totales / ~3B activos | no disponible | Halogen `.hgn` | Apache-2.0 | Solo en halogen-flash-server sobre Strix Halo |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (bf16) | 35B totales / ~3B activos | no disponible | BF16 (33 shards, ~113,65 GB) | Apache-2.0 | Requiere hardware con capacidad para BF16 |
| peonist-ai/halogen-qwen4-35b-a3b-ht4 | 35B totales / ~3B activos | no disponible | Halogen `.hgn` (HT4 stock) | Apache-2.0 | halogen-flash-server sobre Strix Halo |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | safetensors (formato estándar) | Apache-2.0 | Ecosistema estándar (Transformers, vLLM, etc.) |

## Limitaciones y advertencias

- Formato propietario: los pesos `.hgn` no cargan en Transformers, vLLM, llama.cpp ni herramientas equivalentes; el único motor compatible es halogen-flash-server, de código cerrado.
- Dependencia de hardware: está atado a AMD Strix Halo (`gfx1151`) y ROCm; no hay soporte documentado para otras GPU.
- Variante "uncensored": el adaptador de AtomicChat reduce el rechazo de contenido, por lo que las salvaguardas del modelo alineado no están presentes; requiere supervisión humana y filtros externos en producción.
- Riesgo de alucinación: no se documentan evaluaciones de fiabilidad ni tasas de alucinación para esta recuantización.
- Idiomas y contexto: no se especifican en la información disponible, lo que impide garantizar comportamiento en castellano o en ventanas largas.
- Licencia: Apache-2.0 heredada del modelo base, pero la model card advierte de verificar los términos antes de uso comercial; el motor Halogen es un producto separado y "halogen" es marca registrada de Peonist, LLC.
- Trazabilidad: es una conversión independiente (`bf16-to-hgn` HT4/`pk16`) del merge BF16 1.8 de AtomicChat, y la propia card aclara que compatibilidad de formato no equivale a equivalencia con el checkpoint stock de peonist.
- Madurez: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, sin evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/AtomicChat-Qwen4-35B-A3B-Uncensored-ht4-HGN
- Modelo de origen (BF16 1.8): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Carpeta BF16 del modelo de origen: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/bf16
- Notas BF16 de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/resolve/main/bf16/README.md
- Modelo base upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack HT4 de referencia de peonist: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Motor halogen-flash-server: https://github.com/peonist-ai/halogen-flash-server
- Guía de configuración del host: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
- Documentación de imágenes de halogen: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/images.md
- Guía de AtomicChat para ejecutar Qwen 4 35B Uncensored en local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
