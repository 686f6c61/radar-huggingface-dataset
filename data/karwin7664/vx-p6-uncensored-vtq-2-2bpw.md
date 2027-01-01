# karwin7664/VX-P6-Uncensored-VTQ-2.2bpw

## Resumen

VX-P6-Uncensored-VTQ-2.2bpw es una cuantización GGUF v3 del modelo Qwen3.8-Flash-Next en su variante sin censura (orcarouter/Qwen3.8-Flash-Next-Uncensored), publicada por el usuario karwin7664. Se trata de una arquitectura MoE de 48 capas con 176.943.899.520 parámetros totales, cuantizada a 2,38 bits por peso (bpw) mediante el esquema propietario VTQ 1.0 (Volta Tensor-Core Lattice Quantization), sin calibración ni matriz de importancia.

El paquete está diseñado específicamente para GPUs NVIDIA Volta (sm_70, Tesla V100 y Titan V) y se distribuye con el motor de inferencia VoltaXceed (parte del ecosistema CUDAXceed). Incluye un borrador universal mtp.vxd para decodificación especulativa y un vocabulario de borrador de 64K tokens, lo que reduce la latencia en generación autoregresiva sobre hardware sin Tensor Cores de última generación.

Su relevancia actual radica en que permite ejecutar un modelo MoE de casi 177.000 millones de parámetros en un entorno de 48 GB de VRAM (tres V100-16GB o dos V100-32GB) más 28,80 GB de RAM de host para el componente PLE, algo inviable con cuantizaciones convencionales de mayor precisión. El repositorio ocupa 68,1 GB y acumula 1.800 descargas desde su creación el 14 de diciembre de 2026.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (posiblemente híbrida; etiquetado como qwen4exp, 48 capas) |
| Parametros totales | 176.943.899.520 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | VTQ 1.0 a 2,38 bpw (VTQ_T2 en expertos MoE enrutados; Q8_0 sin pérdida en proyecciones densas; BF16 en router); IQ4_NL para PLE (componente en RAM) |
| Idiomas soportados | Inglés (en), coreano (ko), chino (zh) |
| Licencia | qwen-community-license-1.0 (etiqueta "other") |
| Formato de pesos | GGUF v3 (shards de núcleo de 37,43 GB + 28,80 GB IQ4_NL PLE + mtp.vxd de 1,89 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un modelo MoE de 48 capas denominado internamente qwen4exp, derivado de Qwen3.8-Flash-Next. Los expertos MoE enrutados se cuantizan con VTQ_T2 en las proyecciones gate, up y down, con una relación señal-ruido cuantitativa (SQNR) de 10,22 dB y 10,21 dB respectivamente. Las proyecciones densas se conservan en Q8_0 sin pérdida y el router en BF16, con el objetivo de preservar la fidelidad del enrutamiento.

El componente técnico más distintivo es el esquema Direct-HMMA para sm_70: los bloques GGUF de 128 elementos, divisibles en filas, se reordenan en tiempo de carga mediante memcpy O(1) en super-tiles Volta mma.sync.aligned.m8n8k4 de dimensión [M=8 × K=128]. Esto elimina el staging en memoria compartida (0 B de SMEM), las barreras entre warps, el IMUL de 32 bits y los planos residuales xsum, con un residuo central exacto de 0.0f en directiva 0x6000. Se incluye además un borrador universal mtp.vxd y el vocabulario de borrador de 64K tokens para decodificación especulativa.

No hay información disponible sobre número de tokens de entrenamiento, composición del dataset, ni si se aplicó RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional en inglés, coreano y chino.
- Razonamiento multi-paso y agentes (etiqueta "conversational" y "endpoints_compatible").
- Decodificación especulativa con borrador universal mtp.vxd y vocabulario de 64K tokens.
- Variante sin censura (uncensored), orientada a casos donde las salvaguardas del modelo original resultan restrictivas.
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible).
- Ejecución nativa sobre NVIDIA Volta (sm_70) y portabilidad declarada a sm_61..sm_121a vía CUDAXceed.
- No se indican capacidades de visión, audio ni tool calling explícitas en la información disponible.

## Casos de uso

