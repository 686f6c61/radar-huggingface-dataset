# gj-tobisako/Inkling-2-Mini-Unbound-Fast-mixB-2-3bit-GGUF

## Resumen

Inkling-2-Mini-Unbound-Fast-mixB-2-3bit-GGUF es una cuantizacion GGUF de 2-3 bits del modelo nokeepai/Inkling-2-Mini-Unbound, una variante "unbound" (abliterated, sin rechazo de peticiones) del modelo original thinkingmachines/Inkling-2-Mini. El autor de la cuantizacion es gj-tobisako, que aplica la receta mixB del fork inkling-fast de llama.cpp desarrollado por hridaya423. El modelo es multimodal (image-text-to-text) y cuenta con 26.900.857.344 parametros totales, lo que lo situa en la categoria de modelos de ~27B con arquitectura de mezcla de expertos (MoE), segun se deduce de la nomenclatura de tensores de expertos (ffn_*_exps) y del flag --pad-exps empleado en la cuantizacion.

El objetivo de esta publicacion es permitir la ejecucion de un modelo de ~27B multimodal en GPU de consumo mediante una cuantizacion agresiva y selectiva: los expertos en capas concretas se reducen a IQ2_S, IQ3_XXS o IQ4_NL, mientras que las capas no expertas se mantienen en Q6_K y los embeddings de tokens en Q8_0, alcanzando una media de 3,39 bits por peso (BPW) y un fichero de 10.520 MiB. Esto permite ejecutarlo con ~11,5 GB de VRAM en una RTX 4070 SUPER de 12 GB con contexto de 64K.

