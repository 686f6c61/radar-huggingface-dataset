# karwin7664/VX-P6-Uncensored-T6-Q6K-Q80

## Resumen

VX-P6-Uncensored-T6-Q6K-Q80 es una cuantización GGUF de alta precisión (clase Q6/Q7, 7,21 bpw sin PLE) del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored, una variante sin censura del Qwen/Qwen3.8-Flash-Next de Alibaba. Lo publica el usuario karwin7664 dentro de su familia de modelos VoltaXceed, orientada a maximizar el rendimiento de inferencia en GPU NVIDIA Volta (V100) y arquitecturas posteriores mediante un ecosistema de motores de inferencia propios (CUDAXceed y sus forks por arquitectura).

El modelo es de arquitectura MoE (Mezcla de Expertos) con 176.943.899.520 parámetros totales según los metadatos del Hub, y se distribuye en siete shards GGUF que suman 144,9 GB en el repositorio. El autor indica que está construido con tipos GGUF estándar (gate/up en Q6_K, down en Q8_0 y matrices 2D en BF16) e incluye un draft de decodificación especulativa de una capa, mtp.vxd (1,89 GB). La cuantización está pensada para ejecutarse con descarga de pesos a RAM (64–96 GB de offload) sobre configuraciones de 128 GB de VRAM.

Su relevancia actual radica en ofrecer una alternativa reproducida y de código abierto para servir modelos MoE de gran tamaño en hardware de gama alta no Blackwell, con soporte nativo en llama.cpp y en los forks VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed. La licencia heredada (qwen-community-1.0) impone restricciones que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos), formato GGUF estándar |
| Parametros totales | 176.943.899.520 (~177 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor reporta pruebas de prefill a 4K, 16K y 32K) |
| Tipos de cuantizacion | Q6_K (gate/up), Q8_0 (down), BF16 para matrices 2D F32, IQ4_NL para PLE en RAM; 7,21 bpw sin PLE |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (7 shards, 144,9 GB total; 114,18 GB en GPU + 28,80 GB en RAM) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de la familia Qwen (identificada como qwen4exp en los tags del repositorio), heredada de Qwen/Qwen3.8-Flash-Next y posteriormente destilada sin censura por orcarouter y cuantizada por mradermacher antes de la cuantización final de karwin7664. El autor no publica detalles sobre la composición del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La innovación técnica destacable de esta ficha es la cuantización: se usan tipos GGUF estándar (Q6_K, Q8_0) en lugar de formatos experimentales, lo que permite ejecutar el modelo en llama.cpp y en los motores del ecosistema Xceed sin recompilar kernels. Adicionalmente, el paquete incluye un draft de decodificación especulativa de una capa (mtp.vxd, 1,89 GB, fingerprint 5a393b88a1ee86be) que puede acoplarse al motor VoltaXceed para acelerar la decodificación. El soporte en VoltaXceed (>= v0.1.4) incluye un kernel AVX2 de Q6_K con offload reportado de 11,96× y prefill T64 para Q6_K/Q8_0.

## Capacidades

- Generación de texto en inglés, coreano y chino.
- Razonamiento de múltiples pasos y conversación multi-turno (pipeline tag: conversational).
- Compatible con endpoints de inferencia (tag: endpoints_compatible).
- Modo "uncensored": el autor indica que el modelo ha sido destilado para reducir negativas de seguridad, lo que amplía el rango de respuestas pero elimina parte de las salvaguardas del modelo original.
- Soporte de decodificación especulativa mediante el draft mtp.vxd incluido.
- Soporte de tool calling / function calling: no disponible (no se menciona en la información proporcionada).
- Capacidades de visión o audio: no disponible (los tags y la model card no las describen).

## Casos de uso

- Investigación sobre modelos sin censura: el modelo permite estudiar el efecto de quitar salvaguardas de seguridad en un MoE de ~177 B parámetros, manteniendo una cuantización de alta fidelidad que reduce el ruido de cuantización en los experimentos.
- Servicio de chat multilingüe en inglés, coreano y chino: adecuado para aplicaciones donde los tres idiomas convivan, con un motor como VoltaXceed o llama.cpp y offload a RAM para acomodar los 144,9 GB.
- Evaluación de decodificación especulativa en producción: el draft mtp.vxd integrado permite medir ganancias reales de tok/s en configuraciones multi-GPU con V100, tal como el autor documenta (95,02 tok/s con 4× V100 frente a 87,28 tok/s con 6× V100).
- Despliegue en infraestructura legada (V100, Turing, Ampere) sin GPUs Blackwell: los forks TuringXceed, AmpereXceed y VoltaXceed proporcionan kernels nativos, lo que permite reutilizar clústeres de A100 o V100 para servir un MoE grande.
- Benchmarking comparativo de cuantizaciones: útil para comparar Q6_K/Q8_0 frente a IQ4_NL o Q4_K_M en tareas de generación de texto con prompts largos (prefill a 4K, 16K y 32K).
- Razonamiento y generación de código creativo o de bajo filtro: el carácter uncensored lo hace apropiado para entornos de laboratorio o generación literaria sin restricciones de estilo, siempre dentro de la licencia.

