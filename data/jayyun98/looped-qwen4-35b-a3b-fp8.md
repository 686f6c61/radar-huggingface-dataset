# jayyun98/Looped-Qwen4-35B-A3B-FP8

## Resumen

Looped-Qwen4-35B-A3B-FP8 es un bundle experimental publicado por el usuario jayyun98 sobre el modelo base Qwen/Qwen4-35B-A3B-FP8 de Alibaba Qwen. No es un modelo entrenado desde cero, sino un adaptador (relación "adapter" declarada en la model card) que introduce un esquema de profundidad recurrente ("recurrent-depth") sobre las capas 12 a 27 del transformer original, junto con el lanzador necesario para ejecutarlo en vLLM y SGLang. El paquete incluye los shards FP8 sin modificar del modelo Qwen original y un adaptador denominado "Trained T2" que añade 56 slots de caché, una entrada aprendida y cuatro mixers aprendidos.

La propuesta técnica es un bucle de dos pasadas sobre un subconjunto de capas del modelo MoE, una variante de computación recurrente que busca aumentar la profundidad efectiva sin incrementar el número de parámetros del backbone. El repositorio ocupa 60,2 GB y declara 56.823.261.843 parámetros totales en los safetensors, coherente con un MoE de aproximadamente 35B parámetros activos y una huella mayor en disco por el estado adicional del bucle.

La relevancia de esta ficha es doble: por un lado documenta una técnica de investigación (recurrent-depth sobre MoE) poco habitual en modelos abiertos; por otro, es un ejemplo de publicación experimental con verificación parcial, ya que el propio autor advierte que la carga y generación en CUDA del adaptador "Trained T2" no están verificadas. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que debe tratarse como un artefacto de investigación, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con bucle de profundidad recurrente sobre capas 12-27 |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre indica A3B, aproximadamente 3B activos, sin confirmación numérica en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos del bundle); GGUF disponible en repositorio separado del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (código del lanzador bajo MIT) |
| Formato de pesos | safetensors (FP8), adaptador en safetensors (`code-preview.safetensors`), GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) del que la información disponible no detalla número de expertos, dimensión oculta ni ratio de activación. El adaptador "Trained T2" añade un esquema de dos pasadas ("two-pass schedule") que reejecuta las capas 12 a 27 con 56 slots de caché, una entrada aprendida y cuatro mixers aprendidos. Se trata, por tanto, de una modificación de la ruta de cómputo en inferencia más que de un reentrenamiento del backbone: los shards copiados contienen pesos Qwen sin modificar y, según el autor, cargar solo esos shards o usar las instrucciones genéricas del Hub devuelve el Qwen original sin bucle.

No hay información sobre el dataset de entrenamiento del adaptador, número de tokens, composición de datos ni si se empleó RLHF o DPO. El autor describe el bundle como "experimental NVIDIA" y especifica que las comprobaciones del forward y de los hooks del worker se hicieron sobre fixtures de CPU, mientras que la carga y generación en CUDA del adaptador no están verificadas. La evidencia previa citada es limitada: una versión anterior "Cold T2" en FP8 generó tokens en una RTX PRO 6000 Blackwell, y un intento previo en SGLang sobre GB10 cargó el modelo de 56 slots pero falló en la primera petición. El bundle actual no establece calidad, throughput ni requisito mínimo de memoria en CUDA.

## Capacidades

- Generación de texto: pipeline declarado `text-generation`; el autor indica que el preview está pensado para entrada de texto.
- Razonamiento y profundidad efectiva ampliada: el bucle sobre capas 12-27 busca incrementar la profundidad de cómputo sin añadir parámetros al backbone.
- Herencia de capacidades del base: al conservar los pesos Qwen4-35B-A3B, en teoría hereda las capacidades del modelo original (código, matemáticas, multilingüismo), aunque no se documentan en esta model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas del Hub está vacío.
- Capacidades especiales: modo de pensamiento, visión o audio no documentados. El único rasgo diferencial es el bucle recurrente y su estado de caché adicional.
- Compatibilidad de motores: lanzador específico para vLLM y SGLang con builds fijados por digest; paralelismo tensorial y de pipeline quedan fuera del preview.

## Casos de uso

