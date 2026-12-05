# Hailay/VEXMLM

## Resumen

VEXMLM es un modelo de lenguaje enmascarado (masked language model) basado en XLM-RoBERTa, desarrollado por Hailay, que aborda un problema concreto: la fragmentación excesiva de texto en escritura Ge'ez (empleada por el amárico y el tigriña) por parte de tokenizadores multilingües genéricos. El modelo parte de `FacebookAI/xlm-roberta-base` y le añade 30.000 subtokens del script Ge'ez fusionados directamente en el modelo SentencePiece, alcanzando un vocabulario de 280.002 entradas y 301.365.186 parámetros totales.

La relevancia del trabajo está en la metodología: no se limita a ampliar el vocabulario, sino que adapta el modelo expandido mediante preentrenamiento MLM continuado sobre corpus monolingües de amárico y tigriña. La ablación publicada demuestra que la expansión de vocabulario por sí sola degrada el rendimiento en palabras fuera de vocabulario (−7,52 puntos de accuracy), y que es el preentrenamiento continuado el que recupera esa pérdida y supera al baseline en 1,09 puntos.

Es un modelo de 12 capas, dimensión oculta 768 y 12 cabezas de atención, con 514 posiciones máximas de embedding y una ventana de entrenamiento de 256 tokens. Su licencia Apache 2.0 y su tamaño contenido lo hacen adecuado como encoder base para tareas de comprensión en lenguas de bajos recursos, no como modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLMRobertaForMaskedLM), 12 capas, hidden 768, 12 cabezas |
| Parametros totales | 301.365.186 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 514 posiciones máximas de embedding; entrenado con secuencias de 256 tokens |
| Tipos de cuantizacion | No disponible (el autor no publica variantes cuantizadas; al ser safetensors fp32/bf16 es convertible a int8 y a GGUF mediante herramientas estándar) |
| Idiomas soportados | Amárico (am) y tigriña (ti) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer estándar de XLM-RoBERTa con cabeza de modelado de lenguaje enmascarado. La innovación principal reside en el tokenizador: los 30.000 nuevos tokens Ge'ez se fusionan nativamente dentro del modelo SentencePiece en lugar de añadirse como `added_tokens` de Hugging Face. El autor documenta la razón técnica: al añadirlos como tokens extra, el matcher de tokens añadidos se ejecuta antes de la segmentación SentencePiece y emite el marcador de frontera de palabra `▁` en mitad de la palabra, corrompiendo la decodificación. Las nuevas filas de embedding se inicializan con la media global de la matriz existente (`global_mean`) y se entrenan durante el preentrenamiento continuado.

El entrenamiento consistió en MLM continuado sobre corpus monolingües de amárico y tigriña (200.001 y 200.000 líneas no vacías; 9,09 y 6,98 millones de caracteres respectivamente). Los hiperparámetros: longitud máxima 256, batch 32, learning rate 5e-5 con decaimiento lineal y 6% de warmup, weight decay 0,01, probabilidad de enmascaramiento 0,15, clipping de gradiente 1,0, AdamW y precisión bf16 sobre una única NVIDIA A100. Se completaron 56 de las 60 épocas configuradas; el checkpoint publicado es el mejor por pérdida de validación (3,7120 en el paso 24.808 de 26.580), con una reevaluación final de 3,7299 y perplejidad 41,67. El autor advierte que la procedencia original del corpus no está documentada, su licencia es desconocida y no se redistribuye; descarta explícitamente una atribución previa a HornMT.

## Capacidades

