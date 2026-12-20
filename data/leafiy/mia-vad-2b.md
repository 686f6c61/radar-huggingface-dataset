# leafiy/mia-vad-2b

## Resumen

Mia VAD 2B es un modelo de analisis emocional en chino desarrollado por leafiy, afinado sobre el modelo base Mapika/decider-2b (a su vez derivado de Qwen3.5-2B-Base). Su proposito es resolver una limitacion habitual de los clasificadores de sentimiento: en lugar de devolver solo una etiqueta positiva, neutra o negativa, en una unica llamada responde seis preguntas sobre el texto, incluyendo las tres dimensiones del modelo psicologico VAD (valencia, activacion y dominancia), la emocion dominante y su intensidad.

Con 1.882 millones de parametros y un peso en bf16 de aproximadamente 3,8 GB, el modelo esta disenado para ser ligero y desplegable en una GPU de consumo. Su relevancia actual radica en que combina clasificacion categorica y puntuacion ordinal calibrada en un mismo esquema de preguntas, algo poco frecuente en modelos de este tamano para chino, y lo hace con licencia Apache-2.0, lo que facilita su uso comercial.

El modelo se evalua sobre dos conjuntos publicos: CVAT (2.931 frases en chino) y SMP2020-EWECT (4.998 publicaciones de Weibo), con resultados competitivos frente a su modelo hermano mia-decider-2b en modo zero-shot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Qwen3.5-2B-Base (via Mapika/decider-2b v11) |
| Parametros totales | 1.882M (1.882 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`final/model.safetensors`, bf16, ~3,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Mapika/decider-2b v11 (revision `533964da`), que a su vez es Qwen3.5-2B-Base sometido a entrenamiento supervisado, aprendizaje por refuerzo con calibracion y una etapa LoRA dentro del framework decider. Sobre esa base, leafiy realiza un afinado adicional de un epoca (1.569 pasos, 32.768 tokens por paso, learning rate 8e-6, warmup de 180 pasos), completado en aproximadamente dos horas en una RTX 4090.

Los datos de entrenamiento combinan 76.112 ejemplos de clasificacion ternaria de Mia, 42.000 textos cortos en chino con las seis etiquetas anotadas (redes sociales, comercio electronico, literatura, ambito medico, entre otros; tras repetir las emociones raras quedan 48.578), y 22.004 ejemplos genericos de decision propios de decider (aproximadamente el 15 % del total). Las etiquetas de los nuevos textos se generaron con tres modelos grandes siguiendo un mismo criterio, con revision y correccion dirigida; la emocion dominante solo se aprende cuando dos anotadores coinciden.

Una innovacion destacable es el uso de temperaturas distintas por pregunta: 1,04 para la clasificacion ternaria, 0,88 para las preguntas de puntuacion y 1,2 para la emocion dominante. Segun la model card, compartir una unica temperatura hacia subir el error de calibracion esperado de la clasificacion ternaria de 0,010 a 0,043. El modelo tambien emplea un esquema de preguntas (`questions.json`) compartido entre entrenamiento e inferencia, con soporte de CUDA Graphs para acelerar el procesamiento por lotes.

## Capacidades

- Analisis de sentimiento ternario (negativo, neutro, positivo) sobre texto en chino.
- Puntuacion de valencia en una escala de -3 a +3.
- Puntuacion de activacion (arousal) en una escala de 0 a 4.
- Puntuacion de dominancia en una escala de 0 a 4.
- Clasificacion de emocion dominante en siete clases: alegria, ira, tristeza, miedo, sorpresa, asco y sin emocion clara.
- Puntuacion de intensidad emocional en una escala de 0 a 3.
- Salida con distribucion de probabilidades por clase o por nivel, lo que permite calcular valores esperados y aplicar ajustes de temperatura.
- Incluye 22.004 ejemplos de decision generica en el entrenamiento, lo que le otorga cierta capacidad de juicio general (0,932 en las pruebas internas de decider).
- No se documenta soporte de tool calling, agentes, vision ni audio.

## Casos de uso

- Analisis de resenas de comercio electronico: el modelo devuelve en una sola llamada el sentimiento, la emocion dominante y su intensidad, lo que permite priorizar quejas por enfado real frente a quejas de baja intensidad y enrutarlas a distintos equipos de atencion.
- Atencion al cliente y retencion: la dominancia distingue entre un cliente que quiere escalar el problema (alta dominancia) y uno que ha renunciado (baja dominancia), un criterio util para decidir a quien contactar primero en una campana de recuperacion.
- Monitorizacion de redes sociales: la evaluacion sobre SMP2020-EWECT (4.998 publicaciones de Weibo, 71,1 % de precision en emocion dominante y F1 de 0,561 en la clase sorpresa) indica que el modelo es adecuado para detectar cambios de tono en conversaciones publicas en chino.
- Investigacion en psicologia y ciencias sociales: la salida VAD continua (valencia, activacion, dominancia) permite construir series temporales emocionales sobre corpus de texto, algo mas informativo que una etiqueta categorica.
- Moderacion de contenido: la combinacion de emocion dominante, intensidad y sentimiento permite marcar mensajes con ira o asco de alta intensidad para revision humana.
- Analisis de encuestas abiertas: el modelo puede procesar respuestas de texto libre en chino y agregar sentimiento y VAD por segmento de usuarios, con un rendimiento de 67 filas por segundo en RTX 4090 en bf16.
- Evaluacion de calidad de conversaciones en centros de llamadas: la intensidad y la activacion sirven para detectar interacciones que escalan emocionalmente a lo largo de una transcripcion.

## Benchmarks y rendimiento

| Metrica | mia-vad-2b | mia-decider-2b (zero-shot) |
|---|---:|---:|
| CVAT, 2.931 frases, correlacion r de valencia | 0,843 | 0,857 |
| CVAT, correlacion r de activacion | 0,549 | 0,522 |
| CVAT noticias, 1.471 frases, correlacion r de valencia | 0,791 | 0,826 |
| SMP2020-EWECT, 4.998 publicaciones de Weibo, precision | 0,711 | 0,696 |
| SMP2020-EWECT, Macro-F1 | 0,698 | 0,628 |
| SMP2020-EWECT, F1 de la clase sorpresa | 0,561 | 0,254 |

En una prueba interna de 5.372 textos cortos, mia-vad-2b clasifico correctamente 4.736 frente a 4.734 de mia-decider-2b, con una precision ternaria de 88,16 % frente a 88,12 %. En las pruebas internas de decision general de decider, mia-vad-2b obtiene 0,932 en preguntas personalizadas y 0,932 en preguntas de enrutamiento, frente a 0,935 y 0,927 de mia-decider-2b.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4 GB para los pesos, mas memoria para el contexto y las estructuras de inferencia; en la practica, entre 6 y 8 GB.
- GPU recomendadas: RTX 4090 (rendimiento medido de 67 filas por segundo en bf16 con batch 32 y CUDA Graphs), A100 o H100 para mayor margen de contexto y concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070 o superiores).
- Opciones de despliegue: el autor documenta inferencia con `torch`, `transformers>=5` (con soporte `qwen3_5`) y `decider-ai>=1.4` (version 1.5.0 usada en entrenamiento y evaluacion). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 67 filas por segundo en RTX 4090 en bf16, batch 32 y CUDA Graphs, contando cada una de las seis preguntas como una fila.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mia-vad-2b | 1.882M | no disponible | CVAT valencia r 0,843; SMP2020-EWECT precision 0,711 | Apache-2.0 | Hugging Face y ModelScope |
| mia-decider-2b | 2B (familia Qwen3.5-2B) | no disponible | CVAT valencia r 0,857; SMP2020-EWECT precision 0,696 | Apache-2.0 (segun la model card) | Hugging Face |
| Mapika/decider-2b v11 | 2B (familia Qwen3.5-2B) | no disponible | Base del afinado; no se publican metricas VAD propias | no disponible | Hugging Face |

