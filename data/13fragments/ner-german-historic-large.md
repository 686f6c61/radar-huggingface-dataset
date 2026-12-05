# 13fragments/ner-german-historic-large

## Resumen

ner-german-historic-large es un modelo de reconocimiento de entidades nombradas (NER) especializado en alemán histórico, desarrollado por el usuario 13fragments. Se trata de un ajuste fino del modelo base FacebookAI/xlm-roberta-large (558,8 millones de parámetros) para la tarea de token-classification, orientado a textos con tipografía Fraktur y grafías arcaicas, como la s larga (ſ). Resuelve un problema concreto: los modelos NER para alemán moderno pierden precisión cuando se aplican a periódicos, cartas y registros de los siglos XVII a XIX.

El modelo se presenta como un reemplazo directo de flair/ner-german-large, manteniendo las mismas etiquetas (PER, LOC, ORG, MISC), y ofrece múltiples vías de despliegue: transformers, Flair, ONNX Runtime en CPU y transformers.js en navegador. Su relevancia actual radica en la digitalización masiva de fondos históricos por parte de bibliotecas y archivos, donde la extracción automática de entidades es un paso previo a la vinculación con autoridades como GND o Wikidata.

La ficha se basa exclusivamente en la información publicada en la model card y en el model-index del autor; los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) con cabeza de token-classification |
| Parametros totales | 558.850.057 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa large admite hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | int8 ONNX (model_quantized.onnx, 1,4 GB; model_int8.onnx para navegador, 0,86 GB) |
| Idiomas soportados | de (alemán, incluyendo alemán histórico con Fraktur y s larga) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, pytorch, onnx |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-large, un encoder transformer multilingüe, y se ajusta para etiquetado de secuencias con cuatro tipos de entidad (PER, LOC, ORG, MISC). La innovación principal no está en la arquitectura sino en el pipeline de normalización: el tokenizador aplica normalización Unicode NFKC, de modo que la s larga (ſ) se lee como s, mientras que la herramienta tag_ner.py preserva el texto original y los offsets de caracteres. Según el autor, las 931 frases históricas de test reescritas con ſ dieron predicciones idénticas.

El entrenamiento utiliza exclusivamente datos anotados por humanos: NewsEye German (CC BY 4.0), HisGermaNER (CC BY 4.0), Europeana Newspapers NER (CC0) y GermEval 2014 (CC BY-SA 4.0). El autor indica que se entrenaron cuatro semillas y que la puerta de release se definió antes del entrenamiento y se comprobó una sola vez sobre los conjuntos de test. No se detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO, algo esperable en un modelo encoder para NER.

## Capacidades

- Reconocimiento de entidades nombradas en alemán histórico con las etiquetas PER, LOC, ORG y MISC.
- Manejo nativo de tipografía Fraktur y de la s larga (ſ) sin preprocesado manual.
- Conservación de offsets de caracteres sobre el texto original en la CLI tag_ner.py.
- Inferencia en CPU mediante ONNX Runtime con cuantización int8.
- Inferencia en navegador con transformers.js (WebGPU y WASM), sin enviar texto a un servidor.
- Compatibilidad con Flair mediante SequenceTagger.load y con el pipeline de transformers (aggregation_strategy="first").
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo discriminativo de etiquetado, no generativo.

## Casos de uso

- Digitalización de prensa histórica en bibliotecas: procesar lotes de periódicos alemanes de los siglos XVIII y XIX en Fraktur para extraer personas, lugares y organizaciones y alimentar catálogos o índices de búsqueda. El modelo supera a flair/ner-german-large en los cuatro conjuntos históricos evaluados.
- Enriquecimiento de colecciones Europeana: aplicar el modelo a los fondos de la Österreichische Nationalbibliothek (ONB) y otras instituciones para generar metadatos de entidades y facilitar la búsqueda facetada.
- Vinculación con autoridades GND o Wikidata: usar las entidades extraídas como entrada para el entity linker de la misma colección del autor, construyendo un pipeline completo de extracción y desambiguación.
- Investigación histórica y humanidades digitales: analizar redes de actores en cartas, diarios y registros administrativos, aunque el autor advierte que estos géneros no están medidos en la evaluación.
- Despliegue en el navegador para investigadores: la demo con transformers.js permite probar el modelo sobre un fragmento pegado sin instalar nada, útil para validar la calidad antes de integrarlo en un pipeline.
- Procesamiento en servidores sin GPU: la CLI tag_ner.py con ONNX int8 funciona con solo dos núcleos de CPU a unas 2 frases históricas por segundo, adecuada para lotes moderados o entornos con recursos limitados.
- Integración en pipelines de OCR posteriores: etiquetar el texto resultante de motores OCR sobre Fraktur para detectar y corregir errores de segmentación en nombres propios.

## Benchmarks y rendimiento

