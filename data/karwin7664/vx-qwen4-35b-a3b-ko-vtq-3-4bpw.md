# karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-3.4bpw

## Resumen

VX-Qwen4-35B-A3B-KO-VTQ-3.4bpw es una cuantizacion GGUF de tercera generacion del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664 bajo el ecosistema VoltaXceed. Se trata de una build de 3,4 bits por peso (3,80 bpw efectivos) que emplea el esquema propietario VTQ 1.0 (Volta Tensor-Core Lattice Quantization), disenado especificamente para GPUs NVIDIA Volta (sm_70: Tesla V100 y Titan V). El modelo base es un Mixture-of-Experts de 40 capas troncales con 256 expertos enrutados (8 activos mas 1 compartido), dimension oculta de 2048 y d_ff de 512.

La relevancia de esta ficha es doble. Por un lado, permite ejecutar un modelo MoE de aproximadamente 56.400 millones de parametros totales en hardware Volta de segunda mano, un segmento tradicionalmente excluido de las optimizaciones modernas. Por otro, incorpora adaptacion al coreano mediante una LoRA fusionada (KO-LoRA m=0,15) y un drafter MTP oficial embebido, lo que habilita decodificacion especulativa sin GPUs adicionales. El resultado es una pieza de infraestructura muy especializada, no un modelo generalista de proposito multiple.

Conviene subrayar que este repositorio no es un modelo nuevo ni un fine-tuning independiente: es un artefacto de cuantizacion con requisitos de motor muy estrictos. Solo funciona con VoltaXceed, no con llama.cpp estandar, y su valor practico depende de disponer de V100. Para quien no tenga ese hardware, la referencia Q8_0 del mismo autor es la alternativa compatible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas troncales, 256 expertos enrutados, 8 activos + 1 compartido, H=2048, d_ff=512) |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base) |
| Parametros activos | 8 expertos enrutados + 1 compartido por token (no se publica el conteo exacto de parametros activos) |
| Longitud de contexto | 64K tokens (vocabulario draft Hangul-preserving); soporta KV f16 a 128K en el tier 4.5bpw segun la model card |
| Tipos de cuantizacion | VTQ_T3 (gate/up), VTQ_T3P5 (down) para expertos MoE; Q8_0 para proyecciones densas; BF16 para routers; IQ4_NL para el shard PLE |
| Idiomas soportados | Coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (tipos nativos VTQ_T2..VTQ_T5, IDs 64..69), dividido en 2 shards |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts: 40 capas troncales, 256 expertos enrutados de los que se activan 8 por token, mas un experto compartido. La dimension oculta es 2048 y la dimension de feed-forward por experto es 512. Esta build concreta no entrena el modelo desde cero: aplica cuantizacion VTQ 1.0 sin calibracion (zero-imatrix) sobre los pesos originales, con un recipe asimetrico que usa VTQ_T3 para las proyecciones gate/up y VTQ_T3P5 para down, alcanzando SQNR de 16,17 dB y 18,92 dB respectivamente (por encima de Q3_K_M y Q4_0 en calidad). Las proyecciones densas se mantienen en Q8_0 con una LoRA coreana fusionada (m=0,15), y los routers permanecen en BF16.

La innovacion tecnica central es el layout de dos capas de VTQ: bloques de disco de 128 elementos independientes por fila (capa 1) que se reordenan en memoria en tiempo de carga mediante memcpy O(1) hacia super-tiles de 8x128 compatibles con la instruccion mma.sync.aligned.m8n8k4 de Volta (capa 2). Esto elimina el staging en SMEM, las sincronizaciones __syncwarp y las multiplicaciones enteras en el bucle interno. Ademas, el repositorio embebe la capa MTP oficial (blk.40) del checkpoint Qwen/Qwen4-35B-A3B@e45bb95 del 7 de diciembre de 2026, con proyecciones densas Q8_0 y expertos IQ4_NL, lo que permite decodificacion especulativa sin GPUs auxiliares. La model card no detalla el volumen de tokens de entrenamiento del modelo base ni la composicion del dataset; esos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno en coreano, ingles y chino.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B.
- Decodificacion especulativa mediante el drafter MTP oficial embebido (@embedded), con ganancias de hasta 663,5 tok/s en configuraciones TP-2 sobre 2x V100-SXM2-16GB (segun la model card, para el tier 5.1bpw).
- Soporte de drafter auxiliar externo (karwin7664/Qwen4-35B-A3B-KO-DMTP-v3 o DFlash2-B16) en una V100 adicional.
- Guardia de idioma (--lang-guard auto) que reduce la probabilidad de fuga de tokens extranjeros 87,7 veces (de 1,9206% a 0,0219%) y alcanza 0/15 fugas CJK en las pruebas del autor.
- Peticiones estructuradas JSON/GBNF que pasan sin alteracion segun la model card.
- Servidor HTTP compatible con OpenAI y Ollama a traves de VoltaXceed (vx serve).
- No se documentan capacidades de vision, audio ni tool calling explicito en la informacion disponible.

## Casos de uso

