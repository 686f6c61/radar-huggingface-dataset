# karwin7664/VX-Qwen4-35B-A3B-Uncensored-VTQ-3.4bpw

## Resumen

VX-Qwen4-35B-A3B-Uncensored-VTQ-3.4bpw es una cuantización de tipo GGUF v3 con el esquema VTQ 1.0 del modelo `OpenUncensored/Qwen4-35B-A3B-Uncensored`, una variante sin censura del Qwen4-35B-A3B original de Qwen. El autor de la conversión es el usuario `karwin7664` y el formato está pensado para ejecutarse con las herramientas CUDAXceed y VoltaXceed, orientadas a GPUs NVIDIA Volta (`sm_70`) y Turing (`sm_75`) principalmente.

El modelo base emplea una arquitectura MoE con 40 capas de cuerpo (30 GDN y 10 QSA), 256 expertos enrutados con 8 activos por token, una capa MTP embebida (`blk.40`) y una tabla de n-gramas PLE. La cuantización mantiene el núcleo en 17,102 GB (`15,928 GiB`) a 3,9049 bpw, con un shard adicional de 11,520 GB en `IQ4_NL` para la tabla PLE, y un total de 29,2 GB en el repositorio.

El objetivo es doble: reducir requisitos de memoria (aproximadamente 3,4 bits por peso en el tronco) y facilitar la ejecución en hardware no Ampere mediante kernels CUDA especializados. Los idiomas declarados son inglés, coreano, chino y japonés, y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer híbrida (40 capas cuerpo: 30 GDN + 10 QSA), capa MTP embebida (`blk.40`), 256 expertos enrutados con 8 activos, tabla PLE de n-gramas en capa 1 |
| Parametros totales | 56.376.626.816 (según metadatos del Hub) |
| Parametros activos | No disponible (8 expertos activos de 256 enrutados; no se explicita el número de parámetros activos totales) |
| Longitud de contexto | 1M (declarado en la model card) |
| Tipos de cuantizacion | VTQ 1.0: `VTQ_T3` en gate/up y `VTQ_T3P5` en down del tronco; `Q8_0` en proyecciones densas y `output.weight`; `BF16` en `token_embd`, HyperConnection (`hc_*`), router (`ffn_gate_inp`) e `indexer.{q,k}_proj`; `IQ4_NL` en shard PLE; sin cuantizar en normas, `ssm_a`, `ssm_conv1d` (texto truncado en la fuente) |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF v3 (VTQ 1.0), 2 shards |

## Arquitectura y entrenamiento

El modelo base pertenece a la arquitectura `qwen4exp` y combina atención híbrida: de las 40 capas del cuerpo, 30 usan GDN (atención lineal recursiva) y 10 usan QSA (atención con índice). Sobre ese tronco monta una mezcla de expertos con 256 expertos enrutados y 8 activos por token, más una capa MTP (multi-token prediction) embebida en el bloque 40. Además incorpora una tabla PLE (n-gramas) en la capa 1, que en esta cuantización se separa en un shard propio en `IQ4_NL`.

La conversión se realiza directamente desde safetensors de BF16 mediante codificación GPU con `libvtq_enc.so`, sin dependencia de `llama.cpp`. El autor reporta SQNR medido frente al BF16 original: 16,174 dB para gate/up y 18,929 dB para down en los 40 bloques MoE (10.240 expertos enrutados), y 43,499 dB de media para las proyecciones densas en `Q8_0`. El tronco ocupa 17,102 GB (3,9049 bpw) y el shard PLE otros 11,520 GB. El autor no detalla el número de tokens de entrenamiento ni la composición del dataset del modelo base; la variante Uncensored proviene de `OpenUncensored/Qwen4-35B-A3B-Uncensored`, sin datos públicos de alineación o metodología de eliminación de censura en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés, coreano, chino y japonés.
- Razonamiento y matemáticas derivados del modelo Qwen4 subyacente (no se detallan capacidades específicas en la model card).
- MoE con 8 expertos activos de 256, lo que reduce el cómputo por token frente a un modelo denso de tamaño equivalente.
- Contexto de hasta 1M tokens, adecuado para documentos largos y conversaciones de muchas vueltas.
- Multi-token prediction (MTP) mediante la capa embebida `blk.40`.
- Tabla PLE de n-gramas para memoria de contexto y coherencia léxica.
- Ejecución en GPUs Volta (`sm_70`) y Turing (`sm_75`) mediante kernels CUDA propios de CUDAXceed.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y formato GGUF estándar.
- No se documenta soporte explícito de tool calling, función calling ni visión; no disponible.

## Casos de uso

