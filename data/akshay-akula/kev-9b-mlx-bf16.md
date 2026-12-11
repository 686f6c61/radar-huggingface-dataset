# Akshay-Akula/kev-9b-mlx-bf16

## Resumen

Kev-9B para MLX en bf16 es un reempaquetado del modelo Kev-9B de Jared Palmer como modelo autónomo para mlx-lm en Apple Silicon. Se trata de un modelo de decisión: no es un generador de texto conversacional al uso, sino un clasificador que emite probabilidades sobre decisiones a partir de un registro de entrada. El paquete fusiona el adaptador LoRA de Kev-9B en el modelo base Qwen3.5-9B-Base (revisión `68c46c4b`) y conserva la cabeza de puntero (`head.pt`) en fp32 con su temperatura ajustada.

El interés de esta publicación es de ingeniería de despliegue: convierte el modelo original, que dependía de la ruta LoRA propia de Kev, en un checkpoint estándar de mlx-lm con la cabeza de decisión añadida mediante un cargador mínimo. Según las mediciones del autor en un M4 Max, el build bf16 reproduce exactamente las respuestas de la ruta MLX original de Kev (diferencia máxima de probabilidad 0,0 y cero cambios de argmax en 300 registros) con un tiempo de carga de 3,8 s frente a 43,8 s y un pico de memoria de 17,5 GB frente a 30,1 GB.

El modelo tiene 8.953.801.728 parámetros (unos 8,95 mil millones) y un repositorio de 17,9 GB en safetensors. La licencia es Apache-2.0, heredada de Kev-9B y de Qwen3.5-9B-Base. No se ha entrenado ni modificado nada: es el Kev-9B público, reempaquetado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B-Base) con cabeza de puntero para decisión |
| Parámetros totales | 8.953.801.728 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (incluido en el repo); 8-bit y 4-bit medidos por el autor; sin cuantización almacenada |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); `head.pt` en fp32 |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-9B-Base, un transformer denso de aproximadamente 8,95 mil millones de parámetros, servido en formato mlx-lm. Sobre él se aplica un adaptador LoRA de Kev-9B que se fusiona en los pesos del backbone en fp32 sobre CPU y se redondea una sola vez a bf16. La cabeza de decisión (`head.pt`) se mantiene separada, en fp32, con su temperatura ajustada, y es la que produce las probabilidades de decisión a partir de las representaciones del backbone.

No hubo entrenamiento adicional en este reempaquetado: el autor indica explícitamente que no se entrenó ni cambió nada. La fusión del adaptador replica la que usa el backend MLX propio de Kev. El cargador añade dos piezas pequeñas al repositorio de Kev: un módulo de exportación (`code/mlx_export.py`) y un parche (`code/mlx_model.patch`) que lee el tamaño oculto desde la normalización final, de modo que una tabla de embeddings cuantizada siga dimensionando correctamente la cabeza de puntero. El conjunto se probó contra Kev `0588f85` y el parche está propuesto en el PR `jaredpalmer/kev#302`.

## Capacidades

- Clasificación de decisiones: emite probabilidades calibradas sobre un registro de entrada mediante la cabeza de puntero; la interfaz de servicio es `model.probs(model.encode(tok, record))`.
- Integración con mlx-lm: el backbone se carga con `mlx_lm.utils.load_model` como una carpeta mlx-lm convencional.
- Inferencia en Apple Silicon: diseñado y medido para MLX en chips M-series.
- Reproducción fiel del modelo original: el build bf16 iguala exactamente las salidas de la ruta MLX de Kev.
- Cuantización flexible: builds de 8 y 4 bits medidos por el autor, con distinto grado de desviación en las probabilidades.
- Generación de texto: no disponible como capacidad declarada; el modelo está orientado a decisión, no a generación abierta.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Enrutamiento de decisiones en pipelines locales: el modelo puntúa registros y devuelve probabilidades que se pueden umbralizar; encaja en flujos donde la decisión debe ejecutarse en el propio Mac del desarrollador sin depender de la nube.
- Evaluación de modelos de decisión en Apple Silicon: el build bf16 permite reproducir exactamente las salidas de Kev con una carga diez veces más rápida y la mitad de memoria, lo que agiliza ciclos de prueba sobre conjuntos de desarrollo.
- Despliegue con restricciones de memoria: el build de 8 bits reduce el pico a 9,9 GB con un solo cambio de respuesta en 300 registros, adecuado para equipos con 16-32 GB de memoria unificada.
- Prototipado de clasificadores calibrados: la cabeza en fp32 con temperatura ajustada permite usar las probabilidades como scores calibrados en sistemas de scoring, siempre que se use bf16 u 8 bits y no 4 bits.
- Integración en herramientas de desarrollo con MLX: al ser una carpeta mlx-lm estándar más un cargador mínimo, se puede incorporar en scripts de Python que ya usen mlx-lm para otras tareas.
- Reproducibilidad y auditoría de linaje: el repositorio conserva `source-README.md` y `source-provenance.json` del modelo original, lo que facilita verificar la procedencia de los pesos en entornos con requisitos de trazabilidad.
- Experimentación con cuantización: los datos del autor permiten decidir entre bf16, 8 y 4 bits según la tolerancia a cambios de argmax y a la desviación de probabilidades.

