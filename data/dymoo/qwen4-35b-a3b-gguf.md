# dymoo/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba). Con 35.896 millones de parametros totales y un esquema de 256 expertos, emplea una arquitectura hibrida que combina Gated DeltaNet, Qwen Sparse Attention, Hyper-Connections de 4 flujos y un mecanismo de prediccion multi-token (MTP) integrado. El repositorio analizado, `dymoo/Qwen4-35B-A3B-GGUF`, no contiene los pesos originales sino cuantizaciones GGUF calibradas empiricamente (version v3.1) del modelo base, publicadas bajo licencia Apache-2.0.

La relevancia de esta ficha reside en que el autor aplica una metodologia de cuantizacion guiada por sensibilidad: mide la divergencia KL por capa y por tensor frente a las activaciones en BF16 y asigna precision de forma no uniforme (protegiendo routers MoE, compuertas de expertos compartidos y tensores de conexiones hiper-residuales en F32, BF16 o Q8_0). El resultado son cuatro variantes (IQ3_S, IQ4_XS, MXFP4 y Q4_K) que buscan un compromiso optimo entre tamano en disco y fidelidad respecto al modelo original.

El modelo esta pensado para inferencia local y en servidores con llama.cpp, con soporte de contexto largo (hasta 128K segun las pruebas del autor) y decodificacion especulativa nativa mediante los tensores MTP del bloque 40. El repositorio ocupa 316,4 GB e incluye un sidecar PLE Engram que debe descargarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: Gated DeltaNet + Qwen Sparse Attention + 4-Stream Hyper-Connections + Layer-1 PLE Engram + 256 expertos + MTP nativo (blk.40) |
| Parametros totales | 35.896.231.808 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 128K (segun pruebas del autor); evaluado a 512 y 4096 tokens |
| Tipos de cuantizacion | IQ3_S, IQ4_XS, MXFP4, Q4_K (GGUF); sidecar PLE Engram en IQ4_NL o Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina varias innovaciones arquitectonicas: 40 capas de tipo hibrido con Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente), Qwen Sparse Attention para atencion dispersa, cuatro flujos de Hyper-Connections que enlazan capas, un modulo PLE (Per-Layer Embedding) Engram en la capa 1 y una capa MoE con 256 expertos. Ademas incluye un bloque 40 de Multi-Token Prediction (MTP) que actua como cabecera de decodificacion especulativa nativa. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

El repositorio de cuantizacion aplica una calibracion empirica de sensibilidad medida con `llama-perplexity --kl-divergence` sobre `wikitext-2-raw-v1`, comparando cada variante contra caches de logits BF16 identicas. La metodologia protege en F32 las normas, routers MoE (`ffn_gate_inp`), compuertas de expertos compartidos y `ssm_conv1d`; fija en BF16 las claves y valores del PLE de la capa 1 y los indexadores QSA; y reserva Q8_0 para las Hyper-Connections, `output.weight` y `ssm_alpha/beta`. La asignacion de precision sigue una curva invertida en U con pico en las capas L20-L29 (2,53 veces mas sensibles que L00-L09 en KLD a contexto 4096). Tambien explota la asimetria SwiGLU, reinvirtiendo bytes de `ffn_up_exps` en `ffn_down_exps` y `ffn_gate_exps` de las capas L11-L31. La version v3.2 actualiza los tensores MTP al checkpoint oficial del 7 de diciembre (1207) manteniendo el tronco bit-identico verificado por SHA-256.

## Capacidades

- Generacion de texto conversacional y continuacion de contexto largo, con ventana de hasta 128K tokens.
- Razonamiento multi-paso y cadenas de pensamiento (el modelo base Qwen4 incorpora etiquetas think, aunque la model card del repositorio no lo detalla).
- Decodificacion especulativa nativa mediante los tensores MTP del bloque 40: en la variante SG-IQ4_XS se midio un 57,16 % de aceptacion de borradores (1290/2257) y 2,722 tokens aceptados por paso.
- Soporte de tool calling y function calling heredado del modelo base (no verificado en la model card del repositorio).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Inferencia en llama.cpp con gestion separada del sidecar PLE Engram.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 24 GB: la variante SG-IQ3_S (18,27 GB) y SG-IQ4_XS (20,50 GB) caben en tarjetas como la RTX 4090 o la L4, permitiendo ejecutar un MoE de 35B en hardware de consumo.
- Servicio de chat con contexto largo: gracias a la ventana de 128K tokens y a la atencion hibrida (DeltaNet + Sparse Attention), el modelo puede mantener conversaciones multi-turno con documentos extensos sin degradar el throughput.
- Generacion de codigo asistida en IDE: el modelo base soporta tool calling y el formato GGUF es compatible con llama.cpp, lo que permite integrarlo en plugins de editor y pipelines de CI/CD.
- Procesamiento de documentacion tecnica: la combinacion de contexto largo y cuantizacion IQ4_XS (20,5 GB) permite resumir y extraer informacion de manuales o repositorios completos en una sola pasada.
- Inferencia de bajo coste en servidores con A100: la variante SG-Q4_K (23,63 GB) ofrece la menor divergencia KL (0,03791 a ctx 4096) y un 92,21 % de coincidencia Top-1, adecuada para tareas donde la fidelidad al BF16 es critica.
- Prototipado de agentes con decodificacion especulativa: el MTP integrado acelera la generacion en un solo flujo (73,7 t/s en A100 con SG-IQ4_XS), lo que reduce la latencia en bucles de razonamiento multi-paso.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye recetas, estudio de sensibilidad y ledger de GPU-horas, util para investigadores que quieran reproducir o extender la metodologia.

## Benchmarks y rendimiento