Resultados declarados por el autor (entity F1 exact span y tipo, PER/LOC/ORG; media ± desviación estándar de 4 semillas de entrenamiento). La comparación con flair/ner-german-large fue ejecutada por el propio autor sobre las mismas frases. Datos no verificados de forma independiente.

| Conjunto de test | Este modelo | flair/ner-german-large |
|---|---|---|
| Historical pool (SoNAR + HisGermaNER + Europeana) | 0,786 ± 0,003 | 0,680 |
| SoNAR (periódicos de Berlín) | 0,664 ± 0,007 | 0,583 |
| HisGermaNER (periódicos austriacos, 1720-1840) | 0,785 ± 0,008 | 0,663 |
| Europeana Newspapers (ONB y LFT, último 20 % reservado) | 0,816 ± 0,003 | 0,710 |
| GermEval 2014 (alemán moderno) | 0,907 ± 0,003 | 0,882 |

El model-index del autor registra valores ligeramente distintos para algunas filas (por ejemplo, 0,7883 en el pool histórico y 0,6595 en SoNAR), correspondientes a la semilla publicada. El autor reporta además una prueba específica: en 484 frases de validación de periódicos berlineses con Fraktur y s larga, el F1 de entidades es 0,776 frente a 0,754 de flair/ner-german-large.

## Requisitos de hardware

- Inferencia completa en CPU: el archivo int8 ONNX (1,4 GB) etiqueta aproximadamente 2 frases históricas por segundo en 2 núcleos de CPU (0,50 s por frase de 32,4 palabras, onnxruntime, batch 16).
- Navegador: model_int8.onnx (0,86 GB) con transformers.js rinde 0,15-0,2 s por ejemplo en WebGPU y alrededor de 1,2 s en WASM.
- VRAM estimada para GPU: no disponible en la model card; con 558,8 millones de parámetros, una inferencia en fp16 requeriría del orden de 1,2 GB de pesos más activaciones, aunque el autor no publica cifras.
- GPU recomendadas: no disponible; el modelo está optimizado para CPU y navegador, no se documentan requisitos de GPU dedicada.
- Cabe en GPU de consumo: previsiblemente sí por tamaño, pero no hay datos publicados de rendimiento en consumer GPU.
- Opciones de despliegue: transformers (pipeline token-classification), Flair (SequenceTagger), ONNX Runtime (tag_ner.py, Apache-2.0), transformers.js en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de clasificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 13fragments/ner-german-historic-large | 558,8 M | no disponible | NER alemán histórico (Fraktur, s larga) | CC BY-SA 4.0 | Hugging Face, ONNX, navegador |
| flair/ner-german-large | no disponible | no disponible | NER alemán moderno | no disponible | Hugging Face, Flair |
| XLM-RoBERTa large (base) | 558,8 M | hasta 512 tokens (estándar del modelo base) | Encoder multilingüe sin ajuste NER | MIT (modelo base) | Hugging Face |

La comparación directa con flair/ner-german-large en los cinco conjuntos de test muestra ventajas de entre 2,5 y 10,6 puntos de F1 para el modelo histórico, con la mayor diferencia en el pool histórico (0,786 frente a 0,680). No se dispone de datos comparativos con otros modelos NER históricos en la información proporcionada.

## Limitaciones y advertencias

- Las organizaciones son el tipo de entidad más débil: F1 por tipo en validación histórica de LOC 0,84, PER 0,75 y ORG 0,57.
- La mayoría de errores en validación histórica son de límites de span, según el autor.
- La evaluación se limita a texto de periódicos; cartas, diarios y registros no están medidos y su rendimiento es incierto.
- El rendimiento en CPU es modesto (unas 2 frases por segundo en 2 núcleos), lo que limita el procesamiento masivo sin GPU.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede condicionar su integración en productos propietarios.
- Solo soporta alemán; no está entrenado para otros idiomas aunque el modelo base sea multilingüe.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos y de spans mal delimitados en texto OCR ruidoso.
- No se documentan sesgos específicos más allá de las limitaciones de dominio y tipo de entidad indicadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/13fragments/ner-german-historic-large
- Demo en Spaces: https://huggingface.co/spaces/13fragments/historical-german-ner-demo
- Colección de modelos de texto alemán histórico: https://huggingface.co/collections/13fragments/historical-german-text-models-6afdf413cd8ff0d78f677296
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Modelo de referencia para comparación: https://huggingface.co/flair/ner-german-large
- Dataset GermEval 2014: https://huggingface.co/datasets/GermanEval/germeval_14
- Dataset HisGermaNER: https://huggingface.co/datasets/stefan-it/HisGermaNER
- Resultados de evaluación del autor: eval/RESULTS.md dentro del repositorio del modelo
- Prueba de s larga: eval/longs_probe.json dentro del repositorio del modelo
- Split de test de Europeana: eval/europeana_test_split.jsonl dentro del repositorio del modelo
