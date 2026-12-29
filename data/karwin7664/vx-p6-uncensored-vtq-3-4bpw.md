# karwin7664/VX-P6-Uncensored-VTQ-3.4bpw

## Resumen

VX-P6-Uncensored-VTQ-3.4bpw es una cuantización GGUF v3 del modelo Qwen3.8-Flash-Next en su variante sin censura (orcarouter/Qwen3.8-Flash-Next-Uncensored), publicada por el usuario karwin7664. Se trata de una build de 176,9 mil millones de parámetros de pesos completos, con arquitectura MoE (mezcla de expertos) de 48 capas, orientada específicamente a GPU NVIDIA Volta (sm_70, como la Tesla V100) mediante el motor de inferencia VoltaXceed. El objetivo es ofrecer un modelo de gran tamaño ejecutable en hardware Volta de 64 GB (4× V100-16GB o 2× V100-32GB) gracias a una cuantización propietaria VTQ 1.0 de 3,50 bits por peso.

La cuantización emplea el esquema "calibration-free" (sin imatrix) VTQ 1.0, que produce shards de núcleo GPU de 55,05 GB a 3,50 bpw más 28,80 GB de matrices PLE en RAM en formato IQ4_NL. Incluye además un drafter universal `mtp.vxd` de 1,89 GB para decodificación especulativa. Es relevante porque demuestra cómo comprimir un modelo MoE de gran escala para ejecutarlo en GPUs Volta (arquitectura sin los Tensor Cores modernos ni HMMA nativo para muchos formatos), con compatibilidad con forks de inferencia para Turing, Ampere, Ada, Hopper y Blackwell.

Los idiomas declarados son inglés, coreano y chino. La licencia es la qwen-community-license-1.0 (etiquetada como "other"). El repositorio ocupa 85,7 GB y registra 4.323 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), 48 capas, base qwen4exp; cuantizacion VTQ 1.0 con bloques GGUF v3 de 128 elementos |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (KV en f16, segun la model card para el target de 64 GB) |
| Tipos de cuantizacion | VTQ_T3 (gate/up), VTQ_T3P5 (down), Q8_0 en proyecciones densas, BF16 en router, IQ4_NL (PLE en RAM), 3,50 bpw en nucleo GPU |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-license-1.0 (other) |
| Formato de pesos | GGUF v3 (tipos de tensor nativos VTQ_T2..VTQ_T5, ids 64..69), mas ficheros `mtp.vxd` y vocabulario draft |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, una arquitectura de mezcla de expertos identificada como qwen4exp de 48 capas. Sobre esa base, la variante de orcarouter elimina los mecanismos de rechazo (uncensored). Esta build VX-P6 aplica una cuantización VTQ 1.0 "calibration-free" (sin imatrix) que asigna VTQ_T3 a los expertos enrutados de gate/up y VTQ_T3P5 a los de down, manteniendo Q8_0 en las proyecciones densas y BF16 en el router, con un SQNR medido de 16,17 dB y 18,93 dB respectivamente.

La innovación técnica principal es el mapeo Direct-HMMA para Volta sm_70: los bloques GGUF de 128 elementos se reordenan en tiempo de carga mediante memcpy O(1) en super-tiles Quadpair [M=8 × K=128] para la instrucción `mma.sync.aligned.m8n8k4`, evitando el staging en memoria compartida (0 B SMEM), barreras de warp y el uso de IMUL de 32 bits. El modelo incorpora además decodificación especulativa mediante un drafter `mtp.vxd` universal de 1,89 GB con vocabulario draft de 64K, y es compatible con drafters auxiliares externos. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni proceso de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto conversacional en inglés, coreano y chino.
- Razonamiento multi-paso y respuestas de múltiples turnos.
- Ejecución de arquitectura MoE con enrutamiento por expertos a escala de 176,9B parámetros totales.
- Decodificación especulativa nativa mediante el drafter `mtp.vxd` incluido (y drafters auxiliares compatibles).
- Salida sin mecanismos de rechazo (variante uncensored), orientada a contenido sin filtros estándar.
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de cuantización nativa de 3,50 bits para ejecución acelerada en Volta.
- No hay evidencia en la información proporcionada de soporte de visión, audio ni tool calling explícito.

## Casos de uso

