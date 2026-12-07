# lirunki/Qwen3-4B-LiteRT-20K

## Resumen

Qwen3-4B-LiteRT-20K es una conversión del modelo Qwen3-4B de Alibaba Qwen al formato LiteRT-LM, optimizada para inferencia en dispositivo (on-device). La publica el usuario lirunki en Hugging Face bajo licencia Apache 2.0 y hereda la arquitectura y los pesos del checkpoint original Qwen/Qwen3-4B (revisión 1cfa9a72), un transformer denso de aproximadamente 4.000 millones de parámetros.

El elemento diferenciador de esta conversión es la fijación de una caché KV de 20.480 tokens, junto con una receta de cuantización dinámica `dynamic_wi4b32_afp32` (pesos int4 con granularidad de bloque 32 y activaciones fp32). El resultado es un único fichero `.litertlm` de 2.273.165.312 bytes (unos 2,3 GB) pensado para ejecutarse con el runtime LiteRT-LM 0.20.1 o superior en CPU y dispositivos móviles.

Es relevante ahora porque demuestra el patrón de despliegue de modelos Qwen3 en el ecosistema LiteRT (sucesor de TFLite) para escenarios sin GPU dedicada, con un tamaño que cabe en memoria de dispositivos de gama alta. La model card advierte que la verificación realizada es únicamente de aceptación del runtime (un prompt de 6.008 tokens devolvió READY) y no constituye una prueba de calidad en contexto largo, memoria ni velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B) |
| Parametros totales | ~4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 20.480 tokens (cache KV fija) |
| Tipos de cuantizacion | int4 dinamico con bloque 32 en pesos, activaciones fp32 (`dynamic_wi4b32_afp32`) |
| Idiomas soportados | no disponible (la model card no los especifica) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |
| Tamano del fichero | 2.273.165.312 bytes (~2,3 GB) |
| Runtime requerido | LiteRT-LM 0.20.1 o superior |
| Entrada multimodal | no (solo texto) |
| SHA-256 | `17f224b0eaedfffca48059762eac9e2977b0edd65076b59087fa4e32ba909cec` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B, un transformer decoder-only denso de aproximadamente 4.000 millones de parámetros desarrollado por Alibaba Qwen. Esta conversión no reentrena ni modifica los pesos en cuanto a conocimiento: parte del checkpoint oficial de Qwen3-4B y aplica una cuantización post-entrenamiento con receta `dynamic_wi4b32_afp32`, es decir, pesos en int4 con cuantización dinámica por bloques de 32 elementos y activaciones en fp32. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en esta conversión concreta; esos detalles pertenecen al modelo base original.

La innovación técnica de esta ficha no está en el entrenamiento sino en el empaquetado: la conversión fija una caché KV de 20.480 tokens directamente en el artefacto `.litertlm`, con override de metadatos a ese mismo valor. Esto permite al runtime LiteRT-LM reservar memoria de forma determinista para la atención, a costa de un consumo de memoria fijo independientemente de la longitud real del prompt. La model card es explícita en que la verificación realizada consistió en un smoke test de aceptación con un prompt de 6.008 tokens en CPU que devolvió READY, sin medir calidad en contexto largo, ni rendimiento en móvil, ni uso de memoria, ni velocidad.

## Capacidades

- Generación de texto autoregresiva en el formato estándar de Qwen3.
- Razonamiento y matemáticas heredados del modelo base Qwen3-4B (no verificados en esta conversión).
- Generación de código, sujeta a la cuantización int4 aplicada.
- Capacidades multilingües del modelo base, aunque la model card no enumera idiomas concretos.
- No soporta entrada de imagen: la model card indica explícitamente `Image input: false`.
- Soporte de tool calling y agentes: no disponible en la información proporcionada para esta conversión.
- Modo thinking (etiquetas think): no confirmado para esta conversión.
- Ejecución on-device en CPU mediante LiteRT-LM.

## Casos de uso

