# FlagRelease/MiniMax-M3-hygon-FlagOS

## Resumen

MiniMax-M3-hygon-FlagOS es la variante de despliegue del modelo MiniMax-M3 adaptada por la comunidad Zhongzhi FlagOS para aceleradores Hygon (DCU BW1000). MiniMax-M3, publicado el 1 de junio, se presenta como el primer modelo chino que combina capacidades frontier de programación y agentes, contexto ultralargo de 1M de tokens y multimodalidad nativa; su innovación central es una arquitectura de atención dispersa propietaria denominada MSA.

El paquete de pesos contiene 434.531.722.752 parámetros (aproximadamente 434,5 mil millones) en formato safetensors con código personalizado (`minimax_m3_vl`), lo que corresponde a un modelo de tipo visión-lenguaje de gran escala. El repositorio ocupa 451,6 GB y se distribuye bajo licencia Apache 2.0, con soporte declarado de chino e inglés.

Esta ficha describe la variante Hygon-FlagOS, que no es un modelo nuevo sino una adaptación de día 0 del MiniMax-M3 original a la pila de software FlagOS (FlagTree, FlagGems, FlagCX, vllm-plugin-fl) para ejecutarse sobre hardware Hygon DCU. Su relevancia radica en ofrecer una alternativa de despliegue fuera del ecosistema NVIDIA con scripts de inferencia preconfigurados y una imagen de contenedor lista para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención dispersa MSA (MSA sparse attention), tipo `minimax_m3_vl` |
| Parametros totales | 434.531.722.752 (~434,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M de tokens (según model card); en el ejemplo de despliegue se configura `--max-model-len 65536` |
| Tipos de cuantizacion | FP8 (mxfp8 en metadatos); el ejemplo de servicio usa `--dtype bfloat16` |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con código personalizado (`custom_code`) |

## Arquitectura y entrenamiento

MiniMax-M3 emplea una arquitectura de atención dispersa propietaria llamada MSA. Según la model card, a 1M de contexto el coste de cómputo por token es 1/20 del de la generación anterior, con una aceleración de 9× en prefilling y 15× en decodificación. El modelo es multimodal nativo (visión-lenguaje), como indica el tipo `minimax_m3_vl`, y admite entrada de imágenes junto con texto.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones adicionales más allá de la atención dispersa MSA y las mejoras de eficiencia asociadas. La variante Hygon-FlagOS no modifica el entrenamiento: es una adaptación de despliegue que ejecuta los mismos pesos sobre la pila FlagOS.

## Capacidades

- Generación de texto y razonamiento en chino e inglés.
- Programación y capacidades agénticas de nivel frontier, según la model card (SWE-Bench Pro 59,0%).
- Contexto ultralargo de hasta 1M de tokens, con eficiencia mejorada gracias a MSA.
- Multimodalidad nativa: procesamiento de imágenes y texto (entrada de imagen vía `image_url` en la API compatible con OpenAI).
- Capacidades de agente autónomo de larga duración: la model card cita ejecuciones autónomas de casi 12 horas para reproducir un paper y ~24 horas para optimizar un kernel FP8 GEMM.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Reproducción e investigación científica automatizada: el modelo puede ejecutar tareas agénticas de larga duración (la model card reporta casi 12 horas de ejecución autónoma para reproducir un paper con premio ICLR), lo que lo hace adecuado para pipelines de experimentación autónoma.
- Ingeniería de código en producción: con una puntuación de 59,0% en SWE-Bench Pro y capacidad de optimizar kernels (mejora de utilización de un kernel FP8 GEMM de 7,6% a 71,3%), es apto para tareas de refactorización, corrección de bugs y optimización de rendimiento.
- Procesamiento de documentos extensos y multimodal: su contexto de 1M tokens y su naturaleza visión-lenguaje permiten analizar informes, contratos o libros completos con tablas e imágenes, superando a Gemini 3.1 Pro en OmniDocBench según la model card.
- Despliegue en infraestructura no NVIDIA: la variante Hygon-FlagOS está pensada para organizaciones con aceleradores Hygon DCU que necesitan ejecutar un modelo frontier sin depender de GPUs NVIDIA, usando la imagen de contenedor y los scripts de vLLM con plugin FlagOS.
- Asistentes de análisis de imágenes en chino e inglés: la API compatible con OpenAI acepta imágenes en base64, lo que facilita integrar descripción y razonamiento visual en aplicaciones existentes.
- Integración en herramientas de chat de escritorio: la guía de AnythingLLM incluida permite conectar el servidor vLLM local a un cliente de escritorio para consultas interactivas.
- Evaluación comparativa de stacks de software: el paquete incluye resultados de consistencia frente al stack nativo NVIDIA (Mmbenc_en 91,2 vs 91,4; MmStar 65,83 vs 67,33), útil para validar migraciones de hardware.

## Benchmarks y rendimiento

| Metrica | MiniMax-M3-Nvidia-Origin | MiniMax-M3-Hygon-FlagOS |
|---|---:|---:|
| Mmbenc_en | 91,4 | 91,2 |
| MmStar | 67,33 | 65,83 |
| GPQA_Diamond | no disponible | 77,5 |

La model card cita además, sin tabla detallada, SWE-Bench Pro 59,0% y superioridad en OmniDocBench frente a Gemini 3.1 Pro. La línea base NVIDIA procede de FlagEval (enlace en la sección de enlaces).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 434,5 mil millones de parámetros, en FP8 se requerirían del orden de 434 GB de memoria, y en bfloat16 aproximadamente el doble. El ejemplo de despliegue usa tensor-parallel de 8 sobre 8 aceleradores Hygon DCU BW1000 con `--gpu-memory-utilization 0.95`.
- GPU recomendadas: el paquete está adaptado a Hygon DCU BW1000 × 8. No se documenta soporte para A100, H100 ni RTX 4090 en esta variante.
- Cabe en GPU de consumo: no disponible; por el tamaño del modelo (451,6 GB de repositorio) no es viable en GPUs de consumo sin cuantización agresiva no documentada.
- Opciones de despliegue: vLLM 0.32.0 con plugin `vllm-plugin-fl`, FlagTree 0.7.0+hcu3.6, FlagGems 5.4.0 y plugin-FL 0.0.0+g60fca518; imagen Docker `harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:minimax-m3-hygon-20261220`. Requiere aplicar los parches 0001-0008 dentro del contenedor.
- Latencia y throughput estimados: no disponible. La model card menciona aceleraciones de 9× en prefilling y 15× en decodificación a 1M de contexto respecto a la generación anterior, pero sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-M3-hygon-FlagOS | ~434,5 mil millones | 1M (configurado a 65.536 en ejemplo) | Mmbenc_en 91,2; GPQA_Diamond 77,5 | Apache 2.0 | Hugging Face y ModelScope (FlagRelease) |
| MiniMax-M3-Nvidia-Origin | ~434,5 mil millones | 1M | Mmbenc_en 91,4; MmStar 67,33 | Apache 2.0 | Referenciado vía FlagEval |
| GPT-5.5 | no disponible | no disponible | Superado por M3 en SWE-Bench Pro según la model card | Propietaria | API |
| Gemini 3.1 Pro | no disponible | no disponible | Superado por M3 en SWE-Bench Pro y OmniDocBench según la model card | Propietaria | API |

No se dispone de datos de parámetros, contexto ni licencia de los modelos propietarios citados; las comparaciones provienen únicamente de afirmaciones de la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como todo modelo de lenguaje de gran escala, puede generar contenido incorrecto, especialmente en contextos muy largos.
- Limitaciones de idioma: solo se declaran chino e inglés; el rendimiento en otros idiomas no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el paquete incluye código personalizado (`custom_code`) y depende de componentes FlagOS con sus propias condiciones; conviene revisar los parches y la imagen de contenedor antes de producción.
- Caveat de despliegue: la variante está adaptada específicamente a Hygon DCU BW1000 y requiere aplicar los parches 0001-0008, variables de entorno específicas (`GEMS_VENDOR=hygon`, `USE_FLAGGEMS=1`, `VLLM_PLUGINS=fl`) y `--trust-remote-code`. El ejemplo limita el contexto a 65.536 tokens pese a los 1M declarados, y usa `--enforce-eager` y backend de emulación lineal, lo que puede reducir el rendimiento.
- Consistencia: los benchmarks muestran pequeñas degradaciones frente al stack NVIDIA (MmStar 65,83 vs 67,33), por lo que en cargas sensibles a precisión conviene validar con datos propios.
- El repositorio tiene solo 24 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy temprana y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/MiniMax-M3-hygon-FlagOS
- FlagEval (línea base NVIDIA): https://flageval.baai.ac.cn/#/eval/detail?id=4164
- AnythingLLM: https://anythingllm.com/
- Imagen de contenedor: harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:minimax-m3-hygon-20261220
- ModelScope: paquete FlagRelease/MiniMax-M3-hygon-FlagOS (descarga vía `modelscope download`)
