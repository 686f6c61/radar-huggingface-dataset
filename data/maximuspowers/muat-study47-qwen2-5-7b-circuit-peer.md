# maximuspowers/muat-study47-qwen2.5-7b-circuit-peer

## Resumen

`muat-study47-qwen2.5-7b-circuit-peer` es un checkpoint experimental publicado por el usuario `maximuspowers` en Hugging Face, derivado de la familia Qwen2.5-7B y asociado al estudio 47 ("Track C") del repositorio `maximus-powers/muat`. El nombre y la model card indican que se trata de una variante con arquitectura de tipo "product-key PEER circuit-of-experts", es decir, una modificación de la arquitectura base de Qwen2.5 orientada a sustituir o complementar las capas feed-forward densas por un mecanismo de expertos direccionables mediante claves de producto (product-key memory / PEER).

El checkpoint tiene 12.715.555.328 parámetros según los metadatos del Hub y un tamaño de repositorio de 25,4 GB, lo que es coherente con pesos en precisión completa (fp32 o bf16 con ficheros adicionales de estado de entrenamiento). El tag `qwen2_moe` sugiere que la configuración registrada en el Hub corresponde a la arquitectura MoE de Qwen2, aunque el modelo base declarado en el nombre es Qwen2.5-7B.

La relevancia de este modelo es fundamentalmente de investigación: no es un modelo de producción, no tiene licencia ni idiomas declarados, no cuenta con descargas ni likes, y su model card es mínima (tres líneas y una lista de ficheros archivados). Debe tratarse como un artefacto de experimentación reproducible más que como un modelo listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 MoE (tag `qwen2_moe` en el Hub); variante experimental "product-key PEER circuit-of-experts" según la model card |
| Parametros totales | 12.715.555.328 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en `safetensors`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 25,4 GB (13 ficheros archivados, 23,70 GiB según la model card) |
| Fecha de creacion | 2026-12-19 |
| Ultima actualizacion | 2026-12-19 |

## Arquitectura y entrenamiento

La model card describe el checkpoint como "Study 47 Qwen2.5-7B Track C product-key PEER circuit-of-experts checkpoint". Esto indica que parte de Qwen2.5-7B y aplica una modificación de arquitectura basada en PEER (Parameter Efficient Expert Retrieval), un esquema de mezcla de expertos donde los expertos se seleccionan mediante claves de producto (product keys) en lugar de un router convencional de top-k. El tag `qwen2_moe` en el Hub confirma que la configuración registrada es de tipo MoE de Qwen2.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo fases de RLHF, DPO o SFT, ni sobre innovaciones adicionales como decodificación especulativa o atención lineal. El número de parámetros (12,7 mil millones) es superior al de Qwen2.5-7B estándar (7,6 mil millones), lo que es consistente con la adición de tablas de claves de producto y expertos PEER sobre el modelo base, pero no se detalla la distribución entre parámetros del backbone y parámetros de los expertos.

## Capacidades

- Generación de texto autoregresiva, heredada de la arquitectura Qwen2.5-7B subyacente.
- Razonamiento y matemáticas: capacidades esperables del backbone Qwen2.5-7B, aunque no verificadas en este checkpoint.
- Generación de código: esperable por herencia de Qwen2.5, no verificada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Recuperación de expertos mediante claves de producto: capacidad arquitectónica declarada en la model card, sin detalles de comportamiento observado.

## Casos de uso

