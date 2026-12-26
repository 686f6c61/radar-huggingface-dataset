# karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-2.8bpw

## Resumen

VX-Qwen4-35B-A3B-KO-VTQ-2.8bpw es una cuantización GGUF v3 del modelo Qwen/Qwen4-35B-A3B realizada con VTQ 1.0 (Volta Tensor-Core Lattice Quantization), una técnica de cuantización por retícula orientada a las unidades Tensor Core de NVIDIA Volta (sm_70). El autor, karwin7664, publica el modelo con especial foco en la ejecución nativa sobre Tesla V100 y Titan V, con un tamaño de repo de 26,7 GB y 56.376.690.560 parámetros totales de acuerdo con los metadatos del Hub.

La receta emplea cuantización de 2,8 bits por peso (bpw) sin calibración ni imatrix, con bloques GGUF de 128 elementos independientes por fila que se reordenan en tiempo de carga a super-tiles m8n8k4 de Volta. La arquitectura base es un MoE de 40 capas de tronco con H=2048, 256 expertos enrutados, 8 activos más 1 compartido y d_ff=512. Además, el autor incluye una adaptación LoRA para coreano (KO-LoRA m=0,15) y un borrador MTP oficial del 7 de diciembre de 2026 embebido en la capa blk.40.

El modelo resulta relevante porque demuestra que es posible desplegar un MoE de 35B en GPUs Volta antiguas (V100-16GB) combinando una cuantización de muy baja precisión con decodificación especulativa y división de pesos entre VRAM y RAM del sistema. Se publica bajo licencia Apache 2.0 y soporta coreano, inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basado en transformer; 40 capas de tronco, H=2048, 256 expertos enrutados, 8 activos + 1 compartido, d_ff=512 |
| Parametros totales | 56.376.690.560 (según metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el autor menciona un vocabulario borrador de 64K para hangul, no la ventana del modelo) |
| Tipos de cuantizacion | VTQ 1.0 a 2,8 bpw (receta VTQ_T2P5 para gate/up y VTQ_T3 para down en expertos enrutados; proyecciones densas en Q8_0; routers en BF16; fragmento PLE en IQ4_NL; expertos MTP en IQ4_NL) |
| Idiomas soportados | ko, en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF v3 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B (identificador interno qwen4exp), un MoE de 40 capas de tronco, dimensión oculta 2048, 256 expertos enrutados con 8 activos y 1 compartido por token, y d_ff=512. La cuantización emplea VTQ 1.0, una técnica de cuantización por retícula sin calibración ni imatrix que divide los pesos en bloques GGUF de 128 elementos independientes por fila (Layer 1). En carga, esos bloques se reordenan mediante memcpy O(1) a super-tiles m8n8k4 Quadpair compatibles con `mma.sync.aligned.m8n8k4` de Volta (Layer 2), sin etapa en SMEM, sin `__syncwarp`, sin multiplicaciones enteras y con un residuo central exacto 0.0f de 0x6000 en Direct-HMMA. El autor reporta SQNR de 12,81 / 16,17 dB en los expertos enrutados, lo que sitúa la calidad entre Q3_K_M y Q4_0 a un tamaño de clase Q2_K.

Como innovaciones adicionales, el build incorpora un ajuste LoRA para coreano (m=0,15) sobre las proyecciones densas Q8_0 que, según el autor, reduce la probabilidad de fuga de tokens extranjeros en 87,7 veces (de 1,9206% a 0,0219%) y se combina con el modo `--lang-guard auto` de VoltaXceed para casos CJK. También incluye un borrador MTP oficial de Qwen/Qwen4-35B-A3B@e45bb95 (actualización oficial del 7 de diciembre de 2026) en la capa blk.40 (proyecciones densas Q8_0 y expertos IQ4_NL) junto con un vocabulario borrador de 64K que preserva hangul. No se especifican en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional multilingüe en coreano, inglés y chino.
- Razonamiento y respuesta multi-turno (etiqueta conversational en el Hub).
- Formato GGUF compatible con endpoints y con los motores de la familia Xceed (CUDAXceed, VoltaXceed y los forks TuringXceed, AmpereXceed, AdaXceed y BlackwellXceed).
- Decodificación especulativa con MTP oficial embebido (capa blk.40) y borradores auxiliares opcionales como karwin7664/Qwen4-35B-A3B-KO-DMTP-v3.
- Adaptación específica al coreano mediante LoRA m=0,15 y vocabulario borrador de 64K con soporte de hangul.
- Mecanismo de protección de idioma (`--lang-guard auto` en VoltaXceed) que evita fugas de tokens CJK en respuestas en coreano y deja pasar peticiones en chino/japonés y JSON/GBNF estructurados.
- Soporte de structured output mediante JSON/GBNF según el autor.
- No se mencionan capacidades de visión, audio ni tool calling o function calling en la información disponible.

