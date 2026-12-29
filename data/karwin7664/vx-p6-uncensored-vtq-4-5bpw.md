# karwin7664/VX-P6-Uncensored-VTQ-4.5bpw

## Resumen

VX-P6-Uncensored-VTQ-4.5bpw es una cuantización GGUF v3 en formato VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored, derivado a su vez de Qwen/Qwen3.8-Flash-Next. Lo ha publicado el autor karwin7664 y está diseñado específicamente para GPUs NVIDIA Volta (sm_70, es decir Tesla V100 y Titan V) mediante el motor de inferencia VoltaXceed, parte del ecosistema CUDAXceed.

El modelo emplea una arquitectura MoE (Mixture of Experts) de 48 capas con 176.943.899.520 parámetros totales según los metadatos del Hub, y se distribuye como un conjunto de shards de núcleo en GPU de 72,66 GB a 4,62 bpw más 28,80 GB de matrices PLE residiendo en RAM del host, además de un drafter universal mtp.vxd de 1,89 GB. Sus capacidades son de generación de texto conversacional en inglés, coreano y chino.

Su relevancia radica en que es una cuantización sin calibración (zero-imatrix) que apunta a hardware Volta, una generación de GPUs que los formatos estándar (llama.cpp, vLLM) no suelen explotar con kernels nativos de Tensor Cores. Incluye decodificación especulativa mediante MTP (Multi-Token Prediction) y decodificación directa de tensores VTQ_T2..VTQ_T5 (tipos GGUF 64..69) desde el motor VoltaXceed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4exp, 48 capas) |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0: VTQ_T4 (gate/up), VTQ_T5 (down) en expertos MoE enrutados; Q8_0 sin pérdida en proyecciones densas; BF16 en router; IQ4_NL para PLE |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-license-1.0 (other) |
| Formato de pesos | GGUF v3 |

## Arquitectura y entrenamiento

Arquitectura MoE de 48 capas del linaje Qwen3.8-Flash-Next (etiqueta qwen4exp), con el router mantenido en BF16 para preservar la precisión de enrutamiento y las proyecciones densas en Q8_0 sin pérdida. La cuantización VTQ 1.0 aplica VTQ_T4 a las proyecciones gate y up de los expertos MoE enrutados y VTQ_T5 a la proyección down; el autor reporta SQNR de 22,31 dB y 28,37 dB respectivamente. Las matrices PLE (Per-Layer Embeddings, presumiblemente) se almacenan en IQ4_NL y se mantienen residentes en memoria RAM del host (28,80 GB), mientras que los expertos MoE y proyecciones principales ocupan 72,66 GB en GPU a 4,62 bpw.

