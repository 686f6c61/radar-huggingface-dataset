# hummsel/artemis-31b-v1.2-w5-mtp-radiance

## Resumen

Artemis-31B-v1.2-w5-MTP-Radiance es un contenedor cuantizado en formato Radiance (`.rad`) del modelo Artemis-31B-v1.2, un finetune de TheDrummer sobre Google Gemma-4-31B-it. Lo publica el usuario hummsel en Hugging Face y su propósito es empaquetar en un único fichero portátil el modelo cuantizado a 5 bits (w5) junto con el drafter de decodificación especulativa MTP (multi-token prediction) ya fusionado. Esto elimina la necesidad de gestionar el checkpoint original y el fichero del drafter por separado.

El contenedor incluye pesos, metadatos de arquitectura, plantilla de chat, tokenizador, la receta de cuantización y el drafter, todo bajo el formato RAD2. El modelo subyacente es un transformer denso de arquitectura `gemma4` (`Gemma4ForConditionalGeneration`) con 60 capas, dimensión oculta 5376 y un vocabulario y contexto de entrenamiento de 262 144 tokens.

La relevancia de esta ficha es doble: por un lado documenta un caso práctico de cuantización agresiva (≈5.19 bits por peso) con decodificación especulativa integrada; por otro, advierte de que el modelo depende de un runtime propietario (Radiance 2.7.0 o superior) y de kernels específicos para int5 asimétrico, lo que limita su portabilidad fuera de ese ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4` (`Gemma4ForConditionalGeneration`), transformer denso |
| Parametros totales | no disponible (modelo base de 31B según nomenclatura) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262 144 tokens (contexto de entrenamiento; el contexto efectivo de inferencia depende de la VRAM y del KV cache) |
| Tipos de cuantizacion | w5: rejilla asimétrica unsigned-5 (`codes=u5 zero=u8, group=128, scale=f16`), ≈5.19 bpw (clase Q5_K_S); cabeza de salida en int8; error relativo máximo de cuantización ≈5.4% |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (derivado de Gemma) |
| Formato de pesos | Radiance `.rad` (contenedor RAD2, little-endian); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El contenedor se construye sobre Artemis-31B-v1.2, un finetune de TheDrummer sobre `google/gemma-4-31B-it`. La arquitectura declarada es `gemma4` con 60 capas y dimensión oculta de 5376, un vocabulario de 262 144 tokens y una longitud de contexto de entrenamiento de 262 144 tokens. El contenedor incluye 1093 tensores de pesos que suman 23.60 GiB.

La innovación principal es la integración del drafter MTP (`gemma4_assistant`) bajo el prefijo `draft.` dentro del mismo contenedor, lo que habilita decodificación especulativa automática cuando el runtime lo detecta (`num-speculative-tokens: auto`). La cuantización se realiza con una receta RTN asimétrica de 7 líneas sobre las capas lineales del tronco, manteniendo la cabeza de salida en int8. No se dispone de información sobre la composición del dataset de entrenamiento del finetune, el número de tokens utilizados ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento: el modelo base Gemma-4 y el finetune Artemis están orientados a tareas de conversación y razonamiento; la plantilla de chat soporta un canal de pensamiento (`enable_thinking`).
- Modo de razonamiento configurable: la plantilla de chat desactiva `enable_thinking` por defecto; el ejemplo de configuración lo activa y el resultado se parsea en `reasoning_content`. Se puede desactivar por petición con `"reasoning_effort": "none"`.
- Decodificación especulativa: el drafter MTP integrado acelera la generación cuando `num-speculative-tokens` se configura en `auto`.
- Capacidades multimodales: la arquitectura `Gemma4ForConditionalGeneration` sugiere soporte de entrada condicional (visión), aunque la model card no detalla las modalidades concretas.
- Tool calling y agentes: no disponible en la información proporcionada.
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en una sola GPU de 32 GB: el contenedor de 23.6 GiB cabe en tarjetas como la RTX 5090 o A100 de 40 GB con contexto moderado, lo que permite servir el modelo en una única máquina sin infraestructura distribuida.
- Servicio de chat con razonamiento: activando `enable_thinking` y parseando `reasoning_content`, se puede ofrecer un asistente que razona paso a paso antes de responder, útil en atención al cliente técnica o tutoría.
- Inferencia de baja latencia con decodificación especulativa: al fusionar el drafter MTP en el contenedor, se reduce el coste de gestión y se acelera la generación en comparación con servir el modelo sin drafter.
- Contexto largo en dos GPUs: con `tp: 2` y `kv-cache-dtype: i8`, se puede atender documentación extensa o conversaciones multi-turno largas aprovechando la ventana de 262 144 tokens.
- Reproducibilidad y auditoría de cuantización: la receta embebida y el comando `rad-convert` permiten reconstruir el contenedor desde el checkpoint original, útil para equipos que necesitan verificar la integridad del proceso.
- Distribución de artefacto único: al ser un fichero autocontenido con tokenizador, plantilla y drafter, simplifica el despliegue en entornos aislados o con poca capacidad de orquestación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al menos 23.6 GiB solo para pesos, más el KV cache. Cabe en una GPU de 32 GB con contexto moderado.
- GPU recomendadas: una sola tarjeta de 32 GB (por ejemplo, RTX 5090 o A100 40 GB); para contexto largo o mayor throughput, tensor parallelism `tp: 2` en dos GPUs.
- Consumer GPU: sí, en tarjetas de 32 GB o superiores; no cabe en GPUs de 24 GB sin offloading.
- Opciones de despliegue: exclusivamente el runtime Radiance 2.7.0 o superior, con soporte para la arquitectura `gemma4` y kernels GEMM int5 asimétrico. No es compatible con vLLM, llama.cpp, Ollama ni TGI en el formato `.rad`.
- Ahorro de memoria opcional: `kv-cache-dtype: i8` en el bloque de modelo.
- Latencia y throughput: no disponibles; la decodificación especulativa vía MTP está pensada para reducirlos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hummsel/artemis-31b-v1.2-w5-mtp-radiance | 31B (nominal) | 262 144 | w5 (≈5.19 bpw) + int8 head | Gemma Terms of Use | Radiance `.rad` únicamente |
| TheDrummer/Artemis-31B-v1.2 | 31B (nominal) | no disponible | sin cuantizar (checkpoint original) | no declarada explícitamente | Hugging Face (safetensors presumiblemente) |
| google/gemma-4-31B-it | 31B (nominal) | no disponible | sin cuantizar | Gemma Terms of Use | Hugging Face, ecosistema amplio |

La comparativa se limita a los modelos citados en la información disponible; no se dispone de datos de rendimiento para contrastar.

## Limitaciones y advertencias

- Dependencia de runtime propietario: el formato `.rad` solo se puede ejecutar con Radiance 2.7.0 o superior y requiere kernels específicos de int5 asimétrico; no es portable a otros motores de inferencia.
- Licencia: al ser un derivado de Gemma, se rige por los Gemma Terms of Use, con restricciones de uso comercial y de redistribución. El finetune intermedio (TheDrummer/Artemis-31B-v1.2) no declara licencia explícita, lo que añade incertidumbre legal.
- Cuantización agresiva: el error relativo máximo de cuantización es ≈5.4%, lo que puede degradar tareas sensibles a la precisión numérica (matemáticas, código).
- Idiomas y sesgos: no se documentan los idiomas soportados ni los sesgos conocidos del finetune.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo generativo, requiere validación en producción.
- Contexto efectivo: aunque el contexto de entrenamiento es de 262 144 tokens, el contexto real de servicio está limitado por la VRAM disponible y el tamaño del KV cache.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas especificados.

## Enlaces

- [Hugging Face: hummsel/artemis-31b-v1.2-w5-mtp-radiance](https://huggingface.co/hummsel/artemis-31b-v1.2-w5-mtp-radiance)
- [Modelo base del finetune: TheDrummer/Artemis-31B-v1.2](https://huggingface.co/TheDrummer/Artemis-31B-v1.2)
- [Drafter MTP: TheDrummer/Artemis-31B-v1.2-MTP](https://huggingface.co/TheDrummer/Artemis-31B-v1.2-MTP)
- [Modelo base original: google/gemma-4-31B-it](https://huggingface.co/google/gemma-4-31B-it)
