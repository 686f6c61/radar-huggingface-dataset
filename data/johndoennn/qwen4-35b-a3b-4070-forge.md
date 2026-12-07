# JohnDOeNNN/qwen4-35b-a3b-4070-forge

## Resumen

Qwen4-35B-A3B 4070 Forge es una familia de cuantizaciones GGUF derivadas del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario JohnDOeNNN. No se trata de un modelo entrenado desde cero, sino de un proceso de poda no uniforme de expertos (REAP) seguido de un "sanado" mediante destilacion de conocimiento con divergencia KL on-policy, orientado a reducir el modelo hasta que quepa en los 8 GB de VRAM de una GPU consumer como la RTX 4070 Laptop.

El objetivo declarado es ejecutar un MoE de gran tamano en hardware modesto manteniendo la mayor parte de la calidad del maestro. Para ello se podan expertos con perfiles de saliencia por dominio (codigo, herramientas de agente, matematicas y prosa) y se conservan intactos los tensores sensibles (atencion, SSM, embeddings, salida) en Q6_K, mientras que las capas MoE intermedias se cuantizan a Q3_K o Q4_K.

La relevancia actual radica en que demuestra un flujo completo y reproducible de poda mas destilacion mas cuantizacion adaptada al hardware, con artefactos publicados (perfiles, mascaras, scripts y matrices de importancia) y metricas de velocidad en una maquina real. El repositorio incluye pesos GGUF de 7,9 GiB y 5,9 GiB, ademas de troncos maestros Q8_0 para recuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen4 (transformer con componentes SSM y MTP; detalles completos no disponibles) |
| Parametros totales | 11.721.312.128 (dato de safetensors del repo); el modelo base se denomina 35B-A3B |
| Parametros activos | k=8 expertos activos por token (configuracion recomendada); numero exacto de parametros activos no disponible |
| Longitud de contexto | 32.768 tokens en la configuracion de referencia (limitado por la cache KV q4_0 en 8 GB) |
| Tipos de cuantizacion | Q3_K, Q4_K en capas MoE; Q6_K en tensores sensibles; troncos maestros Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); troncos maestros Q8_0 GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE con enrutado por token y componentes adicionales tipo SSM y Multi-Token Prediction (MTP), segun se deduce de los nombres de tensores citados en la model card (`attn_*`, `ssm_*`, `shexp`, `hc_*`, `ple_*`, `nextn.*`, `output`, `blk.40` FullMTP). Sobre esa base se aplica una poda REAP no uniforme: se seleccionan que expertos conservar mediante perfiles de saliencia calculados en cuatro dominios (codigo algoritmico, herramientas de agente, matematicas y prosa), generando mascaras hibridas (`hyb64`, `hyb80`, `hyb96`, `hyb128`).

Tras la poda se realiza una destilacion de conocimiento on-policy con correccion por divergencia KL ("KL-healed"), usando como profesor el modelo original con 256 expertos en Q8_0 y top-32 logprobs cacheados. La perplejidad del profesor en validacion se reporta como 2,9679. Se generan matrices de importancia de 80 chunks para la recuantizacion posterior y se conservan los tensores no-MoE en Q6_K para limitar la degradacion. El resultado son variantes GGUF con kernels K-quant puros para Zen 4, evitando IQ3_XXS por su lentitud en CPU, y con soporte de decodificacion especulativa mediante MTP y n-gram engram externo (`--ple`).

## Capacidades

- Generacion de texto conversacional y prosa, con modo de razonamiento mediante etiquetas think.
- Razonamiento multi-paso y resolucion de tareas agenticas con llamadas a herramientas (tool calling), segun los perfiles de saliencia y las pruebas de tool-call reportadas.
- Generacion y refactorizacion de codigo, incluyendo tareas de refactor de 1,7k tokens con velocidades medidas.
- Razonamiento matematico (dominio incluido en los perfiles REAP).
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible.
- Decodificacion especulativa con MTP (`--spec-type ngram-mod,draft-mtp`) y engram n-gram externo.

## Casos de uso

