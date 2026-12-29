# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw

## Resumen

VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw es una cuantización GGUF-native con formato FITQ-128 (5,1 bits por peso) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664. El modelo conserva la arquitectura MoE sparse del original (40 capas, 256 expertos enrutados con 8 activos más 1 compartido, dimensión oculta H=2048 y d.ff=512) y añade una adaptación específica para coreano mediante una LoRA fusionada en las proyecciones densas, además de un drafter MTP embebido para decodificación especulativa.

El objetivo principal es ofrecer una versión que quepa en GPUs Volta (V100 de 16 o 32 GB) con decodificación especulativa funcional y sin necesidad de calibrar con imatrix, manteniendo el soporte de coreano, inglés y chino. Está pensada para ejecutarse con el motor CUDAXceed y sus forks de arquitectura (VoltaXceed, AmpereXceed, HopperXceed, etc.), no directamente en llama.cpp estándar, ya que utiliza tipos de tensor GGUF propietarios (`FITQ_T2..FITQ_T5`).

Su relevancia actual radica en ser un ejemplo de cuantización orientada a hardware concreto: en lugar de optimizar solo la compresión, incorpora el drafter de decodificación especulativa oficial del modelo base, un vocabulario de borrador específico para Hangul y una salvaguarda de idioma que reduce el sangrado de tokens CJK no deseados en prompts coreanos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE sparse (qwen4exp): 40 capas, H=2048, 256 expertos enrutados, 8 activos + 1 compartido, d.ff=512 |
| Parámetros totales | 56.376.690.560 (según metadatos del Hub); el nombre comercial del modelo indica 35B base |
| Parámetros activos | 3B (A3B en el nombre del modelo), no confirmado de forma explícita en la model card |
| Longitud de contexto | No disponible (la model card menciona vocabulario de borrador de 64K, no la ventana de contexto) |
| Tipos de cuantización | FITQ-128 a 5,1 bpw: `FITQ_T5` en gate/up/down, `Q8_0` en proyecciones densas, `BF16` en routers, `IQ4_NL` en el shard PLE y expertos del drafter MTP |
| Idiomas soportados | Coreano (ko), inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF con tipos propietarios FITQ (`FITQ_T2..FITQ_T5`, IDs 58..63) |

Otros datos de interés: tamaño del repositorio 36,1 GB; descargas 2426; likes 1; creado el 8 de diciembre de 2026 y actualizado el 28 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen4-35B-A3B original, que usa una arquitectura Mixture-of-Experts con 40 capas, dimensión oculta 2048, 256 expertos enrutados (8 activos por token) más un experto compartido y feed-forward de dimensión 512. La cuantización emplea la receta FITQ-128 sin imatrix (calibration-free): `FITQ_T5` para las matrices gate/up/down de los expertos, `Q8_0` para las proyecciones densas, `BF16` para los routers (con SQNR de 27,95 dB reportado tanto en entrada como en salida) e `IQ4_NL` para el shard PLE (probablemente embeddings posicionales o de capa) que reside en RAM.

Sobre esa base se aplica una adaptación al coreano mediante una LoRA con `m=0.15` fusionada en las proyecciones densas `Q8_0`. Según la model card, esta LoRA reduce la probabilidad de fuga de tokens extranjeros no protegidos en un factor de 87,7 (de 1,9206% a 0,0219%). Además, se incluye el drafter MTP oficial del modelo base (actualización del 7 de diciembre de 2026, commit `e45bb95`), que añade la capa `blk.40` con proyecciones densas en `Q8_0` y expertos en `IQ4_NL`, sin GPU adicional, junto con un vocabulario de borrador de 64K específico para Hangul. Existe también un drafter auxiliar opcional `4+1` (DMTP-v3) que se puede ejecutar en una segunda V100.

No se detallan en la información disponible los datos de entrenamiento originales del modelo base ni si hubo RLHF o DPO; toda la información de entrenamiento se refiere a la adaptación LoRA al coreano y a la cuantización.

## Capacidades

- Generación de texto conversacional en coreano, inglés y chino.
- Razonamiento y generación de código (heredadas del Qwen4-35B-A3B base, aunque no se detalla en la card).
- Decodificación especulativa con drafter MTP embebido (capa `blk.40` oficial) y drafter auxiliar opcional `4+1`.
- Adaptación reforzada al coreano con LoRA fusionada y salvaguarda de idioma (`--lang-guard auto` en VoltaXceed) que evita fugas de tokens CJK no deseados.
- Soporte de requests estructurados JSON/GBNF sin interferencia del lang-guard (según la model card, los prompts chinos y japoneses y las peticiones estructuradas pasan sin alterarse).
- Arquitectura MoE sparse para eficiencia de cómputo (8 de 256 expertos activos).
- Compatibilidad con `endpoints_compatible` (marcado en tags del Hub).

## Casos de uso

