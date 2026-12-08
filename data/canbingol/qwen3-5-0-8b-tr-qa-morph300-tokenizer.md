# canbingol/Qwen3.5-0.8B-tr-qa-morph300-tokenizer

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino un tokenizador BPE extendido para el modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario canbingol. El objetivo es mejorar la eficiencia de tokenizacion del turco en el dominio de pregunta-respuesta (QA) mediante la incorporacion de 300 tokens objetivo derivados de un analisis morfologico con Zemberek, la herramienta de referencia para la morfologia del turco.

La extension combina la segmentacion de raices y sufijos de Zemberek con una estrategia de fusion BPE controlada de minimo desplazamiento, anadiendo 290 raices, 7 sufijos compuestos y 3 sufijos. El resultado son 410 IDs nuevos en total (incluyendo los pasos intermedios de merge), con un `max_id` de 248.486. Se conservan intactos los tokens especiales y la plantilla de chat originales de Qwen.

La relevancia practica es doble: reduce un 6,3 % el numero de tokens necesarios para procesar texto turco de QA (de 315,14 a 295,32 tokens por cada 1000 caracteres) sin degradar el rendimiento en ingles ni en codigo/JSON, y mejora la coherencia morfologica. Es una pieza de infraestructura para quien entrene o sirva modelos Qwen 3.5 en turco y quiera abaratar costes de contexto y mejorar la calidad de la segmentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE (Byte Pair Encoding) derivado del de Qwen/Qwen3.5-0.8B |
| Parametros totales | no disponible (el repositorio contiene solo el tokenizador, no pesos del modelo) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (heredada del modelo base Qwen/Qwen3.5-0.8B, no especificada en la model card) |
| Tipos de cuantizacion | no disponible (no aplica al tokenizador) |
| Idiomas soportados | tr, en |
| Licencia | no disponible |
| Formato de pesos | tokenizador (vocabulario BPE); no contiene pesos del modelo |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Tokens anadidos | 300 objetivos (290 raices, 7 sufijos compuestos, 3 sufijos); +410 IDs con merges intermedios |
| max_id resultante | 248.486 |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

El tokenizador parte del vocabulario BPE original de Qwen/Qwen3.5-0.8B y lo amplia con un procedimiento en dos fases. Primero se aplica el analisis morfologico de Zemberek sobre un corpus de QA en turco (fuentes AlicanKiraz0/Turkce-Atlas-Instruct y TFLai/Turkish-Alpaca, excluyendo el system prompt) para identificar raices y sufijos frecuentes. Despues se incorporan esos fragmentos mediante una estrategia de fusion BPE controlada de minimo desplazamiento, que evita romper segmentaciones ya validas. Se compararon dos tokenizadores candidatos como fuente de merges: alibayram/Magibu4Processor y canbingol/tr-bpe-fineweb-alan30-128k.

La innovacion principal es la preservacion de la morfologia turca: en lugar de anadir cadenas arbitrarias, se anaden unidades con significado gramatical (raices y sufijos) que respetan las fronteras morfemicas identificadas por Zemberek. La model card reporta que se mantienen identicos los tokens especiales y la plantilla de chat del modelo original, y que la verificacion round-trip es correcta en 135 de 135 casos. No se menciona entrenamiento del modelo de lenguaje subyacente; el repositorio es exclusivamente de tokenizacion.

## Capacidades

- Tokenizacion BPE optimizada para turco en dominio de pregunta-respuesta, con reduccion del 6,3 % en tokens por cada 1000 caracteres.
- Mejora de la fertilidad (tokens por palabra) de 2,43 a 2,28 en QA turco.
- Mayor proteccion de raices segun Zemberek: del 38,1 % al 45,6 % en 1.500 palabras con sufijos (+7,5 puntos).
- Mejora del F1 de frontera morfemica de Zemberek: del 33,4 % al 35,0 % (+1,6 puntos).
- Preservacion exacta del comportamiento en ingles (219,40 tokens por 1000 caracteres, 60/60 identicos) y en codigo/JSON (364,90, 4/4 identicos).
- Sin efectos secundarios detectados en turco antiguo (0 de 3.115 palabras afectadas).
- Compatibilidad con la plantilla de chat y tokens especiales de Qwen originales.
- Soporte de los idiomas tr y en.
- No incluye capacidades de generacion, razonamiento, vision ni tool calling por si mismo: estas dependen del modelo base al que se acople.

## Casos de uso

- Servicio de QA en turco sobre Qwen/Qwen3.5-0.8B: al sustituir el tokenizador se reduce el consumo de contexto un 6,3 %, lo que permite atender mas turnos o documentos mas largos con la misma ventana y abarata el coste por token en API.
- Indexacion y busqueda semantica en turco: un tokenizador que respeta raices y sufijos mejora la calidad de embeddings y de coincidencias lexicas en motores de recuperacion para corpus turcos.
- Clasificacion y extraccion de informacion en documentos turcos: la mayor proteccion de raices (45,6 %) facilita que el modelo reconozca variantes morfologicas de un mismo termino en tareas de NER o de etiquetado.
- Fine-tuning de modelos Qwen 3.5 para turco: usar este tokenizador como punto de partida reduce la longitud efectiva de las secuencias de entrenamiento y acelera el entrenamiento en corpus de QA.
- Despliegue en entornos con presupuesto de contexto ajustado: al necesitar menos tokens por el mismo texto, encaja mejor en GPUs de consumo con ventanas limitadas o en servicios con facturacion por token.
- Pipelines bilingues tr/en: mantiene intacto el rendimiento en ingles y en codigo/JSON, por lo que sirve para aplicaciones mixtas sin penalizar la parte anglosajona.
- Preprocesamiento para investigacion morfologica: util como componente reproducible para experimentos de segmentacion y analisis de morfologia turca con Zemberek.

