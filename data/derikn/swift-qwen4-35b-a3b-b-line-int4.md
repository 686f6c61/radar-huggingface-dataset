# derikn/Swift-Qwen4-35B-A3B-B-Line-int4

## Resumen

Swift Qwen4-35B-A3B B-Line int4 es una cuantización no oficial en 4 bits del modelo Swift Qwen4-35B-A3B de UkisAI, publicada por el usuario derikn. El modelo base es una variante afinada de Qwen4-35B-A3B, un transformer de arquitectura MoE (mixture of experts) con atención híbrida que combina mecanismos de atención estándar con proyecciones Gated DeltaNet, y que incorpora una torre de visión para tareas image-text-to-text. El resultado es un checkpoint orientado a inferencia en hardware Intel Arc Pro B70 (Battlemage), empaquetado en el formato propietario de B-Line.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de cuantización RTN (round-to-nearest) sin datos de calibración sobre un MoE de gran tamaño, con expertos enrutados a int4 con grupo de 128 y simétrico, y una tabla de embeddings por capa (engram) en int8 con escala fp32. Por otro, ilustra un ecosistema de inferencia alternativo al habitual: los pesos no cargan en transformers, vLLM, SGLang ni llama.cpp, sino únicamente en el motor B-Line, un fork de Xenithium.

El repositorio ocupa unos 44,5 GB e incluye 40 ficheros de expertos, 8 de engram, 2 de tronco, tokenizer, chat template, processor y config. El autor declara que el modelo carga en una sola Arc Pro B70 de 32 GB con los 10.240 expertos enrutados residentes en la tarjeta y contexto de 256K, aunque no publica métricas de velocidad ni de precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (atención estándar + Gated DeltaNet) y torre de visión |
| Parametros totales | 35B (según denominación del modelo base) |
| Parametros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | 256K (probado por el autor de la cuantización; contextos superiores no testeados) |
| Tipos de cuantizacion | Expertos enrutados int4 g128 simétrico RTN; engram int8 por fila con escala fp32; resto en BF16 con conversión a int8 por fila en carga |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato pre-empaquetado propio de B-Line (no safetensors estándar, no GGUF) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parámetros totales con 3B activos por token, distribuido en 40 capas con 256 expertos enrutados por capa (10.240 expertos en total). La arquitectura combina bloques de atención con proyecciones Gated DeltaNet, un experto compartido, router, normas y lm_head, además de una torre de visión que habilita el pipeline image-text-to-text. UkisAI afinó el modelo base Qwen4-35B-A3B de Qwen (Alibaba Cloud) y lo optimizó para el nivel de razonamiento más alto, con un modo de pensamiento que se activa mediante el parámetro `reasoning_effort: "xhigh"`.

La cuantización de derikn se realizó con el script de bake estándar de B-Line release `bline-rc9` (commit `a7e4885`), ejecutado en CPU dentro del contenedor de B-Line con 8 hilos. Los expertos enrutados se cuantizaron a int4 con grupo de 128, simétrico y round-to-nearest, sin datos de calibración. La tabla engram se dejó en int8 por fila con escala fp32. El resto de componentes (atención, proyecciones Gated DeltaNet, experto compartido, router, normas, lm_head y torre de visión) se mantuvieron en BF16 sin cambios, y B-Line convierte las matrices densas grandes a int8 por fila en el momento de la carga. El `config.json` es el de UkisAI más un bloque `quantization_config` con `"xenithium_bake": "rtn"`; el Hub lo interpreta como AutoRound por el campo `quant_method`, pero el autor aclara que estos expertos no se ajustaron con AutoRound. Frente al bake de nxtlvltech, que usa expertos calibrados en GPU, este es RTN puro porque la herramienta de calibración de aquel no es pública.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable en tres niveles (low, high, xhigh), siendo xhigh el recomendado por UkisAI.
- Procesamiento image-text-to-text gracias a la torre de visión incluida en BF16.
- Razonamiento multi-paso y agentes, heredado del modelo base Qwen4-35B-A3B.
- Decodificación especulativa mediante el drafter DFlash2 de RadixArk, que acelera la generación.
- Contexto largo de hasta 256K tokens en una sola tarjeta Arc Pro B70.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en hardware Intel Arc: despliegue de un MoE de 35B en una única Arc Pro B70 de 32 GB, sin necesidad de GPUs NVIDIA, usando el motor B-Line y los pesos pre-empaquetados de este repositorio.
- Procesamiento de documentos largos con visión: análisis de PDFs escaneados, informes o capturas combinando la torre de visión con la ventana de 256K para extraer y razonar sobre contenido extenso en una sola pasada.
- Asistentes de razonamiento profundo: activación de `reasoning_effort: "xhigh"` para tareas de análisis, planificación o resolución de problemas complejos donde se prioriza la calidad frente a la latencia.
- Generación aumentada por recuperación (RAG) sobre corpus grandes: los 256K tokens de contexto permiten inyectar muchos fragmentos recuperados sin truncar, útil en bases de conocimiento técnico o legal.
- Evaluación de cuantizaciones RTN: este checkpoint sirve como referencia para medir la degradación de un MoE int4 g128 sin calibración frente a bakes calibrados como el de nxtlvltech.
- Desarrollo y pruebas de pipelines con decodificación especulativa: integración del drafter DFlash2 para validar el rendimiento de la generación especulativa en el motor B-Line.
- Prototipado de agentes multi-paso en entornos Intel: uso del modelo como cerebro de agentes que requieren contexto largo y razonamiento encadenado, siempre que se acepte la dependencia del motor B-Line.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no publica cifras de velocidad ni de precisión porque sus pruebas se ejecutan en una máquina privada no reproducible por terceros. Tampoco se han testeado con este bake el servicio tensor-parallel en dos tarjetas, la entrada de visión ni contextos superiores a 256K.

