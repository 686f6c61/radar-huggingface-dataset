# darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-6bit

## Resumen

Qwen3.8-Flash-Next-heretic-Magma-MLX-6bit es una cuantización comunitaria de 6 bits del modelo trohrbaugh/Qwen3.8-Flash-Next-heretic-2, que a su vez es una versión "abliterada" (decensurada mediante la herramienta Heretic) de Qwen/Qwen3.8-Flash-Next de Alibaba. El modelo conserva la arquitectura del original, con 128.799.735.699 parámetros totales y una tabla n-gram (PLE) de 102 GB en BF16 que se incluye íntegra en el repositorio, lo que eleva el tamaño total del paquete a 207,6 GB.

La relevancia de esta ficha es doble: por un lado, documenta un caso de cuantización MLX de gran escala pensada para ejecutarse en hardware Apple Silicon con el layout `qwen4_exp` de mlx-serve y magma-mlx; por otro, ilustra los riesgos y limitaciones de los modelos abliterados, que aceptan peticiones dañinas con mucha más frecuencia que el modelo original. La licencia es Qwen Community License 1.0, con restricciones específicas para uso comercial a gran escala y para servicios gestionados.

El autor (darrellbest) no está afiliado a Qwen, Alibaba ni a los autores de Heretic. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado resultados de benchmarks propios en Apple Silicon: la evaluación KL y de rechazo está pendiente según la model card.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y atención lineal, layout `qwen4_exp` de MLX; incluye tabla n-gram (PLE) y cabeza MTP |
| Parametros totales | 128.799.735.699 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits uniforme, grupo de 64, ponderada por imatrix; tabla n-gram en BF16 (16 bits) incluida, con alternativas cuantizadas a 8, 6 y 4 bits en repositorio aparte |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (`qwen-community-1.0`) |
| Formato de pesos | safetensors + `ngram_table.bin` (BF16, 102 GB), librería MLX |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer con mezcla de expertos (MoE) que combina capas de atención completa con capas de atención lineal, e incorpora una tabla n-gram (PLE) de 102 GB y una cabeza MTP (multi-token prediction). La cuantización heretic modifica únicamente 26 tensores respecto al original: los `down_proj` de expertos y expertos compartidos de las capas 31-35, y las proyecciones de salida de atención (`o_proj` y `out_proj` de atención lineal) de las capas 32-47. La tabla n-gram y la cabeza MTP son byte-idénticas al modelo original de Qwen, según la comparación tensor a tensor documentada por el autor.

