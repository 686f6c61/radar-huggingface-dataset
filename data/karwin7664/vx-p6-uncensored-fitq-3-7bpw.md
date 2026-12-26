# karwin7664/VX-P6-Uncensored-FITQ-3.7bpw

## Resumen

VX-P6-Uncensored-FITQ-3.7bpw es una cuantización en formato GGUF del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored, a su vez derivado de Qwen/Qwen3.8-Flash-Next. La desarrolla el usuario karwin7664 y emplea un esquema propio denominado FITQ-128, una cuantización Hadamard-trellis sin calibración (zero-imatrix) que alcanza 3,82 bits por peso (bpw) en los shards de GPU, con un núcleo de 60,08 GB más 28,80 GB adicionales de PLE (ParLLE? embedding) en RAM en formato IQ4_NL. El modelo base tiene 176.943.899.520 parámetros totales según los metadatos del Hub.

El modelo está pensado para su ejecución en GPUs NVIDIA Volta (V100) mediante el motor VoltaXceed, un fork de CUDAXceed que decodifica de forma nativa los tipos de tensor FITQ_T2..FITQ_T5 (identificadores 58..63). Incluye un drafter universal mtp.vxd (1,89 GB) que habilita decodificación especulativa nativa, con velocidades de hasta 158,37 tok/s en configuraciones multi-GPU. Es relevante ahora porque demuestra que es posible cuantizar un modelo MoE de ~177 mil millones de parámetros para ejecutarse en 64–80 GB de VRAM de GPU Volta para centros de datos sin tener que recurrir a hardware Ampere o superior.

Las lenguas declaradas son inglés, coreano y chino; la licencia es qwen-community-1.0, que impone restricciones a considerar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (base: Qwen/Qwen3.8-Flash-Next) |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ-128 (FITQ_T2..FITQ_T5, 58..63), Q8_0 para proyecciones densas y embebidos, BF16 para router, IQ4_NL para PLE en RAM |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (licence: other) |
| Formato de pesos | GGUF con tipos de tensor FITQ nativos; drafter incluido en formato .vxd |

## Arquitectura y entrenamiento

La arquitectura base corresponde a Qwen3.8-Flash-Next, un modelo MoE de cerca de 177 mil millones de parámetros. La cuantización aplicada por karwin7664 sigue la receta FITQ_T3P5 sobre las matrices gate, up y down, mantiene las proyecciones densas en Q8_0 sin pérdida, conserva el router en BF16 (con SQNR de 19,18 dB) y almacena las capas PLE en IQ4_NL en RAM. El esquema FITQ-128 es un método de cuantización Hadamard-trellis sin calibración que no requiere matriz de importancia (zero-imatrix).

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. El modelo no incluye fine-tuning propio: es una derivación cuantizada de orcarouter/Qwen3.8-Flash-Next-Uncensored, que previamente elimina filtros de seguridad.

La innovación técnica destacable es el sistema de decodificación especulativa nativa mediante el drafter universal mtp.vxd (1,89 GB), además de ser compatible con drafters auxiliares 4+1 como karwin7664/vx-p6-ko-dmtp y karwin7664/vx-p6-ko-dflash2-gen3. El motor VoltaXceed implementa la ejecución en GPUs Volta con kernels que operan directamente sobre los tipos FITQ.

## Capacidades

