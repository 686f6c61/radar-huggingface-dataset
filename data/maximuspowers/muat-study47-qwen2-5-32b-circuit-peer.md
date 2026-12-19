# maximuspowers/muat-study47-qwen2.5-32b-circuit-peer

## Resumen

`muat-study47-qwen2.5-32b-circuit-peer` es un checkpoint de investigación publicado por el usuario de Hugging Face `maximuspowers`, descrito por su autor como el producto del "Study 47" sobre Qwen2.5-32B en su variante "Track C", con una arquitectura denominada product-key PEER circuit-of-experts. Se distribuye en formato safetensors con la arquitectura `qwen2_moe` declarada en los metadatos del Hub y un total de 49.416.737.792 parámetros de pesos, lo que arroja un repositorio de 98,8 GB con 28 ficheros archivados (92,06 GiB según la model card).

El interés del modelo es fundamentalmente de investigación: explora una modificación arquitectónica (PEER, product-key expert retrieval) sobre un backbone Qwen2.5-32B, en lugar de ser un modelo listo para producción. No hay información publicada sobre licencia, idiomas, pipeline ni datos de entrenamiento, y el repositorio no registra descargas ni likes en el momento de la consulta.

Por su naturaleza experimental y la ausencia de documentación técnica detallada, debe tratarse como un artefacto reproducible de un estudio interno del autor, no como un modelo evaluado y soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen2_moe` (según metadatos del Hub); el autor la describe como product-key PEER circuit-of-experts sobre Qwen2.5-32B |
| Parametros totales | 49.416.737.792 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (28 ficheros, 92,06 GiB; repositorio de 98,8 GB) |

## Arquitectura y entrenamiento

La model card identifica el checkpoint como "Study 47 Qwen2.5-32B Track C product-key PEER circuit-of-experts". El tag de arquitectura del Hub es `qwen2_moe`, lo que sugiere que el modelo parte de una base tipo Qwen2.5-32B y le aplica una capa de expertos con recuperación por product-key (PEER), un esquema en el que los expertos se seleccionan mediante claves producto en lugar de un router convencional de top-k. El número de parámetros totales (49,4 mil millones) es coherente con un backbone de ~32B más los expertos añadidos por PEER, pero no se detalla cuántos parámetros se activan por token.

No hay información en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, si hubo fases de RLHF, DPO o ajuste supervisado, ni sobre innovaciones adicionales como decodificación especulativa o atención lineal. El prefijo "circuit" sugiere trabajo de interpretabilidad o de circuitos de expertos, pero no se aporta detalle técnico al respecto.

## Capacidades

- Generación de texto autoregresiva heredada del backbone Qwen2.5-32B (capacidad esperada, no verificada en la documentación).
- Razonamiento, código y matemáticas: presumibles por la base Qwen2.5, sin evaluaciones publicadas que lo confirmen.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Visión y audio: no disponible; el pipeline no está declarado.

## Casos de uso

- Reproducción de experimentos de interpretabilidad: el checkpoint permite inspeccionar cómo se comporta un circuito de expertos PEER sobre un backbone Qwen2.5-32B, comparando activaciones y rutas de expertos frente al modelo base.
- Investigación en enrutamiento de expertos: útil para estudiar si la selección por product-key mejora la especialización de expertos frente a routers top-k clásicos en tareas controladas.
- Análisis de escalado de parámetros: con 49,4B totales frente a los ~32B del backbone, sirve para medir el coste y el beneficio de añadir expertos PEER en términos de calidad por parámetro.
- Evaluación comparativa interna: como punto de partida para lanzar benchmarks propios (MMLU, HumanEval, GSM8K) y contrastar con Qwen2.5-32B original antes de considerar cualquier uso aplicado.
- Estudio de destilación o poda de expertos: el checkpoint permite analizar qué expertos son prescindibles y si el modelo tolera reducciones de parámetros activos.
- Docencia y formación: ejemplo práctico de cómo se publica un checkpoint experimental con arquitectura MoE modificada y qué metadatos mínimos conviene documentar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 99 GB solo para pesos (49,4B × 2 bytes), más overhead de activaciones y KV cache; no cabe en una GPU consumer.
- VRAM estimada en cuantización de 8 bits: ~50 GB; en 4 bits: ~25-30 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: para BF16, configuraciones multi-GPU tipo 2× A100 80GB, 2× H100 80GB o 4× RTX 4090 24GB con tensor parallelism; para cuantización 4 bits, una RTX 4090 24GB o A6000 48GB podría ser suficiente en teoría, sin verificación publicada.
- Cabe en GPU consumer: solo con cuantizaciones agresivas (4 bits o inferiores) y no confirmado por el autor.
- Opciones de despliegue: no hay guía oficial; al ser safetensors con arquitectura `qwen2_moe`, cabría esperar compatibilidad con vLLM o TGI si la arquitectura modificada está soportada, y con llama.cpp/Ollama solo tras conversión a GGUF, que no se distribuye.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `muat-study47-qwen2.5-32b-circuit-peer` | 49,4B | no disponible | no disponible | Hugging Face, 0 descargas | Checkpoint experimental PEER sobre Qwen2.5-32B |
| Qwen2.5-32B (base) | ~32,5B | 128K (según documentación oficial de Qwen) | Apache 2.0 (según documentación oficial de Qwen) | Ampliamente disponible | Modelo denso de referencia del que parte este checkpoint |
| Qwen2.5-32B-Instruct | ~32,5B | 128K (según documentación oficial de Qwen) | Apache 2.0 (según documentación oficial de Qwen) | Ampliamente disponible | Variante ajustada para instrucciones, con benchmarks públicos |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32K | Apache 2.0 | Ampliamente disponible | MoE de referencia con router top-2, comparable en orden de magnitud de parámetros totales |

La comparativa con Qwen2.5-32B y Mixtral se basa en datos públicos de esos modelos; para el checkpoint objeto de esta ficha no hay métricas propias publicadas, por lo que la comparación de rendimiento no puede establecerse.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir uso comercial ni redistribución; hay que contactar con el autor antes de cualquier uso fuera de investigación.
- Sin datos de entrenamiento ni de evaluación: no hay forma de conocer sesgos, calidad real ni comportamiento en dominios concretos.
- Riesgo de alucinación desconocido: al no existir benchmarks ni evaluaciones publicadas, no se puede estimar la fiabilidad de las respuestas.
- Idiomas no declarados: no se puede garantizar soporte multilingüe más allá de lo que herede del backbone.
- Contexto no especificado: no se conoce la ventana efectiva ni si la modificación PEER la altera.
- Arquitectura modificada: al no ser un `qwen2_moe` estándar, es probable que las herramientas de inferencia habituales (vLLM, TGI, llama.cpp) no la carguen sin adaptaciones; no hay scripts de carga publicados.
- Tamaño de repositorio elevado (98,8 GB): requiere almacenamiento y ancho de banda considerables para descargarlo.
- Cero descargas y cero likes: no hay evidencia de que el checkpoint haya sido validado por terceros.
- Fecha de creación en 2026-12-19 según los metadatos del Hub: conviene verificar la integridad y procedencia de los ficheros antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/maximuspowers/muat-study47-qwen2.5-32b-circuit-peer
- Repositorio del proyecto: https://github.com/maximus-powers/muat
