# davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2-MultilingualFix-v3.2

## Resumen

Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2-MultilingualFix-v3.2 es una cuantizacion comunitaria del modelo MoE Qwen4-35B-A3B de Qwen, publicada por el usuario davetha, empaquetada en el formato de contenedor Radiance y orientada a hardware ROCm/RDNA4. El contenedor combina expertos cuantizados a 4 bits con calibracion GPTQ (IQ4R-V4), un cabezal de borrador DFlash2 de RadixArk para decodificacion especulativa y una LoRA de LPFchan (Multilingual-Fix v3.2, rango 37, solo `lm_head`, fuerza 1,0) fusionada antes de la cuantizacion.

El modelo parte de Qwen4-35B-A3B, una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que permite inferencia con un coste computacional equivalente a un modelo mucho menor pese al tamano del repositorio. La propuesta del build es ofrecer una ruta practica de despliegue en GPU de consumo (dos Radeon R9700, 24 GB cada una, con tensor parallel 2) con ventana de contexto de 200.000 tokens y KV en int8, corrigiendo la tendencia del modelo base a mezclar ingles en respuestas en idiomas con alfabeto latino.

Es relevante ahora porque documenta una estrategia completa de optimizacion para IA local en GPUs AMD: cuantizacion calibrada, decodificacion especulativa y correccion multilingue en un unico contenedor, con una evaluacion de divergencia KL publicada. Sin embargo, la informacion disponible es escasa en specs nativas (idiomas, contextos oficiales) y el modelo tiene una adopcion marginal (41 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer, con cabezal borrador DFlash2 para decodificacion especulativa |
| Parametros totales | 35.000 millones (nombre del modelo base: Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones (segun denominacion A3B del modelo base) |
| Longitud de contexto | 200.000 tokens (configuracion de servicio incluida, con KV en int8); el modelo base no consta en la informacion disponible |
| Tipos de cuantizacion | Cuantizacion IQ4R-V4 de 4 bits calibrada con GPTQ (expertos) y KV cache en int8; cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponibles en la ficha; el ajuste Multilingual-Fix v3.2 menciona correccion de ingles mezclado en lenguas de alfabeto latino y un detector para turco |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor Radiance (`.rad`), con YAML de configuracion de servicio y recetas asociadas |
| Tamano del repositorio | 42,8 GB |
| Libreria | Radiance (conversion con `rad-convert` de Radiance 2.13.0; probado en 2.9.0) |
| Hardware previsto | ROCm, RDNA4 (ej. Radeon R9700), tensor parallel 2 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos. Sobre el se aplican tres modificaciones comunitarias en serie: primero se fusiona la LoRA Multilingual-Fix v3.2 (rank 37, `lm_head` unicamente, strength 1,0) sobre el cabezal de salida antes de cuantizar; despues se cuantizan los expertos a 4 bits con el esquema IQR-V4 calibrado con GPTQ; por ultimo se incorpora el cabezal borrador DFlash2 de RadixArk (Qwen4-35B-A3B-Dflash2) para decodificacion especulativa, que lee el mismo `lm_head` fusionado. Solo el `lm_head` fusionado y el borrador DFlash2 se convirtieron de nuevo; el resto del contenedor proviene sin cambios del build IQ4R-V4 + DFlash2 del mismo autor.

Segun la model card, la LoRA Multilingual-Fix v3.0 introdujo correccion de "english slips" para idiomas de alfabeto latino y un detector de turco, reduciendo la proporcion de respuestas con mezcla de ingles en aleman del 30,2 % al 11,9 % (la v2.0 la habia empeorado del 23,8 % al 30,2 % frente al modelo stock). El build emplea la v3.2. No se ha publicado informacion sobre el dataset de entrenamiento del modelo base, procesos de RLHF o DPO, ni sobre el numero de tokens de entrenamiento; esos datos no estan disponibles.

La conversion se realizo con `rad-convert` de Radiance 2.13.0 y se probo en Radiance 2.9.0 con 2x R9700 en tensor parallel 2. La model card indica que cualquier version 2.9.0 o superior es compatible.

## Capacidades

- Generacion de texto y respuesta a preguntas en el formato de servicio Radiance; la model card confirma que responde correctamente a aritmetica y genera codigo funcional.
- Razonamiento y matematicas basicas verificados en la prueba de humo del autor (no se publica benchmark formal).
- Generacion de codigo y conversaciones tecnicas, segun la evaluacion KL realizada sobre documentos de codigo, Q&A de codigo, tool calling y prosa tecnica.
- Decodificacion especulativa integrada mediante el cabezal DFlash2, que acelera la generacion en hardware compatible con Radiance.
- Soporte multilingue mejorado respecto al modelo base en lenguas de alfabeto latino, con deteccion especifica para turco, segun la LoRA fusionada. No consta la lista oficial de idiomas del modelo base.
- Soporte de tool calling: la evaluacion de calidad incluye documentos de tool calling, lo que indica que el modelo base soporta esta capacidad, aunque no se detalla en la ficha.
- No se mencionan capacidades de vision, audio ni modo de pensamiento explicito en la informacion disponible.

## Casos de uso

- Inferencia local en GPU de consume AMD (RDNA4): el contenedor esta diseñado para cargarse en dos Radeon R9700 con tensor parallel 2 mediante Radiance, permitiendo ejecutar un MoE de 35.000 millones de parametros en hardware no profesional. Es uno de los pocos builds documentados y probados para ROCm/RDNA4.
- Servicio de chat de contexto largo: la configuracion YAML incluida sirve 200.000 tokens de contexto con KV en int8, adecuada para conversaciones multi-turno extensas, analisis de documentos tecnicos largos o agentes con memoria persistente.
- Asistente de programacion en producción: el modelo genera codigo funcional y el autor lo valida sobre documentos de codigo y Q&A de codigo; el throughput de 497,6 tok/s en prompt de codigo corto con DFlash2 (tp 2) indica viabilidad para asistencia interactiva.
- Atendimiento en lenguas latinas: la LoRA Multilingual-Fix v3.2 reduce la mezcla de ingles en aleman (30,2 % a 11,9 % segun la card de la LoRA), lo que lo hace apropiado para produccion en castellano, frances, italiano o portugues, donde el modelo base tiende a insertar vocabulario en ingles.
- Evaluacion e investigacion de cuantizacion: el build publica divergencia KL frente a bf16 (0,0446 de media, 0,377 en p99, 91,6 % de coincidencia top-1 en 106.780 posiciones), lo que permite comparar esquemas IQ4R-V4 frente a cuantizaciones alternativas en un mismo pipeline.
- Agentes y flujos multi-paso con tool calling: la evaluacion de calidad incluye documentos de tool calling, y la arquitectura MoE con 3.000 millones de parametros activos mantiene latencia baja en flujos encadenados de llamadas a herramientas.
- Prototipado de despliegue especulativo: el build integra el borrador DFlash2 de RadixArk, sirviendo como referencia para medir el efecto de la decodificacion especulativa en ROCm sobre un modelo MoE cuantizado.

## Benchmarks y rendimiento

La model card no incluye benchmarks publicados (MMLU, HumanEval, GSM8K u otros). Si publica una evaluacion de divergencia KL frente a un contenedor bf16 con el evaluador integrado de Radiance (top-512 + cola), sobre 48 documentos retenidos y 106.780 posiciones puntuadas (codigo, Q&A de codigo, tool calling, prosa tecnica y documentos de ~24K tokens):

| Build | KL media | p99 | Coincidencia top-1 |
|---|---:|---:|---:|
| Este build (vs bf16 stock) | 0,0446 | 0,377 | 91,6 % |
| IQ4R-V4 stock sin LoRA (referencia) | 0,0327 | 0,323 | 93,5 % |

La mayor divergencia KL respecto al build de referencia es esperada: la LoRA cambia deliberadamente la distribucion de salida del modelo base para corregir la mezcla de idiomas. El unico dato de velocidad publicado es una prueba de humo: 497,6 tok/s en un prompt de codigo corto, flujo unico, con DFlash2 y tensor parallel 2. El autor aclara explicitamente que no es un benchmark.

## Requisitos de hardware

- VRAM estimada: el contenedor almacena 42,8 GB de pesos cuantizados (IQ4R-V4 de 4 bits sobre expertos), por lo que no cabe en una unica GPU de 24 GB sin descarga de expertos a RAM del sistema. La configuracion recomendada es 2x Radeon R9700 (24 GB cada una, 48 GB en total) con tensor parallel 2.
- En tarjetas de 24 GB, la model card indica que se reduzca `max-model-len` o se permita a Radiance colocar parte de los expertos en memoria del host.
- GPU recomendadas segun el autor: Radeon R9700 (RDNA4) en configuracion de dos unidades. La informacion disponible no detalla compatibilidad con NVIDIA (A100, H100, RTX 4090); el build esta orientado a ROCm y no se publica un road map alternativo.
- Despliegue: solo se documenta Radiance (version 2.9.0 o superior), con imagen Docker `stilldeadcode/radiance:2.9.0` y acceso a `/dev/kfd` y `/dev/dri`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `.rad` no es compatible con esos motores segun la informacion disponible.
- Latencia y throughput: 497,6 tok/s en prompt de codigo corto con DFlash2 y tp 2 (prueba de humo, flujo unico). No se publican cifras de prompt processing ni latencia primera token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware/Despliegue |
|---|---|---|---|---|---|
| Este build (davetha) | 35B totales, 3B activos | 200K (config proporcionada) | IQ4R-V4 4-bit, KV int8 | Apache-2.0 | ROCm/RDNA4, Radiance |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | No disponible | bf16 (stock) | No disponible | No disponible |
| IQ4R-V4 + DFlash2 sin LoRA (davetha) | 35B totales, 3B activos | 200K (config proporcionada) | IQ4R-V4 4-bit | Apache-2.0 | ROCm/RDNA4, Radiance |

La comparativa se limita a los dos builds del mismo autor y al modelo base; no se dispone de datos de modelos de otra organizacion (tamano, contexto, rendimiento o licencia) en la informacion proporcionada, por lo que no se incluye comparacion con alternativas externas. La diferencia entre este build y el build sin LoRA es la divergencia KL (0,0446 frente a 0,0327) y la correccion multilingue asociada a la LoRA v3.2.

## Limitaciones y advertencias

- Modelo comunitario sin evaluacion formal: los unicos datos de calidad son divergencia KL y una prueba de humo de velocidad; no hay MMLU, HumanEval, GSM8K ni evaluaciones humanas publicadas.
- Mayor divergencia respecto al bf16 que el build de referencia (0,0446 frente a 0,0327), consecuencia esperada de la LoRA fusionada, pero que implica cambios en la distribucion de salida frente al modelo stock.
- Riesgo de alucinacion no cuantificado: la informacion disponible no incluye evaluaciones de fidelidad, ni datos sobre tasas de alucinacion en lenguas distintas del ingles.
- Idiomas oficiales no disponibles: aunque se documenta la correccion de ingles mezclado en alemán y un detector de turco, no se publica la lista completa de idiomas soportados ni calidad por idioma.
- Licencia Apache-2.0 en el contenedor; conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B y la de la LoRA Multilingual-Fix v3.2, cuyos terminos no estan detallados en la informacion disponible.
- Dependencia estricta de Radiance: el formato `.rad` solo se carga con Radiance 2.9.0 o superior; no hay conversion a GGUF ni soporte documentado en vLLM, llama.cpp u otros motores.
- Requisito de hardware especifico: la configuracion documentada exige dos GPUs RDNA4 de 24 GB con ROCm; en una sola tarjeta de 24 GB se debe reducir la ventana de contexto o descargar expertos a RAM del host, con impacto en latencia.
- Adopcion muy baja: 41 descargas y 0 likes en la fecha de la ficha, sin tests de terceros.
- El nombre del modelo y la ficha emplean categorias de "thinking" y vision de manera ambigua; no se confirma ni modo de razonamiento explicito ni capacidades multimodales en la informacion disponible.
- Las recetas y configuraciones del repositorio son especificas del autor; no hay garantia de mantenimiento ni de actualizacion frente a versiones futuras de Radiance.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2-MultilingualFix-v3.2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cabezal borrador DFlash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- LoRA Multilingual-Fix (LPFchan): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Build de referencia IQ4R-V4 + DFlash2 del autor: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2
- Proyecto Radiance: https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 Discord: https://discord.gg/launch80
