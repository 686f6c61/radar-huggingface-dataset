# hletrd/gpt-oss-20b-Tensix-BFP4-Experts

## Resumen

gpt-oss-20b-Tensix-BFP4-Experts es una cuantización del modelo abierto gpt-oss-20b de OpenAI, adaptada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El trabajo lo publica el usuario hletrd, con código asociado del repositorio XylolabsInc/tensix-bfp-gptq, y transforma los pesos originales en formato block floating point (bfloat4_b y bfloat8_b) empaquetado como tiles Tensix para su carga mediante la herramienta tensix-runner.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 20.914.757.184 parámetros totales, de los cuales aproximadamente 3.600 millones están activos por token, entrenado por OpenAI bajo licencia Apache 2.0 y pensado para razonamiento, tareas agénticas y uso local. Esta variante cuantizada reduce el peso en disco a 13,246 GB en el formato BFP4 (expertos enrutados en bfloat4_b, atención y cabeza LM en bfloat8_b, resto en bf16), con una divergencia media de KL de 0,0636 frente al modelo en BF16.

Su relevancia radica en que permite desplegar un modelo de razonamiento de 21B en hardware no GPU (NPUs Tensix) con una pérdida de calidad medida y acotada, algo poco habitual en el ecosistema open source, dominado por CUDA y por formatos GGUF/AWQ orientados a GPU. No obstante, la información pública sobre idiomas, benchmarks de tareas y detalles de entrenamiento del modelo base en esta ficha es limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de openai/gpt-oss-20b |
| Parámetros totales | 20.914.757.184 |
| Parámetros activos | ~3.600 millones (dato del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | block floating point: bfloat4_b (expertos enrutados), bfloat8_b (atención y cabeza LM), bf16 (resto); carpetas bfp4-packed y bfp8-packed |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 (con USAGE_POLICY del modelo base) |
| Formato de pesos | safetensors y tiles Tensix empaquetados (tensix_pack.json, quant4.json); no incluye GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del gpt-oss-20b de OpenAI: un transformer con capas de mezcla de expertos, 21B parámetros totales y unos 3,6B activos por token, entrenado sobre el formato de respuesta harmony, que es obligatorio para un funcionamiento correcto según la model card original. El modelo base se distribuye con pesos en BF16 y una licencia Apache 2.0 permisiva.

Esta variante no reentrena el modelo, sino que aplica una cuantización post-entrenamiento de tipo block floating point orientada al hardware Tensix. Los expertos enrutados se almacenan en bfloat4_b y la atención junto con la cabeza LM en bfloat8_b, mientras que el resto de tensores permanece en bf16. Los pesos se empaquetan como tiles TT-NN y se cargan con tensix-runner (versión e4361257 o posterior) o se desempaquetan a bf16 con la utilidad tensix_bfp.packed del repositorio tensix-bfp-gptq. La cuantización se valida midiendo la divergencia KL frente a BF16 sobre 8.188 posiciones de texto en inglés y coreano (WikiText-2 y Wikipedia en coreano).

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable (bajo, medio, alto) heredado del modelo base.
- Cadena de pensamiento completa accesible al desarrollador, según la model card original.
- Soporte de tareas agénticas y uso como modelo de propósito general para desarrolladores.
- Ejecución sobre NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante tensix-runner.
- Desempaquetado a bf16 para su uso con Transformers en pipelines estándar.
- Capacidades multilingües: no disponible en detalle; la validación KL incluye inglés y coreano.
- Tool calling y function calling: no disponible en la información proporcionada para esta variante.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la carpeta bfp4-packed con tensix-runner permite ejecutar un modelo de razonamiento de 21B en NPUs Wormhole o Blackhole sin GPU, con 13,2 GB de pesos en disco.
- Inferencia local de bajo consumo: el formato BFP4 reduce el peso a menos de la mitad respecto a BFP8 (22,8 GB), lo que facilita su alojamiento en entornos con memoria limitada y sin acceso a clústeres GPU.
- Prototipado de agentes: el modelo base está diseñado para tareas agénticas y razonamiento multi-paso, por lo que esta variante sirve para validar flujos de agentes sobre aceleradores Tensix antes de escalar a producción.
- Evaluación de cuantización block floating point: investigadores pueden comparar la calidad BFP4 (KL 0,0636) frente a BFP8 (KL 0,0488) y BF16 para estudiar el impacto de la precisión en tareas de razonamiento.
- Investigación en eficiencia energética: al ejecutarse en NPUs Tensix, permite medir latencia y consumo en hardware alternativo a GPU para modelos MoE de 21B.
- Fine-tuning o adaptación posterior: desempaquetar a bf16 con tensix_bfp.packed y cargar en Transformers permite aplicar ajuste fino o evaluación con herramientas estándar del ecosistema Hugging Face.
- Docencia y experimentación: el modelo cabe en un único repositorio de 34,2 GB y se descarga por carpetas, lo que simplifica su uso en laboratorios con hardware Tenstorrent.

## Benchmarks y rendimiento

La información disponible solo incluye métricas de fidelidad de la cuantización (divergencia KL frente a BF16), no benchmarks de tareas como MMLU o HumanEval.

| Formato | Tamaño empaquetado (GB) | KL medio frente a BF16 |
|---|---|---|
| BFP4 (bfp4-packed) | 13,246 | 0,0636 |
| BFP8 (bfp8-packed) | 22,802 | 0,0488 |

La KL se calcula sobre 8.188 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- Aceleradores soportados: NPUs Tenstorrent Tensix, arquitecturas Wormhole y Blackhole.
- Memoria: los pesos BFP4 ocupan 13,246 GB y los BFP8 22,802 GB; se requiere memoria del acelerador suficiente para el formato elegido más el espacio de activaciones y caché KV (no cuantificado en la información).
- GPU: no aplica de forma nativa; el modelo está empaquetado para Tensix y no para CUDA. Para GPU habría que desempaquetar a bf16 y usar el modelo base.
- Consumer GPU: no disponible para este formato; el modelo base de 21B en bf16 requeriría aproximadamente 42 GB, por lo que no cabe en GPUs de consumo sin cuantización adicional.
- Despliegue: tensix-runner (e4361257 o posterior) para los formatos empaquetados; Transformers tras desempaquetar a bf16 con tensix_bfp.packed.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-Tensix-BFP4-Experts | 20,9B totales, ~3,6B activos | no disponible | Tensix BFP4/BFP8 | Apache 2.0 | Hugging Face, 187 descargas |
| openai/gpt-oss-20b | 21B totales, ~3,6B activos | no disponible | BF16, GPU | Apache 2.0 | Hugging Face (modelo base) |
| openai/gpt-oss-120b | 117B totales, 5,1B activos | no disponible | BF16, GPU de 80 GB | Apache 2.0 | Hugging Face |

La comparativa se limita al ecosistema gpt-oss, ya que no se dispone de datos de rendimiento de tareas para situar esta variante frente a otros modelos de tamaño similar. La diferencia clave frente al modelo base es el hardware objetivo (Tensix frente a GPU) y la reducción de peso (13,2 GB frente a unos 42 GB en bf16), a costa de una divergencia KL de 0,0636.

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: hereda los sesgos, riesgos de alucinación y limitaciones del gpt-oss-20b original.
- El formato harmony es obligatorio según la model card original; usar otro formato de prompt puede degradar el comportamiento.
- La cuantización BFP4 introduce una divergencia KL de 0,0636 frente a BF16, mayor que la de BFP8 (0,0488); puede afectar a tareas sensibles a la precisión.
- El modelo está empaquetado para Tensix y no se ejecuta directamente en GPU ni en CPU sin desempaquetar a bf16.
- Requiere tensix-runner e4361257 o posterior; versiones anteriores no cargan los tiles empaquetados.
- La licencia Apache 2.0 permite uso comercial, pero se mantiene la USAGE_POLICY del modelo base, que conviene revisar.
- Idiomas soportados no documentados; la validación KL solo cubre inglés y coreano.
- Longitud de contexto no disponible en la información proporcionada.
- El repositorio tiene 187 descargas y 0 likes, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gpt-oss-20b-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo mayor de la familia: https://huggingface.co/openai/gpt-oss-120b
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Formato harmony: https://github.com/openai/harmony
- Paper del modelo base: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Guías: https://cookbook.openai.com/topic/gpt-oss
- Documentación de Tenstorrent: https://docs.tenstorrent.com