La innovación técnica principal es la organización de bloques GGUF de 128 elementos (Layer 1) que se swizzlean en tiempo de carga mediante memcpy en O(1) a super-tiles [M=8 × K=128] para instrucciones Volta mma.sync.aligned.m8n8k4 Quadpair Super-Tiles (Layer 2). Según la model card, esto elimina el staging en memoria compartida (0 B SMEM), las barreras de warp, las multiplicaciones IMUL de 32 bits y los planos residuales xsum, con un residuo central exacto de 0.0f (Direct-HMMA 0x6000). El modelo incluye un drafter universal mtp.vxd para decodificación especulativa y es compatible con drafters auxiliares del mismo autor. La información sobre datos de entrenamiento, número de tokens, composición del dataset y fases de RLHF/DPO recae sobre el modelo base Qwen3.8-Flash-Next y no aparece detallada en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generación de código heredados del modelo base Qwen3.8-Flash-Next (no se detalla explícitamente en la información).
- Multilingüe limitado a inglés, coreano y chino.
- Decodificación especulativa mediante MTP (Multi-Token Prediction) con drafter universal mtp.vxd incluido (1,89 GB) y vocabulario de borrador de 64K.
- Compatibilidad con drafters auxiliares 4+1 (karwin7664/vx-p6-ko-dmtp y karwin7664/vx-p6-ko-dflash2-gen3) mediante la ruta de embeddings/head Q8_0 de VoltaXceed.
- Sin censura (variante "Uncensored" del modelo base), orientada a eliminar las restricciones de contenido del modelo original.
- Compatible con la API de endpoints del Hub (tag endpoints_compatible).
- No se indica soporte de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Inferencia de modelos MoE de gran tamaño en granjas de V100: el patrón de reparto (72,66 GB en GPU + 28,80 GB de PLE en RAM) encaja en configuraciones de 5-6× V100-16GB o 3× V100-32GB, aprovechando Tensor Cores nativos para el formato VTQ.
- Generación de texto conversacional en inglés, coreano y chino producida o consumida por mercados asiáticos, con un único modelo cubriendo tres idiomas del área.
- Decodificación especulativa de alta velocidad con el drafter mtp.vxd y el vocabulario 64K, útil para sesiones interactivas donde la latencia de cada token importa.
- Aplicaciones que requieren contenido sin filtros defensivos del modelo original (redacción creativa, generación de diálogos de personaje o análisis de textos delicados) y donde el equipo puede asumir la responsabilidad de moderación posterior.
- Evaluación comparativa de cuantizaciones VTQ frente a formatos clásicos (Q4_K_M, IQ4_XS) sobre el mismo modelo base Qwen3.8-Flash-Next; VTQ 1.0 es una muestra de referencia de esta línea de trabajo.
- Investigación sobre técnicas de cuantización sin calibración (zero-imatrix): el autor reporta SQNR por componente, y el repo del cuantizador VTQ permite reproducir el proceso.
- Servicio de completado de texto en infraestructuras con GPUs V100 ya amortizadas y sin acceso a A100/H100, que de otro modo no podrían alojar un MoE de este tamaño con kernels nativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card señala valores de SQNR (22,31 dB para VTQ_T4 gate/up y 28,37 dB para VTQ_T5 down) como métricas de calidad de cuantización, pero no incluye mediciones de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: 72,66 GB en GPU (shards de núcleo a 4,62 bpw) más 28,80 GB en RAM del host (matrices PLE en IQ4_NL). El drafter mtp.vxd añade 1,89 GB.
- Configuraciones objetivo del autor: 5-6× Tesla V100-16GB o 3× Tesla V100-32GB. También Titan V (sm_70).
- ¿Cabe en GPU de consumo? No: la necesidad de Tensor Cores sm_70 hace que este bundle esté orientado a Volta profesional; las RTX 20/30/40/50 se cubren con otros formatos/fork del ecosistema Xceed, no con este.
- Opciones de despliegue: VoltaXceed (fork nativo para Volta, prioritario), o el hub unificado CUDAXceed, que también maneja otros objetivos (TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed). La model card advierte que se usan tipos de tensor GGUF-nativos VTQ_T2..VTQ_T5 (códigos 64..69) decodificados de forma nativa por VoltaXceed y no por motores estándar (llama.cpp, vLLM, Ollama, TGI). El texto de la model card se corta en la frase sobre compatibilidad con motor estándar, así que no se confirma si llama.cpp puede leer este formato.
- Latencia y throughput estimados: no disponible en la información.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion incluida | Licencia | Hardware objetivo | Rendimiento publicado |
|---|---|---|---|---|---|---|
| VX-P6-Uncensored-VTQ-4.5bpw (este) | 176.943.899.520 totales (MoE) | no disponible | VTQ 1.0 (4,62 bpw) | qwen-community-license-1.0 | Volta sm_70 (V100/Titan V) | no disponible |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | qwen-community-license-1.0 | no disponible | no disponible |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible | no disponible | GGUF estándar (formato del autor, no VTQ) | no disponible | no disponible | no disponible |

No se dispone de datos de parámetros activos, contexto ni benchmarks de las variantes anteriores en la información proporcionada. La diferencia diferencial de este repositorio frente a los anteriores es la cuantización VTQ 1.0 con kernels nativos para Volta, no una mejora de modelo.

## Limitaciones y advertencias

- El formato VTQ_T2..VTQ_T5 (tipos GGUF 64..69) no es compatible con llama.cpp, vLLM, Ollama ni TGI; solo se decodifica nativamente por VoltaXceed/CUDAXceed y sus forks.
- La variante es "Uncensored": se ha eliminado el filtrado del modelo base y no hay garantía de que las salidas sean seguras; para producción hay que moderar la salida.
- Soporte lingüístico limitado a en, ko y zh: el castellano no figura entre los idiomas oficiales.
- La información sobre contexto máximo, parámetros activos, datos de entrenamiento y benchmarks no está disponible; cualquier decisión de despliegue debería validar primero estas cifras en el modelo base.
- La licencia qwen-community-license-1.0 (other) es una licencia comunitaria, no una licencia permisiva estándar; conviene revisar el texto en LICENSE antes de uso comercial.
- La magnitud del repositorio (103,4 GB) y el requisito de reparto GPU+RAM implican un coste de servicio elevado frente a alternativas de menor tamaño; el perfil de 5-6 V100 es específico y no se amortiza en infraestructura moderna.
- El texto de la model card se corta justo en la advertencia de compatibilidad con motores estándar; no hay confirmación completa de ese apartado, por lo que debe consultarse la versión actual del README en el Hub.
- No consta soporte explícito de tool calling, permitiendo agentes o visión; no asumir estas capacidades sin verificarlas.
- Los valores de SQNR informados son del autor y no están verificados por terceros; la cuantización sin calibración puede degradar tareas sensibles aunque la métrica parezca aceptable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF sin censura (mradermacher): https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta del autor en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Drafter auxiliar 1: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar 2: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Forks por arquitectura (Turing, Ampere, Ada, Hopper, Blackwell): https://github.com/wjsghk7664/TuringXceed, https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/HopperXceed, https://github.com/wjsghk7664/BlackwellXceed
