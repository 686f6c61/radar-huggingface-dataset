# mlx-community/kev-9b-bf16

## Resumen

Kev-9b-bf16 es la conversión al formato MLX del modelo Kev-9B, un modelo de decisión (decision model) desarrollado por Jared Palmer sobre la base de Qwen3.5-9B-Base. No se trata de un modelo generativo de propósito general, sino de un clasificador especializado que emite decisiones probabilísticas sobre registros estructurados, con una cabeza de puntero (pointer head) adicional sobre el backbone transformer. Esta versión concreta, publicada por la comunidad mlx-community, reempaqueta el modelo original en bf16 sin cuantización para su ejecución eficiente en hardware Apple Silicon mediante la librería MLX.

El modelo integra un adaptador LoRA fusionado en el backbone Qwen3.5-9B-Base (revisión 68c46c4b) y conserva la cabeza de decisión original en fp32 con su temperatura calibrada. La conversión se realizó con mlx-lm 0.31.3 y el módulo de exportación propio de Kev, sin reentrenamiento ni modificación de pesos. Con 8.953.801.728 parámetros, el repositorio ocupa 17,9 GB y está pensado para servir decisiones calibradas con una interfaz de carga específica que añade la cabeza de puntero al backbone estándar de mlx-lm.

Su relevancia radica en que ofrece una ruta de despliegue en MLX que reproduce exactamente las respuestas del backend MLX original de Kev, pero con un tiempo de carga diez veces menor (3,8 s frente a 43,8 s) y la mitad de memoria pico (17,5 GB frente a 30,1 GB). Está etiquetado como text-classification y decision-model, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B-Base) con cabeza de puntero para decisiones |
| Parametros totales | 8.953.801.728 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (esta version), 8-bit y 4-bit (variantes MLX medidas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), cabeza en head.pt (fp32) |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone Qwen3.5-9B-Base, un transformer denso de aproximadamente 9.000 millones de parámetros, al que se le aplica un adaptador LoRA entrenado específicamente para la tarea de decisión. Sobre la representación final del backbone se sitúa una cabeza de puntero (pointer head) en fp32 con una temperatura ajustada, que convierte las representaciones en distribuciones de probabilidad sobre las decisiones. La fusión del adaptador se realiza en fp32 sobre CPU y se redondea una sola vez a bf16, siguiendo el mismo procedimiento que el backend MLX propio de Kev.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica explícitamente que en esta conversión "no se entrenó ni cambió nada": es el Kev-9B público reempaquetado. La innovación técnica destacable es el propio proceso de exportación a MLX, que permite cargar el modelo con una interfaz de servicio (MLXDecisionModel) que añade la cabeza de puntero al cargador estándar de mlx-lm, leyendo el tamaño oculto desde la norma final para dimensionar correctamente la cabeza incluso con tablas de embedding cuantizadas.

## Capacidades

- Clasificación y toma de decisiones sobre registros estructurados, emitiendo distribuciones de probabilidad calibradas.
- Puntuación de registros mediante prefill computacionalmente intensivo, no mediante lectura de pesos.
- Servicio de decisiones a través de la interfaz MLXDecisionModel de Kev, con método probs sobre registros codificados.
- Integración con el ecosistema mlx-lm para carga del backbone y ejecución en Apple Silicon.
- Soporte de cuantización a 8-bit y 4-bit para reducir huella de memoria, con degradación controlada de calibración.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, tool calling ni agentes; el pipeline declarado es text-classification.

## Casos de uso

- Enrutamiento de decisiones en pipelines de datos: el modelo puntúa registros y devuelve probabilidades calibradas que pueden usarse para umbrales de aceptación o rechazo en procesos automatizados, gracias a su cabeza de decisión con temperatura ajustada.
- Despliegue local en estaciones de trabajo Apple Silicon: con la build bf16 cabe en 17,5 GB de memoria pico y se carga en 3,8 s en un M4 Max de 64 GB, lo que permite servir decisiones en local sin GPU dedicada.
- Evaluación de decisiones con restricciones de memoria: la variante 8-bit reduce la memoria pico a 9,9 GB cambiando solo una respuesta de cada 300, adecuada para entornos con RAM limitada.
- Clasificación por lotes de registros de desarrollo: los 300 registros de decision-v7 se procesan a 0,40 s por registro, lo que permite estimar throughput para volúmenes moderados.
- Sustitución del backend MLX original de Kev: esta build reproduce exactamente las respuestas del camino MLX de Kev con una décima parte del tiempo de carga, útil para acelerar el arranque de servicios existentes.
- Prototipado e investigación sobre modelos de decisión: al ser Apache-2.0 y estar reempaquetado sin cambios, sirve como referencia reproducible para comparar rutas de inferencia y calibración.