- Modelado de lenguaje enmascarado (fill-mask) sobre texto en amárico y tigriña en escritura Ge'ez.
- Tokenización eficiente del script Ge'ez: fertilidad de 1,4888 en amárico y 1,6928 en tigriña, frente a 2,0692 y 3,1300 de XLM-R.
- Mayor compresión de caracteres por token (3,1896 en amárico y 2,6979 en tigriña), lo que reduce coste computacional en tareas posteriores.
- Base para fine-tuning en clasificación de tokens (NER), question answering extractivo y clasificación de secuencias.
- Cobertura de vocabulario fuera de entrenamiento: los tokens añadidos concentran el 24,2% (amárico) y el 45,5% (tigriña) de la masa de tokens, lo que confirma que se usan activamente.
- No soporta tool calling ni function calling: es un encoder MLM, no un modelo instruido.
- No dispone de modo de razonamiento, visión ni audio.
- Capacidades multilingües limitadas a amárico y tigriña; el resto de idiomas de XLM-R se conserva en el vocabulario pero no se ha adaptado ni evaluado.

## Casos de uso

- Reconocimiento de entidades nombradas en amárico y tigriña: fine-tuning sobre MasakhaNER amárico o el corpus NER tigriña, aprovechando la reducción de fragmentación para mejorar la representación de entidades poco frecuentes. El autor reporta Macro-F1 de 0,7423 en amárico y 0,8219 en tigriña.
- Respuesta a preguntas extractiva en amárico: fine-tuning sobre AmQA, donde el modelo alcanza EM 32,57 y F1 48,85, adecuado para asistentes de consulta sobre documentación local.
- Análisis de sentimiento en redes sociales: fine-tuning sobre AfriSenti amárico (accuracy 0,4978), útil para monitorización de opinión en plataformas donde el amárico es dominante.
- Pretokenizador de pipeline para modelos generativos: al reducir la fertilidad un 28% en amárico y un 45,9% en tigriña, sirve para construir tokenizadores derivados que abaraten el entrenamiento de LLMs en estas lenguas.
- Etiquetado de corpus y anotación semiautomática: uso del modelo como componente de preetiquetado en herramientas de anotación para lenguas Ge'ez, reduciendo el esfuerzo manual en proyectos de datos.
- Extracción de información en documentos administrativos etíopes y eritreos: clasificación de secuencias y NER sobre formularios y textos oficiales, con un encoder de 301M parámetros desplegable en una sola GPU.
- Filtrado y deduplicación semántica de corpus: generación de embeddings contextuales para agrupar documentos en amárico y tigriña antes de construir datasets de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor, fine-tuning con semillas 42–46 sobre A100-PCIE-40GB, media ± desviación estándar:

| Tarea | Dataset | Metrica | VEXMLM |
|---|---|---|---|
| NER | MasakhaNER amárico | Accuracy | 0,9413 ± 0,0026 |
| NER | MasakhaNER amárico | Macro-F1 | 0,7423 ± 0,0122 |
| NER | MasakhaNER amárico | Entity-F1 | 0,6347 ± 0,0148 |
| NER | NER tigriña | Accuracy | 0,9515 ± 0,0005 |
| NER | NER tigriña | Macro-F1 | 0,8219 ± 0,0069 |
| NER | NER tigriña | Entity-F1 | 0,7282 ± 0,0079 |
| QA | AmQA | EM | 32,57 ± 0,77 |
| QA | AmQA | F1 | 48,85 ± 0,96 |
| QA | TIGQA | EM | 2,39 ± 0,82 |
| QA | TIGQA | F1 | 9,76 ± 0,97 |
| SA | AfriSenti amárico | Accuracy | 0,4978 ± 0,0331 |
| SA | AfriSenti amárico | Macro-F1 | 0,4971 ± 0,0193 |
| QA (diagnóstico) | TiQuAD | EM | 50,24 ± 0,48 |
| QA (diagnóstico) | TiQuAD | F1 | 58,90 ± 0,66 |

Ablación de accuracy en palabras fuera de vocabulario (NER tigriña, 4 configuraciones × 5 semillas, mismo conjunto de 3.491 de 4.677 tipos de palabra):

| Configuracion | OOV Acc. (%) | Delta |
|---|---|---|
| XLM-R baseline | 94,57 ± 0,16 | — |
| + VocabExp (init aleatoria) | 87,04 ± 0,20 | −7,52 |
| + VocabExp (init media) | 87,63 ± 0,14 | +0,59 |
| + Preentrenamiento continuado | 95,66 ± 0,09 | +8,02 |

