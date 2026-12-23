# milk-labs/Honey-30B-Muse-Glimmer-1.5-E8

## Resumen

Honey-30B-Muse-Glimmer-1.5-E8 es un modelo de generacion de texto derivado de meta-models/Muse-Glimmer-1.5-30B, publicado por milk-labs con licencia Apache-2.0. Su rasgo distintivo no es la arquitectura base, sino el metodo de compresion: combina transformadas de Hadamard aleatorizadas de 512 puntos con cuantizacion en retículo E8×E8 de 16 dimensiones, empaquetando grupos de 16 pesos en un unico codigo de 50-56 bits. El resultado es un artefacto completo de 12,50 GiB en disco, un 57 % menor que la version E8 sin empaquetar (28,84 GiB).

El modelo subyacente es un transformer de 52 capas con 27.855B parametros de texto (el nombre "30B" proviene del modelo multimodal original, del que aqui se eliminan el codificador de imagen y el proyector). Sobre esa base se aplico un LoRA de rango 16 en las proyecciones de atencion (260 proyecciones), entrenado durante 40 pasos sobre HuggingFaceSwarms/FineSwarms-Math y ya fusionado en los pesos. La perplexity de validacion con el adaptador activo bajo de 1,5912 a 1,4521 antes de la fusion y recuantizacion.

Su relevancia es doble: por un lado, demuestra una via de cuantizacion de lattice distinta de las habituales (GPTQ, AWQ, bitsandbytes) con verificacion bit a bit de 417/417 matrices tras empaquetar y desempaquetar; por otro, es un caso practico de distribucion de un modelo de ~28B en un espacio de 12,5 GiB, aunque a costa de requerir un runtime propio (el codec Honey) que ni Transformers ni MLX-LM estandar pueden decodificar directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, 52 capas; configuracion upstream de tipo multimodal (vision) pero release solo texto |
| Parametros totales | 27,855B (modelo de texto); 26,51B en 417 matrices lineales cuantizadas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | E8×E8 lattice quantization de 16 dimensiones con Hadamard aleatorizado de 512 puntos; indices de 50-56 bits por vector; escalas de fila en FP16; formato empaquetado honey-e8xe8-v1; 8-bit (segun tag) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (conservar avisos upstream) |
| Formato de pesos | safetensors empaquetados (12 shards, 12,4060 GiB) + release GGUF separado de 15,86 GiB en milk-labs/Honey-30B-Muse-Glimmer-1.5-GGUF |

Desglose del artefacto (GiB): pesos lineales empaquetados 9,8984; normas BF16 0,0026; embeddings BF16 2,5049; 12 shards 12,4060; release completo 12,5041.

## Arquitectura y entrenamiento

La base es el transformer Muse-Glimmer-1.5-30B de 52 capas. Honey sustituye las matrices lineales (417 matrices, 26,51B parametros) por representaciones en retículo E8×E8: cada vector de 16 pesos se transforma con una matriz de Hadamard aleatorizada de 512 puntos y se codifica en un indice de anchura fija. Dos familias de matrices necesitan 52 bits porque su codebook exacto excede la capacidad de 51 bits. Todas las matrices empaquetadas reconstruyen exactamente las coordenadas cuantizadas originales, las ganancias y las escalas de fila FP16, segun la verificacion del exportador (417/417 matrices).

El ajuste fino es un LoRA de rango 16 limitado a atencion, entrenado 40 pasos sobre FineSwarms-Math, fusionado en 260 proyecciones. La perplexity de held-out bajo de 1,5912 a 1,4521 con el adaptador activo en la comparacion previa a la fusion y recuantizacion; la perplexity del checkpoint fusionado distribuido no se ha medido. El release GGUF anade una segunda etapa de cuantizacion con perdida para compatibilidad, por lo que sus salidas pueden diferir del release E8. La revision base del modelo es 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa.

## Capacidades

- Generacion de texto autoregresiva en modo solo texto; el release no acepta imagenes (sin codificador ni proyector).
- Razonamiento y matematicas: el ajuste se realizo sobre FineSwarms-Math, con mejora medida de perplexity en ese dominio.
- Conversacional (pipeline_tag text-generation, tag conversational).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Investigacion en cuantizacion de lattice: el modelo sirve como referencia reproducible para comparar E8×E8 frente a GPTQ/AWQ/bitsandbytes en un transformer de 52 capas, con verificacion bit a bit de la reconstruccion y perplexity medida en FineSwarms-Math.
- Evaluacion de codecs de pesos comprimidos: util para validar pipelines de empaquetado/desempaquetado (formato honey-e8xe8-v1) y medir el coste real de memoria en runtime frente al tamano en disco.
- Experimentos de ajuste fino sobre modelos comprimidos: el flujo LoRA rango 16 en atencion, fusionado y recuantizado, es replicable como plantilla para adaptar modelos cuantizados a dominios matematicos.
- Inferencia en CPU de bajo presupuesto: el quickstart de referencia corre en Linux x86-64 con 4 nucleos y 16 GiB de RAM (RSS pico de 11,583 GiB en la prueba de humo), apto para entornos sin GPU donde el objetivo es correccion, no velocidad.
- Generacion de continuaciones cortas y verificacion de integridad: el loader de referencia emite exactamente el numero de tokens solicitado con decodificacion greedy, adecuado para smoke tests de releases (las pruebas con "The capital of France is" y "The capital of Japan is" produjeron " Paris." y " Tokyo.").
- Despliegue via GGUF en Ollama o llama.cpp: para entornos que priorizan compatibilidad sobre fidelidad numerica, el release GGUF de 15,86 GiB incluye Modelfile y checksums y no requiere descargar los pesos E8.
- Base para desarrollos de runtime propios: el codigo del codec (repositorio honey) permite integrar la decodificacion E8 en servidores personalizados, aunque hoy el loader MLX solo ha pasado pruebas cortas en CPU Linux y Apple silicon/Metal es experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos cuantitativos son:

