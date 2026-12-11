# firelzrd/Qwen4-35B-A3B-RR

## Resumen

Qwen4-35B-A3B-RR es una variante experimental del modelo Qwen4-35B-A3B de Alibaba Cloud, publicada por el usuario independiente firelzrd. La modificación consiste en poner a cero 1.048.576 pesos (el 0,003% del total) de la matriz `o_proj` de la última capa de atención, concretamente las columnas asociadas a las cabezas de atención 9 y 12. El objetivo es reducir los bucles de repetición que el modelo base produce durante la generación de razonamiento largo, un problema conocido en la comunidad como "thinking loops".

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de Qwen, con 56.823.261.843 parámetros totales según los tensores safetensors y la designación comercial de 35B de parámetros activos (A3B). El modelo base es multimodal (etiqueta image-text-to-text) y está orientado a generación de texto y razonamiento. La edición no altera la estructura de capas ni añade componentes nuevos: es un ajuste quirúrgico sobre los pesos.

La relevancia de esta ficha es doble. Por un lado, documenta una receta comunitaria de bajo coste (ablación de cabezas de atención) para mitigar un fallo concreto en producción. Por otro, advierte de que el autor no ha validado el efecto sobre estos pesos concretos: las mediciones se hicieron sobre un fine-tune derivado (Unbound), no sobre Qwen4 stock. Debe tratarse, por tanto, como un experimento y no como una versión lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia Qwen4 |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 35B (designación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor menciona una build de 4 bits usada en las mediciones, sin especificar el formato) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16 en los tensores editados) |

## Arquitectura y entrenamiento

El modelo hereda íntegramente la arquitectura de Qwen/Qwen4-35B-A3B: un transformer MoE con atención completa en la última capa (capa 39, índice 0-based) y capacidad multimodal de entrada imagen-texto. La edición afecta únicamente a `model.language_model.layers[39].self_attn.o_proj.weight`, una matriz de proyección de salida de atención de dimensiones [2048, 4096] en BF16. Se anulan las 256 columnas correspondientes a la cabeza 9 (rango `[2304, 2560)`) y las 256 de la cabeza 12 (rango `[3072, 3328)`), es decir, 512 columnas en total que, multiplicadas por las 2048 filas, suman los 1.048.576 pesos puestos a cero.

No hay reentrenamiento ni fine-tuning: el resto de los pesos es idéntico al modelo base. El autor proporciona hashes SHA-256 del tensor original (`9f9e420e...`) y del editado (`44417f60...`) para verificar la integridad de la modificación. La idea de la ablación de cabezas proviene de la discusión #130 del repositorio oficial de Qwen4-35B-A3B, donde la comunidad documentó que ciertas cabezas de atención contribuyen de forma desproporcionada a la repetición en cadenas de razonamiento largas.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredadas del modelo base Qwen4.
- Capacidad multimodal de entrada imagen-texto (etiqueta image-text-to-text del modelo base).
- Modo de razonamiento con etiquetas think, según la nomenclatura del modelo base.
- Mitigación de bucles de repetición en generación de razonamiento largo: el objetivo declarado de la edición.
- Soporte de tool calling y function calling: no disponible en la información proporcionada, aunque es esperable en la familia Qwen4; no confirmado para esta variante.
- Capacidades multilingües: no disponible.
- Capacidades de agente y multi-step reasoning: el modelo base está orientado a ello, pero no hay confirmación específica para esta variante.

## Casos de uso

- Sesiones de codificación agéntica de contexto largo: el modelo está pensado para conversaciones de unas 145.000 tokens, el escenario donde el autor detectó los bucles. Se usaría como backend de un agente de código que mantiene estado durante muchas iteraciones, aprovechando la reducción de repeticiones para evitar que el agente se quede atascado repitiendo el mismo paso.
- Evaluación de recetas de ablación: investigadores que estudien el papel de cabezas de atención concretas en el fallo de repetición pueden usar este checkpoint como referencia reproducible, con hashes verificables y una descripción exacta de la edición.
- Prototipado de asistentes con razonamiento extendido: en tareas donde el modelo debe generar cadenas de pensamiento largas (planificación, análisis), la reducción de bucles disminuye el consumo de tokens y la latencia efectiva.
- Generación de documentación técnica a partir de imágenes y texto: al conservar la capacidad image-text-to-text del base, puede usarse para transcribir y explicar diagramas o capturas en un pipeline multimodal.
- Investigación sobre estabilidad de decodificación: comparar este checkpoint con el base bajo el mismo sampler (temperatura 1.0, top-k 20, top-p 0.95) permite aislar el efecto de dos cabezas de atención en la distribución de salida.
- Base para fine-tuning posterior: al ser una edición mínima y con licencia Apache-2.0, sirve como punto de partida para ajustes que necesiten menor tendencia a la repetición, aunque sin garantías de calidad general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica explícitamente que no ha ejecutado benchmarks de calidad general sobre estos pesos.