Es relevante ahora porque demuestra una tecnica de cuantizacion mixta por tipo de tensor que hace viable un modelo multimodal de gran tamano en hardware de consumo, a costa de requerir un fork especifico de llama.cpp (inkling-fast) y de asumir los riesgos de un derivado sin censura. La model card incluye ademas una advertencia de seguridad sobre campanas de malware que distribuyen GGUFs falsos que se hacen pasar por versiones "uncensored" de Inkling 2 Mini.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal image-text-to-text; inferida de los tensores ffn_*_exps y del pipeline declarado |
| Parametros totales | 26.900.857.344 (~26,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256K segun la configuracion de ejecucion documentada (64K en la medicion principal; 256K con KV q4_0) |
| Tipos de cuantizacion | GGUF mixta: expertos IQ2_S / IQ3_XXS / IQ4_NL, resto Q6_K, token embedding Q8_0; media 3,39 BPW; KV cache q8_0 o q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (sujeta a las licencias de los modelos base) |
| Formato de pesos | GGUF (fichero principal de 11.043.480.544 bytes) + proyector de vision mmproj BF16 de 641.805.984 bytes |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de lo inferible de los nombres de tensores: se trata de un transformer con capas de mezcla de expertos (tensores ffn_*_exps por bloque), con 24 bloques identificados en la receta de cuantizacion (blk.0 a blk.23). El pipeline declarado es image-text-to-text, con un proyector de vision separado (mmproj) en BF16 procedente de ggml-org/Inkling-2-Mini-GGUF. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica destacable de esta publicacion no esta en el entrenamiento sino en la cuantizacion: se aplica una matriz de importancia (imatrix) calculada sobre el modelo original (no sobre el derivado Unbound) y se asignan tipos de tensor distintos por rango de capas. Las capas 6-17 usan IQ3_XXS en los expertos, las capas 18-21 usan IQ3_XXS solo en ffn_down_exps, las capas 22-23 usan IQ4_NL, y el resto de expertos cae a IQ2_S. El flag --pad-exps y el motor inkling-fast son necesarios para que el modelo cargue, lo que implica que no funciona con llama.cpp oficial. La variante Unbound procede de nokeepai y es una version abliterated del modelo original de thinkingmachines.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag "conversational".
- Procesamiento de imagenes y texto conjuntamente (image-text-to-text) mediante el proyector de vision incluido.
- Modo sin censura: no rechaza peticiones ilegales o daninas, segun advierte explicitamente la model card.
- Soporte de plantilla de chat Jinja (flag --jinja en la ejecucion documentada).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidad de razonamiento y codigo: no confirmada en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local multimodal en GPU de consumo: el modelo cabe en una RTX 4070 SUPER de 12 GB con contexto de 64K y ~11,5 GB de VRAM, lo que permite desplegar un modelo de ~27B con vision en un equipo de escritorio sin GPU profesional.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede emplearse para extraer y describir contenido de capturas, diagramas o documentos escaneados en un pipeline local, con el proyector de vision BF16 incluido.
- Conversacion multi-turno con contexto largo: la configuracion documentada soporta hasta 256K de contexto con KV cache q4_0, adecuada para asistentes que manejan historiales extensos o ficheros grandes.
- Experimentacion en investigacion sobre alineacion y seguridad: al ser un derivado abliterated, sirve para estudiar el comportamiento de modelos sin rechazo en entornos controlados y aislados.
- Despliegue con llama-server como backend compatible con endpoints: el tag endpoints_compatible y el uso de --jinja permiten integrarlo en herramientas que consumen una API compatible con OpenAI.
- Pruebas de cuantizacion extrema: util para evaluar la degradacion de calidad de una receta mixta de 2-3 bits frente al modelo BF16, comparando con la imatrix original.
- Prototipado de agentes de codigo en local: la model card menciona su uso con OpenCode como agente de codigo, con la advertencia de configurar confirmacion de comandos desconocidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card indica que las cifras de KLD y top-1 publicadas para mixB por el autor de inkling-fast se midieron sobre el modelo original censurado, no sobre este derivado Unbound.

Rendimiento de inferencia medido por el autor (Windows 11, RTX 4070 SUPER 12 GB, driver 610.88, una sola ejecucion):

| Configuracion | VRAM | Decode | Prompt |
|---|---|---|---|
| 64K contexto | ~11,5 GB | ~58 tok/s | ~1.500-1.750 tok/s |
| 256K contexto (KV q4_0, -ub 512, algunos expertos en CPU) | no disponible | ~45 tok/s | ~1.400 tok/s |

## Requisitos de hardware

- VRAM estimada: ~11,5 GB para contexto de 64K con KV cache q8_0; el fichero pesa 10.520 MiB y el proyector de vision 612 MiB adicionales.
- GPU recomendadas: RTX 4070 SUPER 12 GB es la unica medida documentada; por tamano, cualquier GPU con 12 GB o mas de VRAM deberia poder ejecutarlo con contexto reducido. Para contexto de 256K se necesitan mas recursos o descargar parte de los expertos a CPU.
- Cabe en GPU de consumo de 12 GB (confirmado por el autor en RTX 4070 SUPER). En GPUs de 8 GB seria necesario descargar mas capas a CPU.
- Opciones de despliegue: exclusivamente llama-server del fork inkling-fast de llama.cpp (commit 273fae833). No funciona con llama.cpp oficial ni, por tanto, con Ollama o vLLM en su forma estandar.
- Comando de referencia: llama-server con -ngl 99, -fa on, --jinja, -c 65536, -b 512, -ub 512, -ctk q8_0, -ctv q8_0, -np 1 y -ot "blk\.(22|23)\.ffn_.*_exps=CPU".
- Latencia y throughput: ~58 tok/s de decodificacion y ~1.500-1.750 tok/s de procesamiento de prompt a 64K en la maquina medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-Fast-mixB-2-3bit (este) | ~26,9B | 64K-256K | GGUF 3,39 BPW | Apache-2.0 | Requiere fork inkling-fast; sin censura |
| nokeepai/Inkling-2-Mini-Unbound | no disponible | no disponible | safetensors/BF16 | Apache-2.0 | Modelo base sin cuantizar; sin censura |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Apache-2.0 | Modelo original censurado |
| bartowski/nokeepai_Inkling-2-Mini-Unbound-GGUF | ~26,9B | no disponible | GGUF (BF16 y otras) | Apache-2.0 | Cuantizaciones estandar, compatibles con llama.cpp oficial |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura (abliterated): no rechaza peticiones ilegales o daninas. El uso es responsabilidad del usuario y requiere medidas de control en produccion.
- Requiere un fork no oficial de llama.cpp (inkling-fast); no funciona con llama.cpp oficial, Ollama ni vLLM estandar, lo que limita su portabilidad y mantenimiento.
- La cuantizacion de 2-3 bits en los expertos degrada la calidad respecto al BF16; no hay mediciones de KLD sobre este derivado concreto.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero esperable en cuantizaciones agresivas.
- La imatrix se calculo sobre el modelo original censurado, no sobre el derivado Unbound, lo que puede no ser optimo para este.
- Advertencia de seguridad: existen campanas de malware que distribuyen GGUFs falsos que se hacen pasar por versiones "uncensored" de Inkling 2 Mini, ocultando un RAT de Windows tras los datos de tensores y modificando la plantilla de chat para imprimir comandos PowerShell. Este repositorio declara no estar relacionado; el autor publica hashes SHA256 para verificacion.
- No ejecutar comandos que el modelo genere sin relacion con la peticion (PowerShell al inicio de respuestas, lectura del fichero .gguf, decodificacion Base64, descargas y ejecucion). Configurar confirmacion de comandos desconocidos en agentes de codigo.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Licencia Apache-2.0 sujeta a las licencias de los modelos base; verificar condiciones antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/gj-tobisako/Inkling-2-Mini-Unbound-Fast-mixB-2-3bit-GGUF
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Fork llama.cpp inkling-fast: https://github.com/hridaya423/llama.cpp/tree/inkling-fast
- Reproduccion de la receta: https://github.com/GridJapan/gInkling2Mini-Fast-mixB-2-3bit
- GGUFs de bartowski: https://huggingface.co/bartowski/nokeepai_Inkling-2-Mini-Unbound-GGUF
- GGUFs e imatrix de ggml-org: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
