# jiangjiang01/distilbert-emotion-hw

## Resumen

`jiangjiang01/distilbert-emotion-hw` es un modelo de clasificación de texto basado en `distilbert-base-uncased`, ajustado (fine-tuning) para reconocer seis emociones en inglés: `sadness`, `joy`, `love`, `anger`, `fear` y `surprise`. Lo publica el usuario `jiangjiang01` como trabajo de un curso (AI Fundamentals HW2) sobre el dataset `dair-ai/emotion`, y se distribuye con licencia Apache 2.0.

El modelo tiene 66.958.086 parámetros y un tamaño de repositorio de 0,3 GB en formato safetensors. Con 0 descargas y 0 likes en el Hub, es un artefacto académico de bajo perfil, pensado para textos cortos de redes sociales en inglés y no para inferencia de alto riesgo sobre personas, según indica el propio autor.

Su relevancia práctica es limitada pero concreta: sirve como ejemplo reproducible de un pipeline de clasificación emocional con DistilBERT, con hiperparámetros documentados (learning rate 2e-05, 2 épocas, batch size 8, semilla 42) y métricas de validación reportadas (accuracy 0,9415 y F1 ponderado 0,9413).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT) |
| Parametros totales | 66.958.086 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (DistilBERT base usa tipicamente 512 tokens, pero no se confirma en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas obtenido por destilacion de BERT-base, y le anade una cabeza de clasificacion para seis clases de emocion. El ajuste se realizo sobre el dataset `dair-ai/emotion`, compuesto por textos cortos en ingles etiquetados con las seis emociones indicadas.

Los hiperparametros del mejor run documentado (`lower_lr_2epochs`) son: learning rate 2e-05, 2 epocas, batch size de entrenamiento 8 y semilla aleatoria 42. El autor indica que cada run comparado partio del mismo checkpoint preentrenado. No se documentan tecnicas adicionales como RLHF, DPO, decodificacion especulativa ni atencion lineal; no hay informacion sobre el numero total de tokens de entrenamiento ni sobre la composicion detallada del dataset mas alla de su identificador en el Hub.

## Capacidades

- Clasificacion de texto en ingles en seis clases de emocion: `sadness`, `joy`, `love`, `anger`, `fear` y `surprise`.
- Procesamiento de textos cortos, orientado a publicaciones de redes sociales en ingles.
- Inferencia de etiqueta unica por fragmento de texto (pipeline `text-classification`).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: solo ingles.
- No tiene vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Analisis de sentimiento y emociones en redes sociales: el modelo clasifica publicaciones cortas en ingles en una de las seis emociones, adecuado para estudios de opinion o monitorizacion de marca a pequena escala.
- Moderacion de contenido en comunidades en ingles: puede marcar mensajes con alta probabilidad de `anger` o `fear` para revision humana, aunque no debe usarse como unico criterio de decision.
- Investigacion academica y docencia: sirve como referencia reproducible de un pipeline de fine-tuning de DistilBERT con hiperparametros y metricas documentados.
- Etiquetado asistido de datasets: puede preanotar corpus de textos cortos en ingles antes de una revision manual, reduciendo el coste de anotacion.
- Analisis de encuestas abiertas: clasifica respuestas breves en ingles por emocion predominante para agregar resultados por categoria.
- Prototipado de chatbots con deteccion emocional: puede integrarse como modulo auxiliar que adapta la respuesta del sistema segun la emocion detectada en el turno del usuario.
- Filtrado de resenas de productos: permite segmentar resenas cortas en ingles por emocion para priorizar las negativas o las de queja.

## Benchmarks y rendimiento

Los unicos datos disponibles son los de validacion reportados por el autor para el run `lower_lr_2epochs`:

| Metrica | Valor |
|---|---|
| Accuracy (validacion) | 0,9415 |
| F1 ponderado (validacion) | 0,9413 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (66,9 M de parametros, ~268 MB de pesos) y aproximadamente 130-270 MB en fp16 o int8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, y tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: pipeline de `transformers`, `text-classification` en el Hub, exportacion a ONNX, y servidores de inferencia como TGI o vLLM (aunque para un modelo de este tamano la ganancia frente a `transformers` es marginal).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por muestra en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jiangjiang01/distilbert-emotion-hw` | 66,9 M | no disponible | Clasificacion de emociones (6 clases, en) | Apache 2.0 | Hugging Face (0 descargas) |
| `distilbert-base-uncased` | 66,9 M | 512 tokens (tipico) | Modelo base sin cabeza de clasificacion | Apache 2.0 | Hugging Face |
| `bhadresh-savani/distilbert-base-uncased-emotion` | ~66,9 M | 512 tokens (tipico) | Clasificacion de emociones (6 clases, en) | Apache 2.0 | Hugging Face |
| `j-hartmann/emotion-english-distilroberta-base` | ~82 M | 512 tokens (tipico) | Clasificacion de emociones (7 clases, en) | MIT | Hugging Face |

La comparativa se basa en caracteristicas conocidas de esos modelos; no se dispone de resultados de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al entrenarse sobre `dair-ai/emotion` (textos cortos de redes sociales) hereda los sesgos de ese corpus.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la clasificacion puede ser erronea en textos ambiguos, sarcasticos o fuera de dominio.
- Limitaciones de contexto o idioma: solo ingles y orientado a textos cortos de redes sociales; no se garantiza rendimiento en textos largos, formales o de otros dominios.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor indica explicitamente que el modelo es para coursework y no para inferencia de alto riesgo sobre individuos.
- Caveats para produccion: 0 descargas y 0 likes en el Hub, sin evaluacion independiente; las metricas son de validacion del propio autor y no hay test set reportado. No debe usarse como unico criterio en decisiones que afecten a personas (seleccion, moderacion automatica, diagnostico).

## Enlaces

- Hugging Face: https://huggingface.co/jiangjiang01/distilbert-emotion-hw
- Dataset: https://huggingface.co/datasets/dair-ai/emotion
- Modelo base: https://huggingface.co/distilbert-base-uncased