- Despliegue en GPUs de generación anterior (V100 y Turing): gracias a los kernels CUDAXceed y VoltaXceed para `sm_70` y `sm_75`, el modelo puede ejecutarse en tarjetas sin soporte nativo de Ampere, con el tronco en 17,1 GB.
- Chat conversacional multilingüe en inglés, coreano, chino y japonés: la ventana declarada de 1M tokens permite mantener conversaciones largas con historial extenso sin truncar contexto.
- Procesamiento de documentos largos en contexto único: permitiría ingerir manuales o expedientes completos sin recuperación previa. Sin embargo, al ser una cuantización de 3,4 bpw, la precisión en tareas de comprensión profunda puede degradarse respecto al BF16.
- Generación de contenido sin restricciones (creencias, ficción, roleplay): la variante Uncensored elimina filtros de rechazo del modelo original, aunque el usuario debe asumir la responsabilidad de uso.
- Investigación de cuantización: sirve como referencia reproducible del esquema VTQ 1.0, con SQNR publicados, para comparar la pérdida de precisión del tronco MoE (`VTQ_T3/T3P5`) y de la tabla PLE (`IQ4_NL`).
- Integración en pipelines de inferencia vía endpoints: el tag `endpoints_compatible` sugiere compatibilidad con servicios de inferencia gestionados, aunque la model card no detalla el motor exacto.
- Experimentación en codificación de expertos MoE: los 10.240 expertos enrutados codificados con superbloques de 128 elementos ofrecen un caso práctico para estudiar el impacto de cuantizar por experto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato numérico de calidad es el SQNR medido por el autor:

| Tensor | Métrica | Resultado |
|---|---|---|
| gate/up (MoE) | SQNR vs BF16 | 16,174 dB |
| down (MoE) | SQNR vs BF16 | 18,929 dB |
| Proyecciones densas | SQNR medio vs BF16 | 43,499 dB |

El tamaño efectivo del tronco es 17,102 GB (3,9049 bpw) más 11,520 GB de PLE en `IQ4_NL`, con 29,2 GB de repositorio en total.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 29 GB para cargar ambos shards completos; el tronco son 17,1 GB y el shard PLE 11,5 GB, más overhead de caché KV (no reportado).
- GPU recomendadas: Volta (V100, Titan V, `sm_70`) y Turing (Quadro RTX 6000/8000, 2080 Ti, T4, `sm_75`) son el objetivo primario. También hay forks compatibles para Ampere (A100, RTX 30), Ada (RTX 40, L40S), Hopper (H100/H200) y Blackwell (B200, RTX 50, DGX Spark).
- Cabe en GPU de consumo: 2080 Ti (11 GB) o RTX 30 y 40 no tienen VRAM suficiente para el modelo completo, pero al ser MoE con 8 expertos activos podrían plantearse técnicas de descarga a memoria RAM, no documentadas por el autor. No disponible.
- Opciones de despliegue: CUDAXceed (hub principal), VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed, todos del mismo autor. No se menciona vLLM, llama.cpp, Ollama ni TGI; la librería es `cudaxceed` y el formato GGUF v3.
- Latencia y throughput: no disponibles. El autor sugiere "velocidad nativa de Tensor Core" con CUDAXceed v1.1.0, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantización | Licencia |
|---|---|---|---|---|
| VX-Qwen4-35B-A3B-Uncensored-VTQ-3.4bpw | 56,38B totales (MoE, 8/256 activos) | 1M | GGUF v3 VTQ 1.0, 3,4 bpw | Apache-2.0 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56,38B totales (MoE) | 1M | safetensors BF16 | Apache-2.0 (heredada) |
| Qwen/Qwen4-35B-A3B | 56,38B totales (MoE) | 1M | safetensors BF16 | Apache-2.0 |

## Limitaciones y advertencias

- Cuantización agresiva: 3,4 bpw en el tronco y SQNR de 16,2 dB en gate/up implican pérdida de precisión medible; el autor no publica evaluación de perplejidad ni benchmarks de calidad tras cuantizar.
- Riesgo de alucinación: inherente al modelo base, agravado por la cuantización y por la variante Uncensored, que reduce los mecanismos de rechazo y puede generar contenido dañino.
- Sesgos: el levantamiento de censura puede exponer sesgos y contenidos no moderados del modelo original; no hay evaluación de seguridad disponible.
- Idiomas: solo inglés, coreano, chino y japonés; no se documenta un rendimiento fiable en español.
- Licencia Apache 2.0 permite uso comercial, pero la model card no detalla términos del modelo base Qwen4 original ni del derivado Uncensored.
- Dependencia de software propio: la ejecución requiere CUDAXceed o sus forks, no motores estándar como llama.cpp o vLLM; el soporte de contexto de 1M en esta cuantización no está verificado en la card (el texto de la ficha aparece truncado).
- La model card incluye enlaces promocionales (Vast.ai, RunPod, patrocinio); son material publicitario del autor y deben evaluarse con cautela.
- No hay resultados de benchmarks de ningún tipo; cualquier uso en producción debería ir precedido de evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-Uncensored-VTQ-3.4bpw
- Modelo base no censurado: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- CuDAXceed (hub): https://github.com/wjsghk7664/CUDAXceed
- Simulador y guía de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- Plantilla de hardware: https://github.com/wjsghk7664/cudaxceed-cloud
- X del autor: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
