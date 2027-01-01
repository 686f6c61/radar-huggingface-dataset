# karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-3.7bpw

## Resumen

VX-Qwen4-35B-A3B-KO-VTQ-3.7bpw es una cuantización GGUF v3 del modelo Qwen/Qwen4-35B-A3B publicada por el usuario karwin7664, orientada específicamente a tarjetas NVIDIA Volta (Tesla V100 y Titan V, `sm_70`) mediante el esquema VTQ 1.0 (Volta Tensor-Core Lattice Quantization). El modelo base es un transformer MoE con 40 capas de tronco, dimensión oculta 2048, 256 expertos enrutados con 8 activos más 1 experto compartido y `d_ff = 512`; los metadatos del Hub indican 56.376.690.560 parámetros en los pesos completos, mientras que la nomenclatura 35B-A3B indica aproximadamente 35.000 millones totales y unos 3.000 millones activos por token.

La relevancia de esta build estriba en que comprime el modelo a 30,0 GB de repositorio a unos 3,7 bits por peso, con un núcleo que ocupa 18,49 GB de VRAM en GPU más un fragmento PLE `IQ4_NL` de 11,52 GB residente en RAM compartida. Esto permite ejecutar un MoE de 35B en GPUs con 16 GB de VRAM propias de datacenters antiguos como la V100, un caso de uso en el que la mayoría de builds GGUF de este tamaño no caben ni funcionan de forma nativa.

La cuantización es "calibration-free (zero-imatrix)" y emplea la receta `VTQ_T3P5` en las proyecciones `gate`/`up` y `down` de los expertos MoE enrutados (SQNR de 18,92 dB en ambas), `Q8_0` sin pérdida en las proyecciones densas y `BF16` en los routers. Incluye además el borrador MTP oficial de 7 de diciembre incorporado para decodificación especulativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, referencia `qwen4exp`), con expertos enrutados y compartidos |
| Parámetros totales | 56.376.690.560 (metadatos del Hub); nombre comercial 35B |
| Parámetros activos | Aproximadamente 3.000 millones (8 de 256 expertos enrutados + 1 compartido) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | VTQ 1.0 `VTQ_T3P5` en expertos MoE (≈3,7 bpw; SQNR 18,92 dB), `Q8_0` en proyecciones densas, `BF16` en routers, fragmento PLE en `IQ4_NL` |
| Idiomas soportados | ko, en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF v3 con bloques vectoriales VTQ 1.0 (disposición de dos capas: bloques de 128 elementos en disco y super-tiles `[M=8 × K=128]` en memoria) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas de tronco, dimensión oculta `H = 2048`, 256 expertos enrutados de los que se activan 8 por token, un experto compartido adicional y dimensión feed-forward `d_ff = 512`. El autor de la cuantización no documenta los detalles del entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO); esos datos corresponden al modelo original Qwen/Qwen4-35B-A3B y no están incluidos en la información disponible.

La innovación técnica de esta build es la cuantización por retícula para los Tensor Cores de Volta, con una disposición en dos capas: la capa 1 son bloques de disco GGUF de 128 elementos independientes por fila, 100% divisibles para offload en 1 GPU, `PP`, `TP+EP` y repartos asimétricos de VRAM; la capa 2 es un swizzle en tiempo de carga mediante `memcpy` O(1) a super-tiles de tipo `mma.sync.aligned.m8n8k4` de Volta, con 0 bytes de staging en SMEM, sin `__syncwarp` y sin `IMUL`, además de HMMA directo con `0x6000` y residuo de centro exacto de `0.0f`. Se incluye el borrador MTP oficial de 7 de diciembre para decodificación especulativa; en el README se reporta, a 5,1 bpw en 2× Tesla V100-SXM2-16GB con `TP-2` + `DFlash2-B16`, un rendimiento de hasta 663,5 tok/s sin pérdida, entre un 10 % y un 31,7 % más rápido que `FITQ-5.1bpw`. Esta cifra corresponde a otra configuración de cuantización y hardware, no a la build de 3,7 bpw.

## Capacidades

- Generación de texto conversacional en coreano, inglés y chino (etiqueta `conversational`).
- Razonamiento y generación de código heredados del modelo base Qwen4-35B-A3B; el número de parámetros activos (~3B) limita el coste de inferencia por token.
- Decodificación especulativa con el borrador MTP incorporado (tag `mtp`, `speculative-decoding`), pensada para acelerar la generación en Volta.
- Compatibilidad con endpoints de inferencia estándar (tag `endpoints_compatible`).
- Ejecución nativa en GPUs Volta `sm_70` mediante los motores de la familia Xceed (VoltaXceed como motor primario, CUDAXceed como hub unificado).
- Offload parcial de VRAM a RAM compartida: el núcleo cabe en 18,49 GB de VRAM y el fragmento PLE de 11,52 GB se resuelve en RAM del sistema.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni modo de razonamiento explícito; la model card no las menciona.

## Casos de uso

