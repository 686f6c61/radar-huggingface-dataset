# IteraCompute/sabi-noema-1.5-NVFP4

## Resumen

`sabi-noema-1.5-NVFP4` es una cuantizacion en NVFP4 (W4A16) del modelo multimodal `sabicap/sabi-noema-1.5`, un VLM de 27B orientado a programacion agentica y uso de herramientas, construido sobre la arquitectura `Qwen3_5ForConditionalGeneration` con 64 capas hibridas (48 Gated DeltaNet y 16 de atencion completa) y un codificador de vision de 333 tensores. La cuantizacion la publica IteraCompute usando `compressed-tensors` y reduce el checkpoint de 50,96 GiB en BF16 a 18,39 GiB (-63,9%), lo que permite desplegarlo en una unica GPU de 24-32 GB (RTX 5090, RTX 4090 o L4).

La relevancia de esta build radica en que mantiene en BF16 nativo todos los modulos sensibles: las 48 puertas de estado Gated DeltaNet (`in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`), los 333 tensores del codificador de vision, los `embed_tokens` de 248K, `lm_head`, QK-Norms y todas las RMSNorms. Solo se cuantizan las 400 proyecciones lineales 2D con NVFP4 E2M1 (`group_size=16`) y escalas FP8-E4M3 por bloque, con una fidelidad media de 20,461 dB de SQNR.

El modelo esta pensado para vLLM sobre hardware Blackwell y se distribuye bajo licencia Apache-2.0, con verificacion estructural mediante `validate_artifact.py`, `SHA256SUMS` y `quantization-run.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 64 capas (48 Gated DeltaNet + 16 Full-Attention), `Qwen3_5ForConditionalGeneration`, con codificador de vision |
| Parametros totales | 27B (segun la model card del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 E2M1, W4A16, `group_size=16`, escalas FP8-E4M3 por bloque, `weight_global_scale` FP32; modulos sensibles en BF16 nativo |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`compressed-tensors`), 5 shards, 1.984 tensores, 18,39 GiB |

## Arquitectura y entrenamiento

El modelo base combina 48 capas Gated DeltaNet (mecanismo de estado recurrente con decaimiento controlado por puertas) con 16 capas de atencion completa, lo que da un patron hibrido de atencion disenado para reducir coste de contexto largo manteniendo capacidad de recuperacion. Incluye un codificador de vision de 333 tensores (`model.visual.*`) para entrada image-text-to-text. La model card menciona el tag `loopres` asociado a residuales en bucle, sin mas detalle tecnico disponible.

El fine-tune del modelo base esta orientado a programacion agentica y tool-use sobre Qwen3.8-27B. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion se realizo mediante quantizacion en streaming desde el commit fijado `5124b31c9d04218c82623a0bd963a4db5e16ef99`, con preflight estructural y verificacion de integridad.

## Capacidades

- Generacion de texto y razonamiento multi-paso en modo agente.
- Generacion y edicion de codigo, con enfasis en flujos agenticos.
- Tool calling y function calling para integracion en pipelines automatizados.
- Entrada multimodal image-text-to-text: inspeccion de UI, capturas y diagramas tecnicos.
- Capacidades multilingues con soporte principal de ingles y chino.
- Atencion hibrida con estado recurrente (Gated DeltaNet) para contextos largos.
- Modo de razonamiento con etiquetas think segun la nomenclatura habitual de la familia Qwen3.5 (no confirmado explicitamente en la informacion disponible).

## Casos de uso

- Asistente de programacion en IDE: el modelo puede resolver tareas de edicion multi-archivo y llamadas a herramientas gracias a su entrenamiento agentico y su ventana de atencion hibrida, desplegado en una RTX 5090 o 4090 con 24-32 GB.
- Revision de interfaces y capturas: al aceptar image-text-to-text, permite auditar pantallas, detectar regresiones visuales o generar codigo a partir de mockups en pipelines de QA.
- Agente autonomo de CI/CD: con tool calling puede invocar comandos, leer logs y proponer parches dentro de un bucle de varios pasos, ejecutandose en vLLM sobre una L4 o RTX 4090 para tareas de bajo coste.
- Atencion tecnica especializada con contexto largo: las 48 capas Gated DeltaNet reducen el coste por token en conversaciones extensas, adecuado para soporte de desarrolladores con historiales largos.
- Generacion de codigo en produccion: la cuantizacion NVFP4 mantiene SQNR de 20,461 dB y protege en BF16 los modulos criticos, lo que permite servir el modelo en una sola GPU sin perder fidelidad apreciable.
- Analisis de documentacion tecnica con imagenes: diagramas de arquitectura, esquemas de red o tablas escaneadas pueden procesarse junto a texto para extraer especificaciones o generar scripts.
- Despliegue edge en estaciones de trabajo: 18,39 GiB de pesos caben en GPUs consumer de 24 GB, habilitando asistentes de codigo locales sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad reportada es la fidelidad de cuantizacion: SQNR medio de 20,461 dB (minimo 20,43 dB, RMSE aproximado del 9,48%) sobre las 400 proyecciones lineales cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: 18,39 GiB de pesos en NVFP4, mas overhead de KV cache y activaciones; encaja en GPUs de 24-32 GB.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200) por el soporte nativo de NVFP4; tambien RTX 4090 y L4 segun la model card.
- Cabe en GPU consumer: si, en RTX 5090 (32 GB) y RTX 4090 (24 GB).
- Opciones de despliegue: vLLM (libreria declarada), con soporte de `compressed-tensors`; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| `sabicap/sabi-noema-1.5` (BF16) | 27B | No disponible | BF16, 50,96 GiB | Apache-2.0 | Referencia sin cuantizar; requiere 80 GB o 2x 32-48 GB |
| `IteraCompute/sabi-noema-1.5-NVFP4` | 27B | No disponible | NVFP4 W4A16, 18,39 GiB | Apache-2.0 | SQNR 20,461 dB; Blackwell |
| `IteraCompute/sabi-noema-1.5-MXFP4` | 27B | No disponible | MXFP4, 17,68 GiB | Apache-2.0 | SQNR 18,956 dB; compatible con Marlin y ROCm |

## Limitaciones y advertencias

- La cuantizacion NVFP4 requiere hardware Blackwell para aprovechar el formato; en GPUs Hopper o Ampere puede no haber kernels optimizados, y la alternativa recomendada por el autor es la build MXFP4.
- El SQNR de 20,461 dB implica un RMSE aproximado del 9,48% en las proyecciones cuantizadas; aunque los modulos sensibles se preservan en BF16, puede haber degradacion en tareas muy sensibles a precision numerica.
- No se han publicado benchmarks de calidad downstream (MMLU, HumanEval, GSM8K u otros), por lo que el impacto real de la cuantizacion en tareas agenticas no esta cuantificado.
- El modelo base es un fine-tune de Qwen3.8-27B; hereda los sesgos y riesgos de alucinacion propios de la familia, no documentados en la informacion disponible.
- El soporte multilingue se limita a ingles, chino y multilingue generico; no se garantiza calidad en castellano.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye sin garantias y con solo 36 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- El recuento de parametros no esta verificado por la plataforma y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/sabi-noema-1.5-NVFP4
- Modelo base: https://huggingface.co/sabicap/sabi-noema-1.5
- Build hermana MXFP4: https://huggingface.co/IteraCompute/sabi-noema-1.5-MXFP4
- Coleccion de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
