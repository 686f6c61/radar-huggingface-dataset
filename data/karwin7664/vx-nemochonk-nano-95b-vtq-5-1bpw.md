# karwin7664/VX-NemoChonk-Nano-95B-VTQ-5.1bpw

## Resumen

VX-NemoChonk-Nano-95B-VTQ-5.1bpw es una cuantizacion GGUF v3 en formato VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo Mistral 5 Nano Preview (mistralai/NemoChonk-Nano-95B-A7B-Preview), un modelo MoE de 95,2B parametros totales y 6,7B activos con 1M de contexto. La conversion la firma el usuario karwin7664 y esta disenada especificamente para GPUs NVIDIA Volta (sm_70, Tesla V100 y Titan V) mediante el motor de inferencia VoltaXceed y el codec VTQ.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de casi 100B parametros en hardware Volta, que carece de soporte nativo para MXFP4 y otros formatos modernos de cuantizacion. La conversion es calibration-free, decodifica directamente los bloques MXFP4 originales de Mistral a bloques VTQ de 128 elementos con un SQNR medido de 28,36 dB, y preserva capas sensibles sin cuantizar.

El paquete incluye el modelo principal (63,27 GB en 4 shards, 5,32 bpw efectivos), un sidecar MTP de decodificacion especulativa (2,15 GB) y el encoder de vision Pixtral en BF16 sin perdida (3,34 GB). No es compatible con llama.cpp estandar: requiere VoltaXceed para decodificar los tipos de tensor VTQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mistral 5, 40 bloques decodificadores, 28 capas MoE con 512 expertos enrutados por capa) |
| Parametros totales | 95,2B (enrutados: 90,19B; MTP: 3,22B; vision: no disponible) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | VTQ 1.0 (VTQ_T5 up / VTQ_T5 down, 5,32 bpw efectivos), Q8_0 en proyecciones densas, F32/BF16 en capas sensibles |
| Idiomas soportados | en, ko, fr, de, es, ja, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF v3 (tipos VTQ_T2..VTQ_T5, IDs 64..69), sidecars GGUF MTP y Vision BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral 5 Nano Preview con 95,2B parametros totales y 6,7B activos, 40 bloques decodificadores y 28 capas MoE con 512 expertos enrutados por capa. Incluye componentes SSM (ssm_conv1d, ssm_a, ssm_dt, ssm_alpha, ssm_beta), tensores Wide Residual de 3 streams, un indexer DSA y un encoder de vision Pixtral. El tokenizador es Tekken v15 con 262.144 tokens y 532.391 merges BPE, con plantilla de chat Mistral-v15-Reasoning.jinja.

La cuantizacion VTQ 1.0 es calibration-free: decodifica directamente los bloques MXFP4 nativos de Mistral en GPU Volta y los reempaqueta en bloques VTQ de 128 elementos. Las proyecciones densas (token_embd, output, q/k/v/o/gate de GDP y DSA, FFN densa, shared_experts, ffn_routed_down/up) se cuantizan a Q8_0 con SQNR medio de 45,28 dB. Las capas de control, router (ffn_gate_inp, exp_probs_b), indexer, estado SSM, Wide Residual y normas 1D se preservan sin cuantizar en F32 o BF16. Los expertos enrutados MoE (90,19B) y la capa MTP MoE (3,22B) se convierten a VTQ_T5 con SQNR medido de 28,36 dB respecto a la fuente MXFP4. No se dispone de datos sobre el dataset de entrenamiento original, tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multilingue (en, ko, fr, de, es, ja, zh).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el encoder de vision Pixtral en BF16.
- Razonamiento en modo thinking con plantilla Mistral-v15-Reasoning.
- Decodificacion especulativa mediante sidecar MTP de 3 tokens (2,15 GB).
- Contexto largo de hasta 1M tokens.
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada multilingue: el modelo cubre 7 idiomas y 1M de contexto, lo que permite gestionar conversaciones multi-turno extensas con historial completo sin truncar.
- Analisis de documentos extensos con imagenes: la combinacion de contexto de 1M tokens y encoder de vision permite procesar informes, facturas o articulos con figuras en una sola pasada.
- Despliegue en infraestructura Volta existente: organizaciones con Tesla V100 (16 o 32 GB) pueden ejecutar un MoE de 95B sin migrar a Ampere o Hopper, usando 5-6 V100-16GB o 3 V100-32GB.
- Generacion de codigo asistida: no confirmada explicitamente; se recomienda validar antes de usar en produccion.
- Razonamiento en modo thinking para tareas complejas: la plantilla Mistral-v15-Reasoning y la decodificacion especulativa MTP reducen latencia en generaciones largas de razonamiento.
- Procesamiento por lotes de bajo coste: el bajo bpw (5,32) reduce el ancho de banda de memoria, adecuado para despliegues con throughput moderado en GPUs de generacion anterior.
- Investigacion sobre cuantizacion: el ladder de 7 niveles VTQ (2,2 a 5,1 bpw) permite estudiar el compromiso entre SQNR y calidad de salida en hardware Volta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es el SQNR de la cuantizacion respecto a la fuente MXFP4: 28,36 dB para expertos MoE (VTQ_T5) y 45,28 dB de media para proyecciones densas (Q8_0).

