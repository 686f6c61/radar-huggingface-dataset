# casanovalonso/Qwen4-35B-A3B-Pumita-2.75bpw

## Resumen

Qwen4-35B-A3B-Pumita-2.75bpw es una cuantizacion de precision mixta del modelo MoE Qwen/Qwen4-35B-A3B (35.000 millones de parametros totales, aproximadamente 3.000 millones activos por token) publicada por el usuario casanovalonso. El pack emplea el formato propietario `.basalt` de la cadena de herramientas Pumita/Caldera, orientada a inferencia en GPU AMD Radeon mediante ROCm/HIP. El archivo completo ocupa 27.337.869.216 bytes (unos 27,3 GB) y promedia 2,75 bits por peso en las proyecciones de expertos enrutados.

La relevancia de esta ficha es acotada pero tecnica: demuestra una estrategia de cuantizacion asimetrica por capas y expertos que permite ejecutar un MoE de 35B en una GPU de consumo de 16 GiB (RX 9070 XT) apoyandose en lecturas directas desde SSD para la tabla de embeddings. No es un modelo nuevo, sino un artefacto de despliegue especializado con requisitos de software muy estrictos.

La ficha se redacta a partir de la informacion publicada en la model card; los datos no presentes se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen/Qwen4-35B-A3B) |
| Parametros totales | ~35B (modelo base) |
| Parametros activos | ~3B (modelo base, segun nomenclatura A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada; la configuracion de referencia arranca con contexto 1024 |
| Tipos de cuantizacion | Precision mixta: Q4 escalar en proyecciones seleccionadas, H64 en el resto; media de 2,75 bpw en expertos enrutados; secciones no enrutadas procedentes de Caldera STQ 3.000 bpw |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propietario Pumita/Caldera; requiere lector con soporte H64 y lector v8 mixto) |
| Tamano del archivo | 27.337.869.216 bytes |
| SHA256 | e1eed0da8419714b5cfad3271d80eaf62e1b830138e1f6350db9f32d417bce23 |
| Seccion de expertos | 10,31 GiB |
| Tabla de embeddings | 10,73 GiB por capa, con lecturas directas desde SSD en la configuracion de referencia |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. Esta publicacion no entrena el modelo: parte de los pesos en BF16 de Qwen/Qwen4-35B-A3B (revision c93e56b88723044caa5fb44d752795e41f7a0cc8) y aplica una cuantizacion de precision mixta calibrada con activaciones.

La estrategia de cuantizacion es asimetrica por experto dentro de cada capa: los 32 expertos seleccionados con mayor frecuencia durante la calibracion usan Q4 escalar en las tres proyecciones (gate, up y down); los siguientes 96 usan Q4 solo en la proyeccion down; y los 128 restantes usan H64 en todas las proyecciones. Las secciones no enrutadas provienen de la base Caldera STQ de 3,000 bpw para 16 GB. El resultado es una media redondeada de 2,75 bits por peso en el bloque de expertos enrutados, metadatos incluidos. El contenido y el formato son identicos a los del archivo previo `Qwen4-H64-Mixed-3x275.basalt` del mismo autor, por lo que los usuarios existentes pueden reutilizarlo o renombrarlo localmente.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). El paquete cuantizado no incorpora entrenamiento adicional, solo calibracion de activaciones para asignar precision.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B (las capacidades concretas del base no se detallan en la informacion proporcionada).
- Razonamiento multi-paso y soporte de agentes: no confirmado explicitamente en la model card; depende de las capacidades del base.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles; la model card no lista idiomas.
- Capacidades de vision o audio: no disponibles.
- Modo de pensamiento (thinking): no disponible; la model card no menciona etiquetas think.
- Ejecucion local en GPU AMD Radeon mediante ROCm/HIP con el runtime Caldera.
- Tokenizador embebido dentro del archivo `.basalt`.
- No es compatible con cargadores estandar de Transformers ni con GGUF.

## Casos de uso

- Inferencia local en GPU de consumo AMD: el pack esta disenado para ejecutar un MoE de 35B en una RX 9070 XT de 16 GiB con 32 GiB de RAM del sistema, usando lecturas directas desde SSD para la tabla de embeddings de 10,73 GiB por capa. Es el caso de uso principal documentado.
- Laboratorio de cuantizacion de precisión mixta: sirve como referencia reproducible para investigar el impacto de asignar Q4 selectivo a expertos frecuentes frente a H64 en el resto, con metricas de perplejidad y divergencia KL publicadas.
- Evaluacion de runtimes HIP/ROCm: util para probar el lector v8 mixto y el soporte H64 de Caldera en Windows x64 con ROCm/HIP 7.2.1.
- Despliegue de un asistente de chat local con API: la guia del autor cubre un chat API local y una regresion de cinco peticiones, adecuada para entornos de un solo usuario con contexto inicial de 1024 tokens.
- Comparativa de esquemas de compresion: el autor publica una comparacion frente a Pumita 2,25 bpw y frente a STQ, lo que permite medir el compromiso entre tamano en disco y calidad (perplejitud y KL).
- Prototipado de pipelines de agentes en hardware no NVIDIA: para equipos con GPU AMD donde no hay soporte practico de GGUF/vLLM, este pack ofrece una via de ejecucion aunque con requisitos de software propietarios.
- Validacion de integridad de artefactos: el SHA256 publicado permite verificar descargas en pipelines de aprovisionamiento automatizado.

## Benchmarks y rendimiento

