# hummsel/artemis-31b-v1.2-w5-mtp-radiance

## Resumen

Artemis-31B-v1.2 w5 MTP Radiance es un contenedor cuantizado en formato `.rad` (RAD2, little-endian) del modelo Artemis-31B-v1.2 de TheDrummer, un finetune de google/gemma-4-31B-it. Lo publica el usuario hummsel en Hugging Face y su rasgo diferencial es que integra en un unico archivo portable tanto los pesos cuantizados a 5 bits como el drafter MTP de decodificacion especulativa, la plantilla de chat, el tokenizador y la receta de cuantizacion.

La cuantizacion emplea una rejilla asimetrica unsigned-5 (w5) con `group=128` y escala en f16 sobre las lineas lineales del trunk, lo que da aproximadamente 5,19 bits por peso (clase Q5_K_S); la cabeza de salida se mantiene en int8 y el error relativo maximo de cuantizacion es de cerca del 5,4%. El contenedor ocupa 23,6 GiB (25.345.798.144 bytes) y declara 60 capas, dimension oculta de 5376 y un contexto de entrenamiento de 262.144 tokens.

Su relevancia practica es doble: por un lado reduce un modelo de 31B a un tamano manejable en una GPU de 32 GB, y por otro el drafter MTP ya horneado permite activar decodificacion especulativa con una sola opcion de configuracion, con ganancias de throughput declaradas de hasta 65-70 tok/s frente a 30-35 tok/s sin MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4` (`Gemma4ForConditionalGeneration`) |
| Parametros totales | 31B (segun denominacion del modelo base; no se detalla el desglose exacto) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens (contexto de entrenamiento declarado en el contenedor) |
| Tipos de cuantizacion | w5 asimetrica unsigned-5 (`codes=u5`, `zero=u8`, `group=128`, `scale=f16`), ~5,19 bpw; cabeza de salida en int8; KV cache opcional en i8 |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (derivado de Gemma) |
| Formato de pesos | `.rad` (contenedor Radiance RAD2, little-endian) |

Datos adicionales del contenedor: 1093 tensores de pesos (23,60 GiB), drafter MTP (`gemma4_assistant`) incluido bajo el prefijo `draft.`, receta de cuantizacion embebida y vocabulario de 262.144 tokens. SHA256 del archivo `.rad`: `c6d984503185fb487351e67cceadcee2ec9252828073c016e42874410c8bb10c`.

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de la familia Gemma 4 (`Gemma4ForConditionalGeneration`), con 60 capas y dimension oculta de 5376, afinado por TheDrummer sobre google/gemma-4-31B-it. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si el finetune empleo RLHF o DPO; esos datos corresponden al modelo base y al finetune original, no al contenedor cuantizado.

La innovacion tecnica del contenedor es la integracion del drafter MTP (multi-token prediction) de TheDrummer/Artemis-31B-v1.2-MTP dentro del propio archivo `.rad`, fusionado mediante `rad-convert --draft-model`. Esto habilita decodificacion especulativa sin necesidad de un archivo separado ni del checkpoint fuente. La cuantizacion se realiza con una receta RTN de 7 lineas sobre rejilla asimetrica u5, con grupo de 128 y escala f16, y se conserva la cabeza de salida en int8 para limitar la perdida de calidad en la distribucion de vocabulario. El contenedor exige Radiance 2.7.0 o superior, con soporte para la arquitectura `gemma4` y para los kernels GEMM de int5 asimetrico.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto de hasta 262.144 tokens.
- Modo de razonamiento (thinking): la plantilla de chat de Gemma 4 desactiva `enable_thinking` por defecto, pero la configuracion de ejemplo lo activa y parsea el canal de pensamiento en `reasoning_content`; se puede desactivar por peticion con `"reasoning_effort": "none"`.
- Decodificacion especulativa mediante drafter MTP integrado, activada automaticamente con `num-speculative-tokens: auto`.
- Capacidades multimodales potenciales derivadas de `Gemma4ForConditionalGeneration`, si bien la informacion disponible no detalla que modalidades estan soportadas en este contenedor.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat de largo contexto: con 262.144 tokens de ventana, el modelo puede mantener conversaciones extensas o procesar documentos completos en una sola pasada, lo que resulta adecuado para analisis de contratos, informes tecnicos o expedientes largos.
- Generacion asistida en produccion con baja latencia: el drafter MTP integrado permite alcanzar 65-70 tok/s en 2x AMD Radeon AI PRO R9700, adecuado para aplicaciones interactivas donde la velocidad de respuesta es critica.
- Despliegue en una unica GPU de 32 GB: al ocupar 23,6 GiB, cabe en tarjetas como RTX 5090 o Radeon AI PRO R9700 con contexto moderado, lo que simplifica infraestructuras de inferencia de un solo nodo.
- Razonamiento explicito en tareas complejas: activando el modo thinking, el modelo emite un canal de razonamiento separado (`reasoning_content`) util para depuracion, auditoria de respuestas o tareas de analisis que requieren trazas intermedias.
- Despliegue con tensor parallelism para alto rendimiento: con `tp: 2` en dos GPU se puede ampliar el contexto util o aumentar el throughput, adecuado para servicios multi-usuario.
- Reconstruccion y auditoria de la cuantizacion: la receta embebida y el archivo `.recipe` permiten reproducir el contenedor desde el checkpoint fuente con `rad-convert`, util para equipos que necesitan verificar la integridad del proceso.
- Sustitucion de llama.cpp en stacks Radiance: para equipos que ya usan Radiance, este contenedor ofrece la misma calidad con hasta 20 tok/s adicionales respecto a llama.cpp con el mismo drafter MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican datos de rendimiento en terminos de throughput medidos en 2x AMD Radeon AI PRO R9700 con `tp: 2`:

| Motor | Sin MTP | Con MTP |
|---|---|---|
| llama.cpp | ~30-35 tok/s | ~50 tok/s |
| Radiance | ~30-35 tok/s | ~65-70 tok/s |

La diferencia entre motores aparece solo al activar MTP; sin decodificacion especulativa, Radiance y llama.cpp sirven el modelo a velocidad practicamente identica. Con `num-speculative-tokens: auto`, Radiance alcanza hasta ~70 tok/s, unos 20 tok/s por encima de llama.cpp con el mismo modelo y el mismo drafter.

## Requisitos de hardware

- VRAM estimada: aproximadamente 23,6 GiB solo para pesos, mas la KV cache; con KV cache en i8 (`kv-cache-dtype: i8`) se reduce el consumo adicional.
- GPU recomendadas: una GPU de 32 GB (por ejemplo, RTX 5090 o AMD Radeon AI PRO R9700) para contexto moderado; dos GPU con `tp: 2` para contexto largo o mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas de 32 GB; no cabe en GPU de 24 GB sin reducir contexto o aplicar cuantizacion adicional.
- Opciones de despliegue: Radiance 2.7.0 o superior (unico motor que soporta el formato `.rad` y los kernels w5); llama.cpp puede servir el modelo base con el mismo drafter MTP, aunque sin las ventajas de integracion.
- Latencia y throughput estimados: ~65-70 tok/s con MTP activo en 2x Radeon AI PRO R9700; ~30-35 tok/s sin MTP; el valor exacto depende de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hummsel/artemis-31b-v1.2-w5-mtp-radiance | 31B | 262.144 | `.rad` (w5, ~5,19 bpw) | Gemma Terms of Use | Drafter MTP integrado; 23,6 GiB |
| TheDrummer/Artemis-31B-v1.2 | 31B | 262.144 (heredado de Gemma 4) | safetensors (no disponible el detalle) | No declara licencia explicita | Checkpoint fuente sin cuantizar |
| TheDrummer/Artemis-31B-v1.2-MTP | 31B + drafter | no disponible | no disponible | Gemma | Solo el drafter MTP, archivo separado |
| google/gemma-4-31B-it | 31B | 262.144 | safetensors | Gemma Terms of Use | Modelo base original |

La comparativa se limita a los modelos de la misma familia porque la informacion disponible no incluye alternativas de otros autores con caracteristicas equivalentes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Gemma 4, hereda los sesgos del modelo base y del finetune, no documentados aqui.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el error relativo maximo de cuantizacion del 5,4% puede introducir degradaciones adicionales frente al checkpoint original.
- Limitaciones de contexto o idioma: el contexto maximo declarado es de 262.144 tokens, pero el rendimiento con contextos largos depende de la VRAM disponible; los idiomas soportados no estan documentados.
- Restricciones de licencia: el contenedor se distribuye bajo Gemma Terms of Use, con atribucion a Google y TheDrummer; el finetune intermedio no declara licencia explicita en Hugging Face, lo que introduce incertidumbre juridica para uso comercial.
- Dependencia de Radiance 2.7.0 o superior: el formato `.rad` no es portable a otros motores sin conversion; llama.cpp puede servir el modelo base pero no aprovecha la integracion del contenedor.
- Configuracion de MTP: si se elimina o se pone a `0` la opcion `num-speculative-tokens`, el modelo sigue funcionando pero pierde toda la ganancia de velocidad del drafter.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia publica de uso en produccion ni de validacion independiente de la calidad del contenedor.
- El modelo base declara arquitectura `Gemma4ForConditionalGeneration`, pero la informacion disponible no detalla que capacidades multimodales estan efectivamente operativas tras la cuantizacion.

## Enlaces

- Hugging Face del contenedor: https://huggingface.co/hummsel/artemis-31b-v1.2-w5-mtp-radiance
- Modelo base (finetune): https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- Drafter MTP: https://huggingface.co/TheDrummer/Artemis-31B-v1.2-MTP
- Modelo base original de Google: https://huggingface.co/google/gemma-4-31B-it