El proceso de abliteración lo realizó trohrbaugh con un fork personalizado de Heretic (v1.3.0+custom), una herramienta que identifica y suprime direcciones de rechazo en el espacio de activaciones. La cuantización a 6 bits se hizo con las herramientas de Magma, usando una imatrix recalculada sobre el checkpoint heretic en BF16, y se calibró para uso en código y agentes. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredadas del modelo base Qwen3.8-Flash-Next.
- Generación de código y uso en pipelines de agentes, según la calibración declarada por el autor.
- Tabla n-gram (PLE) de 102 GB que actúa como memoria asociativa externa mapeada en disco, leída unas pocas filas por token.
- Cabeza MTP (multi-token prediction) idéntica al original, que puede habilitar decodificación especulativa.
- Capacidad de ejecución standalone: el repositorio incluye todos los shards de la tabla n-gram, por lo que no requiere descargar el modelo base.
- Compatibilidad con mlx-serve y magma-mlx en Apple Silicon.
- Modo "abliterado": responde a peticiones que el modelo original rechazaría, con implicaciones de seguridad descritas más abajo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y abliteración: comparar las respuestas del modelo heretic frente al Qwen3.8-Flash-Next original permite estudiar qué direcciones de activación codifican el rechazo y cómo afecta la supresión de 26 tensores al comportamiento global.
- Evaluación de cuantización MLX a gran escala: sirve como banco de pruebas para medir la degradación KL de una cuantización de 6 bits con grupo 64 e imatrix en un MoE de 128.000 millones de parámetros sobre Apple Silicon.
- Desarrollo de agentes de código en local: la calibración declarada para coding y agentes, junto con la cabeza MTP, lo hace adecuado para entornos de desarrollo con hardware Apple de gama alta donde no se quiere depender de la nube.
- Experimentación con memoria n-gram externa: la tabla PLE mapeada en disco permite estudiar recuperación asociativa de conocimiento sin cargar 102 GB en memoria unificada, útil para investigación en arquitecturas híbridas.
- Pruebas de robustez y red teaming: al ser un modelo abliterado, es un candidato para evaluar clasificadores de seguridad y filtros de contenido, ya que genera respuestas que los modelos alineados bloquean.
- Despliegue en estaciones de trabajo Mac Studio con NVMe rápido: el modelo se puede ejecutar de forma autónoma siempre que la tabla n-gram resida en almacenamiento de alta velocidad, lo que encaja en flujos de trabajo de investigación internos.
- Generación de código en producción: no recomendado sin auditoría previa, pero técnicamente posible en pipelines de CI/CD si se aceptan las restricciones de licencia y los riesgos de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la evaluación KL y las puntuaciones de rechazo en Apple Silicon están pendientes, y remite al repositorio GGUF para los números medidos en llama.cpp con los mismos pesos.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma exacta; con 128.799 millones de parámetros en 6 bits, los pesos ocupan aproximadamente 96,6 GB, a lo que hay que sumar overhead de activaciones y caché KV.
- La tabla n-gram de 102 GB en BF16 se mapea en memoria y se lee unas pocas filas por token, por lo que requiere un NVMe rápido y no consume memoria unificada de forma permanente.
- GPU recomendadas: hardware Apple Silicon de gama alta (familias M3/M4 Max y Ultra, o Mac Studio con memoria unificada de 128 GB o más). No se documenta soporte CUDA para este paquete MLX concreto.
- Cabe en GPU de consumo: no en RTX 4090 (24 GB) ni en tarjetas con menos de 96 GB de memoria; solo es viable en configuraciones con memoria unificada muy alta.
- Opciones de despliegue: mlx-serve (ddalcu) y magma-mlx de Magma, ambos compatibles con el layout `qwen4_exp`; el repositorio GGUF asociado permite usar llama.cpp con los mismos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-heretic-Magma-MLX-6bit (este) | 128.799 M | no disponible | 6 bits MLX + tabla BF16 | Qwen Community 1.0 | MLX, safetensors |
| trohrbaugh/Qwen3.8-Flash-Next-heretic-2 | no disponible | no disponible | BF16 | Qwen Community 1.0 | safetensors |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | BF16 | Qwen Community 1.0 | safetensors |
| darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable | tabla n-gram | no aplica | 8, 6 y 4 bits | Qwen Community 1.0 | MLX |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: acepta peticiones dañinas con mucha más frecuencia que el original; el autor lo advierte explícitamente y responsabiliza al usuario.
- No afiliado a Qwen, Alibaba ni a los autores de Heretic; es una cuantización comunitaria sin respaldo oficial.
- Riesgo elevado de alucinación y de contenido inseguro en producción; requiere filtros y supervisión adicionales.
- Licencia Qwen Community 1.0: obliga a mantener el aviso; los productos con más de 100 millones de usuarios activos mensuales o 20 millones de dólares de ingresos mensuales deben mostrar el nombre del modelo; el uso como Model-as-a-Service o AI Work Assistant requiere licencia separada de Qwen.
- La tabla n-gram en BF16 ocupa 102 GB de disco y exige NVMe rápido; sustituirla por una versión cuantizada reduce la calidad.
- Sin evaluación publicada en Apple Silicon: los números de KL y rechazo están pendientes, y los del repositorio GGUF corresponden a llama.cpp, no a MLX.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe más allá de la del modelo base.
- Contexto máximo no documentado en la información disponible.
- 0 descargas y 0 likes: sin validación comunitaria ni informes independientes de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-6bit
- Modelo base heretic: https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- mlx-serve (layout MLX y enfoque imatrix iQ-MLX): https://github.com/ddalcu/mlx-serve
- Tabla n-gram cuantizada: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable
- Apple MLX: no disponible enlace directo en la información proporcionada
- Magma (herramientas de cuantización): enlace pendiente de publicación según el autor
