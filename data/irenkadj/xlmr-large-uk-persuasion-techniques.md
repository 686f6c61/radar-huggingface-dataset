# irenkadj/xlmr-large-uk-persuasion-techniques

## Resumen

`xlmr-large-uk-persuasion-techniques` es un modelo de clasificación de texto multietiqueta desarrollado por el usuario irenkadj como proyecto de curso ("Detecting Persuasion in Ukrainian Parliamentary Texts", NLP 2026). Se basa en el encoder `xlm-roberta-large` y detecta hasta 25 tecnicas de persuasion (taxonomia de la Subtarea 2 de SlavicNLP 2025) en frases de discurso parlamentario ucraniano.

El modelo resuelve un problema de clasificacion multietiqueta: cada frase puede contener cero, una o varias tecnicas de persuasion, y el modelo emite una probabilidad sigmoide independiente por tecnica, aplicando un umbral por clase ajustado en validacion. La relevancia practica es limitada por el bajo rendimiento reportado: F1 micro de 0,134 y F1 macro de 0,073 en validacion cruzada de 5 particiones, y F1 micro de 0,1276 en el conjunto de prueba en polaco.

Con 559.916.057 parametros, arquitectura transformer encoder XLM-RoBERTa large y salida multi-etiqueta, el modelo se entrenó sobre 1427 frases (345 reservadas para eleccion de epoca y umbrales), con datos privados no publicados. Es un ejemplo de modelo de investigacion con rendimiento insuficiente para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) |
| Parametros totales | 559.916.057 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de XLM-RoBERTa large, 512 tokens, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ucraniano (uk) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Tarea | Clasificacion multietiqueta de 25 tecnicas de persuasion |
| Tamano del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

El modelo parte de `xlm-roberta-large`, un encoder transformer con 559.916.057 parametros. La cabeza de clasificacion sustituye la salida original por una capa sigmoide independiente para cada una de las 25 tecnicas de persuasion de la taxonomia SlavicNLP 2025 Subtask 2. La funcion de perdida es BCE (entropia cruzada binaria) con un `pos_weight` por tecnica limitado a un maximo de 10, lo que compensa el desbalance de clases.

El entrenamiento se realizó durante 15 epocas, seleccionando la mejor epoca segun la perdida de validacion. Se usaron 1427 frases de entrenamiento y 345 frases reservadas (separadas por documento) para elegir epoca y ajustar umbrales por tecnica; cuando una tecnica tenia menos de 3 ejemplos en validacion, se fijo un umbral de 0,3. Ademas, se realizó una validacion cruzada de 5 particiones separada por documento con los mismos ajustes. Los datos de entrenamiento son privados y no se publicaron.

## Capacidades

- Clasificacion multietiqueta de texto: devuelve una probabilidad sigmoide independiente para cada una de las 25 tecnicas de persuasion.
- Deteccion de ausencia de persuasion: si ninguna tecnica supera su umbral, la frase se clasifica como sin persuasion.
- Procesamiento de texto en ucraniano, con salida por tecnica y umbral configurable por clase (`config.label_thresholds`).
- No dispone de generacion de texto, tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada: aunque el backbone XLM-RoBERTa es multilingue, el modelo se entrenó y evaluó solo en ucraniano y polaco traducido.

## Casos de uso

- Analisis exploratorio de discurso parlamentario ucraniano: aplicar el modelo sobre transcripciones para obtener una senal aproximada de presencia de tecnicas retoricas, siempre con revision humana dada la baja F1.
- Investigacion academica en procesamiento de lenguaje natural: servir como linea base reproducible (aunque con datos privados) para comparar metodos de clasificacion multietiqueta con desbalance extremo.
- Estudio de transferencia entre lenguas eslavas: el modelo fue evaluado en 460 frases polacas traducidas, por lo que puede usarse en experimentos de cross-lingual transfer dentro de ese dominio.
- Etiquetado asistido con umbral alto: configurando umbrales estrictos por tecnica, puede usarse para pre-etiquetar candidatos que un anotador humano revise y corrija.
- Filtrado de documentos para curacion de corpus: seleccionar frases con alta probabilidad de contener tecnicas concretas para construir conjuntos de datos de persuasion.
- Docencia y formacion en NLP aplicado: ejemplo didactico de clasificacion multietiqueta con BCE ponderada, umbrales por clase y validacion separada por documento.

