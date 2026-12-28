# Alex-CT/Qwen3.6-35B-A3B-pas8r8-dv64k-GGUF

## Resumen

Qwen3.6-35B-A3B-pas8r8-dv64k-GGUF es una cuantizacion en formato GGUF del modelo Qwen3.6-35B-A3B, publicada por el usuario Alex-CT y orientada especificamente a tarjetas NVIDIA de arquitectura Pascal (Quadro P-series, GTX 10-series y Tesla P-series). El modelo base es un transformer MoE de Qwen con 35.639.469.184 parametros totales y aproximadamente 3B activos, distribuido bajo licencia Apache-2.0.

La cuantizacion emplea GPTQ para los pesos de expertos en IQ4_XS (93 % de los pesos totales), Q8_0 para tensores densos, router y embeddings, y Q5_K para la cabeza de salida, con una matriz de importancia (imatrix) generada por Unsloth. El paquete incluye ademas un proyector multimodal (mmproj) que habilita la entrada de imagenes (pipeline image-text-to-text), asi como una cabeza de borrador (draft head / MTP) embebida para decodificacion especulativa.

Su relevancia reside en que permite ejecutar un modelo MoE de 35B con capacidades multimodales en GPUs Pascal sin unidades tensor de ultima generacion, aprovechando la unidad de enteros de 8 bits (DP4A) mediante el fork llama.cpp-pascal. El modelo cabe en dos tarjetas de 16 GB y alcanza velocidades de generacion de 133-138 tokens/s segun las mediciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según modelo base Qwen3.6-35B-A3B) |
| Parametros totales | 35.639.469.184 (~35,6B) |
| Parametros activos | ~3B (MoE) |
| Longitud de contexto | no disponible (ejemplos de uso con 8.192 tokens y prompts de ~7.650 tokens) |
| Tipos de cuantizacion | IQ4_XS (expertos, GPTQ), Q8_0 (densos, router, embeddings), Q5_K (cabeza de salida); proyector en Q8_0; cache K y V en IQ4_NL en las pruebas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos (MoE) con 35,6B parametros totales y unos 3B activos por token. La model card del autor no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no estan disponibles en la informacion proporcionada.

La aportacion especifica de esta publicacion es la cuantizacion: los pesos de expertos (93 % del total) se cuantizan en IQ4_XS mediante GPTQ con una matriz de importancia de Unsloth, mientras que tensores densos, router y embeddings se mantienen en Q8_0 y la cabeza de salida en Q5_K. Ademas se integra una cabeza de borrador (draft head, tipo MTP) dentro del propio archivo GGUF para decodificacion especulativa, y se distribuye un proyector separado (mmproj) que habilita la entrada de imagenes. La cuantizacion esta disenada para aprovechar la unidad de enteros de 8 bits (DP4A) de las GPUs Pascal.

El autor publica metricas de divergencia KL frente al modelo original en BF16: 0,0125 de media en chats reales (20.475 tokens, 95,9 % de coincidencia en la primera eleccion), 0,0665 en codigo (24.570 tokens, 95,9 %) y 0,0152 en Wikipedia (8.190 tokens, 94,6 %). Las medianas son de 0,0029, 0,0013 y 0,0063 respectivamente, con cache K y V en IQ4_NL y contexto de 8.192 tokens.

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta conversational).
- Entrada de imagenes (pipeline image-text-to-text) gracias al proyector mmproj incluido.
- Razonamiento y generacion de codigo en el modelo base Qwen3.6-35B-A3B (según su identidad de modelo base; no detallado en la model card de esta cuantizacion).
- Decodificacion especulativa mediante la cabeza de borrador MTP integrada en el archivo GGUF.
- Ejecucion en GPUs Pascal mediante el fork llama.cpp-pascal con soporte DP4A.
- Capacidades de tool calling, uso de agentes y multilingues: atribuibles al modelo base, pero no documentadas en la informacion proporcionada.
- Modo thinking: no disponible como dato.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPUs Pascal: el modelo puede servirse con llama-server en configuraciones de una o dos tarjetas (por ejemplo, 2 x P6000 de 24 GB o 2 x P5000 de 16 GB) para equipos que no disponen de GPUs mas modernas.
- Asistente conversacional multimodal: combinando el GGUF con el proyector mmproj, el modelo puede atender consultas con imagenes adjuntas en entornos de escritorio o intranet con llama-server expuesto en localhost:8080.
- Generacion de codigo en pipelinas de desarrollo internas: el autor reporta divergencia KL baja en textos de codigo (0,0665 de media, 95,9 % de coincidencia en la primera eleccion), lo que lo hace adecuado para autocompletado y generacion asistida en entornos con VRAM limitada.
- Servicio multiusuario ligero: el ejemplo de arranque usa `-np 4` (cuatro slots paralelos) y `--spec-type draft-mtp`, suficiente para un pequeno equipo con peticiones concurrentes y baja latencia.
- Investigacion en cuantizacion: la publicacion incluye comparativas de KLD frente a una version anterior (pas8r8 de diciembre de 8) con textos y ajustes identicos, util para investigar el impacto de la cuantizacion en MoE y MTP.
- Prototipado de aplicaciones de vision y lenguaje: la combinacion de image-text-to-text con un modelo de 3B activos permite iterar rapidamente en demos con imagenes sobre hardware modesto.
- Evaluacion comparativa de decodificacion especulativa: permite medir el efecto de la cabeza draft-mtp sobre el rendimiento real (el autor reporta 133-138 tokens/s de escritura).