## Benchmarks y rendimiento

Mediciones del autor en un M4 Max (64 GB) sobre 300 registros limpios de desarrollo de decision-v7:

| Build | Máx. \|dp\| vs bf16 | Cambios de argmax | Precisión | s / registro | Carga | Pico MLX |
|---|---|---|---|---|---|---|
| bf16 | 0 | 0 | 0,893 | 0,40 | 3,8 s | 17,5 GB |
| Ruta LoRA MLX de Kev | 0,0000 | 0 | 0,893 | 0,40 | 43,8 s | 30,1 GB |
| 8-bit (recomendado) | 0,12 | 1 | 0,891 | 0,38 | 1,9 s | 9,9 GB |
| 4-bit | 0,54 | 11 | 0,889 | 0,38 | 1,1 s | 5,9 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 17,5 GB de pico en bf16, 9,9 GB en 8 bits y 5,9 GB en 4 bits, según mediciones en M4 Max con 64 GB.
- GPU recomendadas: Apple Silicon M-series con memoria unificada suficiente; el autor midió en M4 Max de 64 GB. No hay datos para GPU NVIDIA u otras.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí: 8 bits cabe en equipos de 16 GB o más; bf16 requiere previsiblemente 24-32 GB o más de memoria unificada. Para GPU de consumo NVIDIA no hay datos disponibles.
- Opciones de despliegue: mlx-lm (carga del backbone) más el cargador de Kev para la cabeza de puntero; requiere clonar el repositorio de Kev, aplicar el parche y sincronizar con el extra `mlx`.
- Latencia y throughput: 0,40 s por registro en bf16, 0,38 s en 8 y 4 bits; la velocidad es la misma en los tres builds porque el scoring es prefill limitado por cómputo, no por lectura de pesos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Kev-9B MLX bf16 (este) | 8,95 B | no disponible | Decisión con cabeza de puntero, MLX | Apache-2.0 | safetensors MLX |
| Kev-9B (`jaredpalmer/kev-9b`) | 8,95 B (base Qwen3.5-9B) | no disponible | Decisión, ruta LoRA propia | Apache-2.0 | Adaptador LoRA + cabeza |
| Qwen3.5-9B-Base | ~9 B | no disponible | LLM base generativo | no disponible en la información | safetensors |

La comparación con modelos de decisión alternativos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El build de 4 bits no es apto para umbrales calibrados: mueve probabilidades hasta 0,54 y cambia aproximadamente 1 respuesta de cada 27; el autor recomienda 8 bits o bf16.
- El modelo está orientado a decisión, no a generación de texto abierta ni a conversación; no se declaran capacidades de chat, tool calling ni agentes.
- Solo se ha validado en Apple Silicon con MLX; no hay datos de rendimiento ni compatibilidad en CUDA, ROCm u otros backends.
- Requiere pasos de instalación manuales (clonar Kev, copiar el módulo de exportación, aplicar el parche) mientras el PR `jaredpalmer/kev#302` siga en revisión.
- La longitud de contexto y los idiomas soportados no están documentados en la información disponible, lo que limita la planificación de despliegues con entradas largas o multilingües.
- No se han publicado evaluaciones de sesgos ni de tasa de alucinación para este modelo.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B-Base y del modelo original Kev-9B antes de producción.
- El repositorio tiene un volumen de descargas muy bajo (33) y cero likes, por lo que la validación comunitaria es prácticamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Akshay-Akula/kev-9b-mlx-bf16
- Modelo base Kev-9B: https://huggingface.co/jaredpalmer/kev-9b
- Repositorio de Kev: https://github.com/jaredpalmer/kev
- PR del cargador MLX: https://github.com/jaredpalmer/kev/pull/302
- mlx-lm: https://github.com/ml-explore/mlx-lm
