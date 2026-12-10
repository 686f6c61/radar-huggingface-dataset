# LABR-PEFT-Sent-Benchmark/CAMeLBERT_dora_25-shot_seed_456

## Resumen

CAMeLBERT_dora_25-shot_seed_456 es un adaptador PEFT (concretamente LoRA, con la variante DoRA indicada en el nombre del repositorio) publicado por el usuario LABR-PEFT-Sent-Benchmark sobre el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix. Se trata, por tanto, de un checkpoint de ajuste fino paramétricamente eficiente orientado a una tarea de clasificación de sentimiento en árabe, entrenado con un régimen de 25 ejemplos por clase (few-shot) y una semilla concreta (456). No es un modelo generativo ni un modelo de propósito general: es un artefacto experimental de evaluación.

El modelo base CAMeLBERT Mix es un BERT-base entrenado por CAMeL Lab (Universidad de Nueva York en Abu Dabi) sobre grandes corpus árabes que combinan texto clásico, dialectal y moderno estándar. El adaptador hereda la arquitectura transformer encoder de BERT-base y su tokenizador árabe, y añade un pequeño conjunto de pesos entrenados para la tarea concreta de sentimiento. El repositorio no incluye pesos completos, sino únicamente los del adaptador, por lo que su tamaño es prácticamente nulo (0,0 GB).

La relevancia de esta ficha es limitada y de carácter metodológico: forma parte de un conjunto de ejecuciones de un benchmark de clasificación de sentimiento con PEFT, útil para reproducir experimentos de few-shot learning y para comparar variantes de adaptación (LoRA frente a DoRA) sobre modelos árabes. No está pensado para su uso en producción ni como modelo de referencia de capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base) con adaptador PEFT tipo LoRA/DoRA |
| Parametros totales | Modelo base BERT-base: aproximadamente 110 millones; adaptador: no disponible (repo de 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de BERT-base; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | Árabe (heredado del modelo base CAMeLBERT Mix); no confirmado explícitamente en la model card |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre CAMeL-Lab/bert-base-arabic-camelbert-mix, un BERT-base de 12 capas y 768 dimensiones ocultas entrenado con corpus árabes heterogéneos (clásico, dialectal y moderno estándar). La técnica de adaptación es PEFT con LoRA, y el nombre del repositorio sugiere el uso de DoRA (weight-decomposed low-rank adaptation), una variante que descompone los pesos en magnitud y dirección para mejorar la estabilidad del ajuste fino con pocos ejemplos. La model card no documenta hiperparámetros, rango del adaptador, alpha ni capas objetivo.

El entrenamiento se realizó en régimen de 25 ejemplos por clase (25-shot) con la semilla 456, lo que indica un experimento de evaluación few-shot reproducible dentro de un benchmark de sentimiento. No se especifican el dataset de entrenamiento, el número de épocas, la tasa de aprendizaje ni si hubo búsqueda de hiperparámetros. La model card es una plantilla sin rellenar, por lo que no hay información sobre composición de datos, preprocesado ni procedimiento de evaluación.

## Capacidades

- Clasificación de sentimiento en árabe (tarea para la que fue ajustado el adaptador), presumiblemente binaria o de pocas clases; el número exacto de etiquetas no está documentado.
- Representaciones contextuales del árabe heredadas de CAMeLBERT Mix, que cubre árabe moderno estándar, dialectal y clásico.
- No soporta generación de texto, tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No dispone de modo thinking, visión, audio ni multimodalidad.
- Capacidad multilingüe limitada al árabe; el modelo base no está entrenado para otros idiomas de forma significativa.
- Uso previsto como adaptador de clasificación, no como modelo conversacional.

## Casos de uso

- Evaluación de técnicas PEFT en árabe: sirve como punto de comparación reproducible (semilla 456, 25-shot) frente a otras ejecuciones del mismo benchmark para medir el efecto de LoRA frente a DoRA en tareas de sentimiento.
- Análisis de sentimiento en redes sociales árabes: el adaptador puede clasificar opiniones en dialectos árabes, un dominio donde CAMeLBERT Mix rinde mejor que modelos multilingües genéricos, siempre que se valide su precisión en el dominio concreto.
- Moderación de comentarios en foros y plataformas de contenido en árabe: filtrado de mensajes negativos o tóxicos mediante clasificación de polaridad, con la cautela de que el adaptador fue entrenado con muy pocos ejemplos.
- Investigación en few-shot learning: reproducción de experimentos con 25 ejemplos por clase para estudiar la varianza entre semillas y la estabilidad de los adaptadores de bajo rango.
- Prototipado rápido de clasificadores árabes: al ser un adaptador ligero, se puede cargar sobre el modelo base en entornos con recursos limitados para validar una idea antes de invertir en un ajuste completo.
- Docencia y formación en PEFT: ejemplo práctico de cómo se publica y versiona un adaptador LoRA/DoRA con la librería PEFT y transformers, útil en talleres sobre ajuste eficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, F1 ni comparaciones con otras ejecuciones del benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa prácticamente nada; el modelo base BERT-base en fp32 requiere alrededor de 440 MB, y en fp16 alrededor de 220 MB, más el overhead de activaciones y del framework.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior ejecuta el modelo sin problemas. Para lotes grandes, una A100 o H100 aporta margen pero no es necesaria.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más de VRAM, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el modelo base), vLLM no aplica de forma directa para clasificación con adaptadores, llama.cpp no soporta este formato de adaptador, y TGI no está orientado a este caso. La vía natural es un script de transformers con `PeftModel.from_pretrained`.
- Latencia y throughput: no disponibles; al tratarse de BERT-base, la latencia por petición en GPU moderna sería del orden de milisegundos, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMeLBERT_dora_25-shot_seed_456 (este) | Base ~110 M + adaptador | 512 (heredado) | Clasificación de sentimiento árabe, 25-shot | No disponible | Hugging Face, repo vacío de tamaño |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | ~110 M | 512 | Modelo base árabe, ajustable | No disponible en esta ficha | Hugging Face |
| Otros adaptadores del mismo benchmark (otras semillas/variantes) | Base ~110 M + adaptador | 512 | Clasificación de sentimiento árabe | No disponible | Hugging Face |
| MARBERT (UBC-NLP) | ~160 M | 512 | Modelo base árabe dialectal | No disponible en esta ficha | Hugging Face |