- Inferencia de modelos MoE de gran tamaño en clústeres Volta: permite ejecutar un modelo de 176,9B parámetros en 4× V100-16GB o 2× V100-32GB con el motor VoltaXceed, aprovechando el formato VTQ y el Direct-HMMA para no depender de Tensor Cores modernos.
- Despliegue de chat en producción con contexto largo: la ventana de 128K de KV en f16 permite gestionar conversaciones extensas y documentos largos en inglés, coreano o chino.
- Generación acelerada mediante decodificación especulativa: el drafter `mtp.vxd` incluido reduce la latencia de generación token a token en Volta, útil en servicios interactivos con requisitos de throughput.
- Investigación sobre cuantización extrema: sirve como referencia reproducible de VTQ 1.0 a 3,50 bpw con SQNR documentado (16,17/18,93 dB) para estudiar la degradación de calidad frente a formatos como IQ4_NL o Q8_0.
- Evalución de contenido sin censura: útil para proyectos de investigación que necesiten medir el comportamiento del modelo sin mecanismos de rechazo en dominios controlados.
- Servicio multilingüe inglés/coreano/chino: adecuado para aplicaciones de atención al cliente o generación de contenido en esos tres mercados, sin depender de traducción intermedia.
- Benchmarking de kernels Volta: permite comparar el rendimiento del path Direct-HMMA de VoltaXceed frente a implementaciones que usan staging en SMEM o IMUL de 32 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 55,05 GB para el núcleo GPU en VTQ 3,50 bpw, más 28,80 GB de RAM del host para las matrices PLE en IQ4_NL.
- GPU objetivo: 4× Tesla V100-16GB o 2× Tesla V100-32GB (64 GB totales) para el kernel GPU; el path está optimizado para Volta sm_70.
- Compativas con otros motores mediante forks: Turing sm_75 (Quadro RTX 6000/8000, 2080 Ti, T4), Ampere sm_80/86 (A100, RTX 30), Ada sm_89 (RTX 40, L40S, RTX 6000 Ada), Hopper sm_90a (H100, H200, GH200) y Blackwell sm_100a/103a/120a/121a (B200, B300, RTX 50, DGX Spark).
- No cabe en una GPU consumer única: el core de 55 GB excede la VRAM de RTX 4090 (24 GB) y RTX 5090; requiere configuración multi-GPU o de mayor capacidad.
- Opciones de despliegue: CUDAXceed (hub unificado), VoltaXceed (build primaria Volta), y forks compatibles TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed; el cuantizador VTQ (github.com/wjsghk7664/VTQ) para reproducir el formato.
- Latencia y throughput: no disponibles en la información proporcionada; se mencionan discusiones de benchmarks en el repositorio CUDAXceed.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| VX-P6-Uncensored-VTQ-3.4bpw | 176,9B (MoE, 48 capas) | 128K (f16 KV) | VTQ 1.0 3,50 bpw + IQ4_NL | qwen-community-license-1.0 | 4× V100-16GB / 2× V100-32GB |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | original (float/BF16) | no disponible | hardware de mayor VRAM |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible | no disponible | GGUF estandar (Q4_K, Q5_K, etc.) | no disponible | GPU convencionales via llama.cpp |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | original | qwen-community-license-1.0 | hardware de referencia del autor |

## Limitaciones y advertencias

- La variante uncensored elimina mecanismos de rechazo: alto riesgo de generar contenido sensible, ofensivo o inseguro en producción sin filtros externos.
- Riesgo de alucinación estándar en modelos de gran escala; no hay benchmarks publicados que documenten la fidelidad factual tras la cuantización a 3,50 bpw.
- La cuantización VTQ es propietaria (wjsghk7664/VTQ) con tipos de tensor GGUF ids 64..69: no es compatible con llama.cpp estándar ni Ollama sin los motores Xceed específicos.
- El hardware objetivo declarado es Volta (V100, Titan V), una arquitectura descatalogada; la ejecución en otras generaciones depende de forks compatibles con tier "portable" en some casos (por ejemplo Blackwell sm_100a/103a).
- Requiere 64 GB de VRAM distribuidos en múltiples GPU más 28,80 GB de RAM del host, lo que limita el despliegue a infraestructura de servidor.
- Solo soporta inglés, coreano y chino; sin capacidades multilingües más allá de esos tres idiomas anunciados.
- La licencia qwen-community-license-1.0 impone restricciones de uso comercial que deben revisarse antes de producción.
- El modelo está en fase reciente (creado el 2026-12-14, actualizado el 2026-12-28) con 0 likes y 4.323 descargas: poca validación comunitaria.
- No se documentan datos de entrenamiento, alineación ni parámetros activos del MoE, lo que dificulta evaluar el coste real de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-3.4bpw
- Modelo base Qwen/Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored (orcarouter): https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Cuantización GGUF intermedia (mradermacher): https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Hub de inferencia CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (@CudaXceed): https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
- Drafter auxiliar vx-p6-ko-dmtp: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar vx-p6-ko-dflash2-gen3: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
