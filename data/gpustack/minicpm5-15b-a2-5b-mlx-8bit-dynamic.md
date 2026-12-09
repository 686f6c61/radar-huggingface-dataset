# gpustack/MiniCPM5-15B-A2.5B-MLX-8bit-dynamic

## Resumen

MiniCPM5-15B-A2.5B-MLX-8bit-dynamic es una cuantizacion de 8 bits con precision mixta del modelo openbmb/MiniCPM5-15B-A2.5B, publicada por gpustack para su ejecucion nativa en Apple Silicon mediante MLX. Se trata de un checkpoint derivado, no de un modelo entrenado desde cero: el trabajo de gpustack consiste en comprimir los pesos originales con empaquetado affine de MLX (group_size = 64, metodo RTN) manteniendo en BF16 las capas mas sensibles a la cuantizacion, como el lm_head, los embeddings, las normas y los routers del MoE.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 15.002.556.640 parametros totales y una arquitectura identificada como minicpm5_moe. El sufijo A2.5B del nombre indica aproximadamente 2.500 millones de parametros activos por token, lo que lo situa en la categoria de modelos MoE eficientes en computo. El repositorio cuantizado ocupa 16,5 GB y se distribuye en 6 shards de safetensors, con un peso aproximado de 15,32 GiB.

La relevancia de esta ficha es practica: permite ejecutar un modelo MoE de 15B en Macs con Apple Silicon sin necesidad de GPUs dedicadas, usando Genie como motor de inferencia recomendado. La licencia Apache 2.0 del modelo base se mantiene en la cuantizacion, lo que facilita su uso comercial. No obstante, la model card no documenta idiomas soportados, datos de entrenamiento ni resultados de benchmarks, por lo que muchas especificaciones quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (minicpm5_moe) |
| Parametros totales | 15.002.556.640 |
| Parametros activos | ~2.500 millones (indicado por el sufijo A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit dynamic (preset q8-dynamic), affine group_size = 64, metodo RTN, precision mixta con BF16 en lm_head, embed_tokens, normas y routers MoE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX affine packing, 6 shards, ~15,32 GiB) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B emplea una arquitectura de mezcla de expertos con 15.000 millones de parametros totales y aproximadamente 2.500 millones activos por token. La nomenclatura minicpm5_moe confirma la familia arquitectonica, pero la informacion disponible no detalla el numero de expertos, la estrategia de enrutamiento ni la dimension oculta. La cuantizacion de gpustack preserva en BF16 los routers del MoE (mlp.gate y e_score_correction_bias), decision coherente con la sensibilidad del enrutamiento a la perdida de precision, y tambien mantiene sin cuantizar las capas de normalizacion y el lm_head.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens procesados, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del modelo base mas alla de su naturaleza MoE. La aportacion tecnica verificable de este repositorio es la cuantizacion: empaquetado affine estandar de MLX con group_size = 64, cabeceras de safetensors alineadas a 64 bytes, sin claves de relleno virtual y con overrides de precision por modulo en config.json.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline text-generation declarado.
- Razonamiento y generacion de codigo: la model card incluye un ejemplo de generacion de una funcion Fibonacci en Python.
- Eficiencia computacional por su naturaleza MoE: solo activa aproximadamente 2.500 millones de parametros por token.
- Ejecucion nativa en Apple Silicon mediante MLX, con kernels Metal y Metal 4 enrutados por hardware segun Genie.
- Cache de prefijos radix sin copia (zero-copy) en Genie, util para conversaciones con contexto compartido.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac: el modelo puede generar funciones y fragmentos de codigo directamente en el portatil, sin enviar codigo a servicios externos, gracias a su ejecucion nativa con MLX y Genie.
- Prototipado de aplicaciones conversacionales en Apple Silicon: un equipo puede levantar un endpoint local con genie serve y probar flujos multi-turno antes de comprometerse con infraestructura GPU en la nube.
- Generacion de texto en entornos con requisitos de privacidad: al ejecutarse integramente en el dispositivo, los datos no salen del equipo, lo que encaja en escenarios con datos sensibles.
- Servicio de inferencia personal con cache de prefijos: el cache radix zero-copy de Genie reduce el coste de repetir system prompts largos en aplicaciones con muchas peticiones que comparten contexto.
- Evaluacion comparativa de cuantizaciones: investigadores pueden medir la perdida de calidad de la cuantizacion 8-bit dynamic frente al modelo original en BF16 usando el mismo motor MLX.
- Educacion e investigacion sobre MoE: el checkpoint permite estudiar el comportamiento de un MoE de 15B con 2,5B activos en hardware de consumo, algo inviable con GPUs de gama alta en muchos laboratorios.
- Automatizacion de tareas de redaccion y resumen en flujos locales: integrable via CLI (genie generate) en scripts de procesamiento por lotes sin dependencia de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: ~15,32 GiB de pesos en 8-bit dynamic; el repositorio completo ocupa 16,5 GB en disco.
- Plataforma objetivo: Apple Silicon (macOS 14.0 o superior; se recomienda macOS 26.0 o superior). No es un checkpoint para CUDA.
- Memoria unificada recomendada: al menos 24 GB para cargar los pesos con margen para el contexto y el cache KV; 32 GB o mas es aconsejable para contextos largos.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable, el formato es MLX y no se ejecuta en CUDA sin conversion.
- Despliegue: Genie (recomendado por el autor, instalable via npm como @gpustack/genie) con modos serve, start, ps, logs, stop y generate. Otros motores MLX no estan documentados en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| gpustack/MiniCPM5-15B-A2.5B-MLX-8bit-dynamic | 15,0B | ~2,5B | no disponible | safetensors MLX 8-bit | Apache 2.0 | Apple Silicon |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15,0B | ~2,5B | no disponible | safetensors BF16 | Apache 2.0 | GPU generica |
| Otras cuantizaciones del mismo base (GGUF, AWQ) | 15,0B | ~2,5B | no disponible | GGUF / otros | Apache 2.0 | CPU / CUDA |

La comparativa se limita al propio modelo base y a otras cuantizaciones del mismo, ya que la informacion disponible no incluye datos de rendimiento que permitan contrastarlo con modelos de otras familias.

## Limitaciones y advertencias

- La cuantizacion 8-bit dynamic introduce una perdida de calidad no cuantificada respecto al modelo base en BF16; no hay benchmarks publicados que midan esa degradacion.
- El checkpoint esta atado al ecosistema MLX y Apple Silicon; no es portable a CUDA ni a motores como vLLM o llama.cpp sin conversion previa.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion del modelo base.
- La longitud de contexto no esta disponible, lo que impide planificar aplicaciones con ventanas largas.
- El repositorio tiene un uso muy bajo (56 descargas, 0 likes) y fue creado recientemente, por lo que carece de validacion comunitaria.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones del modelo base y de las dependencias (Genie, MLX) antes de desplegar en produccion.
- El metodo RTN (round-to-nearest) es mas rapido que tecnicas como GPTQ o AWQ, pero suele ofrecer peor fidelidad en modelos pequenos o capas sensibles; el autor mitiga esto con overrides BF16 en routers y normas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gpustack/MiniCPM5-15B-A2.5B-MLX-8bit-dynamic
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Genie (motor de inferencia): https://github.com/gpustack/genie
