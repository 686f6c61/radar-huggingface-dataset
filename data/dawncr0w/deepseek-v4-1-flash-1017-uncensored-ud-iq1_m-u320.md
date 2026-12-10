# dawncr0w/DeepSeek-V4.1-Flash-1017-Uncensored-UD-IQ1_M-U320

## Resumen

DeepSeek V4.1 Flash 1017 U320 es un pack de inferencia para el motor Basalt derivado de DeepSeek V4.1 Flash, el modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por DeepSeek. En concreto, se trata de una versión podada a nivel de expertos: conserva 320 de los 384 expertos enrutados en cada una de las 40 capas MoE, lo que reduce el pack de 259,97 GB a 237,94 GB. La conversión reconstruye el layout de expertos y del router a partir de los IDs seleccionados, sin entrenamiento adicional.

El modelo parte de una cadena de derivaciones: el checkpoint base DeepSeek V4.1 Flash 1017, una edición de alineación "uncensored" de dealignai, una cuantización UD-IQ1_M empaquetada para Basalt por klee100 y, finalmente, esta poda U320 publicada por dawncr0w. La licencia declarada es MIT y el formato de pesos es propietario del motor Basalt (fichero `.basalt`), no safetensors ni GGUF.

Su relevancia es práctica: demuestra la viabilidad de ejecutar un MoE de gran tamaño con contexto de 262.144 tokens en una única GPU de consumo (RTX 5090) y 64 GB de RAM, usando caché de expertos en SSD y FP8 para el KV cache. No obstante, se trata de un artefacto experimental con cero descargas y sin evaluación de calidad publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), 40 capas MoE, 384 expertos enrutados por capa en el modelo fuente; esta version retiene 320 por capa |
| Parametros totales | no disponible (el modelo fuente no declara el recuento en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configurado en las pruebas) |
| Tipos de cuantizacion | UD-IQ1_M (cuantizacion del pack fuente, heredada); KV cache en FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con capas de mezcla de expertos: 40 capas MoE con 384 expertos enrutados cada una en el modelo fuente. Esta version aplica una poda estructurada de expertos que reduce el conjunto a 320 por capa, manteniendo los bytes de pesos originales de la cuantizacion UD-IQ1_M de klee100. La seleccion de expertos parte del keep-set U312 de Patrick Devaney (312 expertos por capa) y anade ocho mas por capa mediante el ranking estandar de Basalt, con un bonus de 64 posiciones para candidatos del keep-set REAP256 de BUCKHU. El conversion reconstruye el layout de expertos y del router segun los IDs retenidos.

No hubo entrenamiento adicional ni ajuste fino en esta conversion: es puramente un reempaquetado y poda de pesos. El modelo fuente incorpora una edicion de alineacion "abliterated" de dealignai, de modo que hereda ese comportamiento. La innovacion tecnica destacable no esta en el modelo sino en el sistema de despliegue: Basalt permite servir el pack con un presupuesto de RAM residente configurable (por ejemplo, 20-34 GiB) y un sidecar de expertos en SSD NVMe, ademas de decodificacion especulativa opcional (`--spec`), FP8 KV y perfil de colocacion de expertos.

## Capacidades

- Generacion de texto autoregresiva con contexto largo (hasta 262.144 tokens configurados).
- Razonamiento y generacion de codigo heredados del modelo base DeepSeek V4.1 Flash (no evaluados en esta ficha).
- Recuperacion de informacion en contextos muy largos: las pruebas locales reportan 3/3 marcadores recuperados con prompts de ~261.000 tokens.
- Comportamiento "uncensored" heredado de la edicion de dealignai: sin salvaguardas de salida integradas.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Procesamiento de documentos extensos: ingerir contratos, expedientes o bases de codigo de cientos de miles de tokens en una sola ventana y hacer preguntas de recuperacion, aprovechando el contexto de 262.144 tokens.
- Investigacion sobre poda de expertos: comparar la calidad de la variante de 320 expertos frente al modelo completo de 384 para estudiar el impacto del pruning en el router y en la salida.
- Despliegue en hardware de consumo: servir un MoE grande en una unica RTX 5090 con 64 GB de RAM y SSD NVMe, usando el presupuesto de cache residente para equilibrar latencia y memoria.
- Analisis de corpus largos offline: tareas de resumen o extraccion sobre lotes de documentos donde el throughput no es critico (11-27 tok/s de generacion) pero el contexto si.
- Experimentacion con motores de inferencia alternativos: validar el motor Basalt y sus opciones (FP8 KV, perfiles de expertos, sidecar directo) frente a vLLM o llama.cpp en escenarios de memoria restringida.
- Investigacion sobre alineacion y seguridad: estudiar el comportamiento de un modelo abliterated en entornos controlados, aplicando salvaguardas en la capa de aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas mediciones son de rendimiento de inferencia local (Windows, RTX 5090, 64 GB RAM, un slot de 262.144 tokens, KV en FP8):