## Requisitos de hardware

- VRAM estimada: 32 GB para cargar el modelo completo en una Arc Pro B70 con los 10.240 expertos residentes; el repositorio ocupa 44,5 GB en disco.
- GPU recomendadas: Intel Arc Pro B70 (Battlemage), única tarjeta validada por el autor. El servicio en dos tarjetas con tensor parallel no fue probado con este bake.
- GPU de consumo: no disponible; el formato B-Line y el motor asociado están orientados a Arc Pro B70, no se documenta compatibilidad con GPUs de consumo.
- Opciones de despliegue: exclusivamente el motor B-Line (fork de Xenithium de nxtlvltech), release `bline-rc9`, con los scripts `scripts/b70/build.sh` y `scripts/b70/serve-1card.sh`. No carga en transformers, vLLM, SGLang ni llama.cpp; para esos entornos deben usarse las releases BF16 o FP8 de UkisAI.
- Latencia y throughput: no disponibles; el autor no publica métricas.
- Almacenamiento adicional: los packs de expertos para dos tarjetas (`native/`, 16 GB) no están incluidos y B-Line los genera en carga; pueden preconstruirse con `build/xenithium-bake pack-native`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Motor de inferencia |
|---|---|---|---|---|---|
| derikn/Swift-Qwen4-35B-A3B-B-Line-int4 | 35B totales / 3B activos | 256K | int4 g128 RTN + int8 engram | Apache-2.0 | B-Line (Xenithium) |
| nxtlvltech/Qwen4-35B-A3B-B-Line-int4 | 35B totales / 3B activos | no disponible | int4 con expertos calibrados en GPU | Apache-2.0 | B-Line (Xenithium) |
| ukisai/Swift-Qwen4-35B-A3B (BF16/FP8) | 35B totales / 3B activos | no disponible | BF16 / FP8 | Apache-2.0 | transformers, vLLM, SGLang, llama.cpp |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 original | Apache-2.0 | transformers, vLLM, SGLang, llama.cpp |

La diferencia principal frente al bake de nxtlvltech es el método de cuantización: calibración en GPU frente a RTN puro, lo que previsiblemente favorece al primero en precisión, aunque no hay cifras públicas que lo confirmen. Frente a las releases de UkisAI, la ventaja es el menor espacio en disco y la posibilidad de ejecución en una Arc Pro B70, a costa de perder portabilidad a los motores estándar.

## Limitaciones y advertencias

- Cuantización RTN sin calibración: la calidad de los expertos enrutados puede degradarse frente a bakes calibrados; el autor lo reconoce y no aporta métricas de precisión.
- Formato no portable: los pesos no cargan en transformers, vLLM, SGLang ni llama.cpp; solo funcionan con el motor B-Line, lo que limita su integración en infraestructuras estándar.
- Dependencia de hardware específico: validado únicamente en una Intel Arc Pro B70; no hay pruebas de servicio multi-tarjeta ni de otras GPUs.
- Contexto superior a 256K no testeado con este bake.
- Entrada de visión no testeada con esta cuantización, aunque la torre se mantiene en BF16.
- El drafter DFlash2 no está incluido en el repositorio y debe descargarse por separado desde la página de RadixArk.
- Los packs `native/` para dos tarjetas no están incluidos y deben generarse en carga o preconstruirse, lo que añade tiempo de arranque.
- El Hub interpreta el bloque `quantization_config` como AutoRound por el campo `quant_method`, lo que puede inducir a error sobre el método real de cuantización.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada; es un riesgo inherente a los modelos de lenguaje que debe evaluarse en producción.
- Licencia Apache-2.0, permisiva para uso comercial, pero el modelo base es de Qwen (Copyright 2026 Alibaba Cloud) y la variante Swift es de UkisAI; conviene revisar el `LICENSE` y el `NOTICE` incluidos.
- El autor no está afiliado ni respaldado por UkisAI, Qwen ni los autores de B-Line.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/derikn/Swift-Qwen4-35B-A3B-B-Line-int4
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Bake de referencia de nxtlvltech: https://huggingface.co/nxtlvltech/Qwen4-35B-A3B-B-Line-int4
- Motor B-Line: https://github.com/nxtlvlyt/b-line
- Drafter DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
