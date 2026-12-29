# karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw

## Resumen

VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw es una cuantización GGUF v3 del modelo MoE Qwen/Qwen4-35B-A3B realizada por el usuario karwin7664 mediante el esquema propietario VTQ 1.0 (Volta Tensor-Core Lattice Quantization) a 5,1 bits por peso. El modelo base es un transformer con mezcla de expertos de 56.376.690.560 parámetros totales según los metadatos del Hub, con 40 capas de tronco, dimensión oculta 2048, 256 expertos enrutados, 8 activos más 1 compartido y `d_ff=512`. La cuantización está especialmente orientada a GPUs NVIDIA Volta (`sm_70`, Tesla V100 y Titan V), aunque la documentación del proyecto CUDAXceed enumera forks compatibles para Turing, Ampere, Ada, Hopper y Blackwell.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un esquema de cuantización sin calibración (zero-imatrix) basado en retículos de 128 elementos, una adaptación lingüística al coreano mediante una LoRA densa (`m=0.15`) integrada en las proyecciones Q8_0, y un drafter MTP oficial embebido para decodificación especulativa. El autor reporta una ganancia empírica de hasta 663,5 tok/s en modo exact lossless sobre 2× Tesla V100-SXM2-16GB con TP-2, con 20-25 W menos de consumo por tarjeta frente a FITQ-5.1bpw.

