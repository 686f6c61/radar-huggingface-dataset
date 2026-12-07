# Ayaab/intent-judge-gemma4-e4b

## Resumen

Ayaab/intent-judge-gemma4-e4b es un clasificador de evaluación de traducción (translation judge) construido sobre el modelo base google/gemma-4-E4B mediante LoRA y una cabeza MLP de clasificación. No es un generador: recibe un par formado por una frase en hindi (en escritura devanagari, transcripción literal del habla) y su traducción al inglés, y devuelve una única probabilidad calibrada de que la traducción inglesa preserve el significado del hablante. El modelo está entrenado, no guiado por prompt, lo que lo diferencia de los enfoques de LLM-as-a-judge basados en instrucciones.

El problema que resuelve es el cuello de botella de evaluar miles de traducciones por experimento: un LLM juez guiado por prompt es lento, devuelve etiquetas discretas (lo que provoca empates entre sistemas cercanos) y requiere parseo de la salida. Este clasificador hace un único forward pass por par, produce una puntuación real ordenable y calibrada, y no necesita parseo. El precio es que solo conoce los tipos de error con los que fue entrenado y que los datos de entrenamiento no se han publicado.

El repositorio contiene dos checkpoints (solo LoRA y cabeza, 1,1 GB), el código de entrenamiento y carga, y los pesos base son los públicos de google/gemma-4-E4B. La licencia es Apache 2.0 y los idiomas declarados son hindi e inglés. Es un modelo muy especializado, de nicho, orientado a pipelines de evaluación de traducción automática más que a uso conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma-4 E4B) + LoRA r64 + cabeza MLP de clasificación (LayerNorm, 512 unidades, GELU, 1 salida) |
| Parametros totales | No disponible (el repo solo contiene adaptadores LoRA y cabeza; pesos base en google/gemma-4-E4B) |
| Parametros activos | No disponible |
| Longitud de contexto | Máximo 544 tokens por par (pares más largos se descartan, nunca se truncan) |
| Tipos de cuantizacion | No disponible (entrenado en bf16; el código de inferencia soporta CPU y CUDA) |
| Idiomas soportados | Hindi (hi) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | lora.pt (516 tensores), heads.pt, args.json, meta.json, calibration.json (PyTorch/peft) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B, un transformer decoder, sobre el que se aplica LoRA de rango 64 (alpha 128, dropout 0.05) en todas las proyecciones de atención y MLP del decoder de texto. La entrada tiene el formato `Hindi: <hi>\nEnglish: <en>`; se toma el estado oculto del último token real y se pasa por una cabeza MLP que produce un único logit. La probabilidad final es `p = sigmoid(logit / T)`, con temperatura T ajustada solo sobre el conjunto de desarrollo y aplicada sin cambios al resto de conjuntos.

El entrenamiento usa grupos en lugar de filas: cada grupo contiene una frase fuente con su traducción de referencia, dos reescrituras fieles que difieren en forma y tres versiones corrompidas que se parecen mucho, cada una a lo largo de una dimensión de error nombrada (negación invertida, roles intercambiados, modalidad cambiada, condición omitida o inventada, pregunta frente a afirmación, referencia rota, corrección perdida, rechazo o confirmación). La pérdida combina entropía cruzada binaria puntual con un término de margen por pares dentro de cada grupo, de modo que toda fila fiel debe puntuar por encima de toda fila corrupta de la misma fuente. Las filas corruptas se ponderan con `min(4, sqrt(n_max / n_dim))`. Se usan 3 épocas, 16 grupos por paso, bf16, una H100, con acumulación exacta de gradiente y calentamiento de cabeza durante los primeros 50 pasos (solo entrena la cabeza sobre características separadas).

El segundo checkpoint incorpora layer looping: las capas 8 a 21 del decoder se ejecutan dos veces con los mismos pesos y el mismo LoRA, aumentando la profundidad de cómputo sin parámetros adicionales. Este checkpoint se entrenó además con 50 grupos escritos para modos de fallo específicos y 89 grupos del split de entrenamiento de un conjunto independiente, repetidos tres veces. El baseline usa 3.600 grupos (21.600 filas). El mejor checkpoint se selecciona por AUC de desarrollo.

## Capacidades

- Clasificación binaria de fidelidad semántica de traducciones hindi-inglés: devuelve una probabilidad calibrada de que el inglés preserve el significado del hindi.
- Detección de cambios de significado concretos: negación invertida, roles intercambiados, modalidad alterada, condiciones omitidas o inventadas, pregunta frente a afirmación, referencias rotas, correcciones perdidas, rechazo o confirmación.
- Tolerancia a variaciones de forma que no cambian el significado: redacción, orden de palabras, división de frases, muletillas y tartamudeos eliminados.
- Puntuación real ordenable y calibrada (logit y `p_intent_cal`), útil para comparar sistemas de traducción.
- Inferencia en un solo forward pass por par, sin generación ni parseo de salida.
- Ejecución en CPU y CUDA mediante el script `code/score.py`.
- No soporta tool calling, function calling, agentes, visión ni audio: es un clasificador, no un generador.

## Casos de uso

