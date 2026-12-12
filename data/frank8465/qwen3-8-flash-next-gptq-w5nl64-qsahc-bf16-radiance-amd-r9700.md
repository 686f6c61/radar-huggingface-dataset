# frank8465/Qwen3.8-Flash-Next-GPTQ-W5NL64-QSAHC-BF16-Radiance-AMD-R9700

## Resumen

Qwen3.8-Flash-Next es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba). Esta ficha describe una cuantización concreta del checkpoint oficial en BF16, publicada por el usuario frank8465 bajo el identificador `frank8465/Qwen3.8-Flash-Next-GPTQ-W5NL64-QSAHC-BF16-Radiance-AMD-R9700`. No se trata de un modelo nuevo, sino de una conversión de pesos pensada para el motor de inferencia radiance sobre GPUs AMD RDNA4 (gfx1201), con formato de contenedor propietario `.rad` que no es compatible con GGUF ni con safetensors.

La receta de cuantización sigue una lógica selectiva: mantiene en bf16 las proyecciones de atención QSA y los mezcladores de hiperconexión (las partes que dirigen qué estado de token llega a qué experto), conserva la tabla n-grama de embeddings por capa (PLE) de 95,37 GiB en bf16, y comprime los pesos de los expertos enrutados a cinco bits mediante GPTQ con tablas no lineales de 32 niveles. El resultado es un contenedor de 176,94 GiB, un 53 % del tamaño del BF16 original (335,3 GiB), es decir, 1,90 veces más pequeño.

El modelo base declara una arquitectura `qwen4exp` con 48 capas de tronco más una capa de borrador MTP, 512 expertos en 49 capas (25.088 filas de experto por proyección) y una ventana de contexto nativa de 262.144 tokens. La prueba de despliegue se realizó con 2× Radeon AI PRO R9700 en TP=2, cuatro ranuras de 200.000 tokens y KV en fp8. Es relevante ahora porque demuestra la viabilidad de servir un MoE de gran tamaño en hardware AMD de consumo profesional con un formato de cuantización agresivo pero selectivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (MoE con atención QSA, hiperconexiones y capa MTP de decodificación especulativa) |
| Parametros totales | no disponible (el checkpoint BF16 ocupa 335,3 GiB; el contenedor cuantizado, 176,94 GiB) |
| Parametros activos | no disponible (512 expertos por capa en 49 capas, 25.088 filas de experto por proyección) |
| Longitud de contexto | 262.144 tokens nativos; probado en producción con ranuras de 200.000 tokens |
| Tipos de cuantizacion | GPTQ `w5nl64a8h` (u5 en tabla no lineal de 32 niveles, escala E4M3 por grupo de 64, segundo nivel f32, rotación Hadamard de 128); int8 grupo 128 en experto compartido, compuertas delta-net y `lm_head`; bf16 en QSA, mezcladores de hiperconexión, tabla PLE, embeddings de token y torre de visión; u2 en cabeza de borrador MTP; fp8_e4m3 en filas de mezcla MTP |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | qwen-community-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | contenedor `.rad` propietario del motor radiance; no compatible con GGUF ni safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con detalles propios del linaje Qwen: atención QSA, mezcladores de hiperconexión, compuertas delta-net (denominadas `ssm_inz`/`ssm_out` en el artefacto), una ruta de embeddings por capa (PLE) respaldada por una tabla n-grama de 95,37 GiB, y una capa de borrador MTP (multi-token prediction) para decodificación especulativa. El tronco tiene 48 capas y la capa MTP se numera como 48; los expertos se distribuyen en 49 capas con 512 expertos cada una, lo que da 25.088 filas de experto por proyección. La model card menciona también una torre de visión integrada en el contenedor (0,84 GiB), lo que habilita entrada de imagen.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card de esta cuantización no describe el proceso de entrenamiento original, solo el de conversión. La innovación técnica destacable está en la propia receta de cuantización: se preservan en bf16 las proyecciones QSA (52 filas, +0,59 GiB) y los mezcladores de hiperconexión (194 filas, +0,57 GiB) porque el error en esas capas se propaga y se multiplica; se protegen además 64 filas de expertos en bf16 (+0,20 GiB). Los 50.112 tensores de experto restantes se codifican con GPTQ y descenso de coordenadas 3 en el tronco, y con RTN en el bloque MTP (1.024 filas), porque la capa 48 no tiene matriz de Gram y GPTQ caería silenciosamente a un plano no revisado. La calibración usó los "Grams" publicados por el usuario gostar77, con 1.006.978.080 filas enrutadas.

## Capacidades

- Generación de texto en inglés con ventana de contexto nativa de 262.144 tokens.
- Razonamiento multi-paso y decodificación especulativa mediante la capa MTP integrada.
- Entrada de imagen: la torre de visión viaja dentro del contenedor `.rad` (0,84 GiB), por lo que el modelo acepta entrada multimodal en la forma documentada por el autor.
- Enrutamiento MoE con 512 expertos por capa y experto compartido, lo que permite activar solo una fracción de los parámetros por token.
- Embeddings por capa (PLE) respaldados por una tabla n-grama de 95,37 GiB, que actúa como memoria léxica adicional.
- Compuertas delta-net (`ssm_inz`/`ssm_out`) para mezcla de estados.
- Capacidades de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita, aunque la capa MTP y el contexto largo son compatibles con flujos agénticos.
- Capacidades multilingües: limitadas a inglés según la model card.

## Casos de uso