## Casos de uso

- Despliegue en GPUs Volta heredadas (Tesla V100-16GB, Titan V): el formato GGUF y la cuantización VTQ de 2,8 bpw permiten ejecutar un MoE de 35B con 15,14 GB en VRAM más 11,52 GB en RAM del sistema, extendiendo la vida útil de hardware ya amortizado.
- Atención al cliente en coreano: el ajuste LoRA reduce la fuga de tokens extranjeros en 87,7 veces y el vocabulario borrador de 64K preserva hangul, lo que lo hace adecuado para conversaciones con usuarios coreanos.
- Inferencia interactiva de baja latencia con decodificación especulativa: el autor reporta hasta 663,5 tok/s exactos sin pérdida en 2× Tesla V100-SXM2-16GB con TP-2 y DFlash2-B16, un escenario útil para asistentes conversacionales con SLA exigentes.
- Servicios multilingües ko/en/zh con ficheros GGUF compatibles con endpoints: al ser un formato estándar del Hub y estar marcado como `endpoints_compatible`, puede servirse como servicio de generación de texto en plataformas que soporten GGUF.
- Despliegue mixto VRAM+RAM en entornos con memoria de GPU limitada: el fragmento PLE en IQ4_NL reside en memoria del sistema, de modo que el modelo cabe en una única V100 mientras el resto de pesos queda en la GPU.
- Pipelines de inferencia estructurada sobre Xceed: el modo `--lang-guard auto` pasa peticiones JSON/GBNF sin modificarlas, útil para generación de contratos, formularios o salidas JSON en aplicaciones de negocio.
- Evaluación comparativa de cuantizaciones en entornos de investigación: es un artefacto reproducible para medir la pérdida de calidad de VTQ 2,8 bpw frente a FITQ o a cuantizaciones GGUF convencionales (Q2_K, Q3_K_M, Q4_0).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas internas de cuantización (SQNR de 12,81 / 16,17 dB en expertos enrutados), la reducción de fuga CJK (de 1,9206% a 0,0219%) y una velocidad de decodificación especulativa de hasta 663,5 tok/s exactos sin pérdida en 2× Tesla V100-SXM2-16GB con TP-2 y DFlash2-B16, además de una mejora de +10% a +31,7% frente a FITQ-5.1bpw con 20-25 W menos de consumo por tarjeta.

## Requisitos de hardware

- VRAM estimada: aproximadamente 15,14 GB ocupados en la GPU (núcleo) más 11,52 GB en RAM del sistema (fragmento PLE en IQ4_NL), según la model card; el repositorio completo ocupa 26,7 GB.
- GPU objetivo primaria: NVIDIA Volta (Tesla V100, Titan V) con `sm_70`, ejecutando VoltaXceed como build nativo.
- GPUs compatibles: Turing (Quadro RTX 6000/8000, 2080 Ti, T4), Ampere (A100, RTX 30), Ada Lovelace (RTX 40, L40S, RTX 6000 Ada) y Blackwell (B200, RTX PRO 6000, RTX 50, DGX Spark) mediante los forks TuringXceed, AmpereXceed, AdaXceed y BlackwellXceed.
- Cabe en GPU de consumo (RTX 30, RTX 40, RTX 50) a través de los forks compatibles; la precisión de nivel Volta solo está documentada para V100/Titan V.
- Motores de despliegue: CUDAXceed (hub unificado) y sus forks por arquitectura; el formato GGUF v3 es estándar y potencialmente utilizable por herramientas GGUF compatibles, aunque el autor no documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor documenta 663,5 tok/s exactos sin pérdida en 2× Tesla V100-SXM2-16GB (TP-2 + DFlash2-B16) con VTQ-5.1bpw; para el build de 2,8 bpw no se publica tasa concreta.

