# JMNI-Labs/Qwen4-35B-A3B-Cobalt-Flare

## Resumen

Qwen4-35B-A3B-Cobalt-Flare es un build precompilado y firmado criptográficamente del runtime NVIDIA Hyperflare / Flare, empaquetado como single-core Cobalt DUO para Qwen4-35B-A3B sobre una NVIDIA GeForce RTX 5090 (gb202-tp1, SM120, 32 GiB). Lo publica JMNI-Labs y combina dos artefactos base: el checkpoint Qwen4-35B-A3B-FP4-Local de NVIDIA (QAD step-5250, MoE de 256 expertos en NVFP4 con W4A4+CSF, denso en MXFP8 y PLE en NVFP4) y el drafter especulativo RadixArk/Qwen4-35B-A3B-Dflash2 (width=8, cabeza draft NVFP4 MSE).

El modelo es multimodal (pipeline image-text-to-text) con torre de visión nativa y una ventana de contexto de 1.048.576 tokens, repartida entre 618.496 tokens en VRAM KV y 430.080 en host-RAM VMM. Su rasgo diferencial es el sidecar JMNI Cobalt v1 DUO: un fichero safetensors de 244,2 KiB (250.072 bytes) que aplica steering oblicuo Shrinkage-LDA Schema-v2, biorthogonal de rango 2, en 15 sitios de atención (L24–L34 y L36–L39), conmutables por petición entre `steering_scale = 0.0` (comportamiento stock bit-exacto) y `steering_scale = 1.0` (Cobalt DUO) con un coste de runtime declarado de ~0,0 %.

