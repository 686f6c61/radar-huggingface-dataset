# karwin7664/VX-P6-Uncensored-FITQ-2.8bpw

## Resumen

VX-P6-Uncensored-FITQ-2.8bpw es una cuantización GGUF del modelo Qwen3.8-Flash-Next-Uncensored (variante sin censura de Qwen/Qwen3.8-Flash-Next) publicada por el usuario karwin7664. Emplea el esquema propietario FITQ-128 (Hadamard-trellis, sin calibración ni matriz de importancia) en tres niveles de precisión: FITQ_T2.5 para las proyecciones gate/up, FITQ_T3 para down, Q8_0 sin pérdida para proyecciones densas y BF16 para el router. El resultado ocupa 47,50 GB en shards de GPU a 3,02 bpw efectivos, más 28,80 GB de embedding PLE en IQ4_NL residente en RAM.

El modelo base tiene 176.943.899.520 parámetros totales según los metadatos del Hub y es de tipo MoE (arquitectura qwen4exp), con soporte de decodificación especulativa mediante el borrador universal mtp.vxd incluido (1,89 GB) y compatibilidad con borradores auxiliares externos. Está pensado para ejecutarse en GPUs Volta (V100) a través del motor VoltaXceed, e incluye optimizaciones para Tensor Cores nativos en dicha arquitectura.

Su relevancia actual reside en que ofrece una vía para servir un modelo MoE de gran tamaño en hardware de 64 GB de VRAM (por ejemplo, 4× V100-16GB con NVLink, o 2× V100-32GB) con decodificación especulativa y sin necesidad de calibración externa, alcanzando 163,06 tok/s en batch concurrente R=8. La cuantización mantiene una calidad cercana al Q8_0 de referencia, con KL_mean de 0,03070 y concordancia argmax del 96,4% en 307 posiciones evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo qwen4exp (transformer con mezcla de expertos) |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ-128 (FITQ_T2.5, FITQ_T3), Q8_0 (proyecciones densas), BF16 (router), IQ4_NL (PLE en RAM); bpw efectivo 3,02 |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (tipos de tensor FITQ_T2..T5, IDs 58..63) |

## Arquitectura y entrenamiento

El modelo es una cuantización de orcarouter/Qwen3.8-Flash-Next-Uncensored, a su vez derivado de Qwen/Qwen3.8-Flash-Next. La arquitectura subyacente es un transformer MoE (tag qwen4exp) con 176.943.899.520 parámetros totales; el número de parámetros activos no se indica en la documentación. La cuantización se aplica con el esquema FITQ-128, una técnica trellis con transformada de Hadamard que no requiere calibración ni matriz de importancia (zero-imatrix), y que se distribuye entre shards de GPU (47,50 GB) y un embedding PLE residente en RAM en IQ4_NL (28,80 GB).

La receta de cuantización combina precisión variable según el papel de cada tensor: FITQ_T2.5 para gate y up, FITQ_T3 para down, Q8_0 sin pérdida para las proyecciones densas y BF16 para el router, con SQNR de 13,05 y 15,87 dB en las proyecciones cuantizadas. Se incluye un borrador universal mtp.vxd de 1,89 GB para decodificación especulativa y soporte para borradores auxiliares "4+1" externos. No se proporcionan detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto conversacional en inglés, coreano y chino.
- Razonamiento y generación de código por herencia del modelo base Qwen3.8-Flash-Next (no se detallan capacidades específicas evaluadas).
- Decodificación especulativa nativa mediante el borrador incluido mtp.vxd y borradores auxiliares 4+1 (ko-dmtp, ko-dflash2-gen3).
- Ejecución en GPUs Volta (V100, Titan V) con Tensor Cores nativos a través de VoltaXceed.
- Compatibilidad con el ecosistema CUDAXceed y forks por arquitectura (AmpereXceed, TuringXceed, AdaXceed, BlackwellXceed).
- Capacidad de atención multiusuario con caché KV ampliada (más de 15 GB de margen en 64 GB de VRAM).
- Versión sin censura del modelo base (orcarouter/Qwen3.8-Flash-Next-Uncensored), orientada a reducir rechazos en generación.
- Soporte de inferencia en batch concurrente (R=8) con throughput medido.

## Casos de uso