- Atención al cliente en coreano: el modelo está adaptado específicamente a coreano y la LoRA reduce drásticamente las fugas de tokens en idiomas no deseados, lo que lo hace adecuado para conversaciones multi-turno en coreano donde se requiere coherencia lingüística.
- Generación de contenido en coreano sobre hardware Volta: la cuantización FITQ-128 de 5,1 bpw permite ejecutar el modelo en una V100-32GB o en varias V100-16GB, algo útil en entornos con GPUs Volta cuando no hay acceso a Ampere u Hopper.
- Despliegue en entornos con poca VRAM y RAM de sobra: el shard PLE (11,52 GB) reside en RAM del host, lo que permite ejecutar el modelo con menos memoria de GPU de la que requeriría la cuantización completa.
- Inferencia con decodificación especulativa: el drafter MTP embebido acelera la generación sin necesidad de una segunda GPU; en caso de tener dos V100, el drafter auxiliar DMTP-v3 añade aceleración adicional.
- Peticiones estructuradas tipo JSON/GBNF desde aplicaciones: la card indica que el lang-guard no interfiere con requests estructurados, por lo que se puede usar en pipelines que exijan salida en JSON.
- Investigación en cuantización y optimización para hardware antiguo: el modelo sirve como referencia para evaluar recetas de cuantización sin calibración (FITQ-128, sin imatrix) y su impacto en la calidad multilingüe.
- Procesamiento de texto trilingüe (coreano, inglés, chino) en aplicaciones de traducción o generación de resúmenes con hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona datos internos de calidad (SQNR de routers 27,95 dB; reducción de fuga de tokens de 1,9206% a 0,0219% con KO-LoRA; 0/15 fugas CJK en el set `komix15` con `--lang-guard auto`), pero no ofrece resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM: 24,54 GB de GPU core más 11,52 GB de shard PLE en RAM del host, según la model card.
- Hardware recomendado: 1× V100-32GB, 2× V100-16GB o 4× V100-16GB (0 misses) con 11,52 GB de RAM de host para el PLE.
- GPUs soportadas: Volta (V100, Titan V) como objetivo principal (VoltaXceed); forks compatibles para Ampere (A100, RTX 30), Turing (T4, 2080 Ti, Quadro RTX), Ada (RTX 40, L40S), Hopper (H100, H200, GH200) y Blackwell (B200, B300, RTX 50, RTX PRO 6000, DGX Spark).
- Consumer GPU: una RTX 4090 (24 GB) queda por debajo de los 24,54 GB del core, por lo que no cabe en una sola GPU consumer sin recurrir a más memoria de sistema o a un fork con reparto. Con 2× RTX 3090/4090 habría holgura.
- Motores de despliegue: CUDAXceed (hub principal) y forks (VoltaXceed, AmpereXceed, TuringXceed, HopperXceed, AdaXceed, BlackwellXceed). No es compatible con llama.cpp estándar porque usa tipos de tensor FITQ propietarios (IDs 58..63); la model card remite a la variante `Q8_0` para llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Compatibilidad con motores |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw (este) | 56,4B totales (según Hub), A3B activos | No disponible | GGUF con FITQ-128 (5,1 bpw) | Apache 2.0 | Solo CUDAXceed y forks |
| karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0 | Mismo base (Qwen4-35B-A3B) | No disponible | GGUF Q8_0 estándar | Apache 2.0 | llama.cpp compatible |
| karwin7664/Qwen4-35B-A3B-KO-DMTP-v3 | Drafter auxiliar (~770 MiB) | No aplica | No disponible | No disponible | VoltaXceed (auxiliar) |
| Qwen/Qwen4-35B-A3B (base) | 56,4B (según Hub) | No disponible | No disponible | Apache 2.0 | No disponible |

Alternativas de la misma categoría (cuantizaciones GGUF de modelos MoE de ~35–60B): no disponible información detallada en la búsqueda.

## Limitaciones y advertencias

- Uso restringido a motores CUDAXceed y sus forks: los tipos de tensor FITQ (IDs 58..63) no son compatibles con llama.cpp estándar ni presumiblemente con vLLM/TGI sin adaptación.
- Alta dependencia de hardware Volta: el punto óptimo declarado son V100, lo que excluye despliegues directos en muchas GPUs modernas sin usar los forks compatibles (Ada, Hopper, Blackwell).
- Requiere RAM de host significativa: 11,52 GB para el shard PLE, además de la GPU.
- Idiomas limitados: solo ko, en y zh; no se declara soporte de otros idiomas.
- La LoRA de coreano y el lang-guard pueden alterar prompts mixtos si no se configura correctamente; la card recomienda `--lang-guard auto` para evitar fugas CJK, pero advertimos de que en producción conviene validar prompts multilingües.
- La cuantización a 5,1 bpw con formato FITQ es agresiva; no hay benchmarks estándar publicados que cuantifiquen la pérdida de calidad frente al modelo base.
- Riesgo de alucinación inherente a modelos de lenguaje; la card no documenta evaluación de alucinaciones.
- Sesgos no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero las herramientas de ejecución (CUDAXceed y forks) tienen su propia licencia que debe revisarse.
- El modelo tiene 1 like y 2426 descargas en el momento de la ficha; es un modelo de autor individual sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Setup interactivo y simulador de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discussiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
- Drafter auxiliar DMTP-v3: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Variante Q8_0 compatible con llama.cpp: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Cuenta de X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