- Investigación en cuantización de modelos MoE: el build sirve como referencia reproducible de VTQ 1.0 en un MoE de 177.000 millones de parámetros, permitiendo a investigadores medir la degradación de calidad (SQNR de 10,21-10,22 dB en expertos) frente al modelo original.
- Ejecución de modelos grandes en servidores V100 heredados: con dos V100-32GB y 28,80 GB de RAM de host se puede servir un MoE de casi 177.000 millones de parámetros allí donde no hay Ampere, Hopper ni Blackwell disponibles.
- Aplicaciones conversacionales sin restricciones de contenido: para prototipos de generación de ficción, role-playing o creación de diálogos de carácter adulto, aprovechando la versión uncensored del modelo base.
- Despliegue en cloud bajo demanda: la model card ofrece plantillas de lanzamiento en Vast.ai y RunPod con gate de 5 segundos para GPU, adecuadas para pruebas puntuales sin infraestructura propia.
- Streaming de texto en tiempo real con decodificación especulativa: el drafter mtp.vxd y el vocabulario de 64K tokens permiten acelerar la generación en hardware sin tensor cores de nueva generación.
- Benchmarking de motores CUDAXceed/VoltaXceed: el modelo sirve como carga de referencia para medir throughput y latencia en la familia de forks de arquitectura (Volta, Turing, Ampere, Ada, Hopper, Blackwell).
- Sistemas de chat embebidos en inglés, coreano o chino: el soporte multilingüe declarado (en, ko, zh) permite casos conversacionales en entornos corporativos coreanos o chinos, prestando atención al perfil de licencia descrito más abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 48 GB de VRAM (shards de núcleo de 37,43 GB + borrador mtp.vxd de 1,89 GB + contexto y trabajadores); 28,80 GB adicionales en RAM de host para el PLE IQ4_NL.
- Configuraciones objetivo: 3× Tesla V100-16GB o 2× Tesla V100-32GB (arquitectura sm_70, objetivo principal); compatible con Titan V.
- Portabilidad declarada: soportado en sm_61..sm_121a vía CUDAXceed y sus forks (Turing, Ampere, Ada, Hopper, Blackwell), con tiers nativos o portables según la arquitectura.
- Consumer GPU: no cabe en GPUs de consumo con menos de 48 GB de VRAM combinada; no obstante, la etiqueta v100 indica que el foco es GPU profesional de generación Volta, no RTX de consumo.
- Opciones de despliegue: CUDAXceed (hub unificado), VoltaXceed (fork principal), TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed, VTQ (herramienta de cuantización). No se documenta soporte de llama.cpp, vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | VX-P6-Uncensored-VTQ-2.2bpw | orcarouter/Qwen3.8-Flash-Next-Uncensored | mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF |
|---|---|---|---|
| Parámetros totales | 176.943.899.520 | No disponible | No disponible |
| Cuantización | VTQ 1.0 a 2,38 bpw | No disponible | No disponible (GGUF estándar) |
| Formato | GGUF v3 + mtp.vxd | No disponible | GGUF |
| Contexto | No disponible | No disponible | No disponible |
| Licencia | qwen-community-license-1.0 (other) | No disponible | No disponible |
| Foco de hardware | Volta sm_70 nativo | No disponible | No disponible |

Otros modelos comparables de la misma categoría (MoE de ~177.000 millones de parámetros orientados a GGUF): no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Licencia qwen-community-license-1.0: conviene revisar el enlace LICENSE del repositorio antes de uso comercial; la etiqueta "other" indica restricciones específicas no detalladas.
- Variante "uncensored": el modelo está alineado para reducir rechazos y salvaguardas, por lo que puede emitir contenido sensible o inapropiado sin filtrar; no es adecuado para entornos de cara al público sin capas adicionales de moderación.
- Párrafo: la cuantización a 2,38 bpw tiene una SQNR de 10,22 dB en las proyecciones gate/up y 10,21 dB en down, lo que implica degradación medible respecto al modelo base; los expertos activos pueden perder calidad en tareas de razonamiento complejo o matemáticas duras.
- Párrafo: el router admite BF16 y las proyecciones densas Q8_0, pero el componente PLE se mantiene a IQ4_NL en RAM de host, lo que exige 28,80 GB de RAM y puede limitar el throughput por el movimiento de datos entre host y GPU.
- Idiomas: solo inglés, coreano y chino están declarados; el castellano no está explicitado como soportado.
- Contexto: no se especifica la longitud máxima de contexto; conviene confirmarla consultando el modelo base Qwen3.8-Flash-Next.
- Requisitos de hardware: no cabe en GPUs de consumo con menos de 48 GB de VRAM; plantea un caso de despliegue en V100 o superiores.
- Despliegue: no se documenta compatibilidad con runtimes mainstream (llama.cpp, vLLM, TGI, Ollama); el runtime esperado es CUDAXceed/VoltaXceed, que introduce dependencia de un ecosistema de terceros.
- Etiquetas think: la model card no las menciona explícitamente; si se activan modos de razonamiento, revisar el comportamiento del base.
- El modelo es una contribución de terceros (karwin7664), no de Alibaba/Qwen; el soporte y las actualizaciones dependen del autor del repo.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-2.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de referencia: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantización VTQ: https://github.com/wjsghk7664/VTQ
- Setup interactivo de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Licencia: LICENSE en el propio repositorio de Hugging Face
