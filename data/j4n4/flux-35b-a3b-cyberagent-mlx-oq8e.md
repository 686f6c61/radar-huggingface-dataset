# j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ8e

## Resumen

Flux-35B-A3B-CyberAgent-MLX-oQ8e es una distribucion cuantizada en formato MLX del modelo j4n4/Flux-35B-A3B-CyberAgent, un fine-tune de Qwen4-35B-A3B orientado a ciberseguridad y a la ejecucion autonoma de tool calling. El modelo base combina una arquitectura MoE de 35,04B parametros en el backbone de lenguaje con 3B parametros activos, una tabla N-gram PLE/Engram de 20,48B parametros, una torre de vision de 0,45B y una cabeza MTP (multi-token prediction) de 0,86B para decodificacion especulativa. En total, 56,82B parametros logicos.

Esta variante concreta ha sido generada con oMLX v0.8.5 aplicando cuantizacion mixta `oQ8e`, que combina asignacion de bits por sensibilidad de capa, una imatrix de pesos reales de 1024x512, reajuste de escalas y sesgos por minimos cuadrados ponderados y refinamiento de codigo por Hessiano. El resultado es una precision efectiva de 8,736 bpw (8,495 bpw en el backbone de lenguaje) con un checkpoint de 62,08 GB repartido en 13 shards safetensors y 3.260 tensores.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de casi 57B parametros con vision, tool calling y modo dual de ciberseguridad en Apple Silicon, reduciendo el uso de RAM residente a unos 36,36 GiB gracias al offload de la tabla N-gram a SSD NVMe. Esta pensado para desarrolladores que trabajan en equipos Mac con memoria unificada y necesitan un modelo de agentes local sin depender de GPU dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tabla N-gram PLE/Engram, torre de vision y cabeza MTP (multi-token prediction) |
| Parametros totales | 56,82B (35,04B backbone MoE + 20,48B N-gram Engram + 0,45B vision + 0,86B MTP) |
| Parametros activos | 3B (MoE del backbone de lenguaje) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8e (mixta: affine 8-bit g=64, N-gram affine 8-bit g=32, affine 8-bit g=128, BF16 para componentes preservados) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 13 shards, 3.260 tensores |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) en el que solo se activan 3B parametros por token sobre un backbone de 35,04B. Sobre esa base se anaden tres componentes: una tabla N-gram PLE/Engram de 20,48B parametros que actua como memoria de recuperacion y puede mapearse desde SSD; una torre de vision de 0,45B que habilita la entrada image-text-to-text; y una cabeza MTP de 0,86B que implementa decodificacion especulativa (Lightning MTP). El fine-tune esta orientado a ciberseguridad y a tool calling autonomo en modo dual (`off` / `high`).

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La conversion a MLX se realizo con oMLX v0.8.5 mediante cuantizacion mixta `oQ8e`, que asigna bits por sensibilidad de capa, usa una imatrix de pesos reales de 1024x512 en streaming, reajusta escalas y sesgos con minimos cuadrados ponderados y refina el codigo con informacion de Hessiano. Se preservan en BF16 los componentes criticos: tabla N-gram, torre de vision y cabeza MTP.

## Capacidades

- Generacion de texto y razonamiento sobre un backbone MoE de 35B con 3B activos.
- Tool calling / function calling verificado en la variante MLX.
- Modo dual de ciberseguridad (`off` / `high`) verificado.
- Capacidades de agente y razonamiento multi-paso orientadas a tareas de seguridad.
- Procesamiento image-text-to-text gracias a la torre de vision de 0,45B.
- Decodificacion especulativa mediante cabeza Lightning MTP.
- Recuperacion aumentada por tabla N-gram PLE/Engram con offload a SSD.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de seguridad asistido por agente: el modelo puede encadenar tool calls para inspeccionar artefactos, consultar fuentes y razonar sobre hallazgos, aprovechando el modo dual de ciberseguridad y el soporte verificado de tool calling.
- Automatizacion de triaje de alertas: con 3B parametros activos por token y decodificacion MTP, resulta viable procesar flujos continuos de eventos en un Mac de sobremesa sin GPU dedicada.
- Asistente de respuesta a incidentes en local: el offload de la tabla N-gram a SSD permite mantener el modelo residente en unos 36 GiB de RAM, adecuado para entornos con requisitos de confidencialidad que no pueden enviar datos a la nube.
- Analisis de capturas y diagramas: la torre de vision habilita la entrada image-text-to-text para interpretar pantallas, diagramas de red o capturas de trafico junto a instrucciones en texto.
- Desarrollo de herramientas de seguridad: el modelo puede integrarse como backend en pipelines que requieran function calling estructurado, con la cabeza MTP acelerando la generacion en respuestas largas.
- Prototipado en Apple Silicon: desarrolladores con M1 Max o superiores pueden servir el modelo con `omlx serve` en el puerto 8000 y validar flujos de agente antes de desplegar en infraestructura mayor.
- Investigacion sobre MoE con memoria externa: la combinacion de backbone MoE, tabla Engram offloadable y MTP ofrece un banco de pruebas para estudiar el equilibrio entre RAM residente, latencia y calidad.