El repositorio ocupa 36,1 GB y soporta coreano, inglés y chino. La licencia es Apache 2.0, heredada del modelo base. Las descargas registradas en el Hub son 7004.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4exp): 40 capas de tronco, H=2048, 256 expertos enrutados, 8 activos + 1 compartido, d_ff=512 |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | 8 expertos enrutados + 1 compartido por token (el modelo se denomina "A3B"; el detalle exacto de parametros activos no se indica en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | VTQ 1.0 a 5,1 bpw: VTQ_T5 para expertos MoE enrutados (gate/up y down), Q8_0 para proyecciones densas, BF16 para routers, IQ4_NL para el shard PLE de 11,52 GB en RAM |
| Idiomas soportados | Coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (`qwen4exp`) de 40 capas de tronco, dimensión oculta 2048, 256 expertos enrutados con 8 activos más 1 compartido por token, y dimensión intermedia `d_ff=512`. No se dispone de datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF/DPO; esa información corresponde a la model card del modelo base y no se incluye en la documentación proporcionada.

La innovación principal de este repositorio es el esquema VTQ 1.0 (Volta Tensor-Core Lattice Quantization), una cuantización de retículos sin calibración (zero-imatrix). La receta `VTQ_T5` se aplica a los expertos MoE enrutados (proyecciones gate/up y down) con un SQNR reportado de 27,71 / 27,71 dB, situado en el intervalo casi sin pérdida Q6_K–Q8_0 y un 39,7 % más pequeño que Q8_0 en bloques MoE. Las proyecciones densas usan Q8_0 sin pérdida con una LoRA coreana (`m=0.15`), y los routers se mantienen en BF16. El diseño emplea un layout de dos capas: bloques de disco GGUF de 128 elementos independientes por fila (Layer 1, completamente divisible para offload a 1 GPU, PP, TP+EP y VRAM asimétrica) que se reordenan en carga mediante `memcpy` de coste O(1) a super-tiles Volta `mma.sync.aligned.m8n8k4` de formato [M=8 × K=128] (Layer 2, sin staging en SMEM, sin `__syncwarp`, sin IMUL y con residuo central exacto `0.0f` vía Direct-HMMA `0x6000`). Además, se embebe el drafter MTP oficial de diciembre para decodificación especulativa.

## Capacidades

- Generación de texto conversacional en coreano, inglés y chino.
- Razonamiento multi-paso y conversaciones multi-turno (etiqueta `conversational` en el Hub).
- Compatibilidad declarada con endpoints (`endpoints_compatible`) y `text-generation`.
- Decodificación especulativa mediante drafter MTP embebido y DFlash2-B16 para acelerar la generación.
- Adaptación al coreano con reducción reportada de 87,7× en la probabilidad de fuga de tokens extranjeros no protegidos (de 1,9206 % a 0,0219 %); con `--lang-guard auto` en VoltaXceed, las fugas CJK llegan a 0/15.
- Soporte de salidas estructuradas JSON/GBNF descrito en la documentación del autor.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Atención al cliente en coreano: el modelo está adaptado lingüísticamente al coreano y reduce drásticamente las fugas de caracteres extranjeros, adecuado para agentes conversacionales en producción en ese idioma.
- Inferencia de bajo coste en GPUs Volta sin soporte nativo de las herramientas actuales: el repositorio está optimizado para Tesla V100 y Titan V vía VoltaXceed, aprovechando los Tensor Cores de Volta con bloques de 128 elementos y super-tiles `mma.sync`.
- Despliegue híbrido GPU+RAM: con 24,53 GB en GPU y 11,52 GB de PLE en RAM, permite ejecutar el modelo en configuraciones de 16-32 GB de VRAM combinando offload, útil para nodos V100-16GB.
- Generación de texto acelerada mediante decodificación especulativa: el drafter MTP oficial embebido aporta hasta 663,5 tok/s en modo exact lossless sobre 2× V100-SXM2-16GB, adecuado para servicios con muchas peticiones cortas.
- Salidas estructuradas para integración con APIs: el soporte JSON/GBNF está pensado para aplicaciones que requieren respuestas en formato fijo.
- Despliegue multi-GPU con TP+EP y VRAM asimétrica: el layout de bloques de 128 elementos permite particionar pesos entre GPUs con distinto reparto de memoria, útil en clústeres heterogéneos.
- Sustitución de modelos cuantizados Q8_0 en GPUs existentes: el ahorro del 39,7 % en bloques MoE libera VRAM para contextos más largos o mayor batch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. La documentación del autor aporta únicamente cifras de rendimiento de inferencia:

| Metrica | Valor | Configuracion |
|---|---|---|
| Throughput maximo | 663,5 tok/s | 2× Tesla V100-SXM2-16GB, TP-2 + DFlash2-B16, exact lossless |
| Ganancia frente a FITQ-5.1bpw | +10 % a +31,7 % | Mismo hardware |
| Ahorro energetico por tarjeta | 20-25 W | Frente a FITQ-5.1bpw |
| SQNR en expertos MoE enrutados | 27,71 / 27,71 dB | VTQ_T5 (gate/up y down) |
| Reduccion de tamano vs Q8_0 | -39,7 % | Bloques MoE |
| Reduccion de fuga linguistica | 87,7× (1,9206 % a 0,0219 %) | KO-LoRA m=0,15 |
| Fugas CJK con lang-guard | 0/15 | VoltaXceed `--lang-guard auto` |

## Requisitos de hardware

- VRAM estimada: 24,53 GB en GPU para el núcleo del modelo más 11,52 GB de shard PLE `IQ4_NL` en RAM compartida (diseño híbrido del autor).
- GPU recomendadas y compatibles: Tesla V100 y Titan V (`sm_70`, objetivo nativo); soporte nativo en Turing (Quadro RTX 6000/8000, 2080 Ti, T4), Ampere (A100, CMP 170HX, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada), Hopper (H100 SXM5/PCIe/NVL, H200, GH200) y Blackwell (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark) mediante los forks CUDAXceed.
- GPUs de consumo: las configuraciones de 24 GB o más (por ejemplo RTX 3090/4090 en 24 GB) podrían alojar el núcleo de 24,53 GB solo con reducción de batch o mayor offload a RAM, porque el detalle de memoria exacta por componente no está disponible.
- Motores de despliegue: CUDAXceed (hub unificado), VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed; el formato es GGUF v3, por lo que en principio existe compatibilidad con herramientas GGUF como llama.cpp/Ollama, aunque la documentación del autor solo valida los motores Xceed.
- Latencia/throughput: 663,5 tok/s en 2× V100-SXM2-16GB con decodificación especulativa y exact lossless; no se ofrece latencia por token ni throughput en una sola GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw | 56,4B totales (8+1 activos) | No disponible | 663,5 tok/s en 2× V100 (exact lossless) | Apache 2.0 | Repositorios voltaxceed/cudaxceed del autor |
| VX-Qwen4-35B-A3B FITQ-5.1bpw | No disponible | No disponible | Referencia: hasta 31,7 % más lento que VTQ | No disponible | Referenciado en la comparativa del autor |
| Qwen/Qwen4-35B-A3B (base) | 35B (según nombre) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otros cuantizados GGUF Q8_0 del mismo base | ~56,4B | No disponible | No publicado | Apache 2.0 (herencia) | ecosistema GGUF |

La comparación se limita a los datos aportados; no hay benchmarks independientes para enfrentar este cuantizado con alternativas de la misma categoría.

## Limitaciones y advertencias

- La documentación no reporta resultados de benchmarks estandarizados; el rendimiento en tareas de razonamiento, código o matemáticas no está verificado de forma pública.
- La cuantización VTQ_T5 introduce pérdidas (SQNR 27,71 dB), no es exact lossless en los expertos MoE; el autor la sitúa entre Q6_K y Q8_0.
- Solo se declaran tres idiomas (coreano, inglés y chino); no se garantiza el español ni otros idiomas.
- La adaptación KO-LoRA está orientada al coreano y puede alterar el comportamiento en inglés o chino si no se aplica `--lang-guard auto`.
- El objetivo hardware principal es Volta (`sm_70`); el soporte en arquitecturas más nuevas se valida mediante forks, con ejecución nativa o portable según `src/arch/execution_tier.h`.
- La longitud de contexto, los sesgos y el riesgo de alucinación no están documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad por la cuantización recae en el autor y el modelo base debe cumplir su propia licencia.
- El autor no reporta evaluación de seguridad, red-teaming ni análisis de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed (V100/Titan V): https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed (Turing): https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed (A100/RTX 30): https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed (RTX 40/L40S): https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed (H100/H200): https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed (B200/RTX 50): https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Simulador interactivo de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discussiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X del proyecto: https://x.com/CudaXceed
- Patrocinio del proyecto: https://github.com/sponsors/wjsghk7664
