# claaat/mDeBERTa-v3-base-mnli-xnli-onnx-int8

## Resumen

mDeBERTa-v3-base-mnli-xnli-onnx-int8 es una versión cuantizada a int8 y exportada a ONNX del modelo MoritzLaurer/mDeBERTa-v3-base-mnli-xnli, publicada por el usuario claaat. Se trata de un modelo de clasificación de texto multilingüe para zero-shot classification, es decir, permite asignar etiquetas definidas por el usuario en tiempo de inferencia sin necesidad de entrenamiento adicional. La cuantización a 8 bits reduce el tamaño de los pesos de 1.116 MB (ONNX en precisión completa) a 444 MB, manteniendo una precisión de 61,0% frente al 61,4% del original en el conjunto de evaluación propio del autor.

El modelo está pensado para ejecutarse en CPU mediante ONNX Runtime o transformers.js, lo que facilita su despliegue en entornos sin GPU: navegadores, servidores modestos o aplicaciones de escritorio. Soporta ocho idiomas (árabe, alemán, inglés, español, francés, hindi, ruso y chino) y se distribuye con licencia MIT. Su relevancia radica en ofrecer una alternativa ligera y sin dependencias de PyTorch para tareas de clasificación zero-shot en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2, base) |
| Parametros totales | No disponible (modelo base mDeBERTa-v3-base; el repo ocupa 0,5 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en inferencia) |
| Tipos de cuantizacion | int8 (ONNX quantized) |
| Idiomas soportados | Árabe, alemán, inglés, español, francés, hindi, ruso, chino |
| Licencia | MIT |
| Formato de pesos | ONNX (model_quantized.onnx), transformers.js |

## Arquitectura y entrenamiento

El modelo deriva de mDeBERTa-v3-base-mnli-xnli, un encoder DeBERTa-v2 de tamaño base entrenado originalmente por MoritzLaurer para inferencia de lenguaje natural (NLI) multilingüe y zero-shot classification. La versión publicada por claaat aplica cuantización a 8 bits y exportación a ONNX para su uso con ONNX Runtime y transformers.js. No se dispone de información detallada sobre los datos de entrenamiento del modelo base en la información proporcionada, ni sobre el proceso de cuantización más allá de la reducción de tamaño documentada (444 MB frente a 1.116 MB del ONNX completo).

La innovación principal de esta variante es la cuantización int8 que preserva la precisión del original (61,0% frente a 61,4% en el test del autor) mientras reduce el tamaño a menos de la mitad. El autor señala que la ganancia es en tamaño, no en velocidad: el archivo es solo unas 1,1 veces más rápido que el ONNX completo del original, y 1,7 veces más rápido que el modelo PyTorch en CPU.

## Capacidades

- Clasificación zero-shot de texto con etiquetas definidas por el usuario en tiempo de inferencia.
- Clasificación multilingüe en ocho idiomas (árabe, alemán, inglés, español, francés, hindi, ruso y chino).
- Inferencia de lenguaje natural (NLI) como tarea base.
- Ejecución en CPU sin GPU mediante ONNX Runtime, transformers.js o Optimum.
- Integración en JavaScript (transformers.js) y Python (onnxruntime, tokenizers, optimum).
- No requiere entrenamiento ni ajuste fino para nuevas etiquetas.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Clasificación de correos de soporte: el modelo permite etiquetar tickets entrantes con categorías como "facturación", "técnico" o "devoluciones" sin entrenamiento previo, ejecutándose en CPU en servidores modestos.
- Moderación de reseñas y comentarios: asignar etiquetas de sentimiento o temática a reseñas multilingües en tiempo real, aprovechando el soporte de ocho idiomas y el bajo consumo de recursos.
- Enrutamiento de noticias por tema: clasificar artículos en categorías como ciencia, viajes, política o deportes con etiquetas configurables, útil en agregadores de contenido.
- Clasificación en navegador: mediante transformers.js, el modelo puede ejecutarse en el cliente para tareas de etiquetado sin enviar datos a un servidor, reduciendo la latencia y protegiendo la privacidad.
- Filtrado de contenido en pipelines de datos: etiquetar grandes volúmenes de textos cortos en procesos batch con ONNX Runtime en CPU, sin necesidad de infraestructura GPU.
- Clasificación de consultas en chatbots: determinar la intención del usuario entre un conjunto de etiquetas predefinidas antes de derivar la conversación a un flujo específico.
- Análisis de encuestas abiertas: categorizar respuestas de texto libre en múltiples idiomas con etiquetas definidas por el analista, sin reentrenar el modelo.

