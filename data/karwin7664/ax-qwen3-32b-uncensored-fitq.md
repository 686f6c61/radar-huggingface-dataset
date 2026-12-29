# karwin7664/AX-Qwen3-32B-Uncensored-FITQ

## Resumen

AX-Qwen3-32B-Uncensored-FITQ es una conversión cuantizada nativa en formato GGUF del modelo roslein/Qwen3-32B-abliterated, una variante "abliterated" (con las direcciones de rechazo eliminadas) del Qwen3-32B denso de Alibaba. Lo publica el usuario karwin7664 en el ecosistema de motores de inferencia Xceed (CUDAXceed / AmpereXceed-Dense), no como pesos entrenados desde cero sino como artefactos de cuantización verificados para GPUs NVIDIA.

El problema que resuelve es doble: por un lado ofrece una versión sin filtros de seguridad del Qwen3-32B para casos de investigación y evaluación; por otro, redistribuye el modelo en cuantizaciones FITQ (trellis) optimizadas para Tensor Cores de GPU Ampere (A100, CMP 170HX, RTX 30) y compatibles con Volta, Turing, Ada, Hopper y Blackwell, junto con una pareja de borradores para decodificación especulativa (un DFlash de 5 capas con bloque 16 y el Qwen3-0.6B companion).

Es relevante ahora porque el repositorio agrupa pesos, verificaciones SHA256 y borradores especulativos listos para desplegar en un único paquete de 30,3 GB, y porque las cuantizaciones van desde 12,46 GiB (tier bajo, apto para GPU de 12-16 GB) hasta 14,28 GiB (tier alto, para 24 GB o más). Se trata de un modelo de terceros con etiqueta apache-2.0 heredada del Qwen3 original y sin recuento de parámetros verificado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-32B, sin mezcla de expertos); empaquetado y ejecutado con el runtime AmpereXceed-Dense |
| Parametros totales | 32B nominales (según el nombre del modelo y el modelo base Qwen3-32B); recuento verificado no disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | FITQ_T3 (FFN) + FITQ_T3P5 (atención) + FITQ_T4 (cabeza); FITQ_T3P5 (FFN) + FITQ_T4 (atención y cabeza); borradores DFlash y Qwen3-0.6B en FITQ_T4 |
| Idiomas soportados | No disponible en la model card (verificación menciona generación coherente en inglés y coreano; el modelo base es de origen Qwen) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF cuantizado (también `SHA256SUMS.txt` para verificación de integridad) |

## Arquitectura y entrenamiento

Arquitectura de transformer denso décadas de conocimiento: Qwen3-32B es un modelo denso de 32 mil millones de parámetros con atención estándar, convertido aquí a un formato GGUF propio de la librería `amperexceed-dense` y cuantizado mediante el cuantizador trellis FITQ 1.0 / FITQ-128 del proyecto fitq-Volta. Las capas se asignan a distintos niveles de precisión según su sensibilidad: FFN, atención y cabeza de salida llevan tiers independientes (T3, T3P5 y T4), una técnica de cuantización mixta por bloques pensada para aprovechar los Tensor Cores de las GPUs Ampere y series posteriores.

En cuanto al entrenamiento, este repositorio no entrena: parte de roslein/Qwen3-32B-abliterated, que deriva de Qwen3-32B aplicando abliteration (eliminación del vector de dirección de rechazo) para retirar las negativas de seguridad, y convierte esos pesos a GGUF FITQ sin reentrenamiento posterior según la información disponible. Se acompañan dos borradores especulativos para acelerar la decodificación: AICP-Labs/qwen3-32b-dflash-en-zh (5 capas, bloque 16, DFlash) y Qwen/Qwen3-0.6B como companion autoregresivo. No se detallan datos de entrenamiento (tokens, dataset, RLHF/DPO) porque el repositorio no los aporta.

## Capacidades

- Generación de texto en inglés y coreano verificada en hardware real; capacidades multilingües completas no documentadas en la model card.
- Modo uncensored ("abliterated"): responde a peticiones que el Qwen3 original rechazaría, lo que lo hace útil para red-teaming y evaluación de filtros de seguridad.
- Decodificación especulativa nativa con borradores bundled (DFlash de 5 capas con bloque 16 y Qwen3-0.6B), denominada en la model card como "lossless speculative verification".
- Inferencia CUDA optimizada para Tensor Cores mediante los motores Xceed (CUDAXceed, AmpereXceed-Dense y forks por arquitectura).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de tool calling, razonamiento, código o matemáticas: no documentadas en esta ficha; dependen del modelo base Qwen3-32B, pero no se aportan evidencias en el repositorio.
- No se indica soporte de visión, audio ni modo thinking.

## Casos de uso