- Despliegue de un MoE de ~56B en Tesla V100 de segunda mano: el modelo esta disenado para 1x V100-32GB, 2x V100-16GB o 4x V100-16GB, lo que permite aprovechar hardware Volta ya amortizado en laboratorios y clusters universitarios que no pueden acceder a Ampere o Hopper.
- Asistentes conversacionales en coreano: la LoRA KO fusionada y el guardia de idioma reducen la fuga de tokens extranjeros, algo critico en atencion al cliente o generacion de contenido donde mezclar caracteres CJK no deseados rompe la experiencia.
- Servicio HTTP compatible con OpenAI: mediante vx serve se expone el modelo en 127.0.0.1:8080 y se integra en aplicaciones existentes que ya consumen la API de OpenAI, sin reescribir clientes.
- Decodificacion especulativa de alto throughput: el drafter MTP embebido permite alcanzar cientos de tokens por segundo en configuraciones TP-2, adecuado para generacion por lotes o pipelines de sintesis de texto a gran escala.
- Investigacion en cuantizacion extrema: el esquema VTQ 1.0 con recetas asimetricas y SQNR medidos sirve como banco de pruebas para estudiar el impacto de la cuantizacion lattice en modelos MoE.
- Generacion estructurada con JSON/GBNF: util para extraccion de datos, formateo de respuestas y APIs que requieren salida validada sintacticamente, con la garantia de que el guardia de idioma no interfiere en peticiones estructuradas.
- Experimentacion con decodificacion especulativa multi-GPU: la combinacion TP+EP y el drafter externo en una V100 auxiliar permiten estudiar estrategias de aceleracion en hardware legacy.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Los unicos datos cuantitativos son de calidad de cuantizacion y velocidad de inferencia:

| Metrica | Valor |
|---|---|
| SQNR expertos gate/up (VTQ_T3) | 16,17 dB |
| SQNR expertos down (VTQ_T3P5) | 18,92 dB |
| Throughput pico (VTQ-5.1bpw, 2x V100-SXM2-16GB, TP-2 + DFlash2-B16) | 663,5 tok/s lossless |
| Mejora frente a FITQ-5.1bpw | +10% a +31,7% |
| Ahorro energetico por tarjeta | 20-25 W menos |
| Reduccion de fuga de tokens extranjeros (KO-LoRA) | 87,7x (1,9206% a 0,0219%) |
| Fugas CJK con --lang-guard auto | 0/15 |

No se han publicado resultados de benchmarks de capacidad (razonamiento, codigo, matematicas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: nucleo GPU de 17,15 GB (3,80 bpw efectivos) mas 11,52 GB de shard PLE IQ4_NL residente en RAM del host.
- GPU recomendadas: 1x Tesla V100-32GB, 2x V100-16GB o 4x V100-16GB. El modelo esta optimizado exclusivamente para sm_70 (Volta); no se documenta soporte para Ampere, Hopper ni Ada.
- Cabe en GPU consumer: no. El modelo requiere Volta profesional (V100 o Titan V) por las instrucciones mma.sync.aligned.m8n8k4 y el esquema VTQ; no hay soporte documentado para RTX 4090 u otras consumer.
- Opciones de despliegue: exclusivamente VoltaXceed (comandos vx chat y vx serve). No es compatible con llama.cpp estandar, vLLM, Ollama nativo ni TGI. Para una referencia compatible con llama.cpp, el autor remite a karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0.
- Latencia y throughput: hasta 663,5 tok/s en configuracion TP-2 con drafter externo (tier 5.1bpw, segun el autor). No se publican cifras para este tier 3.4bpw concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-VTQ-3.4bpw | ~56,4B totales (MoE) | 64K | VTQ 3.4bpw (3,80 bpw efectivos) | Apache 2.0 | V100 (sm_70) |
| VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw | ~56,4B totales (MoE) | 64K | VTQ 5.1bpw (5,48 bpw) | Apache 2.0 | V100 (sm_70) |
| VX-Qwen4-35B-A3B-KO-Q8_0 | ~56,4B totales (MoE) | 64K | Q8_0 (8,55 bpw) | Apache 2.0 | V100, llama.cpp compatible |
| Qwen/Qwen4-35B-A3B (base) | ~56,4B totales (MoE) | no disponible | BF16 original | Apache 2.0 | Ampere/Hopper y superiores |

La comparativa relevante es interna a la escalera del propio autor: el tier 3.4bpw ofrece un equilibrio entre tamano (17,15 GB de nucleo) y calidad (SQNR 16,17/18,92 dB), mientras que el 5.1bpw es la opcion casi sin perdidas y el Q8_0 la referencia compatible con llama.cpp. No se dispone de datos de benchmarks que permitan comparar capacidades con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Dependencia total de VoltaXceed: el modelo usa tipos de tensor GGUF no estandar (VTQ_T2..VTQ_T5, IDs 64..69) y no carga en llama.cpp, vLLM, Ollama ni TGI. La portabilidad es nula fuera del ecosistema del autor.
- Hardware restringido a Volta: no hay soporte documentado para Ampere, Hopper, Ada ni GPUs consumer. Sin una V100 o Titan V, el modelo es inutilizable.
- Requiere 11,52 GB adicionales de RAM del host para el shard PLE, lo que debe tenerse en cuenta en el dimensionamiento del servidor.
- El autor no publica benchmarks de capacidad (MMLU, HumanEval, GSM8K), por lo que la calidad real del modelo cuantizado frente al base no esta cuantificada mas alla del SQNR.
- La adaptacion al coreano se limita a una LoRA de magnitud 0,15; el resto de idiomas (ingles, chino) puede degradarse respecto al modelo base.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion a 3,4 bpw puede amplificarlo en tareas de razonamiento largo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de VoltaXceed y VTQ implica revisar las licencias de esas herramientas por separado.
- El modelo base se identifica como "qwen4exp" en la model card, lo que sugiere un checkpoint experimental; conviene verificar la estabilidad del checkpoint Qwen/Qwen4-35B-A3B@e45bb95 antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-3.4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio VTQ (especificacion de formato y codec): https://github.com/wjsghk7664/VTQ
- Motor de inferencia VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Referencia Q8_0 compatible con llama.cpp: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Drafter auxiliar DMTP-v3: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Tier 2.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-2.2bpw
- Tier 2.8bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-2.8bpw
- Tier 3.7bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-3.7bpw
- Tier 4.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-4.2bpw
- Tier 4.5bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-4.5bpw
- Tier 5.1bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw
