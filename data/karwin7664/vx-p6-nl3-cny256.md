# karwin7664/VX-P6-NL3-CNY256

## Resumen

VX-P6-NL3-CNY256 es una cuantización personalizada de 3 bits no lineal del modelo Qwen3.8-Flash-Next, publicada por el usuario karwin7664. El modelo base es un transformer MoE de 48 capas con 176.943.899.520 parámetros totales y configuración de expertos 512E-K10 (512 expertos, 10 activos por token). Esta ficha se centra en la variante cuantizada, diseñada específicamente para el motor de inferencia VoltaXceed, un runtime propio del autor orientado a GPUs Volta (V100).

La relevancia de esta publicación radica en su enfoque de ingeniería: consigue que un modelo MoE de casi 177.000 millones de parámetros quepa íntegramente en 64 GB de VRAM distribuidos en cuatro Tesla V100-SXM2 de 16 GB, sin pérdida de expertos (zero expert misses). Para ello emplea un esquema de cuantización no lineal de 3 bits calibrado con información Hessiana (column-Nyström rank-256 más block-LDLQ) y un drafter de decodificación especulativa de una capa (mtp.vxd) que acelera la generación aproximadamente 2,58 veces sin degradar la salida.

El modelo está pensado para despliegues de investigación sobre hardware Volta antiguo, no para consumidores generales: los tipos de tensor personalizados NL3_32 y NL3_8 no son decodificables por llama.cpp estándar y requieren VoltaXceed v0.1.1 o superior. La licencia es qwen-community-1.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas, configuración 512E-K10, `general.architecture == "qwen4exp"`) |
| Parametros totales | 176.943.899.520 |
| Parametros activos | 10 expertos enrutados por token (sobre 512 totales); número exacto de parámetros activos no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NL3_32 y NL3_8 (3 bits no lineal, codebooks escalares de 8 niveles, empaquetado L4); tipos de tensor 51/53; GSQ-RCO en algunas capas |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (etiquetada como `other` en el repo) |
| Formato de pesos | GGUF (4 shards: 3 de 55,5 GB + 1 de 28,8 GB), más `mtp.vxd` (1,89 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer MoE de 48 capas con 512 expertos y 10 activos por token, identificado internamente con la arquitectura `qwen4exp`. Esta publicación no entrena el modelo desde cero: aplica una re-cuantización sobre los pesos del base. En concreto, 27 capas MoE enrutadas (`gate_up_proj`) se re-cuantizan mediante column-Nyström rank-256 con sketching Hessiano, diagonal exacta y block-LDLQ, proyectando los pesos sobre codebooks escalares no lineales de 8 niveles (NL3_32 / NL3_8). La calibración emplea 300.000 tokens multilingües y de código. El resto de pesos densos y de atención conserva la cuantización GSQ-RCO del checkpoint intermedio de ISTA-DASLab.

La innovación principal es el empaquetado L4 de los tensores de 3 bits con kernels de de-cuantización alineados a los Tensor Cores de Volta, integrados en el motor VoltaXceed. Además, el repo incluye un drafter de decodificación especulativa de una capa (`mtp.vxd`, 1,89 GB) derivado de Qwen3.8-Flash-Next-MTP y una cabeza compacta Q4_K, que propone de 1 a 7 tokens candidatos en aproximadamente 1,9 ms y los verifica en una única pasada paralela del modelo objetivo. No se dispone de información sobre el número total de tokens de entrenamiento del modelo base ni sobre fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, coreano y chino.
- Razonamiento y generación de código, con rendimiento medido en prompts de código KO y EN en los benchmarks del autor.
- Generación de texto estructurado (struct): el autor reporta métricas específicas para KO Struct y EN Struct.
- Decodificación especulativa integrada mediante `mtp.vxd`, con verificación exacta (0 mismatches) y sin GPUs adicionales.
- Modo híbrido opcional MTP + DFlash2 para predicción en bloque de hasta 16 tokens con una quinta GPU.
- Servidor HTTP compatible con la API de OpenAI a través de VoltaXceed (`vx serve`), con planificador automático de tensor/pipeline parallelism.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación sobre cuantización extrema: el modelo sirve como banco de pruebas para evaluar esquemas de 3 bits no lineales calibrados con Hessiano en modelos MoE de gran tamaño, comparando la pérdida de calidad frente a cuantizaciones uniformes de 3 bits.
- Despliegue en clústeres legacy de V100: permite ejecutar un MoE de 177.000 millones de parámetros en cuatro V100-SXM2 de 16 GB con NVLink, un hardware que de otro modo no podría alojar el modelo en precisión completa.
- Servicio de chat multilingüe EN/KO/ZH: el servidor compatible con OpenAI de VoltaXceed permite exponer el modelo como endpoint para aplicaciones de conversación en esos tres idiomas.
- Generación de código asistida: los benchmarks del autor muestran un throughput de hasta 393,7 tok/s en EN Code con `mtp.vxd`, adecuado para autocompletado interactivo en entornos de desarrollo.
- Aceleración de inferencia autoregresiva: el drafter `mtp.vxd` puede estudiarse como referencia para implementar decodificación especulativa sin coste adicional de VRAM en modelos MoE con cuello de botella en ancho de banda HBM.
- Evaluación de motores de inferencia alternativos: útil para comparar VoltaXceed frente a llama.cpp en escenarios donde los tipos de tensor personalizados impiden usar el runtime estándar.
- Prototipado de pipelines de generación estructurada: las métricas de KO Struct y EN Struct sugieren uso en extracción de datos y formateo de salida en coreano e inglés.

## Benchmarks y rendimiento

Los datos publicados miden throughput de decodificación, no calidad de tarea. Configuración: 4× Tesla V100-SXM2-16GB NVLink 2.0 a 1.053 MHz, 12 prompts de 512 tokens, KV en f16, relax 0,30 y 0 mismatches.

| Configuracion del drafter | Global (tok/s) | Aceleracion | Aceptados (τ) | Coreano medio | Ingles medio | KO Prose | EN Prose | KO Code | EN Code | KO Struct | EN Struct |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Sin MTP (chain0) | 114,50 | 1,00× | 1,000 | 114,0 | 115,0 | 113,7 | 114,3 | 114,7 | 115,4 | 113,7 | 115,3 |
| + mtp.vxd (solo 4 GPU) | 295,50 | 2,58× | 4,768 | 264,0 | 335,5 | 211,1 | 262,2 | 282,4 | 393,7 | 324,2 | 386,1 |
| + mtp.vxd + incoai-dflash2 (B=16, 4+1) | 317,38 | 2,77× | 4,746 | 284,8 | 358,4 | 230,4 | 289,4 | 299,2 | 418,3 | 350,6 | 396,2 |
| + mtp.vxd + vx-p6-ko-dflash2-gen3 (4+1) | 318,64 | 2,78× | 4,653 | 290,7 | 352,5 | 234,7 | 279,9 | 305,6 | 406,7 | 359,0 | 403,3 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: 64 GB en total para los shards 1-3 (55,5 GB de pesos densos, atención y expertos enrutados) distribuidos en 4× V100-SXM2 de 16 GB, una configuración 16+16+32 GB o una única GPU de 80 GB.
- El shard 4 (28,8 GB, tabla de embeddings PLE) reside en RAM y se mapea automáticamente por page cache; no consume VRAM de GPU.
- GPU soportadas: Tesla V100-SXM2 (objetivo principal, con Kernels de Tensor Core Volta). Otras arquitecturas no están confirmadas en la información disponible.
- GPU de consumo: no cabe en GPUs consumer de 16 o 24 GB; requiere al menos 64 GB de VRAM agregada.
- El drafter `mtp.vxd` ocupa aproximadamente 0,48 GB por GPU en TP-4 y no necesita GPUs adicionales. El modo híbrido DFlash2 requiere una quinta GPU.
- Despliegue: exclusivamente mediante VoltaXceed v0.1.1 o superior (`vx chat`, `vx serve`, `vx-spec bench`). llama.cpp estándar no decodifica los tipos NL3_*.
- Throughput medido: 114,50 tok/s sin MTP y hasta 318,64 tok/s con el híbrido MTP + DFlash2 en la configuración de 4+1 V100. Latencia del drafter: aproximadamente 1,9 ms por propuesta.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| VX-P6-NL3-CNY256 | 176.943.899.520 | no disponible | NL3 3 bits no lineal (GGUF) | qwen-community-1.0 | 4× V100 16 GB o 1× 80 GB |
| Qwen3.8-Flash-Next (base) | 176.943.899.520 | no disponible | BF16/FP16 original | qwen-community-1.0 | Multi-GPU de alta gama |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | no disponible | no disponible | GSQ-RCO | no disponible | no disponible |

No se dispone de datos de rendimiento de calidad comparables entre estas variantes en la información proporcionada. La comparación se limita a parámetros, esquema de cuantización y requisitos de hardware.

## Limitaciones y advertencias

- Dependencia total del motor VoltaXceed: los tipos de tensor NL3_32 y NL3_8 (51/53) no son compatibles con llama.cpp ni con otros runtimes GGUF convencionales.
- La cuantización de 3 bits no lineal, aunque calibrada con Hessiano, introduce degradación de calidad frente al modelo base; el autor no publica métricas de calidad de tarea que la cuantifiquen.
- Idiomas limitados a inglés, coreano y chino; el castellano no está entre los idiomas declarados.
- Longitud de contexto no documentada en la información disponible; no debe asumirse una ventana larga sin verificarla.
- Riesgo de alucinación inherente al modelo base, no evaluado en esta variante cuantizada.
- Sesgos del modelo base no documentados en la información proporcionada.
- Licencia qwen-community-1.0: es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial, ya que las condiciones concretas no se detallan en la model card.
- El rendimiento medido corresponde exclusivamente a V100-SXM2 con NVLink 2.0; los valores de throughput no son extrapolables a otras GPUs.
- El modo híbrido DFlash2 requiere descargar un modelo adicional y una quinta GPU, con flags de configuración adicionales en versiones de VoltaXceed anteriores a v0.1.2.
- Repositorio con 0 likes y 436 descargas en el momento de la consulta: ecosistema pequeño, sin validación independiente conocida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/VX-P6-NL3-CNY256
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint intermedio GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Drafter híbrido DFlash2 del autor: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
