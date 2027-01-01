# karwin7664/VX-P6-Uncensored-VTQ-3.4bpw

## Resumen

VX-P6-Uncensored-VTQ-3.4bpw es una cuantización GGUF v3 de tipo VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo Qwen3.8-Flash-Next en su variante sin censura (orcarouter/Qwen3.8-Flash-Next-Uncensored), publicada por el usuario karwin7664. Se trata de un modelo de arquitectura MoE (qwen4exp, 48 capas) con 176.943.899.520 parámetros totales en pesos completos, diseñado para ejecutarse en GPUs NVIDIA Volta (sm_70, Tesla V100 y Titan V) mediante el motor VoltaXceed.

El build emplea cuantización sin calibración (zero-imatrix) con 3,50 bits por peso en los shards de GPU (55,05 GB) más 28,80 GB en RAM para las capas PLE en IQ4_NL, e incluye un drafter universal mtp.vxd de 1,89 GB para decodificación especulativa con vocabulario de borrador de 64K. La receta combina VTQ_T3 (gate/up) y VTQ_T3P5 (down) para expertos MoE enrutados, Q8_0 sin pérdida para proyecciones densas y BF16 para el router.

Su relevancia radica en que permite desplegar un MoE de gran tamaño en hardware Volta sin acceso a Tensor Cores de generaciones posteriores, mediante bloques GGUF de 128 elementos directamente conmutados a super-tiles HMMA m8n8k4 en tiempo de carga. El modelo está publicado bajo licencia qwen-community-license-1.0 y soporta inglés, coreano y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4exp), 48 capas, transformer con expertos enrutados |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (f16 KV segun la model card) |
| Tipos de cuantizacion | VTQ 1.0: VTQ_T3 (gate/up), VTQ_T3P5 (down), Q8_0 en proyecciones densas, BF16 en router, IQ4_NL en PLE (RAM) |
| Idiomas soportados | en, ko, zh |
| Licencia | other (qwen-community-license-1.0) |
| Formato de pesos | GGUF v3 (VTQ 1.0); drafter mtp.vxd |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de 48 capas identificado como qwen4exp, del cual este repositorio es una cuantización. La receta VTQ 1.0 aplica VTQ_T3 a las proyecciones gate y up de los expertos MoE enrutados (SQNR de 16,17 dB) y VTQ_T3P5 a las proyecciones down (SQNR de 18,93 dB), manteniendo Q8_0 sin pérdida en las proyecciones densas y BF16 en el router. El build se realizó sin calibración (zero-imatrix) con el cuantizador VTQ del propio autor.

La innovación técnica principal reside en la disposición de bloques de 128 elementos conmutables por filas al cargar, mediante memcpy en O(1), a super-tiles Quadpair m8n8k4 de Volta (mma.sync.aligned.m8n8k4), lo que elimina el staging en memoria compartida (0 B de SMEM), las barreras de warp, los IMUL de 32 bits y los planos residuales xsum. Según la model card, el modelo se apoya en decodificación especulativa con el drafter mtp.vxd incluido. No se han publicado en la información disponible detalles sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO; la variante "Uncensored" proviene de orcarouter/Qwen3.8-Flash-Next-Uncensored, que presumiblemente retiró filtros de seguridad del modelo base.

## Capacidades

- Generación de texto conversacional en inglés, coreano y chino.
- Modelo de tipo MoE con expertos enrutados, orientado a inferencia de alto rendimiento.
- Decodificación especulativa mediante el drafter universal mtp.vxd incluido, con vocabulario de borrador de 64K.
- Variante sin censura: el modelo base orcarouter/Qwen3.8-Flash-Next-Uncensored retiró los filtros de seguridad habituales.
- Compatibilidad declarada con endpoints (tag endpoints_compatible).
- Ejecución en GPUs NVIDIA Volta (sm_70) mediante VoltaXceed, y en el resto de arquitecturas NVIDIA (sm_61 a sm_121a) mediante los forks CUDAXceed.
- Soporte de tool calling y agentes: no disponible (no declarado en la información proporcionada).

## Casos de uso

