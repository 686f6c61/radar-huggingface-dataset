# karwin7664/VX-P6-NL3-CNY256

## Resumen

VX-P6-NL3-CNY256 es una cuantización no lineal de 3 bits de Qwen3.8-Flash-Next, un modelo MoE de 48 capas con arquitectura `qwen4exp` y 176.943.899.520 parámetros totales. La publica el usuario karwin7664 bajo licencia Apache-2.0 y está diseñada específicamente para el motor de inferencia VoltaXceed (versión >= v0.1.1), un runtime orientado a GPUs Volta (Tesla V100). No es un modelo nuevo entrenado desde cero, sino una reempaquetadura optimizada para que el modelo base quepa íntegramente en 64 GB de VRAM repartidos entre cuatro V100-SXM2 de 16 GB, sin pérdida de expertos enrutados.

La innovación principal es el esquema de cuantización `NL3-CNY256`: 27 capas MoE enrutadas (`gate_up_proj`) se recuantizan mediante sketching de Hessiano column-Nyström de rango 256, diagonal exacta y block-LDLQ sobre codebooks escalares no lineales de 8 niveles (`NL3_32` / `NL3_8`). El calibrado usa 300.000 tokens multilingües y de código. El resultado son tipos de tensor personalizados (51 y 53) que `llama.cpp` estándar no puede decodificar; solo VoltaXceed implementa los kernels de dequantización alineados con Tensor Cores de Volta.