## Benchmarks y rendimiento

Resultados medidos en un M4 Max (64 GB) sobre 300 registros limpios de decision-v7:

| Build | max \|dp\| vs bf16 | Cambios de argmax | Precisión | s / registro | Carga | Pico MLX |
|---|---|---|---|---|---|---|
| bf16 | 0 | 0 | 0.893 | 0.40 | 3.8 s | 17.5 GB |
| Ruta LoRA MLX de Kev | 0.0000 | 0 | 0.893 | 0.40 | 43.8 s | 30.1 GB |
| 8-bit (recomendado) | 0.12 | 1 | 0.891 | 0.38 | 1.9 s | 9.9 GB |
| 4-bit | 0.54 | 11 | 0.889 | 0.38 | 1.1 s | 5.9 GB |

La build bf16 ofrece exactamente las mismas respuestas que la ruta MLX propia de Kev. La 8-bit reduce la memoria a la mitad con un solo cambio de respuesta en 300. La 4-bit cambia aproximadamente una respuesta de cada 27 y desplaza algunas probabilidades hasta 0,54, lo que la model card desaconseja para umbrales calibrados. La velocidad es idéntica en las tres builds porque la puntuación es prefill limitado por cómputo, no por lectura de pesos.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 17,5 GB de pico MLX en bf16; 9,9 GB en 8-bit; 5,9 GB en 4-bit.
- Hardware de referencia medido: Apple M4 Max con 64 GB de memoria unificada.
- No se documentan requisitos para GPU NVIDIA (A100, H100, RTX 4090); el formato es MLX y está orientado a Apple Silicon.
- Cabe en equipos Apple Silicon con memoria unificada suficiente: bf16 requiere al menos 18-20 GB libres; 8-bit unos 10-12 GB; 4-bit unos 6-8 GB.
- Opciones de despliegue: MLX mediante mlx-lm y la interfaz MLXDecisionModel de Kev; requiere aplicar code/mlx_export.py y code/mlx_model.patch sobre el repositorio de Kev (probado contra el commit 0588f85).
- Latencia: 0,40 s por registro en bf16 y ruta LoRA de Kev; 0,38 s en 8-bit y 4-bit.
- Tiempo de carga: 3,8 s (bf16), 1,9 s (8-bit), 1,1 s (4-bit), frente a 43,8 s de la ruta LoRA MLX de Kev.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (decision-v7) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mlx-community/kev-9b-bf16 | 8.95 B | no disponible | 0.893 | Apache-2.0 | MLX, Apple Silicon |
| jaredpalmer/kev-9b (original) | 8.95 B | no disponible | 0.893 | Apache-2.0 | Backend MLX de Kev |
| Kev-9B 8-bit (variante MLX) | 8.95 B | no disponible | 0.891 | Apache-2.0 | MLX, Apple Silicon |
| Kev-9B 4-bit (variante MLX) | 8.95 B | no disponible | 0.889 | Apache-2.0 | MLX, Apple Silicon |

No se dispone de datos sobre otros modelos de decisión comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización 4-bit desplaza probabilidades hasta 0,54 y cambia unas 11 respuestas de 300; no es adecuada para umbrales calibrados.
- La 8-bit cambia una respuesta de cada 300; aceptable para muchos usos, pero debe validarse en el dominio concreto.
- El modelo está diseñado para clasificación y decisión, no para generación de texto libre ni tareas generativas generales.
- No se dispone de información sobre sesgos, idiomas soportados ni contexto máximo; no se pueden evaluar riesgos de alucinación en generación porque el pipeline no es generativo.
- Requiere aplicar un parche y un módulo adicional sobre el repositorio de Kev; no funciona con un cargador mlx-lm estándar sin la cabeza de puntero.
- El soporte está limitado a MLX y Apple Silicon; no hay pesos GGUF ni rutas para vLLM, TGI o llama.cpp.
- La licencia Apache-2.0 permite uso comercial, pero debe mantenerse la atribución a Kev-9B y Qwen3.5-9B-Base; se conservan source-README.md y source-provenance.json para linaje.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/kev-9b-bf16
- Modelo base original: https://huggingface.co/jaredpalmer/kev-9b
- Repositorio de Kev en GitHub: https://github.com/jaredpalmer/kev