Resultados de divergencia KL y perplejidad medidos por el autor contra caches BF16 identicas sobre `wikitext-2-raw-v1` (base_ppl a ctx 512 = 6,1296; a ctx 4096 = 5,9476):

| Variante | Tamano | BPW | KLD c512 | KLD c4096 | PPL c4096 | Top-1 c4096 |
|---|---:|---:|---:|---:|---:|---:|
| SG-IQ3_S | 18,272 GB | 4,0688 | 0,09725 | 0,07393 | 6,0289 | 88,83 % |
| SG-IQ4_XS | 20,503 GB | 4,5656 | 0,06233 | 0,04758 | 5,9504 | 91,58 % |
| SG-MXFP4 | 20,998 GB | 4,6759 | 0,09037 | 0,07147 | 6,0058 | 89,22 % |
| SG-Q4_K | 23,627 GB | 5,2614 | 0,04672 | 0,03791 | 5,9892 | 92,21 % |

Comparacion con las referencias Unsloth Dynamic v3.1 medidas de forma identica:

| Referencia | Tamano | BPW | KLD c512 | KLD c4096 | Top-1 c4096 |
|---|---:|---:|---:|---:|---:|
| UD-IQ3_S | 18,289 GB | 4,073 | 0,07449 | 0,05717 | 89,91 % |
| UD-IQ4_XS | 20,516 GB | 4,569 | 0,06331 | 0,04755 | 91,36 % |
| UD-Q4_K_M | 23,664 GB | 5,270 | 0,04416 | 0,03475 | 92,56 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 18 y 24 GB segun la variante GGUF elegida (SG-IQ3_S: 18,27 GB; SG-IQ4_XS: 20,50 GB; SG-MXFP4: 21,00 GB; SG-Q4_K: 23,63 GB), mas el sidecar PLE Engram (IQ4_NL o Q8_0) que puede residir en CPU con `-ot per_layer_token_embd=CPU`.
- GPU recomendadas: NVIDIA A100-SXM4-40GB (usada por el autor para la conversion BF16 y la verificacion MTP), NVIDIA L4 24GB (usada para el build v3.1), y RTX 4090 24GB por capacidad de VRAM.
- Cabe en GPU de consumo: si, las variantes IQ3_S, IQ4_XS y MXFP4 caben en tarjetas de 24 GB; Q4_K queda al limite y puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp (motor de referencia, con `--kl-divergence` para validacion), Ollama u otros frontends compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo TGI o vLLM, aunque no se detalla en la model card.
- Latencia y throughput: 73,7 t/s en un solo flujo sobre A100 con SG-IQ4_XS y MTP K=3, con 2,722 tokens aceptados por paso. No hay datos de throughput multi-flujo.
- Coste de computo del build: 16,70 GPU-horas totales (2,10 h en A100 para la conversion BF16 y el shootout inicial; 14,60 h en L4 para la calibracion dual-context y el build v3.1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | KLD c4096 (referencia) |
|---|---|---:|---|---|---:|
| Qwen4-35B-A3B SG-IQ4_XS (este repo) | 35,9B (MoE) | 128K | Apache-2.0 | GGUF | 0,04758 |
| Qwen4-35B-A3B UD-IQ4_XS (Unsloth) | 35,9B (MoE) | 128K | Apache-2.0 | GGUF | 0,04755 |
| Qwen4-35B-A3B SG-Q4_K (este repo) | 35,9B (MoE) | 128K | Apache-2.0 | GGUF | 0,03791 |
| Qwen4-35B-A3B UD-Q4_K_M (Unsloth) | 35,9B (MoE) | 128K | Apache-2.0 | GGUF | 0,03475 |

No se dispone de datos de otros modelos de la misma categoria (por ejemplo, alternativas MoE de 30-40B de otros fabricantes) en la informacion proporcionada.

## Limitaciones y advertencias

- Las cifras de KLD y PPL proceden de una unica fuente (el propio autor) y de un unico dataset de evaluacion (`wikitext-2-raw-v1`); no hay validacion independiente.
- En la comparacion medida, las referencias Unsloth Dynamic v3.1 obtienen menor KLD que las variantes SG en IQ3_S y Q4_K, aunque con tamanos practicamente identicos; la ventaja de SG se limita a IQ4_XS (diferencia de 0,00003).
- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- Los idiomas soportados no estan especificados; no se puede garantizar calidad fuera del ingles y el chino sin verificacion.
- El repositorio no contiene los pesos originales en safetensors, solo GGUF; para otras tareas (fine-tuning, conversion a otros formatos) hay que acudir al modelo base `Qwen/Qwen4-35B-A3B`.
- El sidecar PLE Engram debe descargarse y pasarse explicitamente con `--ple` y `-ot per_layer_token_embd=CPU`; omitirlo produce una degradacion no documentada.
- La licencia Apache-2.0 permite uso comercial, pero los pesos base siguen sujetos a la licencia del modelo original, que es tambien Apache-2.0 segun la model card.
- El tamano del repo (316,4 GB) implica costes de almacenamiento y ancho de banda considerables para descargar todas las variantes.
- La fecha de creacion del repositorio (2026-12-04) y la referencia al checkpoint 1207 del modelo base deben tratarse con cautela hasta confirmar su disponibilidad publica.

## Enlaces

- Repositorio GGUF: https://huggingface.co/dymoo/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Estudio de sensibilidad: https://huggingface.co/dymoo/Qwen4-35B-A3B-Sensitivity
- Coleccion del autor: https://huggingface.co/collections/dymoo/qwen4-35b-a3b-open-speculative-and-quantization-suite-6b1320b154a19681daddba0f
- Checkpoint MTP oficial (referencia `e45bb9529f`): https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f
