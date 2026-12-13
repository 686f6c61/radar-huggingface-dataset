# karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-3.7bpw

## Resumen

VX-Qwen4-35B-A3B-KO-VTQ-3.7bpw es una cuantizacion GGUF del modelo Qwen/Qwen4-35B-A3B realizada por el usuario karwin7664, orientada especificamente a GPU NVIDIA Volta (sm_70, es decir, Tesla V100 y Titan V). Emplea el esquema propietario VTQ 1.0 (Volta Tensor-Core Lattice Quantization), un formato de cuantizacion sin calibracion (zero-imatrix) que reorganiza los bloques durante la carga para aprovechar las instrucciones `mma.sync.aligned.m8n8k4` de los tensor cores de Volta. El modelo base es un Mixture-of-Experts con 40 capas troncales, dimension oculta de 2048, 256 expertos enrutados con 8 activos mas 1 experto compartido, y una dimension de feed-forward de 512.

La build incluye una adaptacion al coreano mediante una LoRA densa (KO-LoRA m=0.15) aplicada sobre las proyecciones cuantizadas en Q8_0, con el objetivo declarado de reducir la fuga de tokens en idiomas no deseados. Tambien incorpora un drafter MTP oficial embebido (actualizacion oficial del 7 de diciembre de 2026) para decodificacion especulativa sin GPU adicional, y un vocabulario de borrador de 64K que preserva Hangul.