- Servicio de chat multiusuario en un clúster de 4× V100-16GB: el modelo soporta batches concurrentes de 8 usuarios con 163,06 tok/s y más de 15 GB de VRAM libres para caché KV, adecuado para entornos con varios usuarios simultáneos.
- Despliegue de un MoE de 177.000 millones de parámetros en hardware Volta existente: evita la compra de GPUs Ampere o Blackwell al ejecutarse nativamente en V100 mediante VoltaXceed con los tipos FITQ-128.
- Generación de texto sin censura para investigación: permite estudiar comportamientos de modelos sin filtros de rechazo en inglés, coreano y chino, útil para analizar sesgos y límites de seguridad.
- Aceleración de la inferencia mediante decodificación especulativa: el borrador mtp.vxd incluido, o los borradores auxiliares ko-dmtp y ko-dflash2-gen3, reducen la latencia de generación autoregresiva en producción.
- Asistentes de código para equipos con infraestructura V100: el modelo hereda las capacidades de generación de código del Qwen3.8-Flash-Next y puede servirse con baja latencia en clústeres de Volta.
- Evaluación de calidad de cuantizaciones alternativas: sirve como referencia para comparar el ladder FITQ-128 con otras recetas (por ejemplo, con imatrix) usando métricas KL frente a Q8_0.
- Entornos educativos o de laboratorio con presupuesto limitado: la cuantización de 47,50 GB en GPU y 28,80 GB en RAM permite ejecutar un MoE grande en clústeres modestos de 2× V100-32GB o 48 GB con offload ligero.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL_mean vs Q8_0 (teacher-forced) | 0,03070 |
| KL_med vs Q8_0 | 0,00053 |
| Concordancia argmax | 296/307 (96,4%) |
| Throughput 4× V100-16GB NVLink (R=8, TP-4+EP-4) | 163,06 tok/s |
| KL_med vs baseline NL3-CNY256 (300K imatrix) | 0,00053 vs 0,00114 (2,15× mejor) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores corresponden a métricas de fidelidad de la cuantización y rendimiento del motor, no a calidad de tareas.

## Requisitos de hardware

- VRAM estimada: 64 GB para ejecución completa en GPU (4× V100-16GB con NVLink o 2× V100-32GB); modo de offload ligero desde 48 GB; el embedding PLE de 28,80 GB se mantiene en RAM.
- GPU recomendadas: Volta (V100-16GB, V100-32GB, Titan V) como objetivo nativo; compatibilidad con Ampere, Turing, Ada y Blackwell a través de los forks de CUDAXceed.
- Cabe en GPU de consumo: la configuración mínima documentada es de 48 GB con offload ligero, por lo que no cabe en RTX 4090 (24 GB) ni en GPUs de consumo convencionales; requiere GPU de centro de datos o múltiples tarjetas.
- Opciones de despliegue: VoltaXceed (obligatorio nativo para FITQ-128); CUDAXceed como hub unificado; forks AmpereXceed, TuringXceed, AdaXceed y BlackwellXceed. No es compatible con llama.cpp estándar; para una alternativa compatible con llama.cpp, el autor remite a karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL.
- Latencia y throughput: 163,06 tok/s en batch concurrente R=8 sobre 4× V100-16GB con NVLink, TP-4+EP-4 y 0 misses.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-2.8bpw (este) | FITQ-128, 3,02 bpw | 47,50 GB GPU + 28,80 GB RAM PLE | no disponible | qwen-community-1.0 | Requiere VoltaXceed; borrador mtp.vxd incluido |
| VX-P6-Uncensored-FITQ-2.2bpw | FITQ-128 | no disponible | no disponible | qwen-community-1.0 | Tier inferior del mismo ladder |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | IQ4_XS / IQ4_NL | no disponible | no disponible | qwen-community-1.0 | Compatible con llama.cpp estándar |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | GGUF estándar | no disponible | no disponible | qwen-community-1.0 | Modelo base cuantizado sin FITQ |

No se dispone de datos de benchmarks comparativos entre estos tiers en la información disponible.

## Limitaciones y advertencias

- Los tipos de tensor FITQ_T2..T5 (IDs 58..63) solo se decodifican en VoltaXceed; llama.cpp estándar no los soporta, lo que limita el ecosistema de herramientas disponible.
- La versión "uncensored" reduce los filtros de rechazo del modelo base; implica mayor riesgo de generar contenido sensible y requiere políticas de moderación propias en producción.
- Riesgo de alucinación inherente al modelo base; no hay evaluación publicada de tasas de alucinación.
- Idiomas soportados únicamente inglés, coreano y chino; el rendimiento en castellano no está documentado.
- La longitud de contexto y el número de parámetros activos no se detallan, impidiendo estimar con precisión la latencia por token en máquina única.
- La licencia qwen-community-1.0 tiene condiciones específicas de la comunidad Qwen; es necesario revisar el archivo LICENSE antes de uso comercial.
- Requiere al menos 48 GB de VRAM con offload ligero y 64 GB para ejecución completa, lo que excluye GPUs de consumo.
- Los benchmarks publicados miden fidelidad frente a Q8_0 y throughput del motor, no calidad de tareas (MMLU, HumanEval, GSM8K), por lo que la evaluación de capacidades reales queda pendiente.
- El repositorio ocupa 78,2 GB, lo que implica requisitos de almacenamiento y descarga considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.8bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Versión uncensored base: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de referencia: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
- Tier FITQ-2.2bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.2bpw
- Tier compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Borrador auxiliar ko-dmtp: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Borrador auxiliar ko-dflash2-gen3: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
