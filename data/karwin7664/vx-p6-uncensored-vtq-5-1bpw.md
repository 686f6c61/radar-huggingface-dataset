# karwin7664/VX-P6-Uncensored-VTQ-5.1bpw

## Resumen

VX-P6-Uncensored-VTQ-5.1bpw es una cuantización GGUF v3 en formato VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored, a su vez derivado de Qwen/Qwen3.8-Flash-Next. Lo publica el usuario karwin7664 y está diseñado de forma explícita para GPUs NVIDIA Volta (sm_70: Tesla V100 y Titan V), con el motor de inferencia VoltaXceed / CUDAXceed del mismo autor.

El modelo es de tipo MoE (mixture of experts), con 48 capas y 176.943.899.520 parámetros totales según los metadatos del Hub (unos 176,9 mil millones). La cuantización se realiza a 5,26 bits por peso efectivos (etiquetada como 5.1bpw), con un núcleo GPU de 82,73 GB y una componente PLE de 28,80 GB en formato IQ4_NL residente en RAM. Se distribuye como un build "uncensored", es decir, sin las capas de rechazo habituales en el modelo base.

Su relevancia radica en dos factores: permite ejecutar un MoE de gran tamaño en hardware Volta (habitualmente excluido de los kernels optimizados modernos) mediante una arquitectura de bloques HMMA directos, e incluye un drafter MTP universal (mtp.vxd) para decodificación especulativa. El repo ocupa 113,4 GB y la model card está redactada en inglés y coreano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (qwen4exp, 48 capas); cuantización VTQ 1.0 con bloques GGUF de 128 elementos y super-tiles HMMA m8n8k4 para sm_70 |
| Parámetros totales | 176.943.899.520 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | VTQ 1.0 a 5,26 bpw (VTQ_T5 en expertos MoE enrutados gate/up y down; Q8_0 sin pérdida en proyecciones densas; BF16 en router); componente PLE en IQ4_NL |
| Idiomas soportados | inglés (en), coreano (ko), chino (zh) |
| Licencia | qwen-community-license-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF v3 (shards GPU + shard PLE), drafter mtp.vxd |

## Arquitectura y entrenamiento

Se trata de una cuantización, no de un entrenamiento desde cero. El modelo base es Qwen/Qwen3.8-Flash-Next, con 48 capas y arquitectura MoE (tag "moe", "qwen4exp"). El proceso de cuantización VTQ 1.0 es "calibration-free" (sin imatrix): aplica VTQ_T5 a los expertos MoE enrutados con un SQNR declarado de 28,37 dB tanto en gate/up como en down, mantiene las proyecciones densas en Q8_0 sin pérdida y el router en BF16. Los datos de entrenamiento del modelo original, la composición del dataset y si hubo RLHF/DPO no están disponibles en la información proporcionada.

La innovación técnica destacada es la arquitectura de ejecución en Volta: los bloques GGUF de 128 elementos se reordenan en tiempo de carga mediante memcpy O(1) a super-tiles [M=8 × K=128] para las instrucciones mma.sync.aligned.m8n8k4, eliminando staging en shared memory (0 B SMEM), barreras de warp, IMUL de 32 bits y planos residuales xsum, con un residual central exacto de 0.0f. Además, el paquete incluye un drafter universal mtp.vxd de 1,89 GB con vocabulario de borrador de 64K para decodificación especulativa.

## Capacidades

- Generación de texto conversacional en inglés, coreano y chino.
- Razonamiento y generación de código: no hay evidencia detallada en la información disponible más allá de la categoría text-generation; el modelo base Qwen3.8-Flash-Next es un modelo generalista de texto.
- Modo "uncensored": el autor indica que se ha eliminado el comportamiento de rechazo típico del modelo base; esto es una característica del finetuning derivado, no una capacidad verificada.
- Decodificación especulativa mediante el drafter MTP incluido (mtp.vxd) y vocabulario de borrador de 64K.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como API.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidad multimodal (visión, audio): no disponible; el pipeline es text-generation.

## Casos de uso