La relevancia de esta ficha es acotada: no es un modelo nuevo sino una receta de cuantizacion de un modelo Qwen4, publicada con 0 descargas y 0 likes en el momento de la consulta, y dependiente de un motor de inferencia especifico (VoltaXceed) que no es llama.cpp estandar. Resulta de interes para quienes mantienen infraestructura V100 y quieren exprimirla con un MoE de ~56.000 millones de parametros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); cuantizacion VTQ 1.0 sobre GGUF v3 |
| Parametros totales | 56.376.690.560 (dato de safetensors del repo) |
| Parametros activos | 8 expertos enrutados + 1 compartido por token (sobre 256 enrutados); cifra exacta de parametros activos no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card menciona KV f16 a 128K para el tier 4.5bpw, no para este) |
| Tipos de cuantizacion | VTQ_T3P5 para expertos MoE (gate/up y down), Q8_0 para proyecciones densas, BF16 para routers, IQ4_NL para el shard PLE y para los expertos del MTP |
| Idiomas soportados | coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (dos ficheros, `-00001-of-00002.gguf` y siguientes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas MoE: 40 capas troncales, `H = 2048`, 256 expertos enrutados con 8 activos por token mas un experto compartido, y `d_ff = 512`. Esta build no reentrena el modelo: aplica una cuantizacion por recetas. Los expertos enrutados usan `VTQ_T3P5` tanto en gate/up como en down, con un SQNR medido de 18,92 dB en ambos casos, descrito por el autor como de grado cercano a Q4_K_M y un 19 % mas pequeno que los bloques MoE equivalentes. Las proyecciones densas se mantienen en Q8_0 sin perdida y los routers en BF16.

La innovacion tecnica principal es el layout en dos capas de VTQ: los bloques en disco son independientes por fila de 128 elementos, lo que permite trocear el modelo entre una GPU, pipeline parallelism, tensor+expert parallelism y configuraciones de VRAM asimetrica; en el momento de la carga se reordenan con un `memcpy` O(1) a super-tiles `[M=8 × K=128]` compatibles con `mma.sync.aligned.m8n8k4`. El autor declara 0 bytes de staging en memoria compartida, 0 `__syncwarp`, 0 multiplicaciones enteras y un residual exacto de centro `0.0f` en HMMA directo. Sobre la adaptacion linguistica, la KO-LoRA (m=0.15) se declara que reduce la probabilidad de fuga de tokens extranjeros en un factor de 87,7x (de 1,9206 % a 0,0219 %). No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en coreano, ingles y chino.
- Razonamiento y respuesta multi-turno heredados del modelo base Qwen4.
- Decodificacion especulativa mediante el drafter MTP oficial embebido (`blk.40`), sin GPU adicional.
- Compatibilidad con drafter auxiliar externo (`karwin7664/Qwen4-35B-A3B-KO-DMTP-v3` o `DFlash2-B16`).
- Guardia de idioma (`--lang-guard auto`) que bloquea fugas de CJK y permite pasar peticiones estructuradas JSON/GBNF sin alteracion.
- Salida estructurada mediante JSON y GBNF.
- Servidor HTTP compatible con OpenAI y Ollama a traves de VoltaXceed.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia sobre infraestructura V100 heredada: el modelo esta disenado para `1× V100-32GB`, `2× V100-16GB` o `4× V100-16GB`, de modo que permite ejecutar un MoE de ~56B en hardware Volta que de otro modo quedaria fuera de juego para modelos de este tamano.
- Asistentes conversacionales en coreano: la KO-LoRA y el vocabulario de borrador de 64K preservan Hangul y reducen la mezcla de idiomas, lo que resulta adecuado para atencion al cliente o chat en produccion en ese idioma.
- Despliegue con API compatible OpenAI/Ollama: el binario `vx serve` expone un endpoint HTTP en `127.0.0.1:8080`, lo que facilita integrarlo en aplicaciones existentes sin reescribir clientes.
- Generacion con salida estructurada: el paso de peticiones JSON/GBNF sin alteracion permite usarlo en extraccion de datos y pipelines que exigen formato valido.
- Servicio de bajas latencias en V100: el autor reporta hasta 663,5 tok/s en configuracion `2× V100-SXM2-16GB` con `TP-2` y `DFlash2-B16` para el tier 5.1bpw, lo que indica que la familia es apta para cargas interactivas en ese hardware.
- Experimentacion con cuantizacion y decodificacion especulativa: al ser una receta abierta con codec publicado, sirve para evaluar el impacto de VTQ frente a Q8_0 de referencia en tareas de investigacion.
- Escenarios con VRAM asimetrica o pipeline parallelism: el layout por filas de 128 elementos permite repartir el modelo entre GPUs de distinta capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta metricas internas de cuantizacion (SQNR de 18,92 dB en gate/up y down para este tier) y una cifra de throughput especulativo para otro tier de la misma familia (663,5 tok/s en `VTQ-5.1bpw` sobre `2× V100-SXM2-16GB`), no para esta build de 3.7bpw.

## Requisitos de hardware

- VRAM del nucleo: 18,49 GB (4,10 bpw efectivos) mas 11,52 GB de shard PLE `IQ4_NL` residente en RAM del host.
- GPU recomendadas: `1× Tesla V100-32GB`, `2× Tesla V100-16GB` o `4× Tesla V100-16GB`. El autor tambien lista Titan V por ser sm_70.
- GPU consumer: no disponible; el formato esta pensado para Volta y no se declara compatibilidad con RTX u otras arquitecturas consumer.
- Motor de despliegue: VoltaXceed (obligatorio). Para una referencia compatible con llama.cpp estandar, el autor remite a `karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0`.
- Modos de ejecucion: `vx chat` interactivo y `vx serve` con API OpenAI/Ollama.
- Latencia y throughput: no disponibles para este tier concreto. Como referencia de familia, el autor cita 663,5 tok/s exactos sin perdida en el tier 5.1bpw sobre `2× V100-SXM2-16GB` con `TP-2` y `DFlash2-B16`, con 20-25 W menos de consumo por tarjeta frente a `FITQ-5.1bpw`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-VTQ-3.7bpw | 56,38B totales (MoE) | no disponible | VTQ 1.0, 4,10 bpw, 18,49 GB nucleo | Apache 2.0 | HF, 0 descargas |
| VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw | 56,38B totales (MoE) | no disponible | VTQ 1.0, 5,48 bpw, 24,53 GB nucleo | Apache 2.0 | HF, mismo autor |
| VX-Qwen4-35B-A3B-KO-Q8_0 | 56,38B totales (MoE) | no disponible | Q8_0, 8,55 bpw, 38,13 GB | Apache 2.0 | HF, compatible llama.cpp |
| Qwen/Qwen4-35B-A3B (base) | 56,38B totales (MoE) | no disponible | pesos originales | Apache 2.0 | HF |

La comparativa se limita a variantes del mismo modelo base y al original, ya que la informacion proporcionada no incluye modelos de otros desarrolladores con los que contrastar.

## Limitaciones y advertencias

- Dependencia total de VoltaXceed: usa tipos de tensor GGUF nativos `VTQ_T2..VTQ_T5` (64..69) que llama.cpp estandar no reconoce.
- Dirigido exclusivamente a NVIDIA Volta (sm_70); no hay soporte declarado para Ampere, Ada, Hopper ni GPU consumer.
- Requiere 11,52 GB adicionales de RAM del host para el shard PLE, ademas de la VRAM del nucleo.
- La cuantizacion a 3,7bpw (SQNR 18,92 dB) implica perdida de calidad frente al Q8_0 de referencia; el autor la situa en grado cercano a Q4_K_M.
- La adaptacion al coreano se implementa como LoRA sobre proyecciones densas; el comportamiento fuera de ko/en/zh no esta documentado.
- Riesgo de alucinacion y sesgos del modelo base: no evaluados en la informacion disponible.
- Longitud de contexto no declarada para este tier; no debe asumirse la ventana del modelo base.
- Publicacion con 0 descargas y 0 likes: sin validacion externa ni evidencia de uso en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el codec y el motor VoltaXceed tienen sus propias condiciones que deben revisarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-3.7bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia Q8_0 compatible con llama.cpp: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Drafter auxiliar DMTP-v3: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Tier 2.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-2.2bpw
- Tier 2.8bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-2.8bpw
- Tier 3.4bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-3.4bpw
- Tier 4.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-4.2bpw
- Tier 4.5bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-4.5bpw
- Tier 5.1bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw
- Motor de inferencia VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Codec y especificacion VTQ: https://github.com/wjsghk7664/VTQ