No se han identificado en la informacion disponible otros modelos comparables de analisis emocional VAD en chino con los que contrastar.

## Limitaciones y advertencias

- El modelo solo esta entrenado y evaluado en chino; su comportamiento en otros idiomas no esta documentado.
- La correlacion de activacion en CVAT es moderada (0,549), notablemente inferior a la de valencia (0,843), por lo que las puntuaciones de arousal deben interpretarse con cautela.
- En SMP2020-EWECT la clase asco no existe; las predicciones de asco se cuentan como errores, lo que afecta a las metricas en dominios donde esa emocion si aparece.
- La emocion dominante se aprende solo cuando dos anotadores coinciden, lo que puede introducir un sesgo hacia las emociones mas faciles de etiquetar de forma consistente.
- Las etiquetas de los 42.000 textos nuevos se generaron con tres modelos grandes, no con anotacion humana directa, lo que puede propagar sesgos de esos modelos.
- Los ajustes de temperatura (1,04 para clasificacion ternaria, 0,88 para puntuaciones, 1,2 para emocion dominante) son necesarios para obtener probabilidades calibradas; usarlos de forma incorrecta degrada la calibracion.
- El modelo es un afinado especifico para tareas emocionales sobre una base de 2B; no se documenta su comportamiento en tareas generativas abiertas.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Mapika/decider-2b y de Qwen3.5-2B-Base, cuyo detalle de licencia no aparece en la informacion disponible.
- No se documenta la longitud de contexto soportada, lo que impide garantizar el rendimiento en documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/leafiy/mia-vad-2b
- Modelo base: https://huggingface.co/Mapika/decider-2b
- Pesos y configuracion en ModelScope: https://modelscope.cn/models/leafiy2/mia-vad-2b
- Codigo en GitHub: https://github.com/leafiy/mia/tree/main/models/mia-vad-2b
- Registros de evaluacion: https://github.com/leafiy/mia/tree/main/reports/mia-vad-2b
- Rubrica de puntuacion y anotacion: https://github.com/leafiy/mia/blob/main/models/mia-vad-2b/rubric.md
- Documentacion del proceso de entrenamiento: https://github.com/leafiy/mia/blob/main/docs/mia-series.md
- Repositorio principal del proyecto Mia: https://github.com/leafiy/mia