- Inferencia de un MoE de 176,9 mil millones de parámetros en hardware Volta (6× V100-16GB o 3× V100-32GB): el build está optimizado para sm_70 con kernels HMMA directos, por lo que es adecuado para equipos con V100 que no pueden usar los kernels modernos de sm_80 en adelante.
- Servicio de chat multilingüe inglés/coreano/chino en producción: el modelo cubre los tres idiomas declarados y el formato GGUF con etiqueta endpoints_compatible permite servirlo tras una API compatible con OpenAI.
- Investigación sobre cuantización: el build sirve como referencia reproducible del esquema VTQ 1.0 (VTQ_T5 + Q8_0 + BF16) con métricas SQNR declaradas, útil para comparar calidad de cuantización en MoE.
- Evaluación de decodificación especulativa con MTP: el drafter mtp.vxd de 1,89 GB y el vocabulario de borrador de 64K permiten medir ganancias de throughput en entornos controlados frente a decodificación autoregresiva estándar.
- Generación de texto sin filtros intermedios en pipelines de investigación: el carácter "uncensored" lo hace adecuado para estudios de robustez, red teaming y análisis de sesgos, no para atención al cliente directa.
- Despliegue en clústeres de V100 heredados: organizaciones con parques de V100 pueden ejecutar un modelo de escala Flash sin migrar a Ampere o Hopper, siempre que dispongan de ~97 GB de VRAM agregada más 28,80 GB de RAM host para la PLE.
- Prototipado de aplicaciones con contexto largo: no se puede concretar la longitud de contexto porque no está disponible en la información proporcionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento declarado es el SQNR de cuantización de los expertos MoE enrutados: 28,37 dB en gate/up y 28,37 dB en down (VTQ_T5). No hay tablas de MMLU, HumanEval, GSM8K ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada: ~96 GB en GPU (6× V100-16GB o 3× V100-32GB) más 28,80 GB de RAM host para la componente PLE en IQ4_NL, según la propia model card.
- GPU objetivo: NVIDIA Volta sm_70 (Tesla V100, Titan V) como objetivo primario con VoltaXceed. También existen forks compatibles para Turing (sm_75), Ampere (sm_80/86, incluida A100), Ada (sm_89), Hopper (sm_90a, H100/H200/GH200) y Blackwell (sm_100a..sm_121a), por lo que puede ejecutarse en A100/H100 mediante CUDAXceed aunque el build está optimizado para Volta.
- Consumer GPU: no cabe en ninguna GPU de consumo (una RTX 4090 de 24 GB está muy lejos de los ~96 GB necesarios). En consumer solo sería viable mediante reparto en múltiples GPUs con NVLink/PCIe, no documentado.
- Opciones de despliegue: VoltaXceed (primario), CUDAXceed (hub unificado) y forks de arquitectura (TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed). No hay soporte declarado para llama.cpp, Ollama, vLLM o TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles. La decodificación especulativa con mtp.vxd está prevista para acelerar la generación, pero no se publican cifras.
- Plantillas cloud: el autor ofrece despliegue 1-click en Vast.ai y RunPod.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Notas |
|---|---|---|---|---|---|
| VX-P6-Uncensored-VTQ-5.1bpw | 176.943.899.520 (MoE, 48 capas) | no disponible | VTQ 1.0 5,26 bpw, GGUF v3 | qwen-community-license-1.0 | Objetivo Volta sm_70, drafter MTP incluido, sin censura |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | pesos completos (base model) | licencia Qwen (no detallada) | Modelo original; no es GGUF cuantizado |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible | no disponible | Base directa de esta cuantización, versión sin censura |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible | no disponible | GGUF estándar (cuantizaciones habituales de mradermacher) | no disponible | Alternativa GGUF sin la optimización Volta ni el drafter MTP |

No hay datos de benchmarks que permitan comparar rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La versión "uncensored" elimina los mecanismos de rechazo del modelo base, lo que aumenta el riesgo de generar contenido inapropiado o dañino; no es apta para despliegues expuestos a usuarios finales sin filtros adicionales.
- Riesgo de alucinación no cuantificado: no hay datos de benchmarks ni evaluaciones de fidelidad en la información disponible.
- Cobertura idiomática limitada a inglés, coreano y chino; el español no está declarado, por lo que el rendimiento en castellano no está garantizado.
- La licencia qwen-community-license-1.0 impone condiciones de uso comunitario; hay que revisar el archivo LICENSE antes de cualquier uso comercial, y no se detallan aquí sus restricciones concretas.
- La arquitectura de ejecución está ligada al ecosistema CUDAXceed/VoltaXceed del autor; no hay evidencia de compatibilidad con motores estándar como llama.cpp, vLLM o Ollama en la información proporcionada.
- Los kernels HMMA directos están optimizados para sm_70; en Blackwell sm_100a/103a la ejecución es "portable", es decir, no nativa, según la propia tabla del autor.
- La cuantización a 5,26 bpw con VTQ_T5 introduce pérdida (SQNR 28,37 dB) frente a los pesos completos; para tareas sensibles a la precisión habría que validar la degradación.
- El tamaño del repo (113,4 GB) y los requisitos de ~96 GB de VRAM más 28,80 GB de RAM host lo descartan para equipos de consumo.
- El modelo se actualizó por última vez el 2026-12-30 y tiene 0 likes en el Hub, con lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-5.1bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Base sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de mradermacher: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Hub de inferencia CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed (objetivo primario): https://github.com/wjsghk7664/VoltaXceed
- Forks compatibles: https://github.com/wjsghk7664/TuringXceed, https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/HopperXceed, https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y setup de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- Despliegue 1-click en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-P6-Uncensored-VTQ-5.1bpw
- Despliegue en RunPod: https://runpod.io?ref=f5b5tjov
- Perfil del autor en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
