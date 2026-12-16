# kuikuisven/Qwen4-35B-A3B-oathburn-FP8

## Resumen

`kuikuisven/Qwen4-35B-A3B-oathburn-FP8` es una variante cuantizada en FP8 del modelo base `Qwen/Qwen4-35B-A3B`, publicada por el usuario `kuikuisven` en Hugging Face. El nombre y los tags indican que se trata de un derivado del modelo Qwen4-35B-A3B (arquitectura MoE, tipo `qwen4_moe`) al que se le han aplicado modificaciones de tipo "abliterated" y "oathburn", orientadas a eliminar o mitigar mecanismos de rechazo en las respuestas. El pipeline declarado es `image-text-to-text`, lo que sugiere capacidades multimodales de entrada imagen y texto.

El modelo se distribuye en formato safetensors con pesos en FP8 y ocupa 60,2 GB en el repositorio, con 56.823.261.843 parámetros totales según los metadatos del Hub. La licencia declarada es Apache 2.0. El acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo. La información pública disponible es muy limitada: no hay idiomas declarados, no hay resultados de benchmarks y no se documentan detalles del proceso de cuantización ni del procedimiento de abliteración.

Su relevancia práctica radica en que ofrece una versión FP8 de un modelo MoE de gran tamaño con capacidades imagen-texto, lo que reduce los requisitos de memoria frente a los pesos en precisión completa. No obstante, al tratarse de una modificación no oficial con cero descargas y cero likes en el momento de la consulta, debe tratarse con cautela en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`), transformer; multimodal imagen-texto según pipeline |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 60,2 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es un derivado del base `Qwen/Qwen4-35B-A3B`, con arquitectura de mezcla de expertos (MoE) identificada por el tag `qwen4_moe`. Los metadatos del Hub registran 56.823.261.843 parámetros totales, aunque no se especifica el número de parámetros activos por token, dato clave en un MoE. El pipeline declarado es `image-text-to-text`, lo que apunta a un modelo multimodal que acepta imágenes y texto como entrada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otras técnicas de alineación. Los tags `abliterated` y `oathburn` indican que se han aplicado procedimientos de modificación de pesos para suprimir o atenuar comportamientos de rechazo; sin embargo, no se documenta la metodología exacta, el grado de intervención ni el impacto en otras capacidades. Tampoco se detalla el esquema de cuantización FP8 empleado (por ejemplo, si es per-tensor o per-channel, ni si se usó calibración). Toda esta información debe considerarse no disponible.

## Capacidades

- Generación de texto y razonamiento, heredadas del modelo base Qwen4-35B-A3B (no verificadas de forma independiente en esta variante).
- Procesamiento multimodal imagen-texto según el pipeline declarado (`image-text-to-text`).
- Capacidad de mezcla de expertos (MoE) para inferencia eficiente en parámetros activos, aunque el número de parámetros activos no está disponible.
- Comportamiento "abliterated": se espera una reducción de los rechazos ante determinadas solicitudes, si bien no se documenta el alcance ni las garantías.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Modo de razonamiento extendido (thinking mode): no disponible.

## Casos de uso

- Evaluación de modelos abliterados en investigación: útil para estudiar cómo afecta la supresión de rechazos a la seguridad, la utilidad y la tasa de alucinación en un MoE multimodal de gran tamaño.
- Despliegue con requisitos de memoria reducidos: al estar en FP8, permite cargar un modelo de ~56,8 mil millones de parámetros en menos VRAM que su versión en BF16, lo que facilita su ejecución en GPUs de gama alta con memoria limitada.
- Procesamiento de documentos con imágenes: el pipeline `image-text-to-text` permite extraer información de capturas, formularios o diagramas combinados con texto, siempre que se valide el comportamiento real del modelo.
- Experimentación con cuantización FP8: sirve como referencia para comparar calidad y latencia frente al modelo base en BF16 en tareas de generación y razonamiento.
- Generación de texto en entornos de investigación sin restricciones de contenido: el carácter abliterated puede ser relevante en estudios sobre sesgos y filtros de seguridad, con las advertencias oportunas.
- Integración en pipelines de transformers: al usar la librería `transformers` y pesos safetensors, puede cargarse directamente en scripts de evaluación o prototipado.
- Base para fine-tuning posterior: al estar bajo licencia Apache 2.0, puede servir de punto de partida para ajustes específicos, aunque la naturaleza gated y la falta de documentación aconsejan precaución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 56,8 mil millones de parámetros en FP8 (1 byte por parámetro), los pesos ocupan aproximadamente 56,8 GB, a lo que hay que sumar memoria para activaciones, caché KV y overhead del runtime. En la práctica se necesitarán del orden de 65-75 GB de VRAM, dependiendo de la longitud de contexto y del batch.
- GPU recomendadas: H100 (80 GB), A100 (80 GB) o GPUs con 80 GB o más para cargar los pesos completos en una sola tarjeta. En configuraciones multi-GPU, dos A100 de 40 GB o dos RTX 4090 de 24 GB podrían ser insuficientes por el tamaño total de los pesos; se requerirían al menos tres RTX 4090 (72 GB) o configuraciones equivalentes con sharding.
- Cabe en consumer GPU: no en una sola GPU de consumo; solo mediante sharding en varias RTX 4090 o similares, con latencia y complejidad elevadas.
- Opciones de despliegue: `transformers` (librería declarada), y potencialmente vLLM o TGI si soportan el formato FP8 y la arquitectura `qwen4_moe`; llama.cpp y Ollama no están confirmados para FP8 safetensors de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kuikuisven/Qwen4-35B-A3B-oathburn-FP8 | 56,8 B (MoE) | no disponible | Apache 2.0 | Gated, 0 descargas | Variante FP8 abliterated no oficial |
| Qwen/Qwen4-35B-A3B (base) | ~35 B (según nombre) | no disponible | no disponible | Público en HF | Modelo original del que deriva |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | Sin datos suficientes para comparar |

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas concretas; los datos de rendimiento, contexto y parámetros activos del modelo base no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Modelo derivado no oficial: publicado por un usuario individual (`kuikuisven`) con cero descargas y cero likes, sin documentación técnica asociada.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso automatizado.
- Modificación abliterated/oathburn: la supresión de mecanismos de rechazo puede aumentar el riesgo de generar contenido dañino, sesgado o inapropiado, y no se documenta el impacto en la calidad general.
- Riesgo de alucinación: no evaluado; al no haber benchmarks ni evaluación de seguridad, se desconoce su fiabilidad factual.
- Idiomas soportados: no declarados, por lo que no se garantiza un rendimiento multilingüe adecuado.
- Longitud de contexto: no disponible, lo que impide planificar aplicaciones que requieran ventanas largas.
- Cuantización FP8: puede introducir degradación de calidad frente a BF16; no se documenta el esquema de cuantización ni si hubo calibración.
- Licencia Apache 2.0 declarada, pero al ser un derivado de un modelo base cuyos términos no se detallan, conviene verificar la licencia del modelo original antes de uso comercial.
- Sin garantías de soporte, mantenimiento ni actualizaciones por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/kuikuisven/Qwen4-35B-A3B-oathburn-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
