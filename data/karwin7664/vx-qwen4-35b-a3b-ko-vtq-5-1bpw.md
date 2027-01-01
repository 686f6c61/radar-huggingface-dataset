# karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw

## Resumen

VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw es una cuantización GGUF v3 del modelo Qwen/Qwen4-35B-A3B realizada con la herramienta VTQ 1.0 (Volta Tensor-Core Lattice Quantization), publicada por el usuario karwin7664. El modelo base es un transformer de mezcla de expertos (MoE) con 40 capas de tronco, dimensión oculta H = 2048, 256 expertos enrutados de los cuales 8 están activos más 1 experto compartido, y d_ff = 512. La cuantización se ha diseñado de forma explícita para GPU NVIDIA Volta (sm_70, Tesla V100 y Titan V) y se ejecuta con el motor VoltaXceed, parte del ecosistema CUDAXceed del mismo autor.

El interés principal de esta ficha radica en que ofrece una vía para ejecutar un MoE de unos 35.000 millones de parámetros activando solo una fracción por token (aproximadamente 3.000 millones según la nomenclatura A3B) sobre hardware Volta, que carece de soporte nativo para cuantizaciones modernas en la mayoría de los runtimes convencionales. El formato VTQ 1.0 emplea una receta de cuantización sin calibración (sin imatrix) con bloques de 128 elementos y un diseño en dos capas que reordena los pesos en tiempo de carga para encajar en las instrucciones `mma.sync.aligned.m8n8k4` de Volta.

