# karwin7664/AX-Llama-3.3-70B-Instruct-FITQ

## Resumen
AX-Llama-3.3-70B-Instruct-FITQ es una conversión cuantizada en formato GGUF del modelo denso Llama-3.3-70B-Instruct de Meta, publicada por el usuario karwin7664 y orientada a su motor de inferencia propio, AmpereXceed-Dense (librería `amperexceed-dense`). Se distribuye con dos variantes de cuantización FITQ (T3 y T3P5/T4) del modelo de 70.000 millones de parámetros, más un draft companion de Llama-3.2-1B-Instruct cuantizado para decodificación especulativa.

El interés práctico del repositorio radica en que empaqueta pesos ya cuantizados y verificados con sumas SHA256 para ejecutarse a través del ecosistema CUDAXceed (forks por arquitectura de GPU: Ampere, Volta, Turing, Ada, Hopper y Blackwell), en lugar de requerir que el usuario ejecute el pipeline de conversión. No añade datos nuevos de entrenamiento: hereda íntegramente las capacidades y limitaciones del modelo base.

La model card no aporta detalle sobre arquitectura interna, tokenizador, idiomas soportados ni longitud de contexto más allá de lo intrínseco a la familia Llama 3.3. El tamaño total del repositorio es de 62,1 GB y el modelo base declarado es `unsloth/Llama-3.3-70B-Instruct`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Llama-3.3-70B-Instruct; sin detalles adicionales en la model card) |
| Parametros totales | 70B (según el nombre del modelo base; alcance declarado como no verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (no se especifica en la model card) |
| Tipos de cuantizacion | FITQ: variante `fitq_t3` (FFN T3, atención T3P5, cabeza T4) y variante `fitq_t3p5_t4` (FFN T3P5, atención y cabeza T4) |
| Idiomas soportados | No disponible (la verificación de integridad menciona generación coherente en inglés y coreano) |
| Licencia | llama3.3 (Llama 3.3 Community License) |
| Formato de pesos | GGUF |

Detalle de ficheros incluidos en el repositorio:

| Fichero | Formato / precision | Tamano | GPU recomendada (segun la model card) |
|---|---|---:|---|
| `llama3_3_70b_instruct_fitq_t3.gguf` | FITQ_T3 FFN + FITQ_T3P5 Attn + FITQ_T4 Head | 26,63 GiB | 1× 32 GB en VRAM completa o RTX 3090 24 GB en modo híbrido 3-Way |
| `llama3_3_70b_instruct_fitq_t3p5_t4.gguf` | FITQ_T3P5 FFN + FITQ_T4 Attn/Head | 30,61 GiB | A6000 48 GB o A100 80 GB en VRAM completa con companion |
| `llama3_2_1b_instruct_fitq_t4.gguf` | Llama-3.2-1B-Instruct companion, FITQ_T4 | 615 MiB | Borrador (drafter) incluido para decodificación especulativa |

## Arquitectura y entrenamiento
La model card describe este repositorio como una conversión directa de `unsloth/Llama-3.3-70B-Instruct` a pesos GGUF nativos de AmpereXceed-Dense (`axd`), mediante un esquema de cuantización denominado FITQ (referenciado también como "FITQ 1.0 / FITQ-128 trellis quantizer & verifier" en el repositorio de herramientas `fitq-Volta`). La cuantización aplica precisi­ones distintas por bloque funcional: el feed-forward (FFN) usa T3 o T3P5, la atención T3P5 o T4 y la cabeza de salida T4, lo que explica las diferentes huellas de 26,63 GiB y 30,61 GiB.

No hay datos publicados en la información disponible sobre tokens de entrenamiento, composición del dataset, etapas de RLHF/DPO ni innovaciones de atención; esas características pertenecen al modelo upstream y no se detallan aquí. La única innovación específica documentada es el emparejamiento con un borrador Llama-3.2-1B-Instruct cuantizado para decodificación especulativa con verificación sin pérdida (lossless), lo que puede reducir las decodificaciones del modelo 70B por token generado. Todos los artefactos incluyen sumas de verificación en `SHA256SUMS.txt` y la model card afirma una verificación de extremo a extremo en GPU física.

## Capacidades
- Generación de texto autoregresiva en inglés y coreano (idiomas verificados en el proceso de integridad documentado; el resto de idiomas de Llama 3.3 no se detalla).
- Razonamiento, generación de código y matemáticas heredados de Llama-3.3-70B-Instruct (la model card no incluye evaluación específica).
- Decodificación especulativa mediante el borrador Llama-3.2-1B-Instruct incluido.
- Ejecución nativa o portátil en CUDA sobre arquitecturas NVIDIA de Volta a Blackwell según el fork de CUDAXceed elegido (`sm_61..sm_121a` en el hub unificado).
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling, modo thinking o capacidades multimodales: no documentado en la información disponible para esta conversión.

## Casos de uso
- Despliegue en infraestructura Ampere o Volta existente: el repositorio ofrece ejecución nativa en `sm_80/86` (A100, RTX 30) y `sm_70` (V100) sin portar pesos, útil para centros con parques GPU heterogéneos.
- Inferencia local en una RTX 3090 de 24 GB: la variante `fitq_t3` de 26,63 GiB admite el modo "3-Way Hybrid" descrito por el autor, que permite repartir el modelo entre VRAM y memoria del sistema.
- Servicio de baja latencia en A100 80 GB o A6000 48 GB: la variante `fitq_t3p5_t4` (30,61 GiB) junto con el borrador de 1B permite decodificación especulativa en VRAM completa.
- Evaluación de cuantización: los dos niveles FITQ permiten comparar calidad frente a tamaño en un mismo despliegue, con sumas SHA256 para garantizar la reproducibilidad de los artefactos.
- Generación de código asistida en pipelines internos: el modelo hereda las capacidades de código de Llama-3.3-70B-Instruct, siempre que se ejecute con el runtime CUDAXceed o una conversión compatible.
- Prototipado de agentes y asistentes conversacionales en entornos con GPUs NVIDIA de generación Volta a Hopper, aprovechando la matriz de forks por arquitectura.
- Investigación sobre decodificación especulativa: el par 70B + drafter de 1B con verificación lossless sirve como banco de pruebas para medir ganancias de throughput.

## Benchmarks y rendimiento
La model card menciona "Verified Real-Silicon Benchmarks (Standard" que no están presentes en la información proporcionada. No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco se incluyen cifras verificables de latencia o throughput.

## Requisitos de hardware
- VRAM para la variante `fitq_t3`: 26,63 GiB de pesos; cabe en GPU de 32 GB en VRAM completa y en RTX 3090 (24 GB) solo con el modo híbrido 3-Way descrito por el autor.
- VRAM para la variante `fitq_t3p5_t4`: 30,61 GiB de pesos; el autor recomienda A6000 (48 GB) o A100 (80 GB) en VRAM completa con el companion.
- Borrador especulativo: 615 MiB adicionales (`llama3_2_1b_instruct_fitq_t4.gguf`).
- GPUs soportadas por el ecosistema: Volta (`sm_70`: V100, Titan V), Turing (`sm_75`: T4, 2080 Ti, Quadro RTX), Ampere (`sm_80/86`: A100, RTX 30, CMP 170HX), Ada (`sm_89`: RTX 40, L40S), Hopper (`sm_90a`: H100, H200, GH200) y Blackwell (`sm_100a/103a/120a/121a`: B200, RTX 50, DGX Spark).
- Opciones de despliegue: los motores CUDAXceed y sus forks (AmpereXceed-Dense, VoltaXceed-Dense, TuringXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense) son el objetivo principal; la model card no confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI, por lo que su uso en esos runtimes es no disponible.
- Latencia y throughput: no disponibles en la información proporcionada.
- Computación en la nube: se ofrecen enlaces de plantilla para Vast.ai y RunPod.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Notas de disponibilidad |
|---|---|---|---|---|---|
| AX-Llama-3.3-70B-Instruct-FITQ | 70B (denso) | No disponible | GGUF (FITQ T3/T3P5/T4 + drafter 1B) | Llama 3.3 Community License | Hugging Face, carrera CUDAXceed, 2.513 descargas |
| unsloth/Llama-3.3-70B-Instruct | 70B (denso) | No disponible en esta ficha | Safetensors / GGUF Unsloth (no detallado aquí) | Llama 3.3 Community License | Modelo base declarado de esta conversión |
| Meta-Llama-3.3-70B-Instruct | 70B (denso) | No disponible en esta ficha | Safetensors originales | Llama 3.3 Community License | Referencia upstream; esta conversión deriva de la variante de Unsloth |

No se dispone de datos de rendimiento de ninguna de las alternativas en la información proporcionada, por lo que la comparativa cuantitativa de calidad queda como no disponible.

## Limitaciones y advertencias
- No hay evaluación publicada de degradación de calidad tras la cuantización FITQ: el impacto sobre MMLU, código o matemáticas es no disponible.
- La información sobre idiomas es mínima: solo se documenta verificación de generación coherente en inglés y coreano; el soporte real para otros idiomas no está confirmado.
- La longitud de contexto no figura en la model card y debe verificarse en el modelo base o en el runtime.
- La cuantización con precisiones distintas por bloque (T3/T3P5/T4) puede introducir errores acumulados difíciles de diagnosticar; conviene validar en el caso de uso concreto.
- La ejecución está atada al ecosistema CUDAXceed y sus forks; no se confirma soporte en runtimes habituales como llama.cpp, vLLM u Ollama.
- Licencia llama3.3: se aplica la Llama 3.3 Community License con su política de uso aceptable y sus umbrales de usuarios mensuales; revisar antes de uso comercial.
- Los parámetros no están verificados según la propia ficha de Hugging Face ("Alcance del recuento de parámetros sin verificar").
- El repositorio tiene 0 likes y documentación fuertemente promocional (enlaces de afiliado a Vast.ai y RunPod), lo que no garantiza calidad ni soporte mantenido.
- Riesgo de alucinación inherente a Llama-3.3-70B-Instruct: no se documenta ningún ajuste adicional para mitigarlo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/AX-Llama-3.3-70B-Instruct-FITQ
- Modelo base: https://huggingface.co/unsloth/Llama-3.3-70B-Instruct
- Drafter companion: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
- Simulador y configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla de despliegue en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- X (CudaXceed): https://x.com/CudaXceed