- Investigación en arquitecturas MoE con enrutamiento por claves de producto: el checkpoint sirve para reproducir el estudio 47 ("Track C") del repositorio `maximus-powers/muat` y comparar el comportamiento de PEER frente a routers top-k convencionales en un backbone Qwen2.5-7B.
- Análisis de escalado de parámetros en MoE: con 12,7 mil millones de parámetros totales frente a los 7,6 mil millones de Qwen2.5-7B, permite estudiar el coste paramétrico de añadir tablas de claves y expertos PEER.
- Experimentos de interpretabilidad y circuitos de expertos: el nombre "circuit-peer" sugiere que el checkpoint está pensado para analizar qué circuitos de expertos se activan ante distintas entradas, un caso de uso típico de estudios de mecánica interpretativa.
- Reproducibilidad de experimentos académicos: al publicarse con safetensors y un repositorio de código asociado, permite replicar resultados del estudio 47 en entornos de investigación con GPU de gama alta.
- Evaluación comparativa de checkpoints derivados de Qwen2.5: puede usarse como punto de comparación frente al Qwen2.5-7B original en benchmarks internos de razonamiento y código, siempre que se documente que no hay métricas publicadas.
- Base para fine-tuning experimental: al ser un checkpoint de 12,7 mil millones de parámetros en safetensors, es técnicamente adaptable con técnicas como LoRA o QLoRA en GPUs de 80 GB, aunque la falta de licencia explícita impide asumir derechos de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 25,4 GB solo para pesos (12,7 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica se necesitan del orden de 28-32 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: aproximadamente 13-14 GB para pesos, más overhead; viable en GPUs de 24 GB con contexto moderado.
- VRAM estimada en cuantización de 4 bits: aproximadamente 7-8 GB para pesos; viable en GPUs consumer de 12-16 GB, aunque no se distribuyen pesos cuantizados oficialmente.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 4090 24 GB (esta última solo con cuantización de 8 bits o inferior y contexto reducido).
- Cabe en GPU consumer: sí, en RTX 4090 24 GB con cuantización de 8 bits; en GPUs de 12-16 GB solo con cuantización de 4 bits, que habría que generar el usuario.
- Opciones de despliegue: vLLM y TGI para servir en fp16/bf16 en GPUs de 40-80 GB; llama.cpp u Ollama requerirían convertir los safetensors a GGUF, paso no documentado por el autor. La arquitectura MoE con enrutamiento PEER puede no estar soportada por los kernels estándar de vLLM, por lo que el despliegue podría requerir código específico del repositorio `muat`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `maximuspowers/muat-study47-qwen2.5-7b-circuit-peer` | 12,7 mil millones | no disponible | no disponible | Hugging Face, 0 descargas | Checkpoint experimental PEER sobre Qwen2.5-7B |
| Qwen2.5-7B (Alibaba) | 7,6 mil millones | 128K tokens (versión estándar) | Apache 2.0 (Qwen2.5-7B) | Hugging Face, ampliamente usado | Modelo base del que deriva; benchmarks públicos |
| Qwen2-7B (Alibaba) | 7,6 mil millones | 32K tokens | Apache 2.0 | Hugging Face | Predecesor de Qwen2.5; arquitectura Qwen2 |
| Qwen1.5-MoE-A2.7B | 14,3 mil millones (2,7 mil millones activos) | 32K tokens | Apache 2.0 | Hugging Face | MoE de referencia de la familia Qwen; router top-k convencional |

La comparación con Qwen2.5-7B y Qwen1.5-MoE-A2.7B es la más directa por familia y por uso de MoE, pero no hay datos de rendimiento del checkpoint experimental que permitan afirmar superioridad o degradación frente a ellos.

## Limitaciones y advertencias

- Ausencia de licencia: el campo de licencia está vacío en el Hub; no se puede asumir uso comercial ni redistribución sin contactar al autor.
- Ausencia de idiomas declarados: no hay garantía de comportamiento multilingüe verificado.
- Model card mínima: solo tres líneas y una lista de ficheros; no hay detalles de entrenamiento, datos, hiperparámetros ni evaluación.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa del checkpoint.
- Riesgo de alucinación: no evaluado; al ser un checkpoint experimental sin benchmarks, el riesgo es desconocido y potencialmente superior al de Qwen2.5-7B oficial.
- Compatibilidad de despliegue incierta: la arquitectura PEER con claves de producto puede no estar soportada por vLLM, TGI, llama.cpp u Ollama sin adaptaciones; el autor no documenta el procedimiento de conversión a GGUF.
- Tamaño de repositorio de 25,4 GB con 13 ficheros archivados: es posible que incluya estados de optimizador o checkpoints intermedios, lo que complica el despliegue directo.
- Fecha de creación en 2026-12-19: el checkpoint es muy reciente respecto a la información disponible, por lo que no existe historial de uso ni incidencias reportadas.
- Sin datos de contexto: se desconoce si mantiene los 128K tokens de Qwen2.5-7B o si la modificación PEER reduce la ventana efectiva.

## Enlaces

- Hugging Face: https://huggingface.co/maximuspowers/muat-study47-qwen2.5-7b-circuit-peer
- Repositorio del autor: https://github.com/maximus-powers/muat
