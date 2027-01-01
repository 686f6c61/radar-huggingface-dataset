# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw

## Resumen
VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw es una cuantización GGUF nativa en formato FITQ-128 (2,8 bits por peso) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664. La receta es "calibration-free" (sin imatrix), y combina capas densas en Q8_0 con un LoRA coreano (m=0,15) destinado a reducir fugas de tokens extranjeros, además de un drafter MTP integrado (actualización oficial del 7 de diciembre) para decodificación especulativa.

El objetivo declarado es ejecutar el modelo en GPUs Volta (V100, Titan V) mediante el motor propietario VoltaXceed, con un núcleo en VRAM de 15,15 GB y un shard adicional de 11,52 GB en RAM compartida para los expertos PLE. Según la model card, el LoRA coreano reduce la probabilidad de fuga de tokens no coreanos en 87,7 veces (de 1,9206 % a 0,0219 %).

El repo ocupa 26,7 GB y en los metadatos del Hub figuran 56.376.690.560 parámetros totales de pesos, aunque la arquitectura descrita en la model card se refiere a 40 capas, H=2048 y 256 expertos enrutados con 8 activos más 1 compartido. Es relevante para quien necesite desplegar modelos MoE con ventanas de contexto amplias en hardware Volta sin GPUs de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4exp): 40 capas, H=2048, 256 expertos enrutados, 8 activos + 1 compartido, d.ff=512; incluye capa MTP blk.40 |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | 8 expertos enrutados activos + 1 compartido (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ-128 (2,8 bpw): FITQ_T2P5 en gate/up, FITQ_T3 en down, Q8_0 en proyecciones densas, IQ4_NL en expertos PLE, BF16 en routers |
| Idiomas soportados | coreano (ko), inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base es un MoE de 40 capas con dimensión oculta de 2048 y 256 expertos enrutados de los que se activan 8 más 1 compartido, con dimensión feed-forward de 512. Los routers se mantienen en BF16, con valores de SQNR de 13,05 y 15,88 dB reportados en la model card. La cuantización FITQ-128 emplea un formato trellis y se aplica sin imatrix ni proceso de calibración: FITQ_T2P5 para gate/up y FITQ_T3 para down.

Sobre las proyecciones densas Q8_0 se incorpora un LoRA coreano con escala m=0,15. Según el autor, reduce la probabilidad de fuga de tokens extranjeros de 1,9206 % a 0,0219 % y permite 0 de 15 fugas CJK en el conjunto komix15 cuando se combina con `--lang-guard auto`. Se incluye además el drafter MTP `blk.40` oficial del 7 de diciembre de 2026 (Q8_0 denso + expertos IQ4_NL) y un vocabulario de borrador de 64K preservando Hangul. Los datos de entrenamiento del modelo base no se detallan en la información disponible.

## Capacidades
- Generación de texto conversacional en coreano, inglés y chino.
- Razonamiento y procesamiento multilingüe, con adaptación específica al coreano.
- Decodificación especulativa con drafter MTP integrado y vocabulario de borrador de 64K.
- Compatibilidad opcional con drafter auxiliar `4+1` (Qwen4-35B-A3B-KO-DMTP-v3).
- Ejecución en motores CUDAXceed y bifurcaciones por arquitectura (VoltaXceed, AmpereXceed, HopperXceed, entre otras).
- Soporte de peticiones estructuradas JSON/GBNF según la model card.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).

## Casos de uso
- Despliegue en GPUs Volta: el núcleo de 15,15 GB en VRAM y el shard PLE de 11,52 GB en RAM permiten ejecutar un MoE de gran tamaño en V100 sin migrar a Ampere u Hopper.
- Asistentes conversacionales en coreano: el LoRA específico y el `--lang-guard auto` reducen fugas de caracteres no coreanos, adecuado para productos orientados al mercado surcoreano.
- Decodificación especulativa en producción: el drafter MTP integrado y el vocabulario de borrador de 64K con preservación de Hangul aceleran la generación en coreano.
- Generación estructurada: uso con gramáticas JSON/GBNF para salidas de API controladas.
- Investigación sobre cuantización sin calibración: referencia práctica de una receta FITQ-128 cero-imatrix con mezcla de formatos por capa.
- Evaluación de motores alternativos: comparativa de CUDAXceed frente a backends estándar en hardware Volta con arquitecturas MoE.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card cita métricas internas de fidelidad de cuantización (SQNR 13,05 / 15,88 dB) y de fuga de idioma (1,9206 % → 0,0219 %, 0/15 en komix15), pero no tablas de MMLU, HumanEval, GSM8K u otros benchmarks estándar.

## Requisitos de hardware
- VRAM estimada: 15,15 GB para el núcleo GPU más 11,52 GB de shard PLE en RAM compartida, según la model card.
- GPU objetivo declarada: Volta (V100, Titan V), vía VoltaXceed.
- Bifurcaciones compatibles: CUDAXceed para todas las NVIDIA (sm_61 a sm_121a), AmpereXceed (A100, CMP 170HX, RTX 30), TuringXceed (Quadro RTX 6000/8000, 2080 Ti, T4), HopperXceed (H100/H200/GH200), AdaXceed (RTX 40, L40S), BlackwellXceed (B200, B300, RTX PRO 6000, RTX 50, DGX Spark).
- Opciones de despliegue: motores CUDAXceed y forks del autor; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Motor | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw | 56,38 B totales (A3B) | no disponible | Apache 2.0 | CUDAXceed / VoltaXceed | Hugging Face |
| Qwen/Qwen4-35B-A3B | no disponible en la información | no disponible | no disponible | Backends estándar | Hugging Face |
| Qwen4-35B-A3B-KO-DMTP-v3 (drafter auxiliar) | 770 MiB | no disponible | no disponible | CUDAXceed | Hugging Face |

## Limitaciones y advertencias
- La model card advierte que el formato FITQ-128 está pensado para los motores CUDAXceed y sus forks; la compatibilidad con backends habituales (llama.cpp, vLLM, Ollama) no está confirmada.
- Requiere un shard en RAM compartida para los expertos PLE; la VRAM efectiva depende del sistema anfitrión.
- El LoRA coreano puede alterar el comportamiento con otros idiomas; se recomienda `--lang-guard auto`.
- No hay benchmarks públicos comparables que respalden el rendimiento frente a la versión sin cuantizar.
- El repo tiene pocos likes y una única versión la cuantización; conviene verificar integridad al descargar.
- Riesgos habituales de alucinación en modelos cuantizados a baja precisión (2,8 bpw), no medidos en la información disponible.
- Licencia Apache 2.0 del modelo base; el LoRA y la receta FITQ provienen del autor y se distribuyen en el mismo repo, pero conviene revisar los términos del motor VoltaXceed.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter auxiliar: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Motor CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- fitq-Volta (cuantizador): https://github.com/wjsghk7664/fitq-Volta
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- X (@CudaXceed): https://x.com/CudaXceed
