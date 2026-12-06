# alibayram/Magibu4Processor

## Resumen

Magibu4Processor es un procesador multimodal orientado al turco construido a partir del tokenizer y el pipeline de preprocesamiento de Gemma 4 31B, el modelo de Google. Lo desarrolla el usuario alibayram y se publica bajo licencia Apache 2.0. No es un modelo generativo completo, sino un conjunto de ficheros de tokenizer y processor (tokenizer.json, tokenizer_config.json, processor_config.json) acompanados de mapas de identificadores que permiten trasvasar los pesos de un checkpoint Gemma original a un vocabulario modificado.

El problema que aborda es la ineficiencia del tokenizer original de Gemma para el turco: el vocabulario de Gemma 4 31B se poda eliminando 77.144 entradas y se anaden 19.800 piezas nuevas de turco, dando un vocabulario final de 204.800 entradas (185.000 retenidas mas 19.800 nuevas). Segun las mediciones del autor, esto reduce un 20,54 % el numero de tokens en un agregado de 16.196 ejemplos turcos, a costa de un incremento del 4,39 % en ingles FLORES-200 y del 1,74 % en codigo.

Es relevante ahora porque demuestra una via de adaptacion linguistica de subpalabra sobre un modelo multimodal de 31B sin reentrenar el vocabulario desde cero: conserva el orden de reglas BPE, la cobertura Unicode, el byte fallback y los tokens especiales, y proporciona los mapas de IDs necesarios para la inicializacion de un checkpoint adaptado. El modelo generativo completo con este vocabulario aun no esta publicado en el repositorio; solo el processor y los mapas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Processor y tokenizer BPE para Gemma 4 31B (multimodal: texto, imagen, video) |
| Parametros totales | no disponible (el processor no contiene pesos de modelo; el modelo base es Gemma 4 31B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el processor no se cuantiza; aplica al checkpoint futuro) |
| Idiomas soportados | tr, en (con cobertura Unicode y byte fallback heredados de Gemma) |
| Licencia | Apache 2.0 |
| Formato de pesos | tokenizer.json, tokenizer_config.json, processor_config.json, config.json, generation_config.json; mapas de IDs en JSON |

## Arquitectura y entrenamiento

El componente es un tokenizer BPE con 389.684 reglas validas, derivado del vocabulario de Gemma 4 31B mediante poda por cobertura sobre corpus turcos, multilingues y de codigo. Se conservan 185.000 entradas originales (IDs 0-184999) y se anaden 19.800 piezas turcas (IDs 185000-204799). La seleccion de candidatos priorizo formas cotidianas frecuentes, contextos diversos y piezas que fusionan dos fragmentos en tokenizaciones reales de Gemma. Se mantuvieron el orden de reglas BPE original, la cobertura de caracteres Unicode, el byte fallback y los tokens especiales.

Las piezas turcas nuevas provienen de NC Turkish BPE 128K de Nesibe. El autor verifico el processor con Transformers 5.26.0 y comprobo los parches de imagen, las caracteristicas de video y las de audio contra el processor original; el modelo base Gemma 4 31B carece de encoder de audio, por lo que las comprobaciones de audio se limitan al preprocesamiento y a los IDs de placeholder. No se ha realizado entrenamiento de pesos: el repositorio incluye mapas de IDs (gemma-old-to-new.json, cloner-target-to-source-ids.json, added-turkish-tokens.json, removed-gemma-tokens.json) para remapear embeddings de tokens y cualquier cabeza de salida separada antes de usar un checkpoint Gemma original con este processor.

## Capacidades

- Tokenizacion BPE de texto en turco e ingles con 204.800 entradas y 389.684 reglas.
- Preprocesamiento multimodal: parches de imagen, caracteristicas de video y placeholders de audio compatibles con el formato de entrada de Gemma 4.
- Reduccion de longitud de secuencia en turco: 20,54 % menos tokens en el agregado turco de 16.196 ejemplos.
- Preservacion de la fidelidad de decodificacion: el texto decodificado coincide con el tokenizer original en los 235.948 registros de evaluacion, sin tokens desconocidos adicionales.
- Mapas de IDs para trasvase de vocabulario (Gemma a destino y destino a Gemma), con una o dos piezas originales por entrada nueva.
- Compatibilidad con AutoProcessor de Transformers y con el backend estandar TokenizersBackend.
- No incluye generacion de texto por si mismo: requiere un checkpoint adaptado con los pesos remapeados.

## Casos de uso

- Adaptacion de un checkpoint Gemma 4 31B al turco: usar los mapas de IDs para remapear embeddings de tokens y cabeza de salida, reduciendo el coste de secuencia en inferencia turca sin reentrenar el vocabulario desde cero.
- Procesamiento de documentos turcos de gran volumen: la reduccion del 20,54 % en tokens permite procesar mas texto dentro de una misma ventana de contexto y abaratar el coste por documento en tareas de clasificacion o extraccion.
- Pipelines de traduccion turco-ingles: el tokenizer mantiene buen rendimiento en ingles FLORES-200 (penalizacion del 4,39 %), lo que permite usar el mismo processor en ambos lados del pipeline.
- Investigacion en tokenizacion multilingue: los ficheros de metricas por slice y el manifiesto de fuentes permiten reproducir y auditar la seleccion de vocabulario sobre corpus turcos, FLORES-200 y extractos de codigo.
- Preprocesamiento de entradas multimodales en turco: el processor gestiona texto, imagenes y video con el marcador de imagen de Gemma, util para prototipos de captioning o VQA en turco una vez exista el checkpoint adaptado.
- Evaluacion de segmentacion morfologica: el autor reporta el efecto en limites de raiz sobre UD Turkish (de 47,36 % a 36,01 % de recall), dato util para quien investigue tokenizacion aglutinante.
- Integracion en entornos de investigacion con requisitos de licencia permisiva: Apache 2.0 facilita el uso en proyectos academicos y comerciales con atribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de generacion en la informacion disponible. Las unicas metricas son de tokenizacion, relativas al tokenizer original de Gemma 4 31B:

| Slice de evaluacion | Tokens originales | Tokens nuevos | Cambio |
|---|---:|---:|---:|
| Turco cotidiano retenido por el autor (6.500 ejemplos) | 70.022 | 55.914 | −20,15 % |
| Turco cotidiano reciente (105 ejemplos) | 1.955 | 1.504 | −23,07 % |
| Agregado turco (16.196 ejemplos) | 314.530 | 249.911 | −20,54 % |
| Ingles FLORES-200 (1.012 ejemplos) | 27.114 | 28.303 | +4,39 % |
| Codigo (163 extractos) | 48.694 | 49.540 | +1,74 % |
| 203 configuraciones idioma-escritura FLORES no turcas | 10.544.421 | 10.552.998 | +0,08 % |

Datos adicionales: recall de limites de raiz en UD Turkish de 47,36 % a 36,01 %; las ultimas 4.800 adiciones aparecen como 1.937 tipos distintos en turco retenido y se emiten 2.951 veces; decodificacion identica en 235.948 registros.

## Requisitos de hardware

- El processor no requiere GPU: es un componente de CPU que se ejecuta con Transformers 5.26.0 o superior.
- Para usar un checkpoint Gemma 4 31B adaptado se necesita hardware acorde a un modelo de 31B: VRAM estimada de 60-65 GB en bf16/fp16, 30-35 GB en cuantizacion de 8 bits y 18-22 GB en 4 bits.
- GPU recomendadas para el checkpoint: A100 80 GB, H100 80 GB o multi-GPU con 2x RTX 4090 (24 GB cada una) en cuantizacion de 4 bits.
- En consumer GPU: posible en RTX 4090 o RTX 3090 con cuantizacion de 4 bits, con margen limitado para contexto largo.
- Despliegue del checkpoint: vLLM, TGI o llama.cpp/Ollama segun el formato de pesos final; el processor se integra via AutoProcessor.
- Latencia y throughput: no disponibles; dependen del checkpoint adaptado, que aun no se publica.

## Comparativa con modelos similares

| Modelo | Tipo | Vocabulario | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Magibu4Processor | Processor/tokenizer sobre Gemma 4 31B | 204.800 | Turco | Apache 2.0 | Hugging Face |
| Tokenizer original de Gemma 4 31B | Tokenizer multimodal | no disponible en la informacion | Multilingue general | Gemma (terminos propios) | Hugging Face |
| NC Turkish BPE 128K (Nesibe) | Tokenizer BPE turco | 128K | Turco | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento generativo para comparar con alternativas; la comparacion se limita a vocabulario, enfoque y licencia.

## Limitaciones y advertencias

- No es un modelo generativo: sin un checkpoint adaptado con pesos remapeados no produce texto; el repositorio solo contiene processor y mapas de IDs.
- La calidad downstream (generacion, razonamiento, VQA) no se ha evaluado; el autor lo indica explicitamente.
- Penalizacion en ingles (+4,39 % en FLORES-200) y en codigo (+1,74 %): no es un tokenizer neutro para esos dominios.
- Empeora el recall de limites de raiz en UD Turkish (de 47,36 % a 36,01 %), lo que puede afectar a tareas morfologicas.
- El modelo base Gemma 4 31B carece de encoder de audio; las capacidades de audio son solo de preprocesamiento.
- Riesgo de sesgos heredados del vocabulario y corpus de seleccion de Gemma y de NC Turkish BPE; no se documenta una auditoria de sesgos.
- La licencia Apache 2.0 del processor no exime de cumplir los terminos del modelo base de Google al usar un checkpoint Gemma.
- Requiere Transformers 5.26.0 para la verificacion reportada; versiones distintas pueden comportarse de forma diferente.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alibayram/Magibu4Processor
- Modelo base Gemma 4 31B: https://huggingface.co/google/gemma-4-31B
- Configuracion original de Gemma 4 31B: https://huggingface.co/google/gemma-4-31B/blob/main/config.json
- Tokenizer turco NC Turkish BPE 128K: https://huggingface.co/nesicn/nc-turkce-bpe-128k
- Metricas por slice: https://huggingface.co/alibayram/Magibu4Processor/blob/main/evaluation/token-metrics.csv
- Metricas detalladas: https://huggingface.co/alibayram/Magibu4Processor/blob/main/evaluation/metrics.json
- Comprobaciones del processor: https://huggingface.co/alibayram/Magibu4Processor/blob/main/evaluation/processor-checks.json
- Manifiesto de fuentes: https://huggingface.co/alibayram/Magibu4Processor/blob/main/evaluation/sources.json
- Mapa Gemma a IDs destino: https://huggingface.co/alibayram/Magibu4Processor/blob/main/id-maps/gemma-old-to-new.json
- Mapa IDs destino a Gemma: https://huggingface.co/alibayram/Magibu4Processor/blob/main/id-maps/cloner-target-to-source-ids.json
- Candidatos turcos anadidos: https://huggingface.co/alibayram/Magibu4Processor/blob/main/id-maps/added-turkish-tokens.json
- Entradas eliminadas de Gemma: https://huggingface.co/alibayram/Magibu4Processor/blob/main/id-maps/removed-gemma-tokens.json
- Licencia Apache 2.0: https://huggingface.co/alibayram/Magibu4Processor/blob/main/LICENSE
- Atribucion y cambios: https://huggingface.co/alibayram/Magibu4Processor/blob/main/NOTICE.md
