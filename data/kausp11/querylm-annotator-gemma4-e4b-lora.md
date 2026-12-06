# Kausp11/querylm-annotator-gemma4-e4b-lora

## Resumen

QueryLM annotator es un adaptador LoRA de rango 16 (alpha 32, dropout 0,05) entrenado sobre el modelo base `google/gemma-4-E4B-it` por el usuario Kausp11. Su funcion no es la de un asistente general, sino la de un anotador de busqueda: lee un documento y decide, posicion por posicion, en que puntos una busqueda web mejoraria la prediccion del texto siguiente, y redacta la consulta correspondiente para cada uno de esos puntos. Es la herramienta que genero los bloques de busqueda de los datos de preentrenamiento y de ajuste fino del proyecto QueryLM.

El adaptador es minimo en tamano (0,14 GB, repo de 0,2 GB) y no introduce vocabulario nuevo: reutiliza los tokens nativos de herramienta de Gemma (`<|tool_call>`, `<tool_call|>`, `<|tool_response>`, `<tool_response|>`) para delimitar consultas y pasajes. Se distribuye bajo licencia Apache-2.0, aunque el modelo base subyacente tiene sus propios terminos.

Es relevante ahora por su enfoque poco habitual: en lugar de entrenar un modelo para responder con busqueda, se entrena un modelo pequeno para decidir cuando buscar y que preguntar, delegando la recuperacion y el filtrado a un pipeline externo. Esto lo convierte en una pieza util para construir corpus aumentados con busqueda o para investigar politicas de invocacion de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (modelo base Gemma 4 E4B-it); rango 16, alpha 32, dropout 0,05 |
| Parametros totales | Adaptador: no disponible (0,14 GB en safetensors); modelo base: no disponible |
| Parametros activos | No disponible (el modelo base es de la familia E4B; no se confirma si es MoE) |
| Longitud de contexto | 4.096 tokens (truncado en entrenamiento); contexto nativo del base: no disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en bfloat16; el base admite las cuantizaciones habituales) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 (adaptador); el base Gemma tiene sus propios terminos |
| Formato de pesos | safetensors (PEFT/LoRA), con `adapter_config.json` y tokenizer del base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones de atencion y feed-forward del decoder de texto del modelo base Gemma 4 E4B-it. No anade embeddings ni modifica el vocabulario: los cuatro roles de delimitacion (apertura y cierre de consulta, apertura y cierre de pasaje) se mapean a los tokens de herramienta nativos de Gemma. El objetivo de entrenamiento es la perdida de siguiente token sobre el texto del documento, las consultas, los cuatro tokens de frontera y el marcador de fin de turno; la instruccion y los pasajes no contribuyen a la perdida.

Los datos de entrenamiento son aproximadamente 10.000 articulos de Wikipedia en ingles (primeros articulos del dump de noviembre de 2023, entre 2.000 y 9.000 caracteres), anotados en dos pasadas por un modelo profesor de mayor tamano: primero marca donde una busqueda ayudaria a predecir un hecho proximo y despues redacta una consulta para cada posicion usando solo el texto precedente. Para cada consulta se recuperaron pasajes con BM25 sobre FineWeb-Edu, comprimidos a una o tres frases, sin filtro de relevancia. Se generaron unas 20 consultas por articulo, con 9.139 articulos para entrenamiento. El ajuste uso AdamW con LR pico 2e-4, warmup del 3 %, decaimiento coseno, lotes de 32 secuencias y 3 epocas (858 actualizaciones), con truncado a 4.096 tokens. Se uso el checkpoint final, no uno seleccionado por perdida de validacion.

## Capacidades

- Deteccion de posiciones donde una busqueda web aportaria informacion: calcula la probabilidad del token de apertura de consulta en cada posicion del documento.
- Generacion de consultas de busqueda: produce la consulta de forma greedy (maximo 24 tokens) condicionada al texto precedente.
- Anotacion de corpus a escala: permite procesar documentos completos aplicando umbrales de probabilidad (por ejemplo, 0,05) y espaciado minimo entre posiciones (40 caracteres).
- Integracion con pipelines de recuperacion: los pasajes recuperados se insertan despues de la consulta mediante el pipeline externo; el adaptador no genera pasajes ni los evalua.
- Uso de tokens de herramienta nativos de Gemma, sin vocabulario adicional.
- No soporta vision, audio, tool calling general ni razonamiento multi-paso fuera de su tarea de anotacion.

## Casos de uso