Los datos publicados son comprobaciones de desarrollo, no benchmarks completos. El propio autor advierte que las entradas reutilizadas no establecen precision de benchmark completo ni paridad con BF16.

| Metrica | Valor | Notas |
|---|---|---|
| Perplejidad | 4,97541 | Sobre entradas de desarrollo reutilizadas |
| Divergencia KL frente a BF16 | 0,10889 nats | 8.128 posiciones evaluadas |
| MMLU zero-shot (subconjunto) | 372/456 | Subconjunto reducido, no benchmark completo |
| Comparativa con Pumita 2,25 bpw | No disponible en cifras | Enlace publicado por el autor |
| Comparativa con STQ | No disponible en cifras | Referenciada en el repositorio de experimentos |

No se han publicado resultados de benchmarks completos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el sistema de referencia usa una RX 9070 XT de 16 GiB; el archivo completo pesa 27,3 GB, por lo que parte de los pesos debe residir en RAM del sistema o leerse desde disco. La seccion de expertos ocupa 10,31 GiB y la tabla de embeddings 10,73 GiB por capa con lecturas directas desde SSD.
- RAM del sistema: 32 GiB en la configuracion de referencia.
- GPU recomendadas: AMD Radeon RX 9070 XT (16 GiB) es la unica confirmada. No hay datos para otras GPU AMD ni para NVIDIA.
- GPU de consumo: si, cabe en una RX 9070 XT de 16 GiB con el runtime Caldera y las lecturas desde SSD indicadas.
- Opciones de despliegue: exclusivamente el runtime Caldera con el lector v8 mixto y soporte H64, sobre Windows x64 con ROCm/HIP 7.2.1. No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers estandar.
- Latencia y throughput: no disponibles; la model card menciona advertencias de temporizacion en el repositorio de experimentos, pero no publica cifras.
- Configuracion inicial recomendada: un usuario, contexto 1024, lectura directa desde SSD para la tabla de embeddings.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pumita-2.75bpw | ~35B totales / ~3B activos | No disponible | `.basalt` | Apache 2.0 | Este pack; 27,3 GB en disco; perplejidad 4,97541 |
| Qwen4-35B-A3B-Pumita-2.25bpw | ~35B totales / ~3B activos | No disponible | `.basalt` | Apache 2.0 | Variante de menor precision del mismo autor; cifras no disponibles |
| Qwen4-H64-Mixed-3x275.basalt (Trellis H64 Caldera) | ~35B totales / ~3B activos | No disponible | `.basalt` | Apache 2.0 | Contenido identico a este pack segun el autor |
| Qwen/Qwen4-35B-A3B (BF16) | ~35B totales / ~3B activos | No disponible | safetensors | Apache 2.0 | Modelo base sin cuantizar; referencia de calidad |

No se dispone de datos de benchmarks comparativos publicados entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario: el archivo `.basalt` requiere el lector v8 mixto con soporte H64 de Caldera; no se puede abrir con Transformers, GGUF, llama.cpp, vLLM ni Ollama.
- Dependencia de plataforma: la unica configuracion documentada es Windows x64 con ROCm/HIP 7.2.1 y GPU AMD Radeon; no hay soporte ni instrucciones para Linux o NVIDIA.
- Calidad no garantizada: el autor advierte explicitamente que las metricas de desarrollo (perplejidad 4,97541, KL 0,10889 nats, MMLU 372/456 en subconjunto) no establecen paridad con BF16 ni precision de benchmark completo.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser una cuantizacion agresiva (2,75 bpw en expertos), es esperable degradacion respecto a BF16, pero no se aportan datos.
- Contexto limitado en la configuracion de referencia: se arranca con 1024 tokens; no se documenta la longitud maxima soportada por el runtime.
- Idiomas: no se especifican los idiomas soportados; no se puede asumir cobertura multilingue sin verificar el modelo base.
- Licencia: Apache 2.0 en el pack, pero el uso comercial esta sujeto tambien a la licencia del modelo base Qwen4-35B-A3B y a los avisos de terceros incluidos en el repositorio (THIRD_PARTY_NOTICES.md).
- Rendimiento en produccion: no hay cifras de latencia ni throughput; la lectura directa desde SSD para la tabla de embeddings puede convertirse en cuello de botella con concurrencia.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validacion independiente.
- Advertencia de integridad: verificar el SHA256 publicado antes de usar el archivo; el autor incluye un ejemplo de comprobacion con Get-FileHash.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Pumita-2.75bpw
- Descarga directa del archivo `.basalt`: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Pumita-2.75bpw/resolve/main/Qwen4-35B-A3B-Pumita-2.75bpw.basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision BF16 usada para cuantizar: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Variante Pumita 2.25 bpw: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Pumita-2.25bpw
- Repositorio Trellis H64 Caldera (archivo identico): https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Trellis-H64-Caldera/blob/main/Qwen4-H64-Mixed-3x275.basalt
- Runtime Caldera: https://github.com/casanovaalonso/caldera
- Repositorio Pumita: https://github.com/casanovaalonso/pumita
- Guia de instalacion y chat en Windows AMD: https://github.com/casanovaalonso/pumita/blob/main/docs/qwen4-amd-windows.md
- Metodos, advertencias de temporizacion y comparativa STQ: https://github.com/casanovaalonso/pumita/blob/main/experiments/trellis_hip/QWEN_D275.md#development-measurements
- Licencia: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Pumita-2.75bpw/blob/main/LICENSE
- Avisos de terceros: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Pumita-2.75bpw/blob/main/THIRD_PARTY_NOTICES.md