| Build de Basalt 0.7.2 | Tokens de entrada | Tokens de salida | Prefill (tok/s) | Generacion (tok/s) | Marcadores recuperados |
|---|---:|---:|---:|---:|---:|
| Build local de prefill, solo pack | 261.541 | 128 | 2.896,1 | 11,9 | 3/3 |
| Build optimizado, sidecar directo | 261.511 | 512 | 3.243,6 | 19,8 | 3/3 |
| Build optimizado, sidecar directo | 256.873 | 2.043 | 3.879,1 | 26,6 | 3/3 |

Las filas optimizadas usaron un build de Basalt parcheado localmente, un presupuesto de expertos residentes de 34 GiB y un sidecar en SSD generado. El test de marcadores solo mide recuperacion en esos prompts y no estima calidad general de codigo o razonamiento.

## Requisitos de hardware

- Almacenamiento: 237,94 GB para el pack `.basalt`, mas espacio para la cache de descarga del cliente. El sidecar de expertos duplica bytes de expertos ya presentes en el pack.
- VRAM: no disponible de forma explicita; las pruebas usaron una RTX 5090 con KV en FP8 y 262.144 tokens de contexto.
- RAM del sistema: 64 GB en las pruebas; el presupuesto de cache residente de expertos se configura entre 20 y 34 GiB (`--resident-budget-gib`), con reserva de RAM (`--ram-reserve-mib`).
- GPU: NVIDIA Blackwell (RTX 5090) validada; otras GPU no estan documentadas.
- Almacenamiento de apoyo: SSD NVMe recomendado para el sidecar de expertos (`--ple-io direct`).
- Despliegue: exclusivamente mediante el motor Basalt (`basalt serve`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: prefill de 2.896-3.879 tok/s y generacion de 11,9-26,6 tok/s en las condiciones descritas, con un solo slot de peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek V4.1 Flash 1017 (base) | no disponible | no disponible | safetensors (upstream) | no disponible | Hugging Face (deepseek-ai) |
| DeepSeek V4.1 Flash 1017 Uncensored UD-IQ1_M (klee100) | no disponible | no disponible | pack Basalt | MIT (segun esta ficha) | Hugging Face |
| DeepSeek V4.1 Flash 1017 U312 Thor (Patrick Devaney) | no disponible | no disponible | pack Basalt | no disponible | Hugging Face |
| Este U320 (dawncr0w) | 320/384 expertos por capa | 262.144 | `.basalt` | MIT | Hugging Face |

Los recuentos de parametros, contextos y resultados de benchmarks de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La poda de expertos altera que expertos puede seleccionar el router; la salida y la calidad pueden diferir del modelo fuente de 384 expertos.
- No hay evaluacion de calidad publicada (ni benchmarks ni evaluaciones humanas); el unico test es de recuperacion de marcadores en prompts concretos.
- El modelo hereda el comportamiento abliterated de la edicion de dealignai: no incluye salvaguardas de salida y requiere controles en la capa de aplicacion.
- El pack esta atado al motor Basalt y a su version; el perfil de colocacion de expertos debe mantenerse emparejado con el pack porque hace referencia a IDs de expertos reempaquetados.
- Requiere ~238 GB de almacenamiento mas cache y sidecar, y un SSD NVMe para un rendimiento aceptable.
- El throughput de generacion es bajo (11-27 tok/s) y el despliegue validado usa un unico slot de peticion, lo que limita su uso en produccion concurrente.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue.
- Repositorio con cero descargas y cero likes: sin validacion por parte de la comunidad.
- Aunque la licencia declarada es MIT, conviene verificar la cadena de licencias upstream (DeepSeek, dealignai, klee100) antes de un uso comercial.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/dawncr0w/DeepSeek-V4.1-Flash-1017-Uncensored-UD-IQ1_M-U320
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Edicion uncensored (dealignai): https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8
- Pack cuantizado fuente (klee100): https://huggingface.co/klee100/DeepSeek-V4.1-Flash-1017-Uncensored-Basalt/tree/752771a908e5914c811459e1a08d88b21b13c985
- Keep-set U312 (Patrick Devaney): https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-Thor/blob/8f74959686ce96a7cbbeaf10083528dbec41f6b6/keepset.json
- Keep-set REAP256 (BUCKHU): https://huggingface.co/BUCKHU/DeepSeek-V4.1-Flash-1017-Uncensored-REAP256-4bit/blob/edae1de0857f17108c802473a1fbff5e457601ce/keepset_mean_k256.json
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