La comparación de rendimiento entre estas alternativas no está disponible porque no se han publicado métricas para este adaptador.

## Limitaciones y advertencias

- El adaptador se entrenó con solo 25 ejemplos por clase, por lo que su generalización es muy limitada y la varianza entre semillas puede ser alta.
- La model card es una plantilla sin rellenar: no hay información sobre dataset, hiperparámetros, métricas ni uso previsto, lo que impide evaluar su calidad de forma rigurosa.
- Licencia no especificada: no se puede confirmar el uso comercial ni la redistribución; hay que consultar la licencia del modelo base CAMeLBERT Mix, que tampoco se detalla en esta ficha.
- Riesgo de sesgo heredado del corpus árabe de CAMeLBERT Mix, que puede infrarepresentar ciertos dialectos o registros.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en dominios alejados del entrenamiento.
- No debe usarse como modelo conversacional ni para tareas generativas: es un clasificador encoder con un adaptador específico.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- Fecha de creación futura (2026-12-10) en los metadatos, lo que puede indicar un artefacto de automatización o un error de registro.

## Enlaces

- Hugging Face: https://huggingface.co/LABR-PEFT-Sent-Benchmark/CAMeLBERT_dora_25-shot_seed_456
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Paper de LoRA (referenciado en los tags): https://arxiv.org/abs/1910.09700
- Documentación de PEFT: https://huggingface.co/docs/peft
- CAMeL Lab: https://camel-lab.github.io/