- Servicio de inferencia en hardware AMD RDNA4: el contenedor está optimizado para el motor radiance sobre gfx1201 (Radeon AI PRO R9700), por lo que encaja en despliegues con GPUs AMD profesionales donde no hay soporte de CUDA ni de llama.cpp con GGUF.
- Procesamiento de documentos largos: con 262.144 tokens nativos y ranuras probadas de 200.000 tokens, el modelo puede resumir o extraer información de contratos, informes técnicos o expedientes completos en una sola pasada.
- Análisis de imágenes con contexto extenso: la torre de visión integrada permite combinar entrada de imagen con ventanas de contexto muy largas, útil para inspección de planos, capturas de pantalla o documentación escaneada.
- Generación de código en pipelines internos: el modelo base Qwen es competente en código; esta cuantización permite servirlo en infraestructura AMD sin depender de GPUs NVIDIA, integrándolo en flujos de revisión o autocompletado.
- Investigación sobre cuantización selectiva: el artefacto documenta con detalle qué grupos se mantienen en bf16 y cuáles se comprimen, lo que lo convierte en un caso de estudio reproducible para medir el impacto del error por grupo en modelos MoE.
- Despliegue con decodificación especulativa: la capa MTP incluida en el contenedor permite acelerar la generación en el motor radiance sin necesidad de un modelo borrador separado.
- Evaluación comparativa de motores de inferencia: al ser un formato `.rad` exclusivo, sirve para comparar el rendimiento de radiance frente a otros motores (vLLM, TGI) en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de tamaño y despliegue: contenedor de 189.991.063.552 bytes (176,94 GiB), factor de compresión de 0,53× respecto al BF16, SHA256 `bdf7569b84e51c2375560c49eea560a65702d45c9ee268364cb1a30528024f59`, y prueba en 2× Radeon AI PRO R9700 con TP=2, cuatro ranuras de 200.000 tokens y KV en fp8. No hay datos de latencia, throughput, MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: el contenedor completo ocupa 176,94 GiB, por lo que se necesita al menos esa cantidad de memoria total entre todas las GPUs; con TP=2 en 2× Radeon AI PRO R9700 (32 GiB cada una, 64 GiB totales) no cabría el contenedor completo, lo que sugiere que la prueba se realizó con offload o con una configuración de memoria distinta a la indicada; el autor no detalla el reparto exacto.
- GPUs recomendadas: 2× Radeon AI PRO R9700 (RDNA4, gfx1201) según la prueba de producción; cualquier GPU AMD con soporte ROCm y arquitectura gfx1201 o superior.
- GPUs consumer: no disponible; el tamaño del contenedor (176,94 GiB) excede la VRAM de cualquier GPU consumer actual, por lo que no cabe en una RTX 4090 (24 GiB) ni en una RX 7900 XTX (24 GiB) sin offload a RAM.
- Opciones de despliegue: exclusivamente el motor radiance (versión 1.17.0, imagen `stilldeadcode/radiance@sha256:c2acbaa373c89272ec47a22befa1cf04d2ddf1de51c2baf534f5273e517f7100`); no es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato `.rad`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (BF16 original) | no disponible (335,3 GiB) | 262.144 | safetensors | qwen-community-1.0 | GPUs con suficiente VRAM |
| Esta cuantización (W5NL64-QSAHC) | no disponible (176,94 GiB) | 262.144 | `.rad` (radiance) | qwen-community-1.0 | AMD RDNA4 (gfx1201) |
| Otras cuantizaciones del mismo checkpoint | no disponible | 262.144 | no disponible | qwen-community-1.0 | no disponible |

No se dispone de información sobre modelos alternativos de la misma categoría (mismo tamaño o misma tarea) en la documentación proporcionada, por lo que la comparativa se limita al modelo base y a esta conversión.

## Limitaciones y advertencias

- El formato `.rad` es propietario del motor radiance: no se puede cargar en vLLM, llama.cpp, Ollama, TGI ni en ninguna herramienta que espere safetensors o GGUF. Esto limita gravemente la portabilidad.
- La licencia qwen-community-1.0 puede imponer restricciones al uso comercial; es necesario revisar el texto completo en el enlace de licencia del modelo base antes de desplegarlo en producción.
- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- La cuantización a cinco bits en los expertos introduce pérdida de precisión respecto al BF16 original; el autor no publica métricas de degradación (perplejidad, benchmarks) que permitan cuantificarla.
- El contenedor de 176,94 GiB requiere hardware de gama muy alta; no cabe en GPUs consumer y exige configuraciones multi-GPU con ROCm.
- La capa MTP se cuantiza con RTN en lugar de GPTQ por falta de matriz de Gram en la capa 48; el autor advierte que pedir GPTQ sin Hessian no falla de forma visible, lo que introduce un riesgo de error no revisado en esa parte del modelo.
- Riesgo de alucinación: no cuantificado en la información disponible, pero es inherente a los modelos de lenguaje de esta escala.
- Sesgos conocidos: no documentados en la model card; se heredan del modelo base Qwen, sobre el que no se aporta información.
- El autor indica que el archivo se renombra libremente porque el motor lee por contenido, pero cualquier modificación del contenedor invalidaría el SHA256 publicado.
- No hay garantías de soporte a largo plazo: el repositorio tiene 0 descargas y 9 likes, y la librería radiance es un proyecto de nicho.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/frank8465/Qwen3.8-Flash-Next-GPTQ-W5NL64-QSAHC-BF16-Radiance-AMD-R9700
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Motor radiance: https://github.com/StillDeadcode/radiance
- Dataset de calibración (Grams): https://huggingface.co/datasets/gostar77/qwen3.8-flash-next-radiance-q5-w5dn64-grams
