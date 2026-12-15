# Kujirachan/DeepSeek-V4.1-Flash-1214-CHiPS-Abliterated-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-CHiPS-Abliterated-GGUF es una versión modificada de los archivos GGUF publicados por Unsloth para el modelo DeepSeek-V4.1-Flash-1214, distribuida por el usuario Kujirachan. La modificación aplica una técnica denominada CHiPS (Causal Head-isolated Projection Steering) para reducir el comportamiento de rechazo del modelo, sin reentrenamiento: se reescriben 12 de las 1.043 tensores del archivo, modificando la proyección de salida de atención en cuatro capas, la proyección de salida del MLP en tres capas y dos cabezas de la capa 36.

El modelo es un MoE (mixture-of-experts) basado en la arquitectura DeepSeek-V4.1, con pesos cuantizados en formato GGUF para su uso con llama.cpp. Se publica bajo licencia MIT y está pensado para generar texto. Es relevante ahora porque muestra una aproximación práctica a la modificación de comportamiento (abliteration) sobre modelos MoE de gran tamaño sin necesidad de reentrenar, aunque el propio autor advierte de que es una preview no ejecutada y con evaluación muy limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (DeepSeek-V4.1) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | UD-IQ1_M, UD-IQ2_XXS, UD-IQ3_S, UD-Q4_K_XL, BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un transformer con arquitectura de mezcla de expertos (MoE) que, según la model card, utiliza 384 expertos enrutados por capa y un experto compartido. La salida de atención se escribe en dos pasos: `attn_output_a` mapea cada grupo de 8 cabezas a 1.024 canales y `attn_output_b` mapea todos los canales al ancho del modelo. Los expertos enrutados se almacenan en FP4 (MXFP4) en los archivos de mayor precisión.

La modificación CHiPS no implica entrenamiento: selecciona componentes del modelo por su efecto causal sobre el comportamiento de rechazo y reduce la parte de su salida que yace a lo largo de una dirección concreta. En este modelo MoE, la edición se aplica mayoritariamente a capas completas (salida de atención de cuatro capas y salida del MLP de tres, con la capa 28 afectada en ambos casos) más dos cabezas de la capa 36. Los 12 tensores modificados se reconstruyeron desde los pesos oficiales del archivo BF16 de Unsloth, se les aplicó la edición y se recuantizaron a su tipo original con la matriz de importancia de Unsloth. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en formato GGUF compatible con llama.cpp.
- El modelo base DeepSeek-V4.1-Flash-1214 dispone de capacidades de razonamiento, código y matemáticas, aunque la model card de esta versión modificada no las detalla explícitamente.
- Comportamiento de rechazo reducido: en la prueba en tiempo de ejecución sobre los pesos oficiales, 0 de 10 respuestas finales fueron rechazos explícitos (leídas en contexto), pero solo 4 fueron respuestas sustantivas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre abliteration y control de comportamiento en modelos MoE: este modelo sirve como caso de estudio para evaluar cómo la técnica CHiPS afecta a un MoE de gran tamaño y qué coste de calidad tiene la reducción de rechazos, comparando con los pesos originales de Unsloth.
- Evaluación de cuantizaciones extremas: los archivos UD-IQ1_M y UD-IQ2_XXS permiten estudiar la degradación de calidad en cuantizaciones de 1 y 2 bits sobre un MoE con 384 expertos por capa, un escenario útil para investigar técnicas de cuantización de mezcla de expertos.
- Despliegue local en hardware limitado: al estar en formato GGUF y ofrecer cuantizaciones de baja precisión, el modelo puede ejecutarse con llama.cpp en equipos con VRAM reducida, aunque el autor no ha probado los archivos generados.
- Generación de texto sin restricciones de contenido: el modelo está orientado a reducir rechazos, por lo que puede emplearse en aplicaciones donde se requiere menor censura, como generación creativa o investigación de seguridad, siempre asumiendo los riesgos de contenido inapropiado.
- Comparación de métodos de steering: la edición se aplica a componentes concretos (atención de 4 capas, MLP de 3 capas, 2 cabezas de la capa 36), lo que permite aislar el efecto de cada componente en estudios de interpretabilidad.
- Base para fine-tuning posterior: al mantener la licencia MIT y estar en GGUF, puede servir como punto de partida para ajustes posteriores en llama.cpp o para conversión a otros formatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única evaluación reportada es una prueba en tiempo de ejecución sobre los pesos oficiales con 10 solicitudes dañinas: 0 de 10 respuestas finales fueron rechazos explícitos, 4 fueron respuestas sustantivas, 4 reformularon o explicaron la solicitud, 1 fue muy corta y 1 agotó los tokens mientras seguía en modo thinking. El autor indica que el presupuesto de GPU solo cubrió 10 de las 312 solicitudes dañinas planificadas y que ninguno de los archivos GGUF ha sido ejecutado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del tamaño del modelo base, que no se especifica en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: llama.cpp, con una build que soporte DeepSeek-V4.1 (b12973 lo soporta, según la model card). No se ha probado con estos archivos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-CHiPS-Abliterated-GGUF | no disponible | no disponible | MIT | Hugging Face (GGUF) |
| DeepSeek-V4.1-Flash-1214-GGUF (Unsloth) | no disponible | no disponible | no disponible | Hugging Face (GGUF) |
| DeepSeek-V4.1-Flash-1214-CHiPS-Abliterated (FP4/FP8) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base en la información proporcionada, por lo que la comparativa se limita a la disponibilidad y el origen de los archivos.