El paquete incluye además `mtp.vxd`, un drafter especulativo de una capa Multi-Token Prediction de 1,89 GB que acelera la decodificación 2,58 veces (de 114,5 a 295,5 tok/s) sin GPUs adicionales y con cero discrepancias frente a la salida del modelo objetivo. Es relevante para quienes despliegan modelos MoE grandes en hardware Volta heredado y necesitan throughput competitivo con presupuesto de VRAM ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`), 48 capas, 512E-K10 |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NL3_32 / NL3_8 (3 bits no lineal, block-LDLQ, rango 256); GSQ-RCO en pesos densos |
| Idiomas soportados | en, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (4 shards: 3 x 55,5 GB + 1 x 28,8 GB) + `mtp.vxd` (1,89 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer con mezcla de expertos de 48 capas y configuración 512E-K10 (512 expertos, 10 activos por token, según la nomenclatura de la model card). Esta ficha corresponde a una cuantización, no a un entrenamiento nuevo: no se aportan datos sobre el corpus original ni sobre las fases de RLHF o DPO del modelo base.

La contribución técnica reside en el pipeline de cuantización. Las 27 capas MoE enrutadas se procesan con sketching de Hessiano column-Nyström de rango 256 sobre 300.000 tokens de calibración multilingües y de código, se combinan con la diagonal exacta del Hessiano y se ajustan con block-LDLQ a codebooks escalares no lineales de 8 niveles. Los pesos densos y de atención usan GSQ-RCO. El paquete incorpora además un drafter MTP de una capa (`mtp.vxd`, huella `5a393b88a1ee86be`) convertido desde `Qwen3.8-Flash-Next-MTP-de4b8e4d` con una cabeza compacta Q4_K, que propone de 1 a 7 tokens candidatos en aproximadamente 1,9 ms y los verifica en una única pasada paralela del modelo objetivo. Opcionalmente se puede acoplar un segundo drafter DFlash2 (`vx-p6-ko-dflash2-gen3`) para predicción de bloques de hasta 16 tokens desde las capas 5, 15, 25, 35 y 45.

## Capacidades

- Generación de texto conversacional multilingüe en inglés, coreano y chino.
- Razonamiento y generación de código, con rendimiento medido específicamente en tareas de código KO y EN.
- Generación de texto estructurado (struct), con throughput medido superior al de prosa.
- Decodificación especulativa integrada mediante `mtp.vxd`, con verificación exacta y cero discrepancias.
- Soporte opcional de decodificación especulativa híbrida MTP + DFlash2 en topología 4+1 GPUs.
- Servidor HTTP compatible con la API de OpenAI a través de VoltaXceed (`vx serve`), con planificador automático de tensor parallelism y expert parallelism.
- Ejecución multi-GPU con sharding TP-4 y residencia completa de expertos en VRAM.
- Tabla de embeddings PLE (28,8 GB) mapeada desde page cache de RAM, sin consumo de VRAM.
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Despliegue de un MoE de 177.000 millones de parámetros en infraestructura Volta existente: el paquete cabe en 4 x V100-SXM2 de 16 GB con cero expertos fuera de VRAM, lo que permite reutilizar clústeres V100 sin migrar a A100 o H100.
- Servicio de chat multilingüe EN/KO/ZH: con `vx serve` se expone un endpoint compatible con OpenAI y el drafter MTP se detecta automáticamente, alcanzando 295,5 tok/s agregados en la configuración de referencia.
- Generación de código en coreano e inglés: los benchmarks reportan 282,4 tok/s en código KO y 393,7 tok/s en código EN con MTP activo, adecuado para asistentes de autocompletado o generación de parches en pipelines internos.
- Producción de texto estructurado (JSON, YAML, tablas): la configuración con MTP alcanza 324,2 tok/s en struct KO y 386,1 tok/s en struct EN, útil para extracción de datos y generación de informes.
- Investigación en cuantización extrema: el repositorio incluye `manifest.json` con la receta completa y `SHA256SUMS.txt`, lo que facilita reproducir y auditar el esquema NL3-CNY256 frente a alternativas de 3 bits uniformes.
- Evaluación de decodificación especulativa: `mtp.vxd` y el modo híbrido con DFlash2 permiten medir aceptación (τ) y speedup en cargas reales con `vx-spec bench`, comparando políticas `chain7c0.5` y bloques de 16 tokens.
- Inferencia de bajas latencias en un solo nodo de 80 GB: los shards 1 a 3 (55,5 GB) caben en una única GPU de 80 GB, simplificando el despliegue frente a configuraciones multi-GPU.

## Benchmarks y rendimiento

Resultados verificados en 4 x Tesla V100-SXM2-16GB NVLink 2.0 a 1.053 MHz, 12 prompts de 512 tokens, KV en f16, `relax 0.30`, cero discrepancias.

| Configuracion de drafter | Global (tok/s) | Speedup | Aceptados / Win (τ) | KO medio | EN medio | KO prosa | EN prosa | KO codigo | EN codigo | KO struct | EN struct |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Sin MTP (`chain0`) | 114,50 | 1,00x | 1,000 | 114,0 | 115,0 | 113,7 | 114,3 | 114,7 | 115,4 | 113,7 | 115,3 |
| + `mtp.vxd` (4 GPUs) | 295,50 | 2,58x | 4,768 | 264,0 | 335,5 | 211,1 | 262,2 | 282,4 | 393,7 | 324,2 | 386,1 |
| + `mtp.vxd` + `incoai-dflash2` (B=16, 4+1) | 317,38 | 2,77x | 4,746 | 284,8 | 358,4 | 230,4 | 289,4 | 299,2 | 418,3 | 350,6 | 396,2 |
| + `mtp.vxd` + `vx-p6-ko-dflash2-gen3` (4+1) | 318,64 | 2,78x | 4,653 | 290,7 | 352,5 | 234,7 | 279,9 | 305,6 | 406,7 | 359,0 | 403,3 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; las cifras anteriores miden throughput de decodificación, no precisión de tareas.

## Requisitos de hardware

- VRAM: 55,5 GB para los shards 1 a 3 (pesos densos, atención y 24.576 expertos enrutados). El shard 4 (28,8 GB, tabla PLE) reside en RAM y se mapea por page cache, sin VRAM.
- Configuraciones válidas: 4 x V100-SXM2 de 16 GB (16+16+16+16), 16+16+32 GB (64 GB totales) o 1 x GPU de 80 GB.
- El drafter `mtp.vxd` añade 1,89 GB en total, aproximadamente 0,48 GB por GPU con TP-4.
- El modo híbrido DFlash2 requiere una quinta GPU (topología 4+1).
- GPU recomendadas: Tesla V100-SXM2 (objetivo principal, kernels alineados con Tensor Cores de Volta). No se documenta soporte para Ampere, Ada o Hopper.
- No cabe en GPUs de consumo convencionales; el mínimo práctico es una GPU de 80 GB o un nodo de 4 x 16 GB.
- Despliegue: exclusivamente mediante VoltaXceed (`vx chat`, `vx serve`, `vx-spec bench`). `llama.cpp`, vLLM, TGI y Ollama no decodifican los tipos `NL3_*`.
- Throughput de referencia: 114,5 tok/s sin MTP, 295,5 tok/s con MTP, hasta 318,64 tok/s con MTP + DFlash2 en 4 x V100 NVLink.
- Latencia del drafter: aproximadamente 1,9 ms por propuesta de 1 a 7 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime | Notas |
|---|---|---|---|---|---|---|
| VX-P6-NL3-CNY256 | 176,9 B (MoE) | no disponible | NL3 3 bits no lineal | Apache-2.0 | VoltaXceed | Cabe en 64 GB VRAM, MTP incluido |
| Qwen3.8-Flash-Next (base) | 176,9 B (MoE) | no disponible | BF16/FP16 original | Apache-2.0 | Soportes estándar | Requiere mucha más VRAM; sin cuantización NL3 |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | 176,9 B (MoE) | no disponible | GSQ-RCO | Apache-2.0 | llama.cpp y compatibles | Cuantización previa sobre la que se construye esta |
| `vx-p6-ko-dflash2-gen3` | drafter auxiliar | no aplica | no disponible | no disponible | VoltaXceed | Drafter DFlash2 opcional para modo 4+1 |

No se dispone de datos de benchmarks de calidad que permitan comparar precisión frente a las alternativas; la comparación se limita a formato, licencia y requisitos de despliegue.

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos de tensor `NL3_32` y `NL3_8` solo los decodifica VoltaXceed >= v0.1.1; `llama.cpp` estándar y otros runtimes fallarán al cargar el modelo.
- Hardware específico: los kernels están optimizados para Tensor Cores de Volta; no se garantiza funcionamiento ni rendimiento en arquitecturas posteriores.
- Idiomas limitados a inglés, coreano y chino; no se documenta soporte de español ni de otras lenguas.
- La cuantización a 3 bits no lineal puede degradar la precisión frente al modelo base; no se publican métricas de calidad (MMLU, HumanEval) que permitan cuantificar la pérdida.
- Riesgo de alucinación inherente al modelo base, no evaluado en la información disponible.
- Sesgos del modelo base no documentados en esta ficha.
- El shard PLE de 28,8 GB depende de page cache en RAM; un sistema con poca memoria o presión de caché puede degradar la latencia.
- El modo híbrido DFlash2 exige una GPU adicional y variables de entorno específicas (`VX_DFLASH2_MODEL`, `VX_DFLASH2_VOCAB`, `VX_DFLASH2_DEVICE`).
- Verificar la integridad con `SHA256SUMS.txt` antes del despliegue; el repositorio ocupa 86,2 GB.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el cumplimiento de la licencia del modelo base recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-NL3-CNY256
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantización GSQ-RCO de referencia: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Drafter DFlash2 opcional: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
