# karwin7664/VX-P6-Uncensored-VTQ-4.2bpw

## Resumen
VX-P6-Uncensored-VTQ-4.2bpw es una cuantizacion GGUF v3 en formato VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo Qwen3.8-Flash-Next-Uncensored, un derivado sin censura del Qwen3.8-Flash-Next de Qwen. Lo publica el usuario karwin7664 bajo un ecosistema de kernels propio (CUDAXceed, VoltaXceed) y esta disenado especificamente para GPU NVIDIA Volta (sm_70: Tesla V100 y Titan V). El modelo original declara 176.943.899.520 parametros en los metadatos del Hub y una arquitectura MoE (mixture of experts) de 48 capas con soporte de decodificacion especulativa mediante MTP.

El objetivo del build es ofrecer un artefacto de ~4,30 bits por peso (67,63 GB de shards en GPU + 28,80 GB de PLE residiendo en RAM) que quepa en configuraciones de ~80 GB de VRAM (5x V100-16GB o 3x V100-32GB) sin recurrir a calibracion imatrix. Es relevante ahora porque los V100, aunque antiguos, siguen siendo hardware muy disponible y barato en servidores y nubes; este paquete demuestra que un modelo MoE de 177 B puede ejecutarse alli con kernels nativos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer de 48 capas (base Qwen3.8-Flash-Next, codename qwen4exp) |
| Parametros totales | 176.943.899.520 (~177 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (incluye drafter MTP y vocabulario draft de 64K) |
| Tipos de cuantizacion | VTQ 1.0 a 4,30 bpw en expertos MoE enrutados (VTQ_T4 gate/up y down, SQNR ~22,31 dB); Q8_0 sin perdida en proyecciones densas; BF16 en router; IQ4_NL para PLE |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-license-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF v3 (VTQ), con shards en disco; 98,3 GB de tamano total del repositorio |

## Arquitectura y entrenamiento
Sobre el modelo original: la informacion disponible indica un transformer MoE de 48 capas (base Qwen/Qwen3.8-Flash-Next con la etiqueta "qwen4exp"), con un drafter MTP (multi-token prediction) para decodificacion especulativa; no se detallan numeros de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO. El linaje del modelo pasa por Qwen3.8-Flash-Next (base), orcarouter/Qwen3.8-Flash-Next-Uncensored (mismo modelo sin alineamiento de rechazo) y mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF (conversion previa a GGUF).

Sobre la cuantizacion: el build VX-P6 aplica una receta "calibration-free (zero-imatrix)" llamada VTQ 1.0. Se usa VTQ_T4 tanto en las proyecciones gate/up como en las down de los expertos MoE enrutados (SQNR declarado de 22,31 dB), Q8_0 sin perdida en proyecciones densas y BF16 en el router. La innovacion tecnica clave es el uso de bloques GGUF de 128 elementos (Layer 1) que al cargar se reordenan en tiempo O(1) mediante memcpy en super-tiles "Quadpair" de formato [M=8 x K=128] para instrucciones Volta mma.sync.aligned.m8n8k4; esto elimina staging en memoria compartida (0 B de SMEM), barreras de warp, multiplicaciones IMUL de 32 bits y planos residuales xsum (residual central exacto 0,0f en Direct-HMMA 0x6000). El repositorio incluye tambien un drafter universal mtp.vxd de 1,89 GB y un vocabulario draft de 64K (qwen38fn_vocab64k_ids.txt, qwen38fn_popularity.txt).

## Capacidades
- Generacion de texto conversacional multi-turno (pipeline tag: text-generation; el modelo se describe como "conversational").
- Razonamiento y generacion de texto en los tres idiomas declarados: ingles, coreano y chino.
- Modelo "uncensored": derivado de Qwen3.8-Flash-Next-Uncensored, sin las politicas de rechazo habituales del modelo alineado original.
- Decodificacion especulativa nativa: incluye drafter MTP (mtp.vxd) y vocabulario draft de 64K para acelerar la inferencia.
- Compatibilidad con endpoints (tag endpoints_compatible en el Hub).
- No se documentan capacidades de vision, audio, tool calling ni de agentes en la informacion disponible.

## Casos de uso
- Inferencia de un MoE de ~177 B en nodos con GPU Volta: el caso principal es servir el modelo en teslas V100 (5x V100-16GB o 3x V100-32GB) en entornos donde hay abundante hardware Volta de segunda mano, usando el perfil de cuantizacion de 4,30 bpw y la PLE en RAM (28,80 GB) para contener la VRAM.
- Despliegue en nube alquilerada de bajo coste: la model card ofrece plantillas de 1 clic en Vast.ai y RunPod con un "5-Sec GPU Gate" para levantar el modelo directamente sobre instancias con V100; encaja en prototipos que necesitan un modelo grande sin comprar H100.
- Experimentos de investigacion sobre cuantizacion sin calibracion: el build es un caso practico de VTQ 1.0 sin imatrix, util para validar la perdida de calidad (SQNR declarado de 22,31 dB en expertos) frente al modelo original de 177 B.
- Generacion de texto y chat en ingles, coreano y chino: el modelo cubre los tres idiomas declarados, adecuado para aplicaciones multilenguaje en esos idiomas concretos.
- Evaluacion de decodificacion especulativa con drafter MTP: al incluir mtp.vxd y el vocabulario draft de 64K, se puede medir la aceleracion de throughput en Volta con decodificacion especulativa frente a generacion autoregresiva pura.
- Estudio de modelos "uncensored": el derivado de Qwen3.8-Flash-Next-Uncensored permite investigar comportamiento de modelos sin alineamiento de rechazo en dominios de contenido sensible, bajo responsabilidad del operador.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta el SQNR de cuantizacion de los expertos MoE (22,31 dB en gate/up y down), sin metricas de calidad tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada: ~80 GB de VRAM para los shards en GPU (67,63 GB de nucleo a 4,30 bpw) mas 28,80 GB de PLE (IQ4_NL) residentes en RAM del host.
- GPU recomendadas por la model card: 5x Tesla V100-16GB o 3x Tesla V100-32GB (NVIDIA Volta, sm_70). Tambien hay builds compatibles del ecosistema CUDAXceed para Turing (sm_75), Ampere (sm_80/86), Ada (sm_89), Hopper (sm_90a) y Blackwell (sm_100a/103a/120a/121a).
- GPU de consumo: el modelo en conjunto (~177 B) no cabe en una unica RTX 4090 (24 GB) con esta receta; el ecosistema contempla "Compatible Fork" para RTX 30/40/50, pero el requisito de memoria agregada (~96 GB entre VRAM y RAM) queda muy lejos de una consumer GPU unica. No hay datos de ejecucion en consumer GPU en la informacion disponible.
- Opciones de despliegue: CUDAXceed (hub unificado, todas las NVIDIA) o los forks especificos VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed; tambien plantillas de nube en Vast.ai y RunPod. No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; el cuantizador es la herramienta VTQ (github.com/wjsghk7664/VTQ).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-VTQ-4.2bpw | ~177 B (MoE) | no disponible | sin benchmarks; SQNR 22,31 dB | qwen-community-license-1.0 | GGUF VTQ 1.0, 98,3 GB, ~1300 descargas |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | ~177 B (modelo base) | no disponible | no disponible | no disponible en la informacion | GGUF, repositorio referenciado como dependencia |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | ~177 B (modelo base) | no disponible | no disponible | no disponible en la informacion | pesos del modelo sin cuantizar, referencia del linaje |
| Qwen/Qwen3.8-Flash-Next | ~177 B (modelo base oficial) | no disponible | no disponible | qwen-community-license-1.0 | modelo oficial base del linaje |

Los tres modelos alternativos de la tabla no son realmente competidores: son el mismo linaje (base oficial, variante sin censura y conversion GGUF de referencia). No hay datos de otros modelos comparables de ~177 B MoE en la informacion disponible.

## Limitaciones y advertencias
- Modelo "uncensored": ha eliminado las politicas de rechazo del Qwen alineado; el operador asume el riesgo de generar contenido inapropiado y debe aplicar sus propias barreras de contenido.
- Riesgo de alucinacion: no hay benchmarks ni evaluaciones de calidad de la cuantizacion contra el modelo original; el SQNR de 22,31 dB indica degradacion numerica en los expertos, aunque no cuantifica el impacto en tareas reales.
- Idiomas limitados a en, ko y zh; no hay soporte declarado de castellano ni de otros idiomas.
- Requisitos de hardware muy especificos: la receta esta optimizada para Volta sm_70 y el motor CUDAXceed; otros motores (vLLM, llama.cpp, Ollama) no estan mencionados y el formato VTQ 1.0 GGUF v3 puede no ser interoperable con ellos.
- El requisito de memoria agregada (~96 GB entre VRAM y RAM) impide ejecutarlo en una sola GPU de gama de consumo.
- Licencia qwen-community-license-1.0: es necesario revisar el texto de la licencia para uso comercial y redistribucion; ademas existe un binario cuantizado derivado de un modelo "uncensored" cuya cadena de licencias afecta a la redistribucion.
- La model card esta orientada a un ecosistema propio (CUDAXceed/VoltaXceed/VTQ) con enlaces de afiliacion/referidos en las plantillas de nube; conviene validar el codigo antes de llevarlo a produccion.
- No se proporcionan datos de contexto maximo, parametros activos ni latencias, lo que dificulta dimensionar un despliegue en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-4.2bpw
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura (orcarouter): https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Conversion GGUF (mradermacher): https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- CUDAXceed (hub de inferencia): https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Forks por arquitectura: https://github.com/wjsghk7664/VoltaXceed, https://github.com/wjsghk7664/TuringXceed, https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/HopperXceed, https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Plantillas de nube: https://github.com/wjsghk7664/cudaxceed-cloud
- X (Twitter) de CudaXceed: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