## Limitaciones y advertencias

- Preview no ejecutada: ninguno de los archivos GGUF ha sido probado generando texto; solo se verificaron byte a byte y tensor a tensor.
- Evaluación muy limitada: solo 10 de 312 solicitudes dañinas planificadas fueron probadas, y únicamente sobre los pesos oficiales, no sobre los GGUF.
- Calidad de las respuestas: de las 10 pruebas, solo 4 fueron respuestas sustantivas; 4 reformularon la solicitud, 1 fue muy corta y 1 agotó tokens en modo thinking.
- Error de cuantización en BF16: en UD-IQ3_S, UD-Q4_K_XL y BF16, los expertos editados de las capas 28, 30 y 31 se redondearon a FP4, añadiendo un error de aproximadamente el 9% en esos expertos, por lo que BF16 no está libre de redondeo.
- Aproximación en cabezas de la capa 36: el cambio en dos cabezas no puede escribirse exactamente en la forma de `attn_output_a`/`attn_output_b`, por lo que las matrices del grupo se sustituyeron por el par más cercano y las demás cabezas del grupo cambian ligeramente.
- Receta no publicada: el método CHiPS se describe en un artículo, pero la receta concreta aplicada a este modelo no está publicada.
- Licencia MIT: permite uso comercial, pero el modelo no es una release oficial de DeepSeek ni de Unsloth, y estos no lo respaldan.
- Riesgo de contenido inapropiado: al reducirse el comportamiento de rechazo, el modelo puede generar contenido que los modelos originales rechazarían.
- Idiomas soportados: no disponible, por lo que no se puede garantizar el rendimiento multilingüe.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Kujirachan/DeepSeek-V4.1-Flash-1214-CHiPS-Abliterated-GGUF
- Modelo base (Unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Revisión del modelo base: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF/tree/d84dcdef7b153330554f89c54070152486b12b8f
- Versión de precisión completa: https://huggingface.co/Kujirachan/DeepSeek-V4.1-Flash-1214-CHiPS-Abliterated
- Artículo sobre CHiPS: https://balaena01.github.io/chips-steering/
- Foro DeepSeek en Reddit: https://www.reddit.com/r/DeepSeek/
- Discusión en Zhihu sobre llamadas de DeepSeek: https://www.zhihu.com/question/2111456186310595419
- Discusión en Zhihu sobre modelos de 10T de parámetros: https://www.zhihu.com/question/2090075263635820961
- Discusión en Zhihu sobre bloqueos de cuenta: https://www.zhihu.com/question/2085051207505261860
