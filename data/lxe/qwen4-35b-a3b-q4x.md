# lxe/Qwen4-35B-A3B-q4x

## Resumen

Qwen4-35B-A3B-q4x es una cuantizacion de alta fidelidad del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token. La publica el usuario lxe bajo licencia Apache 2.0 y esta empaquetada en el formato propietario q4x, un motor de inferencia nativo en Rust con kernels CUDA desarrollado por el mismo autor. El objetivo no es ofrecer un modelo nuevo, sino una distribucion optimizada del original que quepa y rinda en dos RTX 3090 asimetricas con enlace PCIe 4.0 x16 y PCIe 3.0 x4.

La pieza central es una cuantizacion EXL3 en formato Trellis con transformada de Hadamard de 128 puntos y precision media de 5,20 bits por peso (trellis_backhalf_int5.2), combinada con una tabla PLE (probabilistic lookup embedding) de nivel 1 en Q8_0 o BF16 sin perdida. El autor reporta una divergencia KL de 0,02049 frente a los logits del profesor BF16 en 7.418 posiciones evaluadas, con un 95,88 % de coincidencia top-1, lo que situa la fidelidad por encima de cuantizaciones de referencia como Unsloth UD-Q6_K_XL (KL 0,0247) con menos VRAM ocupada.

Es relevante ahora porque demuestra que es posible servir un MoE de 35.000 millones con contexto de hasta un millon de tokens en hardware de consumo de gama alta (2x RTX 3090, 48 GB de VRAM combinada) manteniendo una calidad cercana al BF16, mediante decodificacion especulativa DFlash2 y gestion de KV cache en int8 o NVFP4. La contrapartida es que depende de un runtime concreto en Rust y de un formato de pesos no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B), cuantizado en formato EXL3 Trellis |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | Hasta 1M+ tokens en modo KV int8 o NVFP4 (segun el autor) |
| Tipos de cuantizacion | EXL3 Trellis backhalf int5.2 (5,20 bpw); PLE en BF16 sin perdida o Q8_0; drafter DFlash2 en Q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | q4x (formato propietario del motor lxe/q4x), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parametros totales y 3B activos, del que no se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La contribucion del repositorio es la capa de cuantizacion: EXL3 en variante Trellis con transformada de Hadamard de 128 puntos y precision media de 5,20 bits por peso, aplicada sobre el backbone, mas una tabla PLE de nivel 1 que puede almacenarse en BF16 sin perdida (40,96 GB) o comprimida en Q8_0 (21,76 GB).

El paquete incluye ademas el tokenizer tiktoken, un tower de vision BF16 cargado de forma perezosa (0,89 GB), un drafter DFlash2 en Q8 (0,55 GB) para decodificacion especulativa, y ficheros auxiliares expert-rank.json y draft_vocab_ids.json. El motor q4x implementa Stage-B, atencion GQA-8 con QSA y Split-KV para el drafter, con grafos CUDA dual-GPU y precalentamiento de la PLE en RAM del host. El autor declara 676,3 tok/s de prefill con 512 tokens de entrada, 617,1 tok/s con 4.096, 105,1 tok/s en decode M=1 y entre 123,5 y 143,2 tok/s con decodificacion especulativa DFlash2-Q8 (22,5 ms por paso).

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Qwen4-35B-A3B (capacidades heredadas, no documentadas en detalle en este repositorio).
- Procesamiento de vision mediante el tower BF16 incluido en el paquete (0,89 GB, carga perezosa).
- Contexto largo: el autor reporta soporte de 1M+ tokens en modo KV int8 o NVFP4.
- Decodificacion especulativa con el drafter DFlash2-Q8 para acelerar la generacion.
- Inferencia multi-GPU con reparto de expertos (expert-split) entre dos tarjetas asimetricas.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modos de razonamiento extendido (etiquetas think).

## Casos de uso

- Despliegue de un MoE de 35B en estaciones de trabajo con 2x RTX 3090: el paquete amalgamado de 67,93 GB o 48,73 GB permite arrancar el modelo con un solo fichero sobre 128 GB o 64 GB de RAM respectivamente, sin flags adicionales de CLI.
- Analisis de documentos extensos: con contexto de hasta 1M tokens en modo KV int8, el modelo puede procesar libros tecnicos, expedientes o bases de codigo completas en una sola pasada.
- Procesamiento de imagenes y texto combinados: el tower de vision BF16 incluido permite tareas de descripcion de imagenes, extraccion de datos de capturas o documentos escaneados.
- Servicio de inferencia local de baja latencia: los 105,1 tok/s en decode M=1 y los 123,5-143,2 tok/s con DFlash2 lo hacen viable para asistentes interactivos en entornos sin conexion a la nube.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye el informe PARETO_REPORT.md con metodologia de ablacion y comparativas KL frente a Unsloth, util para investigadores que estudien compresion de MoE.
- Prototipado de pipelines de agentes con contexto largo: la ventana de 1M tokens permite mantener historiales de conversacion y trazas de herramientas sin truncamiento agresivo.
- Investigacion en decodificacion especulativa: el drafter DFlash2-Q8 y su integracion con grafos CUDA dual-GPU sirven como banco de pruebas para tecnicas de aceleracion.