- Red-teaming y auditoría de filtros de seguridad: el modelo permite generar contenido que los modelos alineados rechazan, útil para probar sistemas de moderación y construir conjuntos de datos adversarios en entornos controlados de investigación.
- Investigación sobre abliteration: sirve para estudiar cómo afecta la eliminación de la dirección de rechazo a la calidad y los sesgos del modelo, comparando respuestas con el Qwen3-32B original.
- Despliegue en GPUs Ampere de gama media: la cuantización T3 (12,46 GiB) permite ejecutar un modelo de 32B en una RTX 3090 o en un A100 con margen para KV cache, con el borrador DFlash para elevar el throughput.
- Servicio de inferencia de alta velocidad: la combinación de FITQ + DFlash está pensada para maximizar tokens por segundo en Tensor Cores, adecuada para APIs de generación donde el coste por token sea crítico.
- Despliegue en hardware legacy: los forks Volta y Turing permiten alojar el modelo en V100 16 GB o T4 con el tier T3, algo útil en clústeres con GPUs anteriores a Ampere.
- Experimentos de decodificación especulativa: los dos borradores incluidos (DFlash y Qwen3-0.6B) permiten comparar estrategias de speculation y medir tasas de aceptación en distintos dominios.
- Generación de datos sintéticos en dominios sin restricciones: útil para fine-tuning posterior de modelos desbloqueados o para benchmarks que requieren respuestas no censuradas.

## Benchmarks y rendimiento

La model card incluye una tabla titulada "Verified Real-Silicon Benchmarks" con la configuración "V100 16GB · FITQ_T3 + DFlash (Full-VRAM E2E verified)" sobre el conjunto "sparkDash EN Code" a temperatura 0, pero los valores de throughput y E[tau] quedan truncados en la información disponible. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información proporcionada.

## Requisitos de hardware

- Inferencia en VRAM: la cuantización T3 (12,46 GiB) cabe en GPU de 12-16 GB según el propio autor, con el borrador DFlash (1,23 GiB) adicional o en modo híbrido; la cuantización T3P5/T4 (14,28 GiB) está recomendada para 24 GB o A100 con Full-VRAM + DFlash.
- GPUs recomendadas: RTX 3060 12 GB (modo híbrido) o 16 GB (VRAM completa) para el tier T3; RTX 3090 24 GB o A100 para el tier T4; soporte declarado para V100/Titan V (Volta), T4/2080 Ti/Quadro RTX (Turing), RTX 40/L40S (Ada), H100/H200/GH200 (Hopper) y B200/RTX 50/DGX Spark (Blackwell).
- Cabe en GPU consumer: sí, en RTX 3060 12 GB (híbrido), RTX 3090/4090 24 GB y GPUs de 16 GB; en 12 GB solo con la variante T3 y posiblemente offloading parcial.
- Opciones de despliegue: motores propios CUDAXceed y sus forks por arquitectura (AmpereXceed-Dense, VoltaXceed-Dense, etc.). No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: datos en tok/s no disponibles (tabla truncada en la información proporcionada); la verificación incluye pruebas de generación coherente y especulación sin pérdida en hardware físico con checksums SHA256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Qwen3-32B-Uncensored-FITQ (este) | 32B denso (no verificado) | No disponible | GGUF FITQ T3/T3P5/T4 | Apache 2.0 | Hugging Face + motores CUDAXceed |
| roslein/Qwen3-32B-abliterated | 32B denso | No disponible | Pesos sin cuantizar (no especificado) | No disponible | Hugging Face |
| Qwen/Qwen3-32B (original) | 32B denso | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (companion incluido) | 0,6B | No disponible | FITQ_T4 (299 MiB) | No disponible | Incluido en este repo |

## Limitaciones y advertencias

- Modelo "abliterated": la eliminación del vector de rechazo reduce la seguridad del alineamiento y puede aumentar la probabilidad de contenido dañino, sesgado o inapropiado; no debe usarse en productos orientados al público sin revisión adicional.
- La cuantización FITQ extrema (tiers T3-T4) puede degradar la calidad respecto a los pesos originales; no hay benchmarks que cuantifiquen esa pérdida.
- Riesgo de alucinación intrínseco a los modelos de 32B; el modelo base Qwen3 puede tener problemas de precisión factual según el dominio.
- Licencia Apache 2.0 heredada de la cadena de modelos base; el autor no documenta si la abliteration cumple con los términos de uso del Qwen3 original, y no se aclaran restricciones adicionales del modelo intermedio.
- Idiomas: solo verificación en inglés y coreano; el comportamiento en castellano no está documentado.
- Contexto máximo no documentado; no se puede planificar despliegues de largo contexto sin datos.
- Ecosistema propietario: el despliegue requiere los motores CUDAXceed y sus forks, con soporte limitado fuera de GPUs NVIDIA.
- Recuento de parámetros sin verificar y pipeline (tarea) sin definir en la ficha de Hugging Face; el repositorio no incluye métricas de evaluación estándar.
- El ocular de la model card contiene texto multilingüe y enlaces a proyectos externos y patrocinio; la procedencia y mantenimiento de los motores no están auditados en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/AX-Qwen3-32B-Uncensored-FITQ
- Modelo base: https://huggingface.co/roslein/Qwen3-32B-abliterated
- Borrador especulativo: https://huggingface.co/AICP-Labs/qwen3-32b-dflash-en-zh
- Companion: https://huggingface.co/Qwen/Qwen3-0.6B
- Motor unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Forks por arquitectura: https://github.com/wjsghk7664/AmpereXceed-Dense, https://github.com/wjsghk7664/VoltaXceed-Dense, https://github.com/wjsghk7664/TuringXceed-Dense, https://github.com/wjsghk7664/AdaXceed-Dense, https://github.com/wjsghk7664/HopperXceed-Dense, https://github.com/wjsghk7664/BlackwellXceed-Dense
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Red social del autor: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