## Benchmarks y rendimiento

El autor publica las siguientes cifras verificadas en V100-SXM2-16GB a 1.053 MHz, con 12 prompts de 512 tokens, KV en f16 y relax 0,30:

| Hardware y modo | Decode (+ mtp.vxd) | Prefill S4 4K / 16K / 32K |
|---|---:|---:|
| 4× V100-16GB NVLink (64 GB RAM offload, PP-4) | 95,02 tok/s (64,53 s) | no disponible |
| 6× V100-16GB (96 GB, 2 PIX x8 + 4 NV2 RAM offload, PP-6) | 87,28 tok/s (70,25 s) | 273,6 / 560,0 / 659,9 tok/s (49,7 s) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM recomendada para inferencia: 128 GB según el autor (114,18 GB de shards GPU + 28,80 GB de PLE residiendo en RAM, con 64–96 GB de offload adicional).
- GPUs recombinadas: configuraciones multi-GPU con V100-16GB (4× o 6× en NVLink), A100, H100/H200 y tarjetas Blackwell (B200, RTX PRO 6000, RTX 50).
- Cabe en consumer GPU: no en su configuración completa; el autor publica versiones compactas de la misma familia para 48 GB (2,96 bpw) y 64 GB (3,55 bpw) de VRAM, pero esta ficha (Q6K-Q80) está pensada para 128 GB VRAM.
- Motores de despliegue: VoltaXceed (>= v0.1.4) y forks CUDAXceed por arquitectura; también llama.cpp estándar mediante GGUF.
- Latencia y throughput: 95,02 tok/s de decodificación con 4× V100 y 87,28 tok/s con 6× V100; prefill de hasta 659,9 tok/s a 32K con 6× V100, medido con el draft mtp.vxd activo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---:|---|---|
| VX-P6-Uncensored-T6-Q6K-Q80 | ~177 B MoE | no disponible | qwen-community-1.0 | GGUF Q6_K/Q8_0 | Cuantización sin censura, orientada a Volta y posteriores |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | qwen-community-1.0 | safetensors original | Modelo de referencia con salvaguardas |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible | safetensors | Versión sin censura previa a la cuantización |
| karwin7664/VX-P6-NL3-XXS (familia) | no disponible | no disponible | qwen-community-1.0 | GGUF 2,96 bpw | Variante compacta para 48 GB VRAM |
| karwin7664/VX-P6-NL3-CNY256 (familia) | no disponible | no disponible | qwen-community-1.0 | GGUF 3,55 bpw | Variante flagship para 64 GB VRAM |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Limitaciones y advertencias

- Sesgos: al ser una versión "uncensored" derivada de un modelo Qwen, puede reproducir sesgos de género, culturales o ideológicos sin la capa de filtrado habitual; no se han documentado evaluaciones de sesgo.
- Alucinación: el autor no publica métricas de fidelidad factual; en un modelo de ~177 B parámetros el riesgo de alucinación en dominios especializados es relevante y debe mitigarse con verificación externa.
- Idiomas: solo se declaran en, ko y zh; no se ha evaluado su rendimiento en castellano.
- Licencia: qwen-community-1.0 impone condiciones específicas (el autor enlaza a LICENSE en el repo); conviene revisar restricciones de uso comercial y políticas de redistribución antes de producción.
- Requisitos de hardware: no cabe en GPUs de consumo; requiere 128 GB de VRAM o configuraciones multi-GPU con offload a RAM (64–96 GB), lo que complica el despliegue en entornos modestos.
- Rendimiento medido solo en V100: las cifras de tok/s publicadas no incluyen latencias en A100, H100 o Blackwell; habrá que validarlas por cuenta propia.
- Dependencia del ecosistema Xceed: aunque es GGUF estándar y funciona en llama.cpp, el aprovechamiento de mtp.vxd y los kernels AVX2 Q6_K requiere los motores VoltaXceed u otros forks de CUDAXceed.
- El tag "speculative-decoding" y el draft mtp.vxd están pensados para VoltaXceed; su uso en otros motores puede no ser compatible.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-T6-Q6K-Q80
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta X del autor del ecosistema: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Variante compacta base: https://huggingface.co/karwin7664/VX-P6-NL3-XXS
- Variante compacta sin censura: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Versión sin censura previa: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