## Benchmarks y rendimiento

Los unicos datos disponibles son las metricas de tokenizacion reportadas por el autor (evaluacion previa a FVT):

| Metrica | Qwen/Qwen3.5-0.8B (original) | Este tokenizador (+300) | Diferencia |
|---|---:|---:|---:|
| Turco QA, tokens / 1000 caracteres | 315,14 | 295,32 | -6,3 % |
| Turco QA, fertilidad (tokens / palabra) | 2,43 | 2,28 | -0,15 |
| Proteccion de raices Zemberek (1.500 palabras con sufijos) | 38,1 % | 45,6 % | +7,5 puntos |
| F1 de frontera morfemica Zemberek | 33,4 % | 35,0 % | +1,6 puntos |
| Ingles, tokens / 1000 caracteres (60/60 identicos) | 219,40 | 219,40 | 0,00 |
| Codigo / JSON, tokens / 1000 caracteres (4/4 identicos) | 364,90 | 364,90 | 0,00 |
| Efecto secundario en turco antiguo (3.115 palabras) | — | 0 / 3.115 (0,000 %) | — |
| Round-trip | 135/135 | 135/135 | OK |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el repositorio no incluye evaluacion del modelo de lenguaje.

## Requisitos de hardware

- El repositorio no contiene pesos del modelo; los requisitos de VRAM dependen del modelo base Qwen/Qwen3.5-0.8B al que se acople el tokenizador.
- Para el modelo base de 0,8 mil millones de parametros, la inferencia en FP16 requiere aproximadamente 1,6 GB de VRAM solo para pesos, mas overhead de cache KV y activaciones; en cuantizacion de 4 bits cabe holgadamente en GPUs de consumo.
- GPUs recomendadas para el modelo base: RTX 3060/4060/4090 en consumo, A100/H100 para despliegues de mayor concurrencia.
- Al anadir tokens hay que redimensionar la tabla de embeddings: la model card indica `model.resize_token_embeddings(248512, mean_resizing=False)` para alinear a multiplo de 64, ya que `max_id = 248.486` supera las 248.320 filas por defecto.
- Opciones de despliegue: transformers con AutoTokenizer, y los mismos runners que soporten el modelo base (vLLM, llama.cpp, Ollama, TGI) siempre que admitan el vocabulario extendido.
- Latencia y throughput: no disponibles; la reduccion del 6,3 % en tokens de entrada puede traducirse en una mejora proporcional en el coste de prefill para texto turco, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Tokenizador | Base | Tokens anadidos | Enfoque | Licencia |
|---|---|---|---|---|
| canbingol/Qwen3.5-0.8B-tr-qa-morph300-tokenizer | Qwen/Qwen3.5-0.8B | 300 (+410 IDs) | Zemberek + BPE controlado | no disponible |
| Qwen/Qwen3.5-0.8B (tokenizador original) | — | 0 | BPE multilingue generico | no disponible |
| canbingol/tr-bpe-fineweb-alan30-128k | no disponible | no disponible | BPE sobre FineWeb turco | no disponible |
| alibayram/Magibu4Processor | no disponible | no disponible | Procesador turco | no disponible |

La comparativa se limita a los tokenizadores citados en la model card; no se dispone de datos de rendimiento de las alternativas para establecer una comparacion cuantitativa completa.

## Limitaciones y advertencias

- Es un tokenizador, no un modelo: no genera texto ni razona por si mismo; su valor depende del modelo base al que se acople.
- La licencia no esta declarada en la informacion disponible, lo que impide confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base Qwen/Qwen3.5-0.8B y contactar con el autor.
- El redimensionado de embeddings es obligatorio antes de usar el tokenizador con el modelo base; omitirlo provoca errores de indice fuera de rango.
- Las mejoras reportadas son del autor y no han sido verificadas de forma independiente; los datos de evaluacion son previos a FVT (fine-tuning / validacion final) y pueden no reflejar el comportamiento en produccion.
- El tokenizador esta optimizado para turco de QA; su rendimiento en otros dominios turcos (legal, medico, tecnico) no esta documentado.
- Aunque no se detectaron efectos secundarios en turco antiguo, no se han evaluado otros dominios o variantes dialectales.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion ni de validacion por la comunidad.
- No se han publicado benchmarks de tareas downstream (calidad de respuesta, exactitud en QA), solo metricas de tokenizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/canbingol/Qwen3.5-0.8B-tr-qa-morph300-tokenizer
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Tokenizador candidato 1: https://huggingface.co/alibayram/Magibu4Processor
- Tokenizador candidato 2: https://huggingface.co/canbingol/tr-bpe-fineweb-alan30-128k
- Dataset de QA 1: https://huggingface.co/datasets/AlicanKiraz0/Turkce-Atlas-Instruct
- Dataset de QA 2: https://huggingface.co/datasets/TFLai/Turkish-Alpaca
- Zemberek (herramienta de morfologia turca): no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