- Asistente de codigo en portatil con GPU de 8 GB: la variante H64 permite generar y refactorizar codigo a mas de 200 t/s en picos, adecuada para autocompletado interactivo y edicion en IDE sin conexion a la nube.
- Agentes con tool calling en local: el modelo mantiene el modo de razonamiento y llamadas a herramientas a unos 63-69 t/s, suficiente para pipelines de agentes multi-paso en estaciones de trabajo modestas.
- Procesamiento por lotes de documentacion tecnica: con 32k de contexto y cache KV q4_0, puede resumir y reescribir documentos largos en una sola pasada.
- Prototipado de razonamiento matematico: util para validar pipelines de evaluacion y generacion de problemas antes de escalar a modelos mayores.
- Servidor de inferencia personal con llama-server: la configuracion documentada permite desplegar una API compatible con endpoints en una RTX 4070 Laptop con 7 GB de RAM en uso.
- Recuantizacion personalizada: los troncos maestros Q8_0 y las matrices de importancia publicadas permiten generar nuevas cuantizaciones adaptadas a otros presupuestos de VRAM.
- Investigacion en poda y destilacion: los perfiles de saliencia, mascaras y scripts permiten reproducir y extender el proceso REAP sobre otros MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card reporta metricas internas de calidad y velocidad:

| Metrica | H96-V2-Q3K4K | H64-V2-Q3K |
|---|---:|---:|
| Perplejidad de codigo (16ch) | 3,1643 | 3,4693 |
| Hardcore-16 (T=0.0) | 15/16 | 13/16 |
| Hardcore-16 (T=1.0) | 13/16 | 11/16 |
| Tamano del archivo | 7,9 GiB | 5,9 GiB |
| Tamano MoE | 5,36 GiB | 3,30 GiB |
| RAM en uso | 7,0 GB | 4,9 GB |
| Prosa con etiquetas think (T=1.0) | 62,6 t/s | 65,8 t/s |
| Codigo en frio (T=1.0) | 64,3 t/s | 63,4 t/s |
| Refactor 1,7k | 73,5-116,1 t/s | 209,9 t/s |
| Tool-call omp | 63,6 t/s | 69,3 t/s |
| Media de 4 tareas | 66,0-73,9 t/s | 102,1 t/s |
| Pico | 116,1 t/s | 209,9 t/s |

El maestro Q8_0 hyb96 reporta perplejidad 3,1426 y 14/16 en Hardcore-16 a T=0.0; el profesor original, 2,9679.

## Requisitos de hardware

- VRAM: aproximadamente 5,2 GiB libres en la prueba de referencia; el H96 requiere ajustar `--moe-cache-mib` a VRAM libre menos 3400 MiB (1800 MiB en el ejemplo).
- GPU probada: RTX 4070 Laptop con 8 GB de VRAM.
- CPU probada: Ryzen 7 7745HX (Zen 4, AVX-512) en modo powersave, 8 hilos.
- RAM del sistema: 7,0 GB para H96 y 4,9 GB para H64, sin swap.
- Cabe en GPU consumer de 8 GB; no se han publicado pruebas en otras GPU.
- Despliegue: llama.cpp / llama-server con soporte de MoE cache, decodificacion especulativa MTP y engram n-gram (`--ple`).
- Throughput: entre 62 y 210 t/s segun variante y tarea, con cache KV q4_0 de 32k y `-ub 512`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B 4070 Forge H96 | 11,7B (repo) | 32k en la config probada | apache-2.0 | GGUF en HF | Poda REAP + destilacion KL |
| Qwen4-35B-A3B 4070 Forge H64 | 11,7B (repo) | 32k en la config probada | apache-2.0 | GGUF en HF | Mayor poda, mayor velocidad |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | no disponible | HF | Modelo original sin podar |
| Baseline GSQ-RCO-REAP128 | no disponible | no disponible | no disponible | no disponible | Referencia interna de la model card |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La poda de expertos reduce la calidad respecto al maestro; la propia model card muestra una caida de 15/16 a 13/16 en Hardcore-16 entre configuraciones y temperaturas.
- El rendimiento medido depende de hardware muy concreto (RTX 4070 Laptop, Ryzen 7 7745HX); en otras plataformas las velocidades pueden diferir sustancialmente.
- Requiere un archivo engram externo (`--ple`) y flags especificos de llama.cpp; no es un GGUF generico cargable en cualquier runtime.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la comunidad.
- El contexto practico esta limitado a 32k por la cache KV cuantizada en 8 GB de VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JohnDOeNNN/qwen4-35b-a3b-4070-forge
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