## Requisitos de hardware

- VRAM estimada: 63,27 GB para el modelo principal en 4 shards, mas 2,15 GB del sidecar MTP y 3,34 GB del encoder de vision BF16. Total aproximado: 68,8 GB.
- GPU recomendadas: 5-6x Tesla V100-16GB o 3x Tesla V100-32GB (80-96 GB saturados).
- Cabe en consumer GPU: no. Requiere GPUs de datacenter Volta o superiores con suficiente VRAM agregada.
- Opciones de despliegue: exclusivamente VoltaXceed (sm_70, kernels Direct-HMMA [8x128] Quadpair). llama.cpp estandar no decodifica los tipos de tensor VTQ.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa MTP de 3 tokens puede reducir latencia en generacion autoregresiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| VX-NemoChonk-Nano-95B-VTQ-5.1bpw | 95,2B totales / 6,7B activos | 1M | GGUF VTQ 1.0 | mistral-5-ecosystem-open-weight-license | Volta (V100) |
| VX-NemoChonk-Nano-95B-VTQ-4.2bpw | 95,2B totales / 6,7B activos | 1M | GGUF VTQ 1.0 | mistral-5-ecosystem-open-weight-license | Volta (64 GB, 4x V100-16GB) |
| VX-NemoChonk-Nano-95B-VTQ-3.4bpw | 95,2B totales / 6,7B activos | 1M | GGUF VTQ 1.0 | mistral-5-ecosystem-open-weight-license | Volta (48 GB, 3x V100-16GB) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | 1M | MXFP4 (original) | mistral-5-ecosystem-open-weight-license | Ampere/Hopper |

El ladder VTQ de karwin7664 permite elegir el nivel de cuantizacion segun la VRAM disponible: 2,2 bpw (29,45 GB, SQNR 10,21 dB) hasta 5,1 bpw (63,27 GB, SQNR 28,36 dB). El modelo original en MXFP4 requiere hardware con soporte nativo de ese formato, no disponible en Volta.

## Limitaciones y advertencias

- Incompatibilidad con llama.cpp estandar: solo funciona con VoltaXceed. Esto limita las opciones de despliegue y el ecosistema de herramientas.
- Restriccion de hardware: disenado para sm_70 (Volta). No se garantiza funcionamiento en Ampere, Hopper u otras arquitecturas.
- SQNR de 28,36 dB en expertos MoE implica perdida de precision respecto al original MXFP4; puede afectar a tareas sensibles.
- Licencia mistral-5-ecosystem-open-weight-license: revisar terminos de uso comercial en LICENSE.md antes de desplegar en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican los riesgos habituales de modelos de lenguaje.
- Capacidades de codigo, tool calling y agentes no confirmadas en la informacion proporcionada.
- El modelo base es una Preview: puede no representar la version final de Mistral 5.
- Idioma: 7 idiomas soportados, pero no se detalla el nivel de calidad por idioma.
- Sin datos de benchmarks publicados: no se puede comparar calidad de salida con modelos similares.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-5.1bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Codec VTQ: https://github.com/wjsghk7664/VTQ
- Motor de inferencia VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Nivel 2,2 bpw: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-2.2bpw
- Nivel 3,4 bpw: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-3.4bpw
- Nivel 4,2 bpw: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-4.2bpw