- Asistentes de texto en aplicaciones móviles Android: el fichero `.litertlm` de 2,3 GB puede empaquetarse junto a una app que use LiteRT-LM para ofrecer generación de texto sin conexión, con la caché KV de 20.480 tokens reservada de antemano.
- Procesamiento de documentos de longitud media en el dispositivo: con 20.480 tokens de contexto fijo se pueden ingerir contratos, correos largos o informes de decenas de páginas y resumirlos localmente sin enviar datos a la nube.
- Privacidad por diseño en entornos regulados: al ejecutarse en local con un runtime de Google, el modelo permite clasificar o redactar texto sensible sin salida de datos a servidores externos.
- Prototipado rápido de demos on-device: el artefacto único y la verificación de aceptación del runtime facilitan montar demos de generación de texto en CPU sin infraestructura GPU.
- Generación de texto en dispositivos edge con memoria limitada: el tamaño de 2,3 GB y la cuantización int4 lo hacen viable en dispositivos de gama alta con suficiente RAM.
- Evaluación comparativa de runtimes: sirve como referencia para medir latencia y consumo de LiteRT-LM frente a otros runtimes (llama.cpp, MLC) sobre el mismo modelo base Qwen3-4B.
- Filtrado y etiquetado de texto en pipelines locales: tareas de clasificación, extracción o reescritura que se beneficien de un modelo de 4B cuantizado ejecutándose en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta una prueba de aceptación del runtime: un prompt de 6.008 tokens en CPU fue aceptado y devolvió READY, sin mediciones de calidad, latencia, throughput ni memoria.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero pesa ~2,3 GB; la caché KV de 20.480 tokens añade memoria adicional no cuantificada en la model card. Se recomienda al menos 4-6 GB de RAM libre para el proceso, aunque el dato exacto no está disponible.
- GPU recomendadas: no aplica de forma nativa; LiteRT-LM está orientado a CPU y aceleradores móviles (GPU/NPU del dispositivo según el runtime).
- ¿Cabe en GPU de consumo? No es el objetivo del formato; para GPU de consumo conviene usar el checkpoint original en GGUF o safetensors con llama.cpp o vLLM.
- Opciones de despliegue: LiteRT-LM 0.20.1 o superior (runtime específico). No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card advierte que el rendimiento y la memoria varían según el dispositivo y la caché de 20K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3-4B-LiteRT-20K (este) | ~4B | 20.480 tokens (KV fija) | `.litertlm` | Apache 2.0 | On-device CPU (LiteRT-LM) |
| Qwen/Qwen3-4B (original) | ~4B | hasta 32.768 tokens (modelo base) | safetensors | Apache 2.0 | Servidor / GPU |
| Qwen3-4B en GGUF (p. ej. Qwen oficial) | ~4B | según configuración | GGUF | Apache 2.0 | llama.cpp / Ollama |
| Gemma 3 4B (referencia on-device) | ~4B | variable | safetensors / LiteRT | Gemma license | On-device y servidor |

No se dispone de datos de rendimiento comparativo para esta conversión concreta; la comparación se limita a parámetros, contexto, formato y licencia.

## Limitaciones y advertencias

- La model card no documenta evaluación de calidad: no hay benchmarks de MMLU, HumanEval, GSM8K ni similares para esta conversión.
- La cuantización int4 puede degradar tareas sensibles a precisión (matemáticas, código, razonamiento largo) respecto al modelo base en fp16/bf16.
- La caché KV es fija en 20.480 tokens: prompts más largos no serán aceptados y el consumo de memoria no se reduce con prompts cortos.
- No soporta entrada de imagen; tratarlo como modelo solo de texto.
- Idiomas soportados no especificados en la model card.
- El autor advierte que la verificación es solo de aceptación del runtime, no una prueba de calidad, memoria ni velocidad.
- Riesgo de alucinación inherente a los modelos de 4B, no evaluado en esta conversión.
- Sesgos conocidos del modelo base Qwen3-4B no documentados aquí.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3-4B y del runtime LiteRT-LM por separado.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; usar con cautela en producción.
- Requiere LiteRT-LM 0.20.1 o superior; no es portable a otros runtimes sin reconversión.

## Enlaces

- Hugging Face: https://huggingface.co/lirunki/Qwen3-4B-LiteRT-20K
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- LiteRT-LM (runtime): https://github.com/google-ai-edge/LiteRT-LM
- LiteRT (Google AI Edge): https://github.com/google-ai-edge/LiteRT
- Documentación de Qwen3: https://qwen.readthedocs.io/
