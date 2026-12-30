# Beer-Gut-Boomer/Qwen3.6-35B-A3B-Pascal-sm61-GGUF

## Resumen

Qwen3.6-35B-A3B-Pascal-sm61-GGUF es una recuantización comunitaria en formato GGUF v3 del modelo base Qwen/Qwen3.6-35B-A3B, publicada por el usuario Beer-Gut-Boomer (Pascal Factory). El objetivo no es mejorar el modelo original, sino adaptarlo para que sea ejecutable en GPU NVIDIA de arquitectura Pascal (compute capability 6.1), incluyendo tarjetas como la GTX 1080 Ti o la Tesla P40, que carecen de soporte nativo de BF16/F16 y de instrucciones tensor core modernas.

El repositorio ofrece dos variantes cuantizadas: una Q4_K_M de 20,58 GiB y una Q8_0 de 35,21 GiB, ambas con todos los tensores en disco en formatos compatibles con sm_61 (Q4_K, Q4_1, Q6_K, Q8_0 y F32 para normas/routers), sin rastros de BF16, F16, IQ*, Q3_K, Q5_K ni F64. El modelo base tiene 35.505.251.456 parámetros (35,5B) y una arquitectura MoE identificada en los metadatos GGUF como `qwen35moe`.

La relevancia de esta publicación radica en que permite a la comunidad con hardware Pascal ejecutar un modelo MoE de 35B mediante DP4A e imatrix, aunque el propio autor advierte de que se trata de un lanzamiento de pruebas comunitarias sin suite de benchmarks completa (N=200) ejecutada sobre estos pesos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (identificador GGUF: `qwen35moe`) |
| Parametros totales | 35.505.251.456 (35,5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (20,58 GiB) y Q8_0 (35,21 GiB); tensores internos en Q4_K, Q4_1, Q6_K, Q8_0 y F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (753 tensores por fichero) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3.6-35B-A3B, un modelo de mezcla de expertos (MoE) con 35,5B parámetros totales cuya arquitectura queda identificada en los metadatos GGUF como `qwen35moe`. El número de parámetros activos por token, la composición exacta de expertos, la longitud de contexto nativa y los detalles del entrenamiento original no se detallan en la información disponible y pertenecen a la model card del modelo base, no a esta recuantización. La nomenclatura "A3B" del identificador sugiere del orden de 3B parámetros activos, pero es una inferencia del nombre y no un dato confirmado en el material proporcionado.

El valor diferencial de este repositorio está en el pipeline de optimización aplicado por el autor, clasificado como Tier-3 ("FP64 I-Matrix + QDoRA -> Pascal Requant"). Este pipeline consiste en calibrar una I-Matrix en precisión FP64 sobre los pesos de alta precisión, aplicar ajuste con adaptadores QDoRA (250 pasos de entrenamiento), fusionar el adaptador en FP64 mediante CUDA FP64 merge, y después realizar una recuantización de una sola pasada a formatos lineales sm_61. El resultado son ficheros que evitan por completo formatos no ejecutables eficientemente en Pascal (BF16, F16, IQ*, Q3_K, Q5_K) y que mantienen los routers, normas y capas SSM en F32. La auditoría `pf-foundry` reporta `issues=0` y 753 tensores por fichero.

## Capacidades

- Generación de texto conversacional (el repositorio está etiquetado como `conversational`).
- Ejecución en GPU NVIDIA Pascal (sm_61) mediante instrucciones DP4A para operaciones INT8.
- Compatibilidad con `endpoints_compatible` según las etiquetas del Hub.
- El resto de capacidades concretas (razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües) dependen del modelo base Qwen/Qwen3.6-35B-A3B y no se detallan en la información proporcionada para esta cuantización.

## Casos de uso

- Ejecución local en GPU Pascal para pruebas de modelos MoE de 35B: usuarios con GTX 1080 Ti, Tesla P40 u otras tarjetas sm_61 pueden cargar la variante Q4_K_M (20,58 GiB) sin necesidad de herramientas de cuantización adicionales, ya que todos los tensores son compatibles con la arquitectura.
- Validación comunitaria de cuantizaciones: el autor publica explícitamente estos pesos para que testers con Pascal ejecuten GSM8K, ARC-C, MMLU-Pro y HumanEval y compartan resultados, siendo útil como banco de pruebas para pipelines de recuantización.
- Servicios de inferencia autoalojados en hardware antiguo: el formato GGUF es consumible por llama.cpp, Ollama y motores compatibles, lo que permite desplegar el modelo en infraestructura de servidor con GPUs legacy.
- Integración en flujos donde BF16/F16 no están soportados: entornos con drivers o toolchains antiguos que fallan al cargar modelos en BF16 pueden usar estos ficheros directamente en F32/Q*_K.
- Experimentación con adaptadores QDoRA: los artefactos Tier-3 demuestran un flujo reproducible de ajuste, fusión FP64 y recuantización que otros desarrolladores pueden replicar para modelos MoE.
- Evaluación comparativa de metaheurísticas de cuantización: la disponibilidad simultánea de Q4_K_M y Q8_0 permite medir el impacto de la precisión en calidad y velocidad sobre el mismo pipeline Tier-3.
- Reproducción de entornos de investigación con hardware limitado: la cuantización permite someter modelos de 35B a pruebas de razonamiento en entornos académicos que no disponen de A100/H100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El propio autor indica explícitamente que no se ha ejecutado la suite completa N=200 sobre estos pesos y solicita a la comunidad de testers de Pascal que ejecuten y compartan resultados de GSM8K, ARC-C, MMLU-Pro y HumanEval en paralelo.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: aproximadamente 20,58 GiB de pesos más overhead de contexto y buffers, lo que exige al menos 24 GB de VRAM operativos.
- VRAM estimada para Q8_0: aproximadamente 35,21 GiB de pesos más overhead, lo que exige al menos 40-48 GB de VRAM.
- GPU recomendadas: tarjetas Pascal con 24 GB o más, como Tesla P40 (24 GB) o GTX 1080 Ti (11 GB, no suficiente para Q4_K_M completo salvo offload parcial a CPU). Para Q8_0, tarjetas de 48 GB como Tesla P40 doble o equivalentes.
- Opciones de despliegue: llama.cpp, Ollama y motores GGUF compatibles con llama.cpp; no se menciona compatibilidad con vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles; el uso de DP4A y formatos sm_61 sugiere mayor compatibilidad que rendimiento absoluto frente a arquitecturas Ampere o Ada.
- Verificación de integridad: el repositorio incluye `SHA256SUMS.txt` para comprobar los ficheros antes del despliegue.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Pascal-sm61-GGUF | 35,5B | no disponible | Apache 2.0 | GGUF | Repositorio comunitario HF |
| Qwen/Qwen3.6-35B-A3B (modelo base) | 35,5B | no disponible | Apache 2.0 | Safetensors (según convención Qwen) | Modelo oficial Qwen |
| Otras cuantizaciones GGUF del mismo modelo base | 35,5B | no disponible | Apache 2.0 | GGUF | No disponible en la información proporcionada |

La comparativa con alternativas de la misma categoría es limitada porque la información proporcionada no incluye otros repositorios GGUF del mismo modelo base ni modelos MoE equivalentes de otros proveedores con datos verificables. El modelo base Qwen/Qwen3.6-35B-A3B es el único comparador con información confirmada, y la diferencia clave de la cuantización Pascal es la eliminación de formatos incompatibles con sm_61.

## Limitaciones y advertencias

- Lanzamiento de pruebas comunitarias: el autor advierte que estos pesos son pre-N=200 y no han pasado una suite de benchmarks completa, por lo que la calidad de la cuantización no está verificada exhaustivamente.
- Riesgo de alucinación y sesgos: no se han documentado sesgos ni tasas de alucinación para esta cuantización; hereda los que tenga el modelo base Qwen/Qwen3.6-35B-A3B.
- Restricciones de licencia: Apache 2.0 permite uso comercial y derivados siempre que se respeten las condiciones de la licencia (atribución y aviso de cambios). El pipeline Tier-3 incluye adaptadores QDoRA entrenados por el autor, cuyos datos de entrenamiento no se detallan.
- Contexto limitado: la longitud de contexto no está especificada en la información disponible y debe consultarse en la model card del modelo base.
- Hardware objetivo muy concreto: la recuantización está optimizada para sm_61; en arquitecturas modernas (Ampere, Ada, Hopper) puede rendir por debajo de cuantizaciones estándar con IQ* o K-quants más agresivas.
- Tamaño de repositorio elevado: 59,9 GB en total, lo que implica requisitos significativos de almacenamiento y descarga.
- Cero descargas y cero likes en el momento de la consulta: modelo sin adopción comunitaria verificada todavía.
- Ausencia de pipeline declarado en el Hub (`Pipeline: no disponible`), lo que puede afectar a la integración automática con herramientas de inferencia.
- Idiomas no declarados: no hay confirmación de las lenguas soportadas para esta cuantización.
- No se recomienda su uso en producción sin validación previa de calidad y comportamiento en la tarea concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3.6-35B-A3B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Colección Pascal Factory: https://huggingface.co/Beer-Gut-Boomer/pascal-sm-61-tuned-llm-and-engine-suite-6b201cb3437f5c528d392120
- Guía visual de arquitectura sm_61: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