- Investigación en profundidad recurrente: el modelo sirve como banco de pruebas para estudiar si reejecutar un subconjunto de capas mejora el razonamiento frente al backbone original, comparando salidas con y sin el adaptador cargado.
- Reproducción de experimentos de eficiencia: permite medir el coste real (memoria y latencia) de añadir 16 módulos de capa repetidos y estado de caché adicional sobre un MoE FP8, usando los motores vLLM o SGLang con los digests fijados.
- Validación de pipelines de inferencia: útil para equipos que desarrollan integraciones con vLLM o SGLang y necesitan un caso con hooks de worker personalizados y carga de adaptadores no estándar.
- Estudio de cuantización FP8 en MoE: al incluir el base FP8 oficial más un adaptador, permite analizar cómo interactúa el estado adicional del bucle con la precisión FP8 en distintas GPU.
- Docencia y formación técnica: ejemplo práctico de publicación experimental con verificación parcial, útil para enseñar buenas prácticas de model cards y de reproducibilidad.
- Comparación con la variante MLX y GGUF: el autor enlaza repositorios MLX (verificado en Mac) y GGUF (CPU), lo que permite contrastar el comportamiento del mismo esquema de bucle en distintas plataformas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el bundle no establece calidad, throughput ni requisito mínimo de memoria en CUDA.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra verificada; el autor advierte que las cifras de memoria de la guía de vLLM para Qwen4 no miden el bucle, que añade 16 módulos de capa repetidos y estado de caché adicional.
- Peso en disco: los shards suman 60,17 GB (repositorio de 60,2 GB), por lo que la inferencia en FP8 requiere al menos esa huella más el estado del bucle y el overhead del motor.
- GPU recomendadas: no hay recomendación oficial. La evidencia previa menciona una RTX PRO 6000 Blackwell (generación de tokens con Cold T2) y un GB10 (carga correcta en SGLang, fallo en la primera petición).
- ¿Cabe en GPU de consumo? No confirmado. Por tamaño (60 GB de pesos FP8) no cabría en GPU de consumo de 24 GB sin cuantización adicional; el repo GGUF del mismo autor sería la vía para CPU o VRAM reducida.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai` con digest fijado, Linux AMD64) y SGLang (imagen `lmsysorg/sglang` con digest fijado, Linux ARM64). El lanzador `native/launch_trained.py` arranca el servidor en `127.0.0.1:18412` en modo eager y con una sola GPU visible.
- Latencia y throughput: no disponibles; el autor no aporta mediciones y señala que el preview no las establece.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Looped-Qwen4-35B-A3B-FP8 | 56,8B totales (A3B nominal) | no disponible | Apache 2.0 | Experimental, verificación CUDA pendiente |
| Qwen/Qwen4-35B-A3B-FP8 (base) | ~35B (A3B) | no disponible en la información | Apache 2.0 | Modelo oficial, listo para producción |
| Looped-Qwen4-35B-A3B-MLX (mismo autor) | mismo esquema de bucle | no disponible | Apache 2.0 | Verificado en Mac según el autor |
| Looped-Qwen4-35B-A3B-GGUF (mismo autor) | mismo esquema de bucle | no disponible | Apache 2.0 | Orientado a CPU |

La comparación directa con alternativas de otros desarrolladores no está disponible en la información proporcionada. La referencia natural es el modelo base Qwen4-35B-A3B-FP8, del que este bundle hereda pesos y licencia, y las variantes MLX y GGUF del mismo autor.

## Limitaciones y advertencias

- Verificación incompleta: el forward y los hooks del adaptador "Trained T2" solo se comprobaron en fixtures de CPU; la carga y generación en CUDA no están verificadas.
- Fallo previo documentado: un intento anterior en SGLang sobre GB10 cargó el modelo pero falló en la primera petición.
- Sin métricas de calidad: no hay benchmarks ni evaluaciones que respalden que el bucle mejore al base; podría degradar la salida.
- Riesgo de confusión de configuración: cargar solo los shards o usar las instrucciones genéricas del Hub devuelve el Qwen original, no el modelo con bucle.
- Memoria no caracterizada: el autor advierte que las cifras de memoria de la guía de vLLM no aplican al bucle; no hay requisito mínimo de VRAM establecido.
- Restricciones de paralelismo: el preview excluye paralelismo tensorial y de pipeline y se limita a una GPU visible en modo eager.
- Idiomas y sesgos: no disponibles; al no documentarse el adaptador, no se puede evaluar el impacto del bucle en sesgos o alucinación.
- Licencia: pesos y adaptador bajo Apache 2.0, lanzador bajo MIT; el uso comercial del adaptador es en principio permitido, pero la ausencia de verificación en producción desaconseja su despliegue sin una evaluación propia.
- Madurez: 0 descargas y 0 likes; artefacto de investigación sin comunidad ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Revisión fijada del base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/tree/4d35041fcd017a5608bd83bb65388757919d029c
- Variante MLX (verificada en Mac): https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX
- Documentación HOWTO de la variante MLX: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX/blob/main/docs/HOWTO.md#nvidia
- Variante GGUF para CPU: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-GGUF
- Guía de vLLM para Qwen4-35B-A3B: https://vllm-project.github.io/2026/12/04/qwen4-35b-a3b.html