## Benchmarks y rendimiento

| Metrica | Qwen4-35B-A3B-q4x | Unsloth UD-Q6_K_XL | Unsloth UD-Q4_K_XL |
|---|---|---|---|
| Tamano en disco | 24,51 GB (backbone) + 0,55 GB (drafter) | 30,45 GB | 24,72 GB |
| KL (Prose+Long, kv=int8) | 0,02049 (BF16-PLE) / 0,02044 (Q8_0-PLE) | 0,0247 | 0,0375 |
| Coincidencia top-1 | 95,88 % (BF16-PLE) / 95,34 % (Q8_0-PLE) | 94,52 % | 93,20 % |
| KL en referencia PyTorch | 0,01941 (95,91 % top-1) | no disponible | no disponible |
| KL con KV NVFP4 | 0,02431 | no disponible | no disponible |

Rendimiento medido en 2x RTX 3090 (expert-split, x16 + x4): 676,3 tok/s de prefill con 512 tokens, 617,1 tok/s con 4.096 tokens, 105,1 tok/s en decode M=1 y 123,5-143,2 tok/s con DFlash2-Q8 (22,5 ms por paso, 3,1 microsegundos de espera en GPU1). La evaluacion KL se realizo sobre 7.418 posiciones puntuadas contra los logits exactos del profesor BF16. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 24,51 GB para el backbone cuantizado mas 0,55 GB para el drafter DFlash2, lo que deja aproximadamente 21,9 GB libres en 2x RTX 3090 (48 GB combinada).
- RAM del host: 128 GB o mas para el amalgamado con PLE BF16 sin perdida (67,93 GB); 64 GB para el amalgamado con PLE Q8_0 (48,73 GB); 22,78 GB adicionales si se usa el fichero modular qwen4-ple-q8.q4x.
- GPU recomendadas: 2x RTX 3090 con enlace PCIe 4.0 x16 y PCIe 3.0 x4 (configuracion objetivo del autor). No se documenta compatibilidad con A100, H100 ni otras GPU de centro de datos.
- Cabe en GPU de consumo: si, en 2x RTX 3090. No se indica soporte para una sola tarjeta de consumo.
- Despliegue: exclusivamente mediante el motor lxe/q4x (Rust + CUDA, compilado con `CUDA_ARCHS=86 cargo build --release`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 105,1 tok/s en decode M=1 y 123,5-143,2 tok/s con decodificacion especulativa; prefill de 676,3 tok/s (512 tokens) y 617,1 tok/s (4.096 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-q4x (este) | 35B totales / 3B activos | 1M+ tokens (KV int8/NVFP4) | q4x (propietario) | Apache 2.0 | Hugging Face, runtime lxe/q4x |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors (presumible) | Apache 2.0 | Hugging Face |
| Unsloth UD-Q6_K_XL | 35B totales / 3B activos | no disponible | GGUF | Apache 2.0 (heredada) | Hugging Face |
| Unsloth UD-Q4_K_XL | 35B totales / 3B activos | no disponible | GGUF | Apache 2.0 (heredada) | Hugging Face |

La ventaja del q4x frente a las cuantizaciones GGUF de Unsloth es la menor divergencia KL con menor o similar huella en disco, a costa de requerir un runtime especifico en Rust y CUDA en lugar de motores ampliamente soportados como llama.cpp.

## Limitaciones y advertencias

- Dependencia total del motor lxe/q4x: el formato q4x no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y ata el despliegue a un proyecto de un solo autor.
- La cuantizacion introduce perdida: incluso en el mejor caso, la coincidencia top-1 es del 95,88 %, no del 100 %; en tareas sensibles a la fidelidad exacta conviene validar contra el modelo base.
- El modo KV NVFP4 degrada la fidelidad (KL 0,02431 frente a 0,02049 en int8), por lo que el contexto de 1M tokens con NVFP4 tiene un coste de calidad.
- No se documentan sesgos conocidos, idiomas soportados ni evaluaciones de alucinacion en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni comunidad de validacion.
- La licencia Apache 2.0 permite uso comercial, pero el formato y el runtime no estan cubiertos por esa licencia mas alla de lo que el autor del motor establezca.
- El rendimiento declarado se midio en una configuracion concreta (2x RTX 3090, PCIe asimetrico); en otros equipos los numeros de throughput pueden diferir sustancialmente.
- El tower de vision se carga de forma perezosa y no se detalla su comportamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lxe/Qwen4-35B-A3B-q4x
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia q4x: https://github.com/lxe/q4x
- Informe de ablacion y arquitectura: PARETO_REPORT.md dentro del repositorio de Hugging Face