- Generación de texto conversacional (pipeline_tag: text-generation).
- Modo MoE con enrutamiento nativo a expertos; el router BF16 preserva la calidad de selección de expertos.
- Decodificación especulativa nativa mediante drafter MTP incluido (mtp.vxd), con hasta 158,37 tok/s en modo estricto.
- Compatibilidad con drafters 4+1 auxiliares para mayor aceleración.
- Capacidad multilingüe en inglés, coreano y chino.
- Modelo "uncensored": sin las salvaguardas de contenido del modelo original (ver limitaciones).
- Compatible con endpoints del Hub (etiqueta endpoints_compatible).
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- **Despliegue en infraestructura Volta heredada**: el modelo está diseñado específicamente para GPUs V100. Permite ejecutar un MoE de ~177B parámetros en 4× V100-16GB (64 GB) o 2× V100-32GB, aprovechando hardware que de otro modo no soporta modelos de este tamaño. Es el caso de uso principal y el más validado.
- **Inferencia conversacional de alto rendimiento**: con el drafter MTP incluido y decodificación especulativa, se alcanzan 116,92 tok/s en modo estricto y 127,02 tok/s en modo relajado sobre 4× V100-16GB, lo que hace viable servir conversaciones multi-turno con baja latencia.
- **Investigación sobre cuantización sin calibración**: el esquema FITQ-128 zero-imatrix es un objeto de estudio en sí mismo; los benchmarks publicados (KL_mean = 0,01176 frente a Q8_0, argmax 96,7%) permiten comparar métodos de cuantización de MoE.
- **Generación de texto en lenguas asiáticas**: el soporte declarado de coreano y chino junto con inglés permite aplicaciones de traducción o generación en esos idiomas, siempre que se acepte la ausencia de salvaguardas.
- **Experimentación con decodificación especulativa**: el modelo sirve para evaluar comparativamente MTP nativo frente a drafters 4+1 auxiliares (vx-p6-ko-dmtp, vx-p6-ko-dflash2-gen3), con métricas publicadas para distintas configuraciones.
- **Integración mediante endpoints del Hub**: la etiqueta endpoints_compatible indica que el modelo puede servirse a través de la infraestructura de endpoints de Hugging Face, útil para prototipado rápido sin montar infraestructura GPU propia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL_mean frente a Q8_0 (307 posiciones) | 0,01176 |
| KL_med frente a Q8_0 | 0,00021 |
| Argmax frente a Q8_0 | 297/307 (96,7%) |
| SQNR del router BF16 | 19,18 dB |
| Throughput 4× V100-16GB sin MTP | 71,24 tok/s |
| Throughput MTP estricto (--no-relax) | 116,92 tok/s |
| Throughput MTP relajado (--relax 0.30) | 127,02 tok/s |
| Throughput drafter 4+1 vx-p6-ko-dmtp estricto | 123,46 tok/s |
| Throughput drafter 4+1 relajado | 137,21 tok/s |
| Throughput R=8 | 158,37 tok/s |
| KL_mean de la variante FITQ-3.4bpw (comparada) | 0,01124 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 64–80 GB en total. El núcleo GPU pesa 60,08 GB y el PLE residen en RAM (28,80 GB, formato IQ4_NL).
- GPU compatibles: NVIDIA Volta (V100-16GB o V100-32GB); configuraciones validadas son 4× V100-16GB, 2× V100-32GB o 5× V100-16GB.
- No cabe en GPUs de consumo (RTX 4090 tiene 24 GB y la cuantización requiere 60 GB solo de núcleo).
- Motor de despliegue: VoltaXceed >= v0.1.8 (rama feat/qfn-fitq-2p5-4p5), parte del ecosistema CUDAXceed. Los forks compatibles incluyen VoltaXceed, AmpereXceed, TuringXceed, AdaXceed y BlackwellXceed según su tabla de arquitecturas.
- llama.cpp estándar NO es compatible con los tipos de tensor FITQ-128. Para una alternativa compatible con llama.cpp se indica karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL.
- Herramienta de cuantización/verificación: fitq-Volta (FITQ 1.0 / FITQ-128 trellis).
- Latencia y throughput: ver sección de benchmarks (hasta 158,37 tok/s con R=8 en 4× V100-16GB).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-3.7bpw | 176,9B (MoE) | FITQ-128 3,82 bpw | no disponible | qwen-community-1.0 | VoltaXceed nativo |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | no disponible | IQ4_XS / IQ4_NL (llama.cpp) | no disponible | qwen-community-1.0 | llama.cpp estándar |
| Qwen3.8-Flash-Next-Uncensored (orcarouter) | base del cuantizado | pesos completos | no disponible | no disponible (comunidad) | Hugging Face |
| Qwen3.8-Flash-Next-Uncensored-GGUF (mradermacher) | base del cuantizado | GGUF cuantizado estándar | no disponible | qwen-community-1.0 | llama.cpp estándar |

La comparativa con modelos externos de la misma categoría (otras arquitecturas MoE de ~177B parámetros en cuantización de baja precisión) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": carece de las salvaguardas de contenido del modelo base; su uso en producción exige filtros propios y revisión legal.
- Licencia qwen-community-1.0: es una licencia de comunidad con restricciones; debe revisarse antes de cualquier uso comercial.
- Compatibilidad restringida: solo funciona con VoltaXceed (u forks del ecosistema CUDAXceed con soporte de tipos FITQ 58..63). No es ejecutable en llama.cpp estándar, Ollama, vLLM ni TGI convencionales.
- Hardware específico: orientado a NVIDIA Volta, con throughput reducido a 71,24 tok/s sin el drafter MTP.
- Con 4× V100-16GB (64 GB), el autor recomienda la variante FITQ-3.4bpw (55,04 GB) por mayor margen de KV cache y velocidad comparable (KL 0,01124), mientras que 3,7bpw prioriza igualdad de SNR entre gate/up y down.
- Idiomas: solo inglés, coreano y chino; no se declara soporte de español ni de otras lenguas ibéricas.
- Sin datos de contexto: no se ha publicado la longitud máxima de contexto, lo que impide planificar aplicaciones de ventana larga.
- Riesgo de alucinación: inherente a modelos cuantizados de baja precisión, aunque hay verificaciones de fidelidad (argmax 96,7%).
- Deriva de entrenamiento: al ser una cuantización de un modelo "uncensored" comunitario, no existe validación de la fidelidad del modelo base original frente al derivado.
- Sin documentación de sesgos conocidos ni de comportamiento en idiomas de España.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.7bpw
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- CUDAXceed (hub principal): https://github.com/wjsghk7664/CUDAXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- fitq-Volta (herramienta de cuantización): https://github.com/wjsghk7664/fitq-Volta
- Simulador GPU y setup: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X: https://x.com/CudaXceed
- Sponsor: https://github.com/sponsors/wjsghk7664
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Derivado uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de referencia: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Drafter auxiliar vx-p6-ko-dmtp: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar vx-p6-ko-dflash2-gen3: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Variante compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