- Despliegue en infraestructura Volta existente: el modelo permite servir un MoE de 177B parámetros en 4× V100-16GB o 2× V100-32GB aprovechando Tensor Cores Volta mediante los super-tiles HMMA, evitando la renovación de hardware.
- Investigación sobre cuantización sin calibración: el build sirve como caso de estudio reproducible de la receta VTQ 1.0 (SQNR documentado por tipo de proyección) y de la conmutación en tiempo de carga a bloques m8n8k4.
- Generación de texto en producción con contexto largo: los 128K tokens de ventana en f16 KV permiten atender conversaciones multi-turno extensas o procesar documentos largos en un solo prompt.
- Evaluación de decodificación especulativa con drafter universal: el mtp.vxd incluido permite medir ganancias de throughput en escenarios donde el modelo original no proporciona drafter propio.
- Trabajo con contenido sin filtros de seguridad: la variante Uncensored es aplicable a investigación en seguridad de modelos, red-teaming y generación de contenidos que los filtros estándar bloquearían, con las precauciones legales y éticas correspondientes.
- Compatibilidad con herramientas de cuantización GGUF: al ser GGUF v3 es inspeccionable y convertible con la herramienta VTQ del autor y con el ecosistema GGUF general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card sí documenta métricas internas de calidad de cuantización (SQNR): 16,17 dB para VTQ_T3 en gate/up y 18,93 dB para VTQ_T3P5 en down, además de la eliminación de planes residuales (0,0f exacto en el centro de 0x6000 Direct-HMMA). No figuran resultados de MMLU, HumanEval, GSM8K ni de ninguna otra tarea.

## Requisitos de hardware

- VRAM recomendada: configuración objetivo de 64 GB, es decir, 4× V100-16GB o 2× V100-32GB, con 55,05 GB de shards de GPU a 3,50 bpw.
- RAM del host: 28,80 GB adicionales para las capas PLE en IQ4_NL.
- GPUs compatibles: Volta (V100, Titan V, sm_70) como objetivo primario; también Turing (Quadro RTX 6000/8000, 2080 Ti, T4), Ampere (A100, CMP 170HX, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada), Hopper (H100 SXM5/PCIe/NVL, H200, GH200) y Blackwell (B200, B300, RTX PRO 6000, RTX 50, DGX Spark) mediante los forks CUDAXceed.
- GPU de consumo: no cabe en una sola GPU consumer; se requieren múltiples GPUs Volta o la configuración multi-GPU indicada (64 GB en total).
- Opciones de despliegue: VoltaXceed (primario para sm_70), CUDAXceed (hub unificado), y los forks TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed; no se indica soporte de vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles; la model card menciona la decodificación especulativa con mtp.vxd y la eliminación de barreras y staging como ventajas de rendimiento, pero sin cifras publicadas.
- Plantillas de despliegue en nube: enlaces a plantillas de Unicorn (Vast.ai) y RunPod con puerta de hardware de 5 segundos (5-Sec GPU Gate).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-VTQ-3.4bpw | 176.943.899.520 | 128K | VTQ 1.0 (3,50 bpw) | qwen-community-license-1.0 | GGUF en Hugging Face (4.766 descargas) |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible | no disponible | modelo base sin cuantizar en Hugging Face |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible | no disponible | GGUF (estandar) | no disponible | GGUF en Hugging Face |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | qwen-community-license-1.0 | modelo base en Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a modelos de la misma categoría.

## Limitaciones y advertencias

- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni de alucinación; como cualquier LLM de este tipo, puede generar contenido inexacto.
- Sesgos: al ser una variante "Uncensored", los filtros de seguridad del modelo base se han retirado presumiblemente; el modelo puede generar contenido sensible o inapropiado sin restricciones, con los riesgos legales y éticos asociados.
- Idiomas: solo inglés, coreano y chino; no cubre castellano ni otros idiomas.
- Licencia: qwen-community-license-1.0 (licencia "other"); las condiciones exactas de uso comercial no están detalladas en la información disponible y deben consultarse antes de producción.
- Hardware: requiere 55,05 GB de VRAM más 28,80 GB de RAM del host; no es viable en una GPU consumer única. La ejecución fuera de Volta requiere los forks CUDAXceed específicos de cada arquitectura.
- Cuantización: el build es sin calibración (zero-imatrix); las pérdidas de calidad de los expertos MoE están cuantificadas por SQNR pero no por benchmarks de tarea.
- Fuente y soporte: el repositorio no tiene likes ni visibilidad elevada (4.766 descargas); el autor publica bajo el ecosistema CUDAXceed u otros repositorios de terceros, no bajo el respaldo oficial de Qwen.
- Datos no disponibles: no hay información sobre parámetros activos, dataset de entrenamiento, licencia de uso comercial detallada ni opciones de despliegue en vLLM, llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-3.4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura (orcarouter): https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Cuantización GGUF de referencia (mradermacher): https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed (sm_70): https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed (sm_75): https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed (sm_80/86): https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed (sm_89): https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed (sm_90a): https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed (sm_100a/103a/120a/121a): https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Simulador interactivo de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Red social X (@CudaXceed): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Plantilla 1-Click en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-P6-Uncensored-VTQ-3.4bpw
- Referencia en RunPod: https://runpod.io?ref=f5b5tjov
- Plantilla y puerta de hardware en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