## Benchmarks y rendimiento

El autor publica una evaluación propia con 504 frases en ocho idiomas y siete temas (ciencia/tecnología, viajes, política, deportes, salud, entretenimiento y geografía):

| Modelo | Tema correcto | Velocidad en CPU | Tamaño |
|---|---|---|---|
| Este modelo (int8 ONNX) | 61,0% | 1,7x | 444 MB |
| Archivo int8 en la carpeta del original | 33,4% | 1,8x | 339 MB |
| Original (PyTorch) | 61,4% | 1x | 558 MB (1.116 MB como ONNX) |

La velocidad se midió con frases individuales y siete etiquetas, en 12 hilos de un AMD Threadripper PRO 9975WX. No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo está diseñado para CPU.
- GPU recomendadas: no aplica (inferencia en CPU); puede ejecutarse en cualquier CPU moderna.
- Cabe en consumer GPU: sí, aunque su diseño es para CPU; el tamaño de 444 MB permite ejecución en cualquier GPU con suficiente memoria.
- Opciones de despliegue: ONNX Runtime, transformers.js, Optimum ONNX, Python con onnxruntime y tokenizers.
- Latencia y throughput: 1,7 veces la velocidad del modelo PyTorch original en CPU (12 hilos, AMD Threadripper PRO 9975WX, frases individuales con 7 etiquetas). No se proporcionan cifras absolutas de latencia.
- Nota del autor: no se probó en CPUs ARM ni en navegadores; en una CPU antigua emulada sin VNNI se obtuvieron las mismas respuestas en 200 ejemplos comparados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (int8 ONNX) | No disponible (base) | 512 tokens | 61,0% | MIT | Hugging Face, transformers.js |
| MoritzLaurer/mDeBERTa-v3-base-mnli-xnli (PyTorch) | No disponible (base) | 512 tokens | 61,4% | MIT | Hugging Face |
| Int8 ONNX en carpeta del original | No disponible (base) | 512 tokens | 33,4% | MIT | Hugging Face |

## Limitaciones y advertencias

- Precisión limitada: el propio modelo original acierta el 61,4% de las frases en el test del autor; conviene validar con textos y etiquetas propios antes de usarlo en producción.
- Escalado con el número de etiquetas: el modelo procesa el texto una vez por cada etiqueta, por lo que más etiquetas implican más tiempo de inferencia.
- Longitud de texto: el modelo lee como máximo 512 tokens y trunca el resto; la calidad solo se probó con frases individuales y pares cortos.
- Hardware no probado: no se evaluó en CPUs ARM ni en navegadores; en una CPU antigua emulada sin VNNI se obtuvieron las mismas respuestas en 200 ejemplos comparados.
- Cambios en casos límite: cuando dos etiquetas encajan de forma similar, el archivo cuantizado puede cambiar la etiqueta elegida respecto al original (el texto de la model card se corta en este punto).
- Riesgo de alucinación: no aplica de forma directa en clasificación, pero las etiquetas asignadas pueden ser incorrectas en textos ambiguos o fuera de dominio.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero se recomienda revisar los términos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/claaat/mDeBERTa-v3-base-mnli-xnli-onnx-int8
- Modelo base: https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-mnli-xnli
- Carpeta ONNX del original: https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-mnli-xnli/tree/main/onnx
- Página de evaluación: EVALUATION.md (incluida en el repositorio del modelo)