- Evaluación a gran escala de sistemas de traducción hindi-inglés: puntuar miles de pares por experimento con un forward pass por par, ordenando sistemas por probabilidad calibrada en lugar de por etiquetas discretas que empatan.
- Control de calidad en pipelines de subtitulado o transcripción: filtrar traducciones con probabilidad baja de preservar el significado antes de publicarlas.
- Detección de errores críticos en dominios sensibles: identificar negaciones invertidas o roles intercambiados en traducciones de declaraciones, testimonios o comunicaciones oficiales.
- Comparación A/B de versiones de un traductor: usar la puntuación continua para decidir qué versión conserva mejor el significado en cada par.
- Investigación en traducción automática: medir la generalización de un juez entrenado frente a uno guiado por prompt, con métricas de AUC y precisión por pares.
- Anotación asistida: priorizar pares dudosos para revisión humana, aprovechando que el modelo solo necesita un forward pass y funciona en CPU.
- Monitorización en producción: integrar el script de puntuación en un pipeline que marque traducciones con `p_intent_cal` por debajo del umbral de 0,5.

## Benchmarks y rendimiento

Resultados publicados por el autor (AUC / precisión por pares dentro de grupo / precisión con umbral 0,5 tras calibración). Ejecuciones únicas, sin repeticiones de semilla.

| Conjunto (filas) | baseline | layerloop |
|---|---|---|
| dev (1.200) | 0,997 / 0,997 / 0,973 | 0,990 / 0,989 / 0,957 |
| held-out A (1.800) | 0,996 / 0,999 / 0,979 | 0,993 / 0,996 / 0,969 |
| held-out B (600) | 0,994 / 0,997 / 0,977 | 0,994 / 0,997 / 0,970 |
| probe 1 (300) | 0,998 / 0,998 / 0,977 | 0,991 / 0,984 / 0,960 |
| probe 2 (300) | 0,983 / 0,982 / 0,923 | 0,977 / 0,982 / 0,940 |
| independent set (170) | 0,954 / 0,960 / 0,894 | 0,991 / 0,970 / 0,953 |

Lectura del autor: los dos checkpoints difieren en dos cosas (el bucle y los grupos extra de entrenamiento, que incluyen datos del split de entrenamiento del conjunto independiente), por lo que la mejora en el conjunto independiente no puede atribuirse al bucle. En los conjuntos construidos como los datos de entrenamiento, el baseline es al menos igual de bueno. La caída del baseline de los conjuntos propios al independiente (AUC de 0,997 a 0,954) es la medida honesta de generalización. Los checkpoints se eligieron sobre los mismos conjuntos held-out que se reportan.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base google/gemma-4-E4B cargado en bf16 más los adaptadores LoRA y la cabeza (el repo de adaptadores ocupa 1,1 GB).
- GPU recomendadas: el entrenamiento se realizó en una H100; para inferencia se puede usar CUDA o CPU. No se especifican GPU concretas de consumo.
- Cabe en CPU: el autor verificó `score.py` en CPU para ambos checkpoints sobre 18 filas de desarrollo, con diferencia máxima de logits de 0,024 (baseline) y 0,032 (layerloop) frente a los logits guardados en GPU.
- Opciones de despliegue: script propio `code/score.py` con `--device cpu` o `--device cuda`, usando torch 2.13, transformers 5.19.0, peft 0.21.3 y numpy. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Un forward pass por par; el modelo no genera tokens.
- Advertencia de carga: el checkpoint `layerloop` debe cargarse solo a través del código proporcionado, ya que el bucle se lee de `args.json`; los mismos pesos sin el bucle dieron logits desviados hasta 4,96 en la comprobación del autor.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ayaab/intent-judge-gemma4-e4b | Clasificador de fidelidad de traducción (LoRA sobre Gemma-4 E4B) | No disponible (adaptadores) | 544 tokens por par | hi, en | Apache 2.0 | Hugging Face, 0 descargas |
| LLM juez guiado por prompt (p. ej. un LLM general grande) | Generador con prompt JSON | Depende del modelo | Depende del modelo | Multilingüe | Depende del modelo | Amplia |
| Métricas automáticas tipo BLEU/COMET | Métrica de similitud/estimación | No aplica | No aplica | Multilingüe | Varía | Amplia |

El autor compara implícitamente con el enfoque de LLM juez guiado por prompt: el clasificador es más rápido (un forward pass frente a generación), devuelve una puntuación real calibrada en lugar de una etiqueta y no requiere parseo, pero solo conoce los tipos de error con los que fue entrenado. No se proporcionan comparaciones numéricas frente a BLEU, COMET u otros jueces.

## Limitaciones y advertencias

- Solo conoce los tipos de error con los que fue entrenado; errores fuera de esas dimensiones pueden pasar desapercibidos.
- Los datos de entrenamiento no se publican, lo que limita la reproducibilidad y la auditoría del sesgo.
- La generalización cae fuera de los conjuntos construidos como los datos de entrenamiento: AUC de 0,997 a 0,954 en el baseline sobre el conjunto independiente.
- Los checkpoints se eligieron sobre los mismos conjuntos held-out que se reportan, lo que puede inflar las métricas publicadas.
- El checkpoint `layerloop` incorpora datos del split de entrenamiento del conjunto independiente, por lo que su mejora en ese conjunto no es atribuible al bucle.
- Pares de más de 544 tokens se descartan, nunca se truncan; esto puede excluir frases largas.
- El checkpoint `layerloop` requiere cargarse con el código del repo; sin el bucle los logits se desvían hasta 4,96.
- Resultados de ejecuciones únicas, sin repeticiones de semilla: no hay estimación de varianza.
- Solo soporta hindi e inglés; no es un modelo generativo ni multilingüe general.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en pares ambiguos o con errores no vistos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base google/gemma-4-E4B tiene su propia licencia que debe verificarse por separado.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación externa por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Ayaab/intent-judge-gemma4-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B