## Comparativa con modelos similares

| Modelo | Arquitectura / tamaño | Cuantización | Contexto | Licencia | Instrumentación de despliegue |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-VTQ-2.8bpw (este modelo) | MoE Qwen4, 56,4B totales, 8 activos + 1 compartido | VTQ 1.0 a 2,8 bpw | No disponible | Apache 2.0 | GGUF v3; CUDAXceed/VoltaXceed |
| Qwen/Qwen4-35B-A3B (modelo base) | MoE Qwen4, 56,4B totales | BF16 original | No disponible | Apache 2.0 | Safetensors (formato base) |
| FITQ-5.1bpw (referencia del autor) | Misma base Qwen4-35B-A3B | FITQ a 5,1 bpw | No disponible | Apache 2.0 (probable, no confirmado) | No disponible |
| karwin7664/Qwen4-35B-A3B-KO-DMTP-v3 | Borrador auxiliar MTP para Qwen4-35B-A3B | IQ4_NL en expertos | No disponible | No disponible | Diseñado para emparejarse con este build |

## Limitaciones y advertencias

- La cuantización a 2,8 bpw introduce pérdida respecto al modelo base BF16; el propio autor reporta SQNR de 12,81 / 16,17 dB, dentro de rango equivalente a Q3_K_M-Q4_0 en tamaño Q2_K, pero sin evaluación de calidad de texto pública (MMLU, HumanEval, GSM8K).
- El soporte de idiomas se limita a coreano, inglés y chino según los metadatos; no hay datos para otros idiomas.
- La adaptación LoRA para coreano reduce fugas CJK según el autor, pero no elimina el riesgo de alucinación o de respuestas incorrectas en dominios específicos; no se publican evaluaciones independientes.
- El build está orientado a CUDA Volta (`sm_70`) y se ejecuta con motores propios del autor (CUDAXceed/VoltaXceed); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI ni con backends no-NVIDIA.
- El borrador MTP depende de la actualización oficial del 7 de diciembre de 2026 de Qwen/Qwen4-35B-A3B; cambios posteriores en el base pueden invalidar la alineación.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta el origen de los datos de entrenamiento del modelo base ni el impacto de la cuantización en dominios regulados.
- El número de descargas (757) y la ausencia de likes (0) sugieren un modelo reciente y poco validado por la comunidad; conviene verificar la calidad con conjuntos propios antes de llevarlo a producción.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-2.8bpw)
- [Modelo base Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Borrador auxiliar karwin7664/Qwen4-35B-A3B-KO-DMTP-v3](https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3)
- [CUDAXceed (hub unificado)](https://github.com/wjsghk7664/CUDAXceed)
- [VoltaXceed (fork instalado por defecto para Volta)](https://github.com/wjsghk7664/VoltaXceed)
- [TuringXceed](https://github.com/wjsghk7664/TuringXceed)
- [AmpereXceed](https://github.com/wjsghk7664/AmpereXceed)
- [AdaXceed](https://github.com/wjsghk7664/AdaXceed)
- [BlackwellXceed](https://github.com/wjsghk7664/BlackwellXceed)
- [VTQ 1.0 (herramienta de cuantización por retícula)](https://github.com/wjsghk7664/VTQ)
- [Simulador interactivo de configuración de GPU](https://wjsghk7664.github.io/CUDAXceed/)
- [Discusiones y benchmarks de CUDAXceed](https://github.com/wjsghk7664/CUDAXceed/discussions)
- [Cuenta de X del autor](https://x.com/CudaXceed)
- [Patrocinio del autor](https://github.com/sponsors/wjsghk7664)