Calidad del tokenizador (corpus de desarrollo de 2.588 y 2.811 frases):

| Metrica | Idioma | XLM-R | VEXMLM |
|---|---|---|---|
| Fertilidad (subpalabras/palabra) | Amárico | 2,0692 | 1,4888 |
| Fertilidad (subpalabras/palabra) | Tigriña | 3,1300 | 1,6928 |
| Compresión (caracteres/token) | Amárico | 2,2950 | 3,1896 |
| Compresión (caracteres/token) | Tigriña | 1,4591 | 2,6979 |
| Round-trip de palabras OOV | Amárico | 1,0000 | 1,0000 |
| Round-trip de palabras OOV | Tigriña | 0,9954 | 0,9987 |

No se han publicado comparaciones directas contra otros modelos adaptados a Ge'ez en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB de pesos más activaciones; en bf16/fp16, unos 0,6 GB.
- En cuantización int8: alrededor de 0,3 GB de pesos, holgado en cualquier GPU de consumo.
- GPU recomendadas: NVIDIA A100 (la usada en el entrenamiento), pero el modelo cabe sin problema en RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 y superiores.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 4 GB o más de VRAM, incluso en fp32.
- Despliegue: transformers con `AutoModelForMaskedLM`, vLLM para serving de encoders, TGI, y conversión a GGUF para llama.cpp u Ollama si se necesita ejecución en CPU.
- Latencia y throughput: no disponibles en la información proporcionada; con 301M parámetros y secuencias de 256 tokens, se espera un throughput alto en A100, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas Ge'ez | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VEXMLM | 301.365.186 | 514 posiciones (entrenado a 256) | Amárico y tigriña adaptados | Apache 2.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278M aprox. | 514 posiciones | Cubiertos pero con tokenización ineficiente | MIT | Hugging Face |
| XLM-R large | 560M aprox. | 514 posiciones | Cubiertos, mayor coste | MIT | Hugging Face |
| AfroXLMR-base | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

La ventaja medible de VEXMLM frente a XLM-R base es de tokenización (fertilidad un 28% menor en amárico y un 45,9% menor en tigriña) y de accuracy OOV en NER tigriña (95,66 frente a 94,57). No se dispone de comparaciones publicadas con AfroXLMR ni con otros modelos específicos de Ge'ez en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo MLM, no un modelo generativo ni instruido: no responde a prompts ni sigue instrucciones sin fine-tuning específico.
- El corpus de preentrenamiento tiene procedencia no documentada y licencia desconocida; aunque los pesos se publican bajo Apache 2.0, la cadena de derechos sobre los datos de entrenamiento no está aclarada.
- El rendimiento en tigriña para QA es muy bajo (EM 2,39, F1 9,76) y se apoya en un conjunto de desarrollo de solo 67 preguntas, insuficiente para sostener una afirmación de calidad en esa tarea.
- El análisis de sentimiento en amárico está en el umbral del azar (accuracy 0,4978), lo que sugiere que la tarea o el dataset no se benefician de este encoder tal como está configurado.
- La ablación de +8,02 puntos atribuida al preentrenamiento continuado incluye el efecto de 56 épocas adicionales de entrenamiento; el autor reconoce que no se ejecutó una rama sin expansión de vocabulario con el mismo presupuesto para separar ambos efectos.
- La ventana de entrenamiento es de 256 tokens, muy por debajo de las 514 posiciones máximas del embedding; el rendimiento en documentos largos puede degradarse.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de predicciones erróneas en fill-mask fuera de los dominios del corpus.
- No se han publicado evaluaciones de sesgo; se desconoce el comportamiento del modelo en variedades dialectales distintas de las representadas en el corpus.
- Uso comercial permitido por Apache 2.0, pero conviene revisar la procedencia de los datos si el modelo se redistribuye como parte de un producto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hailay/VEXMLM
- Implementación oficial: https://github.com/hailaykidu/VEXMLM
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