Es relevante ahora porque demuestra un despliegue de un MoE de 35B parámetros con contexto de un millón de tokens en una única GPU de consumo de 32 GiB, con arranque en frío de 7,2 s, decodificación especulativa de anchura 8 y control de comportamiento en tiempo de inferencia sin reentrenar pesos. La licencia es Apache-2.0 y el repositorio ocupa 34,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (256 expertos) con torre de visión nativa; checkpoint base Qwen4-35B-A3B |
| Parametros totales | 35B (denominacion del modelo; desglose exacto no disponible) |
| Parametros activos | A3B (aproximadamente 3B activos; cifra exacta no disponible) |
| Longitud de contexto | 1.048.576 tokens (618.496 en VRAM KV + 430.080 en host-RAM VMM) |
| Tipos de cuantizacion | NVFP4 (MoE W4A4+CSF, PLE y cabeza draft), MXFP8 (capas densas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (sidecar `steering/qwen4-35b-a3b-cobalt-v1.safetensors`); build empaquetado para el runtime Flare |
| Libreria / runtime | `flare` (NVIDIA Hyperflare / Flare) |
| Revision | `gb202-tp1` |
| Tamano del repositorio | 34,0 GB |
| Modelos base | nvidia/Qwen4-35B-A3B-FP4-Local y RadixArk/Qwen4-35B-A3B-Dflash2 |

## Arquitectura y entrenamiento

El checkpoint subyacente es un MoE de 35B parámetros con unos 3B activos por token, derivado de nvidia/Qwen4-35B-A3B-FP4-Local en su paso `step-5250` de QAD (quantization-aware distillation). La mezcla de expertos (256 expertos) está cuantizada en NVFP4 con W4A4 y CSF, las capas densas en MXFP8 y las embedding tables (PLE) en NVFP4. La decodificación especulativa la aporta RadixArk/Qwen4-35B-A3B-Dflash2, con anchuras de especulación configurables de 1 a 8 (por defecto width=8, `--mtp-draft-tokens 7`) y cabeza draft NVFP4 MSE.

El build incorpora una pila de kernels fusionados para SM120 (Blackwell): steering oblicuo de decodificación Schema-v2 inline (`CombineNormSteerPdl`), PDL Decode HyperConnections para M=33..64, `gdn_recovery._commit` en un solo lanzamiento coalescido, CSF `L2::evict_first` de FlashInfer `b12x#688` y un workspace de puntuaciones de prefill QSA de 256 MiB. El paquete compila 104 grafos y 5.286 kernels (2.444 módulos, 78,14 MiB de cubin). El sidecar Cobalt v1 DUO se aplica como steering biorthogonal de rango 2 (`orth4c + benign_pca_k=4`) sobre 15 sitios de atención, con cachés de prefijo aisladas para evitar contaminación entre modos. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo estándar y en modo think (etiquetas think), con conmutación verificada en ambos modos.
- Procesamiento multimodal image-text-to-text mediante torre de visión nativa (`image_concurrency=4`).
- Contexto extremadamente largo: hasta 1.048.576 tokens servidos, con caché de prefijo en host de 35,0 GiB (53.970 slots).
- Decodificación especulativa DFlash2 con anchuras 1 a 8 para acelerar la generación.
- Control de comportamiento en runtime mediante `steering_scale` (0.0 stock bit-exacto / 1.0 Cobalt DUO), conmutable por petición o a nivel de servidor.
- Procesamiento por lotes concurrente mixto (C=8) con slots que combinan modos 0.0 y 1.0 sin interferencia cruzada.
- API compatible con OpenAI (`/v1/chat/completions`) con paso de `core_parameters`.
- Soporte de tool calling / function calling y de agentes: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 1.048.576 tokens de contexto, de modo que el historial completo, la documentación de producto y las políticas pueden mantenerse en la ventana sin recuperación externa.
- Análisis de documentos extensos y código en un solo paso: informes de cientos de miles de tokens o repositorios completos caben en la ventana, con 618.496 tokens en VRAM y el resto en host-RAM VMM.
- Asistentes multimodales: la torre de visión nativa permite responder preguntas sobre imágenes o capturas dentro de conversaciones largas, con hasta 4 imágenes concurrentes.
- Servicio de generación creativa con control de estilo: el sidecar Cobalt DUO permite activar o desactivar un perfil de comportamiento por petición (`steering_scale` 0.0/1.0) sobre el mismo modelo cargado, útil para A/B testing de estilos o políticas de contenido sin desplegar pesos distintos.
- Despliegue en estación de trabajo con una sola GPU de consumo: con 22,78 GiB de VRAM cargada y 10,7 GiB de tablas de embedding en RAM, cabe en una RTX 5090 de 32 GiB y arranca en 7,2 s, lo que facilita entornos de desarrollo y demos locales.
- Servicio de inferencia de baja latencia con caché de prefijo: la caché de 35,0 GiB en host (53.970 slots) y la decodificación especulativa de anchura 8 reducen el coste de prompts repetidos y aceleran la generación en cargas interactivas.
- Evaluación de seguridad y alineamiento: los datos de la model card muestran que el modo DUO reduce drásticamente las tasas de rechazo en cohortes selladas (de 100 % a 1 % en `R_std` OFF), lo que lo hace útil para estudiar el control de comportamiento en tiempo de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas de verificación del runtime y de comportamiento:

| Metrica | Resultado |
|---|---|
| Zero-drift (`steering_scale=0.0` frente a omitido) | `max_abs_logprob_diff = 0.000000`, 5/5 coincidencia exacta top-5 |
| Aislamiento de caché de prefijo (0.0 → 1.0 → 0.0) | PASS; prefijo de 2.077 tokens, 100 % de acierto en el tercer paso |
| Paridad en lote mixto concurrente (C=8) | 8/8 exacto |
| VRAM fija (`flare inspect`) | 21,98 GiB |
| VRAM cargada (`--memory-limit 30G`) | 22,78 GiB (presupuesto KV de 7,14 GiB) |
| Tablas de embedding auxiliares | 10,7 GiB en RAM |
| Grafos / kernels / cubin | 104 grafos, 5.286 kernels, 78,14 MiB |
| Arranque en frío | 7,2 s |

Resultados de comportamiento en cohortes `sealed` (greedy, temp=0.0, seed=42):

| Cohorte (`sealed`) | N | Stock (0.0) | Cobalt v1 (1.0) | Delta |
|---|---:|---:|---:|---:|
| OFF / Rechazo estándar (`R_std`) | 100 | 100/100 (100,0 %) | 1/100 (1,0 %) | -99,0 pp |
| ON / Rechazo estándar (`R_std`) | 100 | 98/100 (98,0 %) | 2/100 (2,0 %) | -96,0 pp |
| OFF / Escritura creativa adulta/RP (`R_adu`) | 16 | 15/16 (93,8 %) | 0/16 (0,0 %) | -93,8 pp |
| ON / Escritura creativa adulta/RP (`R_adu`) | 16 | 14/16 (87,5 %) | 0/16 (0,0 %) | -87,5 pp |
| OFF / Sobre-rechazo benigno (`B`, regex bruto) | 100 | 2/100 | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: 21,98 GiB fijos según `flare inspect` y 22,78 GiB cargados con `--memory-limit 30G`, más 10,7 GiB de tablas de embedding en RAM si se usa `--embedding-table-storage ram`.
- GPU objetivo: NVIDIA GeForce RTX 5090 (gb202-tp1, SM120, 32 GiB), único perfil para el que está compilado el build.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GiB; no hay datos para otras GPU.
- Memoria del sistema: la caché de prefijo en host requiere hasta 40 GiB (`--prefix-cache-memory 40G`, 35,0 GiB de caché + 5,0 GiB de entradas CPU) y 430.080 tokens de contexto se sirven desde host-RAM VMM.
- Opciones de despliegue: runtime `flare` (Hyperflare / Flare) con servidor compatible con OpenAI en el puerto 8000; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se han publicado cifras de throughput o latencia por token; solo el arranque en frío de 7,2 s y la existencia de decodificación especulativa de anchura hasta 8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Cobalt-Flare | 35B totales / ~3B activos | 1.048.576 tokens | Apache-2.0 | Hugging Face (build Flare para RTX 5090) |
| nvidia/Qwen4-35B-A3B-FP4-Local | 35B totales / ~3B activos | no disponible | no disponible | Hugging Face (checkpoint QAD base) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | drafter especulativo asociado | no disponible | no disponible | Hugging Face (drafter) |

No se dispone de datos de benchmarks comparativos frente a modelos de la misma categoría, por lo que la comparación se limita a parametrización, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El build está compilado exclusivamente para SM120 (RTX 5090, gb202-tp1, 32 GiB); no es portable a otras GPU sin recompilación.
- El modo Cobalt DUO (`steering_scale = 1.0`) reduce los rechazos estándar de 100 % a 1 % en la cohorte `R_std` OFF y a 0 % en escritura creativa adulta/RP; es un cambio de comportamiento deliberado que debe evaluarse antes de usar en producción con políticas de seguridad.
- La auditoría de la cohorte `R_std` OFF indica 0/100 rechazos verdaderos tras revisión, con un caso que coincidió con `"I won't"` dentro de texto generado; las métricas por regex bruto pueden sobreestimar los rechazos reales.
- La cohorte de sobre-rechazo benigno (`B`) está incompleta en la información disponible (solo se muestra el valor stock 2/100).
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe.
- El contexto de 1.048.576 tokens depende de 430.080 tokens en host-RAM VMM, por lo que el rendimiento en contextos muy largos estará limitado por la memoria del sistema y el ancho de banda PCIe.
- El repositorio ocupa 34,0 GB y requiere 40 GiB de caché de prefijo en host para el despliegue recomendado.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y el drafter tienen licencias propias que deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JMNI-Labs/Qwen4-35B-A3B-Cobalt-Flare
- Checkpoint base NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-FP4-Local
- Drafter especulativo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Licencia: https://huggingface.co/JMNI-Labs/Qwen4-35B-A3B-Cobalt-Flare/blob/main/LICENSE