## Benchmarks y rendimiento

| Evaluacion | Metrica | Resultado |
|---|---|---|
| Validacion cruzada 5-fold (por documento), umbral 0,3 | F1 micro | 0,134 |
| Validacion cruzada 5-fold (por documento), umbral 0,3 | F1 macro | 0,073 |
| Validacion cruzada 5-fold, umbrales ajustados | F1 micro | 0,089 |
| Validacion cruzada 5-fold, umbrales ajustados | F1 macro | 0,074 |
| Test en polaco (460 frases traducidas, etiquetas humanas) | F1 micro | 0,1276 |
| Test en polaco (460 frases traducidas, etiquetas humanas) | F1 macro | 0,0985 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible. El propio autor advierte que las puntuaciones son bajas: hay unas 600 frases persuasivas de entrenamiento repartidas entre 24 tecnicas, y `Guilt_by_Association` nunca aparece en entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB para los 559,9 M de parametros, mas el overhead de activaciones y tokenizador (del orden de 3 a 4 GB en total).
- VRAM estimada en fp16: aproximadamente 1,1 a 1,5 GB, mas overhead.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas (RTX 2060, RTX 3060, RTX 4090, etc.).
- GPU recomendadas para produccion: A100, H100 o L4 si se necesita throughput alto; RTX 4090 para inferencia local.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`, `text-classification` pipeline, TGI o vLLM para servir el encoder; `llama.cpp` no aplica al no ser un modelo generativo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `xlmr-large-uk-persuasion-techniques` | 559,9 M | no disponible (512 por backbone) | F1 micro 0,134 en CV; 0,1276 en test PL | no disponible | Hugging Face (0 descargas, 0 likes) |
| `xlm-roberta-large` (base) | 559,9 M | 512 | no aplica (encoder sin cabeza de persuasion) | MIT (según repositorio original, no confirmado aqui) | Hugging Face |
| Modelos de la Subtarea 2 SlavicNLP 2025 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa de rendimiento con alternativas especificas de clasificacion de tecnicas de persuasion en ucraniano.

## Limitaciones y advertencias

- Rendimiento muy bajo: F1 micro 0,134 y F1 macro 0,073 en validacion cruzada con umbral 0,3; 0,089 y 0,074 con umbrales ajustados. No es apto para produccion sin revision humana.
- Desbalance extremo: aproximadamente 600 frases persuasivas repartidas entre 24 tecnicas; la tecnica `Guilt_by_Association` no aparece en entrenamiento y no puede aprenderse.
- Datos de entrenamiento privados y no publicados, lo que impide reproducir el entrenamiento o auditar el conjunto.
- Licencia no disponible, lo que impide determinar si el uso comercial esta permitido.
- Entrenado y evaluado solo en ucraniano (y polaco traducido); el rendimiento en otras lenguas eslavas o en espanol no esta caracterizado.
- Riesgo de falsos positivos y falsos negativos alto por los umbrales bajos (0,3 por defecto cuando hay menos de 3 ejemplos en validacion).
- El backbone XLM-RoBERTa large limita la entrada a 512 tokens, aunque este dato no aparece confirmado en la model card.
- Modelo de investigacion con 0 descargas y 0 likes en el Hub; no hay evidencia de uso o mantenimiento posterior.

## Enlaces

- Hugging Face: https://huggingface.co/irenkadj/xlmr-large-uk-persuasion-techniques
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