- Construccion de corpus aumentados con busqueda: el adaptador permite anotar grandes volumenes de texto con posiciones de busqueda y consultas, que despues se completan con pasajes recuperados por un motor externo (BM25, denso, etc.) para entrenar modelos que aprendan a usar evidencia recuperada.
- Investigacion sobre politicas de invocacion de herramientas: sirve para estudiar cuando un modelo pequeño decide buscar, comparando umbrales de probabilidad y estilos de consulta frente a anotaciones humanas o de modelos mayores.
- Generacion de datos de entrenamiento para modelos de retrieval: las consultas generadas pueden usarse como consultas sinteticas para ajustar retrievers o evaluar sistemas de busqueda sobre dominios especificos.
- Preprocesamiento de articulos enciclopedicos: dado el entrenamiento sobre Wikipedia, es adecuado para anotar articulos con hechos verificables y fechas, donde la busqueda aporta contexto actualizado.
- Analisis de cobertura informativa: midiendo la densidad de posiciones con busqueda en un documento se puede estimar cuanto conocimiento externo requiere ese texto, util para curar datasets o detectar lagunas.
- Prototipado de asistentes con busqueda bajo demanda: en arquitecturas donde un modelo pequeno decide buscar y un modelo mayor responde, este adaptador puede actuar como enrutador de bajo coste en CPU o GPU modesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta un ejemplo de ejecucion: para el texto "Albedo is the fraction of sunlight that is diffusely reflected by a body. It is measured on a scale from", el adaptador devuelve P(search here) = 0,076 y la consulta "Albedo scale fraction sunlight reflected body range" en CPU con bfloat16, torch 2.8.0 y peft 0.13.2.

## Requisitos de hardware

- El adaptador pesa 0,14 GB; el modelo base debe descargarse aparte y es el que determina los requisitos reales.
- Inferencia en CPU viable: el ejemplo de la model card se ejecuto en CPU con bfloat16, lo que sugiere que el base E4B es manejable sin GPU para anotacion por lotes.
- VRAM estimada para el base en bfloat16: no disponible con precision al no publicarse el numero de parametros; para un modelo de la clase E4B se espera que quepa en GPUs de consumo con cuantizacion de 4 bits, pero no hay dato confirmado.
- GPUs recomendadas: no disponible. Para anotacion a escala se recomienda una GPU con al menos 16-24 GB si se usa el base sin cuantizar, aunque no hay cifra oficial.
- Despliegue: transformers + peft (patron documentado); tambien compatible con vLLM o TGI cargando el adaptador LoRA, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles. El coste dominante es una pasada forward por posicion para calcular la probabilidad, mas una generacion greedy de hasta 24 tokens por posicion retenida.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QueryLM annotator (este) | LoRA sobre Gemma 4 E4B-it | Adaptador 0,14 GB; base no disponible | 4.096 (entrenamiento) | Decidir donde buscar y generar consulta | Apache-2.0 (adaptador) | Hugging Face, 89 descargas |
| Modelo profesor (anonimo) | LLM mayor | No disponible | No disponible | Anotacion de datos QueryLM | No disponible | No distribuido |
| Gemma 4 E4B-it (base) | Transformer decoder | No disponible | No disponible | Asistente general, tool calling | Terminos Gemma | Hugging Face (Google) |

No se dispone de informacion sobre otros adaptadores de anotacion de busqueda comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigacion, no un asistente general; no debe usarse como chatbot ni para responder preguntas directamente.
- Entrenado solo con articulos de Wikipedia en ingles y aplicado despues a texto web; su estilo de consulta imita al modelo profesor y puede no generalizar a otros dominios o idiomas.
- Solo ingles; no soporta castellano ni otros idiomas.
- Decide donde buscar y que preguntar, pero no juzga si el pasaje recuperado es correcto o relevante; el pipeline debe filtrar las inserciones despues.
- No se aplico filtro de relevancia a las consultas durante la generacion de datos, por lo que puede producir consultas poco informativas o redundantes.
- El checkpoint usado es el final tras 3 epocas, no uno seleccionado por validacion; puede estar sobreajustado a los datos de entrenamiento.
- Licencia Apache-2.0 para el adaptador, pero el modelo base Gemma tiene terminos propios que deben respetarse para uso comercial.
- Riesgo de alucinacion en las consultas generadas: al ser generacion greedy de hasta 24 tokens, puede producir terminos inexactos o inventados sobre el documento.
- El umbral de probabilidad (0,05) y el espaciado minimo (40 caracteres) son heuristicas del pipeline, no del adaptador; su calibracion afecta directamente a la calidad de la anotacion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Kausp11/querylm-annotator-gemma4-e4b-lora
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de preentrenamiento Wikipedia: https://huggingface.co/datasets/Kausp11/querylm-wiki-pretraining-data
- Dataset de preentrenamiento DCLM-Edu: https://huggingface.co/datasets/Kausp11/querylm-dclm-pretraining-data
- Dataset de ajuste fino con busqueda: https://huggingface.co/datasets/Kausp11/querylm-search-sft-data
- Paper referenciado (arXiv 2611.26809): no disponible como enlace directo en la informacion proporcionada