| Metrica | Valor |
|---|---|
| Perplexity held-out FineSwarms-Math (adaptador activo, pre-fusion) | 1,4521 (frente a 1,5912 sin adaptador) |
| Matrices verificadas bit a bit tras empaquetar/desempaquetar | 417/417 |
| Reduccion de tamano vs. E8 sin empaquetar (28,84 GiB) | 57 % |
| Prueba de humo (3 prompts, 2 tokens, 4 nucleos CPU) | 828,3 s, RSS pico 11,583 GiB |

## Requisitos de hardware

- VRAM/RAM estimada: el release E8 ocupa 12,5041 GiB en disco; en inferencia, 9,9010 GiB de matrices empaquetadas y normas si residen en memoria, mas 2,5049 GiB de embeddings mapeados en memoria (memory-mapped). El uso real depende de paginas mapeadas, buffers de capa desempaquetados, activaciones, longitud de secuencia, batch y runtime. No se establece un minimo de RAM.
- Prueba verificada: Linux x86-64, 4 nucleos CPU, limite de 16 GiB de memoria, RSS pico 11,583 GiB.
- GPU recomendadas: no disponibles en la informacion proporcionada. El loader de referencia es solo CPU; MLX en Apple silicon y Metal es experimental.
- Cabe en GPU consumer: no disponible (no se documenta ruta GPU funcional).
- Opciones de despliegue: runtime Honey (generate_packed.py, codec compilado con GCC/OpenMP, Python 3.12, uv); GGUF para Ollama y llama.cpp (release separado de 15,86 GiB); loader MLX (experimental). Transformers y MLX-LM estandar no pueden decodificar las matrices empaquetadas.
- Latencia y throughput: el loader CPU de referencia no tiene KV cache ni parada temprana por EOS y recalcula el prefijo completo por 52 capas en cada paso; puede tardar minutos por token. La prueba de humo no establece throughput ni memoria para contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Honey-30B-Muse-Glimmer-1.5-E8 | 27,855B texto | No disponible | safetensors empaquetados E8×E8 (12,50 GiB) | Apache-2.0 | Hugging Face + runtime Honey |
| Honey-30B-Muse-Glimmer-1.5-GGUF | 27,855B texto | No disponible | GGUF con cuantizacion adicional (15,86 GiB) | Apache-2.0 | Hugging Face, Ollama/llama.cpp |
| Muse-Glimmer-1.5-30B (base) | 30B (multimodal) | No disponible | Pesos BF16 sin empaquetar | No disponible | meta-models |
| E8 sin empaquetar (artefacto de referencia) | 27,855B texto | No disponible | E8 sin comprimir (28,84 GiB) | Apache-2.0 | Referencia del autor |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, tamano, formato y licencia.

## Limitaciones y advertencias

- Runtime propietario: los pesos no son cargables con Transformers ni MLX-LM estandar; requieren el codec Honey o el GGUF alternativo.
- El release GGUF anade una cuantizacion con perdida adicional, por lo que las salidas pueden diferir del release E8; la evaluacion de perplexity solo cubre el E8.
- Perplexity del checkpoint fusionado y recuantizado distribuido: no medida; la mejora de 8,74 % corresponde al adaptador activo antes de fusionar.
- Solo texto: la configuracion upstream aun declara arquitectura de vision, pero el release no acepta imagenes (sin codificador ni proyector).
- Sin KV cache en el loader de referencia: coste por token muy alto (minutos por paso en CPU) y sin parada temprana por EOS; no apto para produccion interactiva tal cual.
- La prueba de humo (3 prompts, 2 tokens) no valida contextos largos, batches grandes ni estabilidad numerica extendida.
- Sesgos conocidos: no disponibles. Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Idiomas soportados: no disponibles.
- Licencia Apache-2.0: uso comercial permitido, pero deben conservarse los avisos upstream (NOTICE del repositorio).
- El recuento de parametros del Hub (11,97B elementos almacenados, incluidos bytes empaquetados y escalas) no refleja el tamano real del modelo (27,855B); no debe usarse para estimar VRAM.
- El adaptador swarm_lora.safetensors ya esta fusionado: no debe cargarse de nuevo.
- Apple silicon y Metal: experimentales; solo hay pruebas cortas en CPU Linux.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/milk-labs/Honey-30B-Muse-Glimmer-1.5-E8
- Release GGUF: https://huggingface.co/milk-labs/Honey-30B-Muse-Glimmer-1.5-GGUF
- Repositorio del codec y runtime: https://github.com/milk-labs-ai/honey
- Documentacion de runtimes (MLX): https://github.com/milk-labs-ai/honey/blob/224fb183793bc768d4854f01225d6eb13edfa356/docs/RUNTIMES.md#mlx
- Checkpoint fijado con manifiesto verificado: https://huggingface.co/milk-labs/Honey-30B-Muse-Glimmer-1.5-E8/tree/7698363c2cfba38bbfa19438ca61043409a7cdb6
- Modelo base: meta-models/Muse-Glimmer-1.5-30B
- Dataset de ajuste: HuggingFaceSwarms/FineSwarms-Math
