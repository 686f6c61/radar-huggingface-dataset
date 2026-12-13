# karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-2.2bpw

## Resumen

VX-Qwen4-35B-A3B-KO-VTQ-2.2bpw es una cuantizacion GGUF de muy baja precision (2,2 bits por peso) del modelo Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 56.376.690.560 parametros totales. La desarrolla el usuario karwin7664 aplicando su propio esquema de cuantizacion, denominado VTQ 1.0 (Volta Tensor-Core Lattice Quantization), disenado especificamente para GPUs NVIDIA Volta (sm_70), es decir, Tesla V100 y Titan V. El modelo incorpora ademas una adaptacion al coreano mediante LoRA (KO-LoRA m=0.15) sobre las proyecciones densas.

El problema que resuelve es el de ejecutar un MoE de gran tamano en hardware Volta con recursos de VRAM muy limitados: el nucleo del modelo ocupa 12,45 GB y se complementa con un shard PLE de 11,52 GB residente en RAM del sistema, de modo que cabe en una unica V100 de 16 GB. La cuantizacion es sin calibracion (zero-imatrix) y emplea tipos de tensor nativos GGUF (VTQ_T2 a VTQ_T5), lo que exige el motor VoltaXceed en lugar de llama.cpp estandar.

Es relevante ahora porque demuestra una via practica para reutilizar GPUs Volta (ya descatalogadas pero abundantes en infraestructura existente) con modelos MoE modernos, apoyandose en decodificacion especulativa con un drafter MTP embebido y en una capa de proteccion de idioma que reduce las fugas de tokens extranjeros. La licencia es Apache 2.0 y los idiomas declarados son coreano, ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas troncales, H = 2048, 256 expertos enrutados / 8 activos + 1 compartido, d_ff = 512) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | 8 expertos enrutados + 1 compartido de 256 (no se indica el computo exacto en parametros) |
| Longitud de contexto | no disponible (la model card menciona 128K f16 KV para el tier 4.5bpw; no se confirma para este tier) |
| Tipos de cuantizacion | VTQ_T2 (gate/up y down de expertos MoE), Q8_0 en proyecciones densas, BF16 en routers, IQ4_NL en shard PLE y en expertos del MTP |
| Idiomas soportados | ko, en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (tipos de tensor VTQ_T2..VTQ_T5, IDs 64..69) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas troncales, dimension oculta de 2048, 256 expertos enrutados de los que se activan 8 por token, mas un experto compartido, y dimension de feed-forward de 512 por experto. Sobre esa base, esta ficha aplica una cuantizacion por capas: los expertos MoE enrutados usan VTQ_T2 tanto en gate/up como en down, con un SQNR medido de 10,21 dB en ambos casos y una huella MoE un 19,0 % menor que Q2_K; las proyecciones densas se mantienen en Q8_0 sin perdida aparente; y los routers se conservan en BF16. La cuantizacion es sin calibracion (zero-imatrix).

La innovacion tecnica principal es el diseno de layout en dos capas: los bloques de disco GGUF de 128 elementos son independientes por fila y por tanto divisibles entre offload a una GPU, pipeline parallelism, tensor parallelism con expert parallelism y reparto asimetrico de VRAM; en tiempo de carga se reordenan mediante memcpy O(1) en super-tiles de 8x128 adaptados a la instruccion mma.sync.aligned.m8n8k4 de Volta, sin staging en memoria compartida, sin sincronizacion warp y sin multiplicaciones enteras. El modelo incluye ademas la capa MTP oficial (blk.40) de Qwen/Qwen4-35B-A3B en la revision e45bb95 del 7 de diciembre de 2026, cuantizada en Q8_0 para densas e IQ4_NL para expertos, junto con un vocabulario de borrador de 64K que preserva hangul. Sobre las proyecciones densas se aplica una LoRA coreana (m=0.15) que, segun el autor, reduce la probabilidad de fuga de tokens extranjeros en un factor de 87,7 (de 1,9206 % a 0,0219 %). No se detallan en la informacion disponible el volumen de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en coreano, ingles y chino.
- Razonamiento y respuesta multi-turno (pipeline text-generation, tag conversational).
- Decodificacion especulativa integrada mediante drafter MTP embebido (capa blk.40 oficial), sin GPUs adicionales.
- Soporte opcional de drafters auxiliares externos (karwin7664/Qwen4-35B-A3B-KO-DMTP-v3 o DFlash2-B16 en una V100 auxiliar).
- Proteccion de idioma (--lang-guard auto): evita fugas de tokens CJK en respuestas en coreano o ingles; segun el autor, 0/15 fugas, permitiendo pasar prompts en chino y japones y solicitudes JSON/GBNF sin alteracion.
- Salida estructurada compatible con JSON y GBNF.
- Servidor HTTP compatible con OpenAI y Ollama mediante el motor VoltaXceed.
- No se declaran capacidades de vision, audio ni tool calling explicito en la informacion disponible.

## Casos de uso