- Ejecución de un MoE de ~35B en GPUs Volta de 16 GB: el diseño específico para `sm_70` y el reparto VRAM/RAM permiten servir el modelo en Tesla V100 de 16 GB, hardware que de otro modo no admitiría builds de este tamaño.
- Investigación en cuantización de bajo bit: el esquema VTQ 1.0 (retícula de 128 elementos, super-tiles de Tensor Core, sin calibración) es un objeto de estudio reproducible para medir SQNR y calidad frente a `Q4_K_M` u otros cuantizadores.
- Evaluación de decodificación especulativa: el borrador MTP embebido permite comparar throughput especulativo frente a decodificación autorregresiva en el mismo hardware.
- Servicio multilingüe ko/en/zh: el modelo soporta los tres idiomas documentados y puede emplearse en asistentes conversacionales dirigidos a esos mercados, siempre que la calidad en chino e inglés se valide empíricamente.
- Despliegue con offload de PLE en clústeres con VRAM ajustada: la divisibilidad por filas de los bloques permite tensor parallelism, pipeline parallelism y expert parallelism en configuraciones asimétricas.
- Prototipado de inferencia de MoE en entornos con Python y GGUF: la tag `endpoints_compatible` y el formato GGUF encajan con servidores de inferencia compatibles con la familia de motores Xceed.
- Integración en pipelines de generación de texto por lotes: el modelo es de text-generation y puede procesar peticiones concurrentes siempre que la VRAM disponible supere los 18,49 GB del núcleo más el espacio KV del contexto.
- Bancos de pruebas de cuantización: comparar la misma build (3,7 bpw) con builds superiores en bits por peso del mismo autor para caracterizar la curva calidad/velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta datos de velocidad para la variante VTQ-5.1bpw en 2× Tesla V100-SXM2-16GB (hasta 663,5 tok/s exact lossless, entre un 10 % y un 31,7 % más rápido que `FITQ-5.1bpw`), sin cifras de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad.

## Requisitos de hardware

- VRAM estimada: 18,49 GB para el núcleo GPU más 11,52 GB del fragmento PLE `IQ4_NL` en RAM compartida, según la model card; el repositorio pesa 30,0 GB.
- GPU recomendadas: Tesla V100 y Titan V (`sm_70`) como objetivo primario; también se declaran compatibles ejecuciones en Turing, Ampere (A100), Ada, Hopper (H100/H200) y Blackwell mediante los forks de la familia Xceed.
- ¿Cabe en GPU de consumo? No hay datos específicos para RTX 4090 u otras GPUs de consumo; el núcleo de 18,49 GB excede los 16 GB de una RTX 4090 estándar y no se documenta un reparto válido para 24 GB de consumo. El objetivo declarado es Volta de 16 GB con PLE en RAM.
- Opciones de despliegue: motores CUDAXceed y VoltaXceed (y forks por arquitectura) del mismo autor; no se mencionan vLLM, llama.cpp ni Ollama en la documentación disponible. Existe un template de despliegue en Vast.ai y RunPod con gate de hardware.
- Latencia y throughput estimados: no disponibles para esta build de 3,7 bpw. Para la variante de 5,1 bpw en 2× V100-SXM2-16GB con `TP-2` + `DFlash2-B16` se reportan hasta 663,5 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-VTQ-3.7bpw | 56,4B totales / ~3B activos | No disponible | Sin benchmarks de calidad; 663,5 tok/s reportados para la variante 5,1 bpw en 2× V100 | Apache-2.0 | Hugging Face, motores Xceed |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B comercial (metadatos de la derivada: 56,4B) | No disponible | No disponible | No disponible en la información | Hugging Face |
| FITQ-5.1bpw (citado en la model card) | No disponible | No disponible | Entre un 10 % y un 31,7 % más lento que VTQ-5.1bpw según el autor | No disponible | No disponible |

No hay más alternativas comparables documentadas en la información proporcionada.

## Limitaciones y advertencias

- Cuantización a 3,7 bpw: las proyecciones de expertos MoE presentan SQNR de 18,92 dB, por debajo de la precisión completa; se espera degradación de calidad frente al modelo base, no cuantificada en la información disponible.
- La build está optimizada para NVIDIA Volta `sm_70`; fuera de esa arquitectura requiere los forks compatibles de la familia Xceed, cuya madurez no está documentada aquí.
- El offload del fragmento PLE de 11,52 GB a RAM compartida añade tráfico de memoria que puede limitar la latencia en función del ancho de banda del sistema.
- No se documentan benchmarks de calidad ni evaluación de sesgos; existe riesgo de alucinación como en cualquier modelo generativo, sin datos de mitigación.
- Cobertura lingüística declarada solo ko, en y zh; el rendimiento en castellano u otros idiomas no está evaluado.
- No se documenta soporte de tool calling, agentes ni visión; los casos de uso en producción basados en esas capacidades no están respaldados.
- La licencia Apache-2.0 del derivado no aclara las condiciones de la licencia del modelo base Qwen4, que no aparecen en la información disponible; conviene verificarlas antes de uso comercial.
- El repositorio pesa 30,0 GB y requiere un despliegue con al menos 18,49 GB de VRAM para el núcleo; no es apto para GPUs de consumo estándar según la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-3.7bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Repositorio TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Repositorio AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Repositorio AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Repositorio HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Repositorio BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta X del proyecto: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Template de despliegue en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-Qwen4-35B-A3B-KO-VTQ-3.7bpw
- Despliegue en RunPod: https://runpod.io?ref=f5b5tjov
- Template y gate de hardware: https://github.com/wjsghk7664/cudaxceed-cloud
