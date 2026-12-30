# florian862-art/Xing4.1-Flash-NVFP4-Basalt-Exp

## Resumen

Xing4.1-Flash-NVFP4-Basalt-Exp es una conversion comunitaria no oficial del modelo XingChen-AGI/Xing4.1-Flash a un paquete experimental en formato `.basalt` v2 con cuantizacion NVFP4 en los expertos enrutados. El modelo base es un MoE de 285.000 millones de parametros totales con 17.000 millones activos, 45 capas, arquitectura MLA (Multi-head Latent Attention) combinada con DSA e IndexShare, y una ventana de contexto nativa de 1 millon de tokens. El autor de la conversion es florian862-art, y la ficha se publica bajo licencia Apache 2.0.

El paquete esta marcado explicitamente como experimental y solo para pruebas: no cuenta con soporte oficial en la rama `main` de Basalt, requiere compilar la rama experimental `feat/xing41-mvp`, y necesita GPU NVIDIA Blackwell (`sm_120`/`sm_121`, CUDA 13+). El contenedor ocupa 151,62 GiB (162,8 GB) y esta pensado para sistemas con 192 GB o mas de RAM y una o dos GPU Blackwell con al menos 16 GB de VRAM cada una.

Su relevancia es acotada pero tecnica: permite evaluar localmente un MoE de gran escala con cuantizacion de 4 bits en expertos enrutados y tronco denso en Q8_0, algo poco habitual en modelos de este tamano. No obstante, al tratarse de un MVP sin calibracion, con un solo slot y sin decodificador especulativo, debe considerarse una pieza de investigacion y no un artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con MLA (Multi-head Latent Attention), DSA e IndexShare; 45 capas; 42 capas MoE con 256 expertos cada una |
| Parametros totales | 285.000 millones (285B) |
| Parametros activos | 17.000 millones (17B) |
| Longitud de contexto | 1.048.576 tokens nativos (1M); configuracion de ejemplo a 32.768 tokens |
| Tipos de cuantizacion | NVFP4 en expertos enrutados; Q8_0 en proyecciones del tronco denso; BF16 en embeddings; F32 en normas y routers |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` v2 (contenedor propio de Basalt); tamano 151,62 GiB / 162,8 GB |

## Arquitectura y entrenamiento

El modelo base Xing4.1-Flash emplea una arquitectura MoE con atencion MLA, DSA (atención dispersa o mecanismo equivalente segun la nomenclatura del autor) e IndexShare, distribuida en 45 capas, de las cuales 42 son capas MoE con 256 expertos enrutados. El modelo activa 17B de los 285B parametros totales por token, lo que reduce el coste de inferencia frente a un modelo denso de ese tamano. La ventana de contexto nativa alcanza 1M de tokens.

Esta conversion concreta no realiza entrenamiento ni ajuste: segun la model card, aplica unicamente una conversion determinista de formato y empaquetado en `.basalt` v2, sin calibracion, sin fine-tuning y sin reentrenamiento. Los expertos enrutados se cuantizan a NVFP4 mediante RTN directo (round-to-nearest) sin calibracion ni compresion STQ-Trellis, mientras que las proyecciones del tronco denso se mantienen en Q8_0, los embeddings en BF16 y las normas y routers en F32. En el MVP se omite el decodificador especulativo MTP de la capa 45 (no hay `--spec`) y todavia no se ha implementado la captura de CUDA graphs. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion de su dataset.

## Capacidades

- Generacion de texto en ingles y chino, con soporte nativo de contexto largo (hasta 1M de tokens segun el modelo base).
- Razonamiento y modo de pensamiento segun los parametros de muestreo recomendados por el autor del modelo base (escenarios de razonamiento, agente/codigo y general).
- Generacion de codigo y uso en escenarios de agente, con parametros de muestreo especificos para codigo y agentes.
- Capacidad de arquitectura MoE con 256 expertos por capa, orientada a un equilibrio entre calidad y coste de inferencia.
- Soporte de contexto extendido con cache KV en FP8 e IndexShare (aproximadamente 3,70 GiB a 128K de contexto y 0,93 GiB a 32K).
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, vision, audio ni agentes multi-paso; el modelo base podria tenerlo, pero esta ficha solo puede confirmar lo indicado en la model card de la conversion.

## Casos de uso

- Evaluacion tecnica de cuantizacion NVFP4 en MoE de gran escala: investigadores que quieran medir la degradacion de calidad de cuantizar expertos enrutados a 4 bits frente al modelo base en BF16, usando el contenedor `.basalt` como banco de pruebas reproducible.
- Pruebas de inferencia local en hardware Blackwell: desarrolladores con una o dos GPU Blackwell y 192 GB o mas de RAM que quieran validar el soporte experimental de `xing41` en la rama `feat/xing41-mvp` de Basalt antes de que se integre en `main`.
- Procesamiento de documentos largos en ingles y chino: con contexto nativo de 1M de tokens, el modelo puede analizar libros, expedientes o codebases extensos en una sola pasada, aunque en el MVP la configuracion de ejemplo limita el contexto a 32.768 tokens.
- Generacion de codigo asistida en entornos de laboratorio: los parametros recomendados para agente/codigo (temperatura 0,8, top_p 0,95, repetition_penalty 1,05) permiten probar el modelo en tareas de programacion, siempre que se asuma que es una version experimental sin garantias.
- Investigacion sobre arquitecturas MLA + DSA + IndexShare: el paquete permite estudiar el comportamiento de estas tecnicas de atencion y compresion de cache KV en un modelo de 285B con cuantizacion agresiva.
- Benchmarking de infraestructura de servidores: el paquete incluye configuracion de servidor local (puerto 8080, pool de 20 workers) que sirve para medir latencia, throughput y consumo de memoria en configuraciones peer de dos GPU.
- Validacion de pipelines de cuantizacion comunitaria: otros autores de conversiones pueden usar este MVP como referencia para empaquetar modelos MoE en `.basalt` v2 con NVFP4 y Q8_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes, ni comparaciones numericas con el modelo base en BF16. Tampoco se documentan latencias ni throughput medidos.

## Requisitos de hardware

- VRAM estimada: el contenedor completo ocupa 151,62 GiB; la model card recomienda 192 GB o mas de RAM del sistema y una o dos GPU NVIDIA Blackwell con al menos 16 GB de VRAM cada una, en modo `peer` para dos GPU.
- Cache KV: aproximadamente 3,70 GiB con `--kv fp8` a 128K de contexto y 0,93 GiB a 32K.
- GPU recomendadas: NVIDIA Blackwell con `sm_120` o `sm_121` (por ejemplo, serie RTX 50 o equivalente Blackwell) y CUDA 13 o superior. No se indica compatibilidad con A100, H100 ni RTX 4090, que no son Blackwell.
- Cabe en GPU consumer: si, en GPU Blackwell consumer con 16 GB o mas de VRAM, aunque el modelo completo requiere descargar 162,8 GB y disponer de 192 GB de RAM.
- Opciones de despliegue: motor Basalt en la rama experimental `feat/xing41-mvp` del repositorio `jesdga95/basalt`, con archivo `basalt_config.json` y servidor HTTP local en el puerto 8080. No se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles.
- Latencia y throughput: no disponibles. El MVP no incluye captura de CUDA graphs ni decodificador especulativo MTP, lo que previsiblemente reduce el rendimiento frente a una implementacion completa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xing4.1-Flash-NVFP4-Basalt-Exp (este) | 285B totales / 17B activos | 1M nativos (32K en config de ejemplo) | Apache 2.0 | Hugging Face, formato `.basalt` v2 | Conversion experimental no oficial, solo pruebas, requiere Blackwell |
| XingChen-AGI/Xing4.1-Flash (base) | 285B totales / 17B activos | 1M nativos | No disponible en la informacion | Hugging Face | Modelo original sin cuantizar; referencia de calidad |
| Alternativas MoE de tamano comparable | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la informacion proporcionada |

No se han encontrado en la informacion proporcionada modelos comparables con datos verificados de parametros, contexto y licencia; la unica comparacion solida es frente al modelo base del que deriva esta conversion.

## Limitaciones y advertencias

- Estado experimental y sin soporte: no esta integrado en la rama `main` de Basalt; requiere compilar `feat/xing41-mvp` y puede cambiar o desaparecer sin aviso.
- Solo para pruebas: la model card lo etiqueta como `testing-only` y lo entrega tal cual, sin garantia ni soporte.
- Hardware muy restrictivo: exige GPU NVIDIA Blackwell (`sm_120`/`sm_121`) y CUDA 13+, lo que excluye A100, H100 y RTX 4090.
- Limitaciones del MVP: un solo slot (`max_slots = 1`), sin decodificador especulativo MTP de la capa 45 (`--spec`), sin captura de CUDA graphs.
- Cuantizacion sin calibracion: NVFP4 aplicado por RTN directo, sin calibracion ni compresion STQ-Trellis, por lo que la degradacion de calidad frente al modelo base no esta cuantificada.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; al ser una cuantizacion agresiva de 4 bits en expertos, el riesgo puede ser mayor que en el modelo base.
- Idiomas: solo ingles y chino; no se documenta soporte de castellano ni de otros idiomas.
- Sesgos: no se proporciona informacion sobre sesgos conocidos del modelo base ni de la conversion.
- Licencia: Apache 2.0 permite uso comercial, pero la propia model card desaconseja su uso en produccion por el estado experimental y la falta de soporte.
- Afiliacion: conversion comunitaria no afiliada ni respaldada por China Telecom Artificial Intelligence Technology (Beijing) Co., Ltd., XingChen-AGI ni los mantenedores de Basalt.
- Contexto en la practica: aunque el modelo base soporta 1M de tokens, la configuracion de ejemplo del paquete limita `max-context` a 32.768 tokens.
- Descarga y almacenamiento: 162,8 GB de descarga y 192 GB de RAM recomendados, lo que limita su uso a equipos de gama alta o servidores.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/florian862-art/Xing4.1-Flash-NVFP4-Basalt-Exp
- Modelo base: https://huggingface.co/XingChen-AGI/Xing4.1-Flash
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Licencia del paquete: https://huggingface.co/florian862-art/Xing4.1-Flash-NVFP4-Basalt-Exp/blob/main/LICENSE
- Archivo de pesos: https://huggingface.co/florian862-art/Xing4.1-Flash-NVFP4-Basalt-Exp/blob/main/Xing4.1-Flash-NVFP4.basalt
- Perfil del autor: https://huggingface.co/florian862-art
- Apoyo al autor (Ko-fi): https://ko-fi.com/florian862art
- Paper referenciado en los tags: arxiv:2611.22115 (no se dispone de URL verificada en la informacion proporcionada)