- Despliegue de un MoE de 56B en una unica Tesla V100 de 16 GB: el nucleo de 12,45 GB reside en VRAM y el shard PLE de 11,52 GB en RAM del sistema, lo que permite reutilizar GPUs Volta existentes en lugar de adquirir hardware nuevo.
- Servicio de chat multilingue coreano-ingles: la LoRA coreana y el lang-guard reducen las fugas de tokens extranjeros, adecuado para atencion al cliente o asistentes internos en entornos donde el coreano es el idioma principal.
- Generacion de respuestas estructuradas: el paso intacto de solicitudes JSON y GBNF permite usar el modelo en pipelines que requieren salida parseable, como extraccion de datos o rellenado de formularios.
- Inferencia de baja latencia en produccion: con decodificacion especulativa MTP y, segun el autor, hasta 663,5 tok/s exactos en 2x V100-16GB con TP-2 y DFlash2-B16 (cifra medida para el tier 5.1bpw, no para este), resulta viable para servicios conversacionales con requisitos de throughput moderados.
- Prototipado e investigacion en hardware legacy: sirve para estudiar el comportamiento de MoE cuantizados a 2,2 bpw y comparar recetas de cuantizacion dentro de la escalera de siete tiers del mismo autor.
- Despliegue con servidor compatible OpenAI/Ollama: el comando `vx serve` expone una API HTTP en 127.0.0.1:8080, lo que facilita integrarlo en aplicaciones existentes que ya consumen esas interfaces.
- Procesamiento por lotes en pipelines con paralelismo: el layout divisible por fila permite repartir el modelo entre varias V100 con TP+EP o PP, util para trabajos de generacion masiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta metricas de cuantizacion (SQNR de 10,21 dB en gate/up y down) y una cifra de throughput para el tier 5.1bpw (hasta 663,5 tok/s en 2x V100-16GB con TP-2 y DFlash2-B16, un 10 % a un 31,7 % mas rapido que FITQ-5.1bpw y con 20-25 W menos por tarjeta), que no corresponde a este tier de 2,2 bpw.

## Requisitos de hardware

- VRAM estimada: 12,45 GB para el nucleo en VRAM, mas 11,52 GB de shard PLE en RAM del sistema.
- GPU recomendada: 1x Tesla V100 de 16 GB (sm_70). Tambien Titan V por compartir arquitectura Volta.
- No es compatible con GPUs consumer modernas (Ampere, Ada, Hopper) en su forma nativa, ya que los tipos de tensor VTQ y el motor VoltaXceed estan disenados para sm_70.
- Opciones de despliegue: exclusivamente VoltaXceed (comandos `vx chat` y `vx serve`). No es compatible con llama.cpp estandar; para una referencia compatible con llama.cpp en 8 bits, el autor remite a karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0.
- Latencia y throughput: no disponibles para este tier concreto; las cifras publicadas corresponden al tier 5.1bpw.
- Integridad: el repo incluye SHA256SUMS.txt para verificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | VRAM recomendada | Licencia |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-VTQ-2.2bpw (este) | 56,38B totales (MoE) | no disponible | VTQ_T2 + Q8_0 + BF16 + IQ4_NL | 1x V100-16GB + 11,52 GB RAM | Apache 2.0 |
| VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw | 56,38B totales (MoE) | no disponible | VTQ_T5 + Q8_0 + BF16 | 2x V100-16GB / 4x V100-16GB / 1x V100-32GB | Apache 2.0 |
| VX-Qwen4-35B-A3B-KO-Q8_0 | 56,38B totales (MoE) | no disponible | Q8_0 | 4x V100-16GB / 2x V100-32GB | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (base) | 56,38B totales (MoE) | no disponible | BF16 original | no disponible | Apache 2.0 |

La comparativa se limita a los tiers del mismo autor y al modelo base, ya que la informacion disponible no incluye modelos de otros desarrolladores con caracteristicas equiparables en hardware Volta.

## Limitaciones y advertencias

- Cuantizacion extremadamente agresiva (2,2 bpw): el SQNR de 10,21 dB en los expertos MoE es bajo y puede degradar la calidad frente a tiers superiores como el 5.1bpw o el Q8_0 de referencia.
- Dependencia total del motor VoltaXceed: no funciona con llama.cpp, vLLM, TGI ni Ollama nativo; requiere compilar el motor del autor y verificar la integridad con SHA256SUMS.txt.
- Limitado a GPUs Volta (sm_70): no aprovecha ni es compatible de forma nativa con arquitecturas posteriores.
- Requiere 11,52 GB de RAM del sistema adicionales a la VRAM, lo que condiciona el nodo de despliegue.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se documentan evaluaciones de fidelidad en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible; la adaptacion coreana puede introducir sesgos especificos de ese corpus.
- Idiomas soportados limitados a coreano, ingles y chino; el rendimiento en castellano no esta evaluado.
- Las cifras de reduccion de fugas de idioma (87,7x) y de throughput (663,5 tok/s) son afirmaciones del autor y corresponden a configuraciones concretas; no se aportan evaluaciones independientes.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero la model card no detalla obligaciones adicionales derivadas del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-2.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio VTQ (especificacion y codec): https://github.com/wjsghk7664/VTQ
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Drafter auxiliar DMTP-v3: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Referencia compatible con llama.cpp en Q8_0: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Tier 2.8bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-2.8bpw
- Tier 3.4bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-3.4bpw
- Tier 3.7bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-3.7bpw
- Tier 4.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-4.2bpw
- Tier 4.5bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-4.5bpw
- Tier 5.1bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw
