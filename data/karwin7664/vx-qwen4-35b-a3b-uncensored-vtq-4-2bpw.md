# karwin7664/VX-Qwen4-35B-A3B-Uncensored-VTQ-4.2bpw

## Resumen

VX-Qwen4-35B-A3B-Uncensored-VTQ-4.2bpw es una cuantización de 4,2 bits por peso (bpw) en formato GGUF v3 generada con el cuantizador VTQ 1.0 sobre el modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, a su vez derivado de Qwen/Qwen4-35B-A3B. La publica el usuario karwin7664 y está pensada para ejecutarse con el motor CUDAXceed (y sus forks VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed), con soporte explícito para GPUs Volta (sm_70) y Turing (sm_75) además de arquitecturas posteriores.

El modelo subyacente es un MoE de tipo qwen4exp con 40 capas corporales (30 GDN y 10 QSA), una capa MTP embebida (blk.40), 256 expertos enrutados con 8 activos, una tabla PLE de n-gramas en la capa 1 y una ventana de contexto de 1M tokens. Los metadatos del Hub declaran 56.376.626.816 parámetros en los pesos completos, aunque el nombre del repositorio indica 35B-A3B, lo que sugiere que el conteo del Hub incluye la tabla PLE y la capa MTP.

La relevancia de esta publicación radica en que permite ejecutar un MoE de gran tamaño con cuantización de celosía (trellis quantization) sin calibración y con calidad medida mediante SQNR, en hardware NVIDIA antiguo (Volta/Turing) que normalmente queda fuera de los motores de inferencia modernos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido tipo qwen4exp (40 capas corporales: 30 GDN + 10 QSA, más 1 capa MTP embebida blk.40) |
| Parámetros totales | 56.376.626.816 (metadatos del Hub); el nombre indica 35B-A3B |
| Parámetros activos | 8 expertos activos de 256 enrutados por capa (A3B en el nombre); cifra exacta de parámetros activos no disponible |
| Longitud de contexto | 1M tokens (según la model card) |
| Tipos de cuantización | VTQ 1.0 (VTQ_T4, 4,2 bpw; superbloques canónicos de 128 elementos), Q8_0 para proyecciones densas y output.weight, BF16 para token_embd, HyperConnection (hc_*), router (ffn_gate_inp) e indexer.{q,k}_proj de QSA, IQ4_NL para el shard de la tabla PLE |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (3 shards; tronco 20,458 GB / 19,053 GiB a 4,6711 bpw + shard PLE IQ4_NL de 11,520 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE qwen4exp con 40 capas corporales compuestas por 30 capas GDN y 10 capas QSA, una capa MTP (multi-token prediction) embebida como blk.40, 256 expertos enrutados por capa con 8 activos, una tabla PLE de n-gramas ubicada en la capa 1 y un contexto de 1M tokens. Esta compilación concreta no se ha entrenado desde cero: es una conversión de cuantización del checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez parte de Qwen/Qwen4-35B-A3B. No se dispone de información sobre el corpus de entrenamiento original, el número de tokens vistos ni si hubo fases de RLHF o DPO.

La innovación técnica de esta publicación es la cuantización VTQ 1.0 (trellis quantization) sin calibración, realizada directamente desde safetensors de HuggingFace sin depender de llama.cpp. Las 40 capas MoE corporales (10.240 expertos enrutados) se codifican en superbloques canónicos de 128 elementos mediante libvtq_enc.so en GPU, con una SQNR medida de 22,313 dB tanto en gate/up como en down frente al BF16 original. Las proyecciones densas y output.weight se cuantizan a Q8_0 con una SQNR media de 43,499 dB. Se mantienen en BF16 token_embd, HyperConnection (hc_*), el router (ffn_gate_inp) y las proyecciones separadas indexer.{q,k}_proj de QSA; las normas, ssm_a, ssm_conv1d, ssm_dt.bias, ssm_{alpha,beta} y ffn_gate_inp_shexp también se preservan sin cuantizar (la model card se corta en este punto). El shard de la tabla PLE se cuantiza aparte en IQ4_NL (11,520 GB).

## Capacidades

- Generación de texto conversacional en inglés, coreano, chino y japonés.
- Razonamiento multi-paso y soporte de agentes mediante las capas QSA y la capa MTP de predicción multi-token.
- Predicción multi-token (MTP) integrada en el modelo como capa blk.40, orientada a decodificación especulativa.
- Modelo sin censura (uncensored): el checkpoint base está afinado para reducir rechazos en contenido sensible.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Uso de tabla PLE de n-gramas en la capa 1 para mejorar la modelización de secuencias.
- Compatibilidad declarada con endpoints (tag endpoints_compatible) y pipeline text-generation.
- Soporte de function calling y tool calling: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multi-turno en inglés o coreano: el modelo gestiona conversaciones largas gracias a su ventana de 1M tokens, manteniendo el historial completo sin truncar.
- Análisis de documentos extensos en chino o japonés: contratos, informes o artículos de más de cientos de miles de tokens se procesan en una sola pasada sin chunking agresivo.
- Generación de contenido creativo sin restricciones editoriales: el ajuste uncensored permite redactar ficción o guiones con temáticas sensibles sin rechazos sistemáticos.
- Despliegue en infraestructura Volta o Turing heredada: la cuantización VTQ 1.0 con soporte sm_70/sm_75 permite aprovechar V100, Titan V, T4 o 2080 Ti que no son compatibles con motores modernos como vLLM.
- Servicio de chat multilingüe con requisitos de privacidad: al ejecutarse en local con CUDAXceed, los datos no salen del entorno, y cubre los cuatro idiomas declarados.
- Prototipado de agentes con predicción multi-token: la capa MTP embebida acelera la generación en motores que la aprovechan para decodificación especulativa.
- Evaluación comparativa de cuantizadores: la SQNR publicada (22,313 dB en expertos, 43,499 dB en densas) sirve como referencia para medir el impacto de VTQ 1.0 frente a otras cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card solo aporta métricas de fidelidad de cuantización (SQNR frente a BF16): 22,313 dB en gate/up y down para los expertos enrutados, y 43,499 dB de media en las proyecciones densas cuantizadas a Q8_0. No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 32,5 GB, por lo que la inferencia requiere al menos ~33 GB de VRAM para cargar todos los shards; con overhead de contexto y KV cache conviene contar con 40-48 GB.
- Shards: 3 en total; tronco de 20,458 GB (19,053 GiB a 4,6711 bpw) más shard PLE IQ4_NL de 11,520 GB.
- GPUs compatibles declaradas: Volta (V100, Titan V, sm_70), Turing (Quadro RTX 6000/8000, 2080 Ti, T4, sm_75), Ampere (A100, RTX 30, sm_80/86), Ada (RTX 40, L40S, RTX 6000 Ada, sm_89), Hopper (H100, H200, GH200, sm_90a) y Blackwell (B200, RTX 50, sm_120a/121a nativo; sm_100a/103a portable).
- GPU de consumo: no cabe en una GPU de consumo de gama media; sí en configuraciones multi-GPU o en tarjetas de 48 GB (RTX 6000 Ada, RTX PRO 6000 o A6000) y en A100/H100 de 80 GB. Una RTX 4090 de 24 GB no puede cargar el modelo completo.
- Motores de despliegue: CUDAXceed v1.1.0 como hub principal, con forks específicos (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed); también hay plantillas de despliegue en cloud (Vast.ai y RunPod).
- llama.cpp, Ollama, vLLM y TGI: no compatibles según la información disponible, ya que el formato VTQ 1.0 depende de CUDAXceed y la conversión se realizó sin llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Cuantización | Licencia | Motor |
|---|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-Uncensored-VTQ-4.2bpw | MoE qwen4exp (GDN+QSA+MTP) | 56,38B nominales (35B-A3B) | 1M | VTQ 1.0 4,2 bpw | Apache 2.0 | CUDAXceed |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | MoE qwen4exp (base) | No disponible | 1M | BF16/FP16 (base) | Apache 2.0 | Transformers / CUDAXceed |
| Qwen/Qwen4-35B-A3B | MoE qwen4exp (base original) | 35B-A3B | No disponible | BF16 | Apache 2.0 | Transformers / vLLM |

Las alternativas específicas de cuantización VTQ 4,2 bpw para otros modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: al ser un modelo "uncensored", puede producir contenido sensible, ofensivo o polarizado; no se documentan evaluaciones de seguridad ni de sesgo.
- Riesgo de alucinación: no hay datos de benchmarks ni de tasas de alucinación; la cuantización a 4,2 bpw por expertos (SQNR de 22,313 dB) introduce ruido adicional frente al BF16.
- Idiomas: solo se declaran en, ko, zh y ja; el castellano no está soportado oficialmente.
- Tool calling: no confirmado en la información disponible, aunque la arquitectura QSA/MTP lo haría plausible.
- Licencia: Apache 2.0 permite uso comercial, pero el autor del cuantizador no ofrece garantías; además, el modelo base está marcado como "uncensored", lo que traslada la responsabilidad del filtrado de contenido al desplegador.
- Compatibilidad restringida: la cuantización VTQ 1.0 requiere los motores CUDAXceed; no es portable a llama.cpp, Ollama, vLLM ni TGI.
- Requisitos de memoria elevados: 32,5 GB en disco y alrededor de 33-48 GB de VRAM, fuera del alcance de GPUs de consumo de 24 GB.
- La model card está parcialmente truncada en la descripción de las capas preservadas en BF16 (normas, ssm_*, ffn_gate_inp_shexp), por lo que no se puede confirmar la lista completa de tensores sin cuantizar.
- El conteo de parámetros del Hub (56,38B) no coincide con el nombre (35B-A3B); probablemente incluye PLE y MTP, pero no se documenta explícitamente.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-Uncensored-VTQ-4.2bpw
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- CUDAXceed (hub principal): https://github.com/wjsghk7664/CUDAXceed
- Setup interactivo y simulador de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Repositorio cloud/templates: https://github.com/wjsghk7664/cudaxceed-cloud
- Plantilla Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-Qwen4-35B-A3B-Uncensored-VTQ-4.2bpw
- RunPod: https://runpod.io?ref=f5b5tjov
- X del autor: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