La licencia es Apache 2.0 y los idiomas declarados son coreano, inglés y chino. El repositorio ocupa 36,1 GB y los metadatos del Hub registran 56.376.690.560 parámetros de pesos completos. A fecha de la información disponible, el modelo cuenta con 7.496 descargas y 0 likes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parámetros totales | 56.376.690.560 (metadatos del Hub) |
| Parámetros activos | 8 expertos enrutados de 256 + 1 experto compartido por token (nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | VTQ 1.0 a 5.1 bpw; expertos enrutados VTQ_T5 (SQNR 27,71 dB), proyecciones densas Q8_0, routers BF16, shard PLE en IQ4_NL |
| Idiomas soportados | Coreano, inglés y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 |
| Capas del tronco | 40 |
| Dimensión oculta (H) | 2048 |
| d_ff | 512 |
| Expertos enrutados / activos / compartidos | 256 / 8 / 1 |
| Tamaño del repositorio | 36,1 GB |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas de tronco, dimensión oculta de 2048 y 256 expertos enrutados, de los que se activan 8 por token junto con 1 experto compartido. Cada experto tiene d_ff = 512. La información disponible no detalla la composición del conjunto de datos de entrenamiento, el número de tokens procesados ni si se aplicaron técnicas de alineación como RLHF o DPO.

La cuantización VTQ 1.0 se realiza sin calibración (zero-imatrix) mediante bloques GGUF de 128 elementos independientes por fila. La disposición en dos capas permite reordenar los pesos en tiempo de carga con una operación de memcpy O(1) hacia super-tiles de 8×128 adaptados a la instrucción mma.sync.aligned.m8n8k4 de Volta, con 0 bytes de staging en memoria compartida, 0 sincronizaciones __syncwarp y 0 IMUL. Según la model card, la receta VTQ_T5 aplicada a los expertos enrutados alcanza un SQNR de 27,71 dB tanto en las proyecciones gate/up como en down, situándose entre Q6_K y Q8_0 en la escala de cuantizaciones GGUF y ocupando un 39,7 % menos que Q8_0 en los bloques MoE. El modelo incorpora además un drafter MTP oficial del 7 de diciembre para decodificación especulativa, y la model card reporta hasta 663,5 tok/s en modo lossless sobre 2× Tesla V100-SXM2-16GB en configuración TP-2.

## Capacidades

- Generación de texto conversacional multilingüe en coreano, inglés y chino.
- Razonamiento y generación de código como capacidades heredadas del modelo base Qwen4, aunque la información disponible no detalla benchmarks concretos.
- Soporte de decodificación especulativa mediante un drafter MTP integrado, orientado a reducir la latencia en GPU Volta.
- Compatibilidad con endpoints en la plataforma de Hugging Face (tag `endpoints_compatible`).
- Capacidad de ejecución distribuida: el diseño de bloques de 128 elementos por fila permite slicing para offload entre GPU, pipeline parallelism (PP), tensor parallelism más expert parallelism (TP+EP) y asignaciones asimétricas de VRAM.
- Ejecución en GPU NVIDIA Volta con el motor VoltaXceed y en otras generaciones (Turing, Ampere, Ada, Hopper, Blackwell) mediante los forks correspondientes del ecosistema CUDAXceed.

## Casos de uso

- Inferencia en servidores con Tesla V100: el modelo está optimizado para las instrucciones Tensor Core de sm_70 y permite ejecutar un MoE de este tamaño en GPUs Volta de segunda mano, que no disponen de soporte nativo para cuantizaciones modernas en la mayoría de los runtimes convencionales.
- Atención al cliente en coreano: los idiomas declarados incluyen coreano como idioma principal de la ficha (etiqueta KO), lo que lo hace adecuado para asistentes conversacionales en ese idioma con un modelo abierto y licencia Apache 2.0.
- Despliegue multi-GPU con TP+EP: el diseño de bloques sliceables permite repartir expertos entre varias GPUs, por ejemplo en configuraciones como la de 2× V100-SXM2-16GB reportada por la model card con 663,5 tok/s en modo lossless.
- Investigación sobre cuantización: ofrece un caso de estudio reproducible de cuantización de red vectorial sin calibración a 5,1 bpw, útil para investigadores que comparan métodos de compresión de MoE.
- Pipelines de generación de texto en producción con presupuesto de memoria ajustado: el reparto entre 24,53 GB en GPU y un shard PLE de 11,52 GB en RAM permite ejecutar el modelo en equipos con menos VRAM de la que requeriría el formato BF16.
- Pruebas de decodificación especulativa: el drafter MTP integrado permite evaluar técnicas de speculative decoding sobre hardware Volta, un soporte poco común en los motores de inferencia actuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única cifra de rendimiento reportada en la model card es de velocidad de inferencia: hasta 663,5 tok/s en modo lossless sobre 2× Tesla V100-SXM2-16GB con TP-2 y DFlash2-B16. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar.

## Requisitos de hardware

- Memoria en GPU: la model card indica 24,53 GB en el núcleo GPU más un shard PLE de 11,52 GB residente en RAM (en formato IQ4_NL), es decir, aproximadamente 36 GB totales de memoria entre GPU y RAM.
- GPU recomendadas: Tesla V100 y Titan V (sm_70) son el objetivo principal. Los forks compatibles del ecosistema cubren Turing (Quadro RTX 6000/8000, 2080 Ti, T4), Ampere (A100, CMP 170HX, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada), Hopper (H100, H200, GH200) y Blackwell (B200, B300, RTX PRO 6000, RTX 50, DGX Spark).
- GPU de consumo: no se indica soporte explícito para GPU de consumo de gama media; en el ecosistema se mencionan las RTX 30 y RTX 40/50 como compatibles a través de AmpereXceed, AdaXceed y BlackwellXceed, pero el modelo exige del orden de 24 GB en GPU más RAM adicional, por lo que en GPU de consumo solo encajaría en modelos con 24 GB o más de VRAM junto con memoria del sistema.
- Opciones de despliegue: CUDAXceed (hub unificado), VoltaXceed (build nativo para Volta) y los forks por arquitectura del ecosistema. No se han encontrado referencias a soporte en vLLM, llama.cpp, Ollama o TGI en la información disponible. La model card incluye enlaces de despliegue con un clic en Vast.ai y RunPod.
- Latencia y throughput: hasta 663,5 tok/s en modo lossless sobre 2× Tesla V100-SXM2-16GB (TP-2 + DFlash2-B16), según la model card. No se proporcionan cifras para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw | 56.376.690.560 (8+1 expertos activos) | No disponible | VTQ 1.0 a 5,1 bpw, GGUF v3 | Apache 2.0 | Hugging Face (7.496 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 56.376.690.560 | No disponible | BF16 (formato original) | Apache 2.0 (heredada) | Hugging Face |
| Otras cuantizaciones GGUF del mismo modelo base | No disponible | No disponible | No disponible | No disponible | No disponible |

La información disponible solo permite comparar con el modelo base. No se han encontrado datos de cuantizaciones alternativas del mismo Qwen4-35B-A3B ni de modelos comparables de la misma categoría en el material proporcionado.

## Limitaciones y advertencias

- Modelo derivado y comunitario: la ficha publicada por el autor no detalla evaluación de calidad posterior a la cuantización más allá del SQNR; el riesgo de degradación en tareas sensibles (razonamiento, código) no se ha cuantificado con benchmarks estándar.
- Idiomas restringidos: solo se declaran coreano, inglés y chino; el español no está entre los idiomas soportados oficialmente, por lo que el rendimiento en castellano no está garantizado.
- Dependencia de un toolchain poco extendido: la ejecución requiere los motores del ecosistema CUDAXceed/VoltaXceed y el formato VTQ 1.0, no soportado en los runtimes habituales según la información disponible; esto limita la portabilidad y el soporte a largo plazo.
- Riesgo de alucinación: no hay evaluaciones publicadas que midan la tasa de alucinación del modelo cuantizado; se aplican los riesgos generales de los modelos de lenguaje de este tamaño.
- Promoción comercial en la model card: el documento incluye enlaces de referidos a proveedores de GPU en la nube y una invitación a patrocinar el proyecto; conviene descontar posibles sesgos en las cifras de rendimiento reportadas por el autor.
- Licencia Apache 2.0: permite uso comercial, pero hereda las condiciones del modelo base Qwen/Qwen4-35B-A3B, que deben verificarse por separado.
- Longitud de contexto no documentada: no se especifica la ventana de contexto efectiva del modelo cuantizado, lo que limita la planificación de casos de uso con entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Plantilla de despliegue en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Enlace de despliegue en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-Qwen4-35B-A3B-KO-VTQ-5.1bpw
- Enlace de despliegue en RunPod: https://runpod.io?ref=f5b5tjov