Las únicas mediciones disponibles son sobre el derivado Unbound con la misma edición, no sobre este modelo:

| Conjunto de prueba | Original Unbound | Unbound con la edición | Valor p |
|---|---|---|---|
| 12 prompts propensos a bucle x 2 muestras | 16/24 (67%) | 7/24 (29%) | 0,02 |
| 9 prompts x 3 muestras | 10/27 (37%) | 2/27 (7%) | 0,019 |
| Prompts que no hacían bucle antes | 0/8 | 0/8 | no aplica |

El detector de bucles es heurístico: un texto de razonamiento cuenta como bucle cuando al menos el 30% de sus 8-gramas son repeticiones y un mismo 8-grama aparece cinco o más veces. La prueba estadística es exacta de Fisher bilateral.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 56.823 millones de parámetros, en BF16 se necesitan aproximadamente 113,7 GB solo para pesos (coincide con el tamaño del repo), más overhead de activaciones y caché KV. En 4 bits, el orden de magnitud baja a unos 30-35 GB para pesos, sin contar contexto.
- GPU recomendadas: para BF16, configuraciones multi-GPU tipo A100 80 GB o H100 80 GB (al menos dos). Para cuantización de 4 bits, una sola A100 80 GB o H100 es suficiente; en consumer, una RTX 4090 de 24 GB probablemente no basta para 4 bits con contexto largo, y una RTX 5090 o configuraciones de 32 GB quedan en el límite.
- ¿Cabe en consumer GPU? En BF16 no. En 4 bits, posiblemente en GPUs de 32 GB o superiores, aunque no hay datos oficiales de memoria.
- Opciones de despliegue: el autor remite a la model card de Qwen/Qwen4-35B-A3B para serving. Por la librería declarada (transformers) y el formato safetensors, es compatible con vLLM, TGI y llama.cpp si el soporte de la arquitectura Qwen4 MoE está implementado en esas herramientas; no confirmado en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| firelzrd/Qwen4-35B-A3B-RR | 56,8B totales, 35B activos | no disponible | Apache-2.0 | Edición anti-bucle, sin benchmarks generales |
| Qwen/Qwen4-35B-A3B | 56,8B totales, 35B activos | no disponible | Apache-2.0 | Modelo base original, sin editar |
| nokeepai/Qwen4-35B-A3B-Unbound | no disponible | no disponible | no disponible | Fine-tune del base; sobre él se midió el efecto de la edición |
| firelzrd/Qwen4-35B-A3B-Unbound-RR | no disponible | no disponible | no disponible | Unbound con la misma ablación de cabezas |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El efecto anti-bucle no se ha medido sobre estos pesos: las cifras proceden de un fine-tune derivado (Unbound), no de Qwen4 stock. El autor lo califica de experimento.
- No se han ejecutado benchmarks de calidad general; se desconoce si la ablación degrada otras capacidades (razonamiento, código, multimodal).
- Las mediciones se basan en una única sesión como fuente de todos los bucles, con 24-27 muestras por celda, un detector heurístico y una build de 4 bits en lugar de BF16.
- Riesgo de alucinación: inherente al modelo base; la edición no lo aborda.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del modelo base.
- Idiomas soportados: no disponibles; se asumen los del base, sin confirmación.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del checkpoint editado.
- Para producción, conviene validar con evaluaciones propias antes de adoptarlo, dado el estado no verificado de la edición.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/firelzrd/Qwen4-35B-A3B-RR
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Discusión #130 del modelo base (receta de ablación): https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/130
- Derivado Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Derivado Unbound con la edición: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-RR