## Benchmarks y rendimiento

El autor publica metricas de divergencia KL frente al modelo en BF16 y mediciones de velocidad, que se reproducen a continuacion.

| Texto | Tokens | Media (archivo anterior) | Media (este archivo) | Cambio | Mediana (este archivo) | Misma primera eleccion |
|---|---|---|---|---|---|---|
| Chats reales | 20.475 | 0,0142 | 0,0125 | -12 % | 0,0029 | 95,9 % |
| Codigo | 24.570 | 0,0808 | 0,0665 | -18 % | 0,0013 | 95,9 % |
| Wikipedia | 8.190 | 0,0159 | 0,0152 | -4 % | 0,0063 | 94,6 % |

| Tarjetas | Lectura (tokens/s) | Escritura (tokens/s) |
|---|---|---|
| 2 x Quadro P6000 (24 GB, con overclock) | 2.843 | 138,5 |
| 2 x Quadro P5000 (16 GB, con overclock) | 2.390 | 133,6 |

Las pruebas de velocidad usan un prompt de ~7.650 tokens, 400 tokens generados con la cabeza draft y la mediana de tres respuestas tras arranque limpio. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo principal de 20,1 GB se ajusta en dos tarjetas de 16 GB según el autor; el proyector mmproj ocupa 0,5 GB adicionales. La cache K y V en las pruebas se almacena en IQ4_NL.
- GPUs objetivo: Quadro P-series, GTX 10-series y Tesla P-series (arquitectura Pascal con DP4A). El autor mide con 2 x Quadro P6000 (24 GB) y 2 x Quadro P5000 (16 GB), ambos con overclock.
- No es compatible ni esta probado con llama.cpp original: requiere el fork llama.cpp-pascal (link en enlaces).
- Despliegue: llama-server del fork con `-ngl 99`, `-sm tensor` para repartir cada capa entre dos tarjetas y `-np 4` para cuatro slots paralelos; se indica `--fit on -c 0 --spec-type draft-mtp`.
- Latencia y throughput: 2.843 tokens/s de lectura y 138,5 tokens/s de escritura en 2 x P6000; 2.390 tokens/s y 133,6 tokens/s en 2 x P5000 (mediciones del autor con prompt de ~7.650 tokens).
- Opciones adicionales como Ollama o TGI: no documentadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Este GGUF (Alex-CT, Qwen3.6-35B-A3B-pas8r8-dv64k-GGUF) | ~35,6B | ~3B | no disponible | Apache-2.0 | Cuantizacion IQ4_XS/Q8_0/Q5_K para Pascal con mmproj y draft head MTP |
| Qwen/Qwen3.6-35B-A3B (base) | ~35,6B | ~3B | no disponible | Apache-2.0 | Modelo original; pesos completos, mismo rendimiento de referencia BF16 |
| Archivo anterior pas8r8 (8 de diciembre) | ~35,6B | ~3B | no disponible | no disponible (presumiblemente Apache-2.0) | Version previa de la misma cuantizacion; KLD medio peor (0,0142 en chats, 0,0808 en codigo) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Compatibilidad restringida: requiere el fork llama.cpp-pascal; no ha sido probado con llama.cpp original, por lo que no funciona en herramientas estandar que dependan de ese runtime.
- Orientado a Pascal: aprovecha la unidad DP4A de tarjetas Pascal; su comportamiento en otras arquitecturas no esta documentado.
- La cuantizacion introduce divergencia frente al BF16 (KLD media de hasta 0,0665 en codigo, aunque con mediana de 0,0013), con riesgo de diferencias en tareas sensibles a la precisión numerica.
- Idiomas soportados: no disponible en la informacion proporcionada; conviene validar el multilingüismo antes de usarlo en produccion.
- Longitud de contexto: no disponible; las pruebas del autor usan 8.192 tokens de contexto y prompts de ~7.650 tokens, por lo que el rendimiento en contextos mas largos no esta documentado.
- Sesgos y riesgos de alucinacion: no documentados en la informacion proporcionada; son heredados del modelo base Qwen3.6-35B-A3B.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso; el modelo base tiene la misma licencia.
- Los datos de velocidad del autor incluyen overclock, por lo que los valores reales en equipos de serie pueden ser inferiores.
- Capacidades de tool calling y agentes: atribuibles al modelo base, pero no verificadas en esta model card; conviene probarlas antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Alex-CT/Qwen3.6-35B-A3B-pas8r8-dv64k-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Fork llama.cpp-pascal: https://github.com/AlexSkellington/llama.cpp-pascal