## Benchmarks y rendimiento

La model card solo publica mediciones locales en Apple Silicon (M1 Max 64 GB con offload de la tabla N-gram a SSD):

| Metrica | Valor |
|---|---|
| Prefill en caliente | 221,0 tok/s |
| Decodificacion | 43,4 tok/s |
| Memoria Metal maxima | 35,91 GiB |
| Modo dual (`off` / `high`) | Verificado |
| Tool calling | Verificado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- RAM residente con offload SSD de la tabla N-gram: aproximadamente 36,36 GiB.
- RAM residente sin offload: aproximadamente 57,82 GiB (checkpoint completo en memoria).
- Espacio en disco: 62,08 GB para los 13 shards safetensors.
- Hardware de referencia validado: Apple Silicon M1 Max con 64 GB de memoria unificada.
- Cabe en equipos Apple Silicon con memoria unificada de 64 GB o superior; no esta pensado para GPU consumer tipo RTX 4090 por el formato MLX y el volumen de memoria.
- Despliegue recomendado: `omlx serve j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ8e --port 8000`, activando SSD N-gram Offload y Lightning MTP.
- Throughput medido: 221,0 tok/s en prefill y 43,4 tok/s en decodificacion sobre M1 Max 64 GB.
- Otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles para este formato MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Flux-35B-A3B-CyberAgent-MLX-oQ8e | 56,82B totales / 3B activos | no disponible | MLX safetensors 8-bit mixto | apache-2.0 | Vision, MTP, Engram con offload SSD |
| Flux-35B-A3B-CyberAgent-MLX-bf16 | 56,82B totales / 3B activos | no disponible | MLX BF16 | apache-2.0 | Variante sin perdida, mayor huella de memoria |
| Flux-35B-A3B-CyberAgent-MLX-oQ6e | 56,82B totales / 3B activos | no disponible | MLX 6-bit mixto | apache-2.0 | Menor huella, mayor perdida de precision |
| Flux-35B-A3B-CyberAgent (Transformers) | 56,82B totales / 3B activos | no disponible | safetensors BF16 | apache-2.0 | Version original con MTP para GPU |

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo en la informacion disponible.
- Riesgo de alucinacion inherente a modelos generativos; no se documentan evaluaciones especificas de fidelidad.
- La longitud de contexto no esta indicada en la model card; conviene validarla antes de usos con ventanas largas.
- Los idiomas soportados no estan declarados; el rendimiento fuera del ingles o castellano no esta verificado.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento del fine-tune no se detallan, por lo que conviene revisar la cadena de licencias.
- El modo dual de ciberseguridad (`high`) puede producir respuestas orientadas a analisis ofensivo; debe desplegarse con controles de uso y supervision.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente portable a CUDA sin reconversion.
- El offload de la tabla N-gram a SSD depende de oMLX v0.8.5 o superior; sin esa funcion la huella de RAM sube a unos 57,8 GiB.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no existe validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ8e
- Modelo base: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent
- Adaptador LoRA BF16: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-lora
- Variante MLX BF16: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-bf16
- Variante MLX oQ6e: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ6e
- Variante MLX oQ5e: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ5e
- Variante MLX oQ4e: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ4e
- Papers, blogs o repos adicionales: no disponibles en la informacion proporcionada.
