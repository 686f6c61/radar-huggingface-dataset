# guan-wang/EBFL-ClimbMix-974M

## Resumen

EBFL-ClimbMix-974M es un modelo de lenguajes de 974 millones de parametros entrenado con el paradigma Energy-based Foundation Learning (EBFL), una propuesta que combina un backbone Transformer con una cabeza de energia y una cabeza generativa. Lo publica el autor guan-wang en el marco del proyecto OpenEBFM (repositorio `datamllab/openebfm`), asociado al trabajo titulado "Evidence for Scalable Energy-based Foundation Learning". La ficha del modelo corresponde a la fase de pre-entrenamiento sobre ClimbMix, un corpus de 7.000 millones de tokens.

El modelo se distribuye con `pipeline_tag: fill-mask` y una implementacion remota personalizada (`modeling_ebfm.py`, `configuration_ebfm.py`), lo que implica que no usa clases nativas de Transformers sino codigo del autor que debe habilitarse con `trust_remote_code=True`. Su arquitectura interna, denominada `d26`, consta de 26 bloques Transformer con dimension de embedding 1664 y 13 cabezas de atencion, con una ventana de contexto de 2048 tokens y un vocabulario de 32768 tokens gestionado con tiktoken.

Es relevante ahora porque propone una alternativa al paradigma estandar de modelado de lenguaje (prediccion autoregresiva con softmax) basada en aprendizaje por energia, y lo hace a una escala manejable (menos de 1.000 millones de parametros) con licencia MIT, lo que facilita su reproduccion y estudio por parte de investigadores. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado resultados de benchmarks externos en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer backbone + energy head + generative head (`d26`) |
| Parametros totales | 973.749.504 (metadatos del Hub); 973.643.009 parametros entrenables segun la model card |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (solo se mencionan pesos safetensors; no se documentan cuantizaciones GGUF, AWQ, GPTQ ni FP8) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (`model.safetensors`) |

Otros datos de configuracion confirmados en la model card:

| Parametro | Valor |
|---|---|
| Paradigma de aprendizaje | Energy-based Foundation Learning (EBFL) |
| Etapa de entrenamiento | Pre-training |
| Blocos Transformer | 26 |
| Dimension de embedding | 1664 |
| Cabezas de atencion | 13 |
| Vocabulario | 32768 |
| Tamano del repositorio | 3.9 GB |
| Libreria | Transformers con codigo remoto personalizado (`custom_code`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida denominada `d26`: un backbone Transformer de 26 bloques, dimension de embedding de 1664 y 13 cabezas de atencion, acoplado a una cabeza de energia y a una cabeza generativa. Este diseno corresponde al paradigma Energy-based Foundation Learning, en el que la funcion de puntuacion se formula como una energia en lugar de una distribucion de probabilidad normalizada directamente por softmax. La model card no detalla la funcion de perdida concreta, el mecanismo exacto de la cabeza de energia ni el procedimiento de inferencia asociado a la cabeza generativa.

El entrenamiento se realizo sobre ClimbMix con 7.000 millones de tokens, en una unica etapa de pre-training. No se documenta el uso de RLHF, DPO, RLAIF ni tecnicas de alineacion por preferencias, ni la composicion detallada del dataset. Tampoco hay informacion sobre tecnicas como decodificacion especulativa, atencion lineal o mezcla de expertos. El tokenizador se apoya en tiktoken y se distribuye junto con `token_bytes.pt`, un activo destinado a la evaluacion de bits por byte (BPB).

## Capacidades

- Modelado de lenguaje enmascarado: la tarea declarada es `fill-mask`, coherente con un objetivo de tipo prediccion de tokens enmascarados sobre la cabeza generativa.
- Puntuacion basada en energia: la arquitectura expone una cabeza de energia que permite obtener valores de energia a partir de secuencias, util para reranking y evaluacion de hipotesis.
- Evaluacion de bits por byte (BPB): el repositorio incluye los activos (`token_bytes.pt`, `tokenizer.pkl`) necesarios para evaluar el modelo con esta metrica.
- Inferencia en CPU y GPU via Transformers, con `trust_remote_code=True`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta soporte multilingue explicitamente; los idiomas se listan como no disponibles.
- No se documentan capacidades de vision, audio ni modo de razonamiento (thinking mode).
- Al ser un modelo de pre-entrenamiento puro, no se documenta ajuste por instrucciones ni formato de chat.

## Casos de uso

- Investigacion en objetivos de entrenamiento alternativos: el modelo sirve como referencia escalable (974M parametros) para reproducir y comparar EBFL frente a objetivos autoregresivos clasicos. Su licencia MIT y su tamano permiten reinserirlo en experimentos academicos sobre GPUs de gama alta.
- Evaluacion de bits por byte (BPB) en corpus de control: el repositorio entrega los activos `token_bytes.pt` y `tokenizer.pkl`, de modo que un investigador puede medir BPB del modelo sobre un conjunto de validacion propio y compararlo con modelos de tamano equivalente entrenados con 7B tokens.
- Reranking de candidatos mediante energia: la cabeza de energia permite puntuar varias hipotesis para una misma entrada y ordenarlas; encaja en pipelines de generacion-en-ventana donde se generan N candidatos con otro modelo y se reordenan con el score de EBFL.
- Completado de texto enmascarado en prototipos de busqueda y autocompletado: con ventana de 2048 tokens y vocabulario de 32768, el modelo puede usarse en demos de `fill-mask` para evaluar la calidad de predicciones en huecos dentro de plantillas y prompts enmascarados.
- Banco de pruebas de integracion con codigo remoto: al requerir `trust_remote_code=True`, el modelo es un caso practico para probar el flujo de carga personalizada de Transformers en entornos controlados (`modeling_ebfm.py`, `configuration_ebfm.py`) antes de llevar arquitecturas no estandar a produccion.
- Estudio de escalado en regimen de 7B tokens: con 26 bloques y dimension 1664, resulta adecuado para trazar curvas de escalado de perdida y de BPB frente a tokens de entrenamiento, al ser un punto de comparacion de bajo coste frente a modelos de miles de millones de parametros.
- Base para ajuste posterior: al estar en fase de pre-training y con licencia MIT, se puede usar como inicializacion para tareas especificas de clasificacion o enmascarado, siempre que el equipo asuma el coste de depurar el codigo remoto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta MMLU, HumanEval, GSM8K, HellaSwag, ARC ni metricas de BPB concretas; unicamente enumera los activos necesarios para evaluar BPB.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP32): aproximadamente 3,9 GB solo de pesos, mas activaciones; con 974M parametros en BF16/FP16 se situa en torno a 1,9–2,0 GB de pesos.
- En cuantizacion de 8 bits el peso rondaria 1,0 GB, y en 4 bits unos 0,5 GB, aunque el autor no documenta cuantizaciones oficiales ni scripts de conversion.
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100 o L40S para entrenamiento y evaluacion a gran escala; para inferencia o evaluacion BPB puntual basta una GPU con 4–6 GB libres.
- Cabe en GPUs de consumo: si, en tarjetas como RTX 3060/4060 (8–12 GB) o superiores en BF16, y en GPUs con 4–6 GB si se aplica cuantizacion de 8 bits.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (flujo oficial documentado). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la existencia de codigo remoto personalizado y la ausencia de pesos GGUF hacen plausible que estos motores no lo soporten sin adaptacion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de resultados de benchmarks del modelo ni de una lista de comparables publicada en la informacion proporcionada, por lo que no se puede construir una comparativa cuantitativa fiable. A nivel de encuadre, el modelo se situa en la categoria de modelos de menos de 1.000 millones de parametros entrenados con 7B tokens, donde la referencia habitual serian modelos tipo Pythia-1B o TinyLlama, pero sus cifras de rendimiento no estan verificadas en esta ficha y no se afirman.

| Modelo | Parametros | Contexto | Paradigma | Licencia | Rendimiento publicado | Disponible en la informacion |
|---|---|---|---|---|---|---|
| EBFL-ClimbMix-974M | 973,7M (metadatos Hub) | 2048 | Energy-based Foundation Learning | MIT | No disponible | Si |
| Modelos comparables de ~1B | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo de pre-training sin ajuste por instrucciones ni alineacion documentada: no debe esperarse comportamiento de asistente, formato de chat ni adherencia a instrucciones.
- Riesgo de alucinacion: sin datos de evaluacion publicados y entrenado con solo 7B tokens, la calidad facturada no esta verificada; puede generar contenido plausible pero incorrecto.
- La tarea declarada es `fill-mask` y la arquitectura incluye una cabeza de energia; el flujo de generacion libre no esta documentado, por lo que no se debe asumir que el modelo funcione como un generador autoregresivo convencional.
- Requiere `trust_remote_code=True`: el codigo remoto (`modeling_ebfm.py`, `configuration_ebfm.py`) se ejecuta localmente, lo que implica un riesgo de cadena de suministro que conviene auditar antes de usarlo en produccion.
- Idiomas soportados no documentados; el tokenizador usa tiktoken y se desconocen sesgos y cobertura linguistica fuera del corpus ClimbMix.
- Ventana de contexto limitada a 2048 tokens, insuficiente para documentos largos, conversaciones multi-turno extensas o tareas de lectura de repositorios completos.
- Licencia MIT, permisiva, sin restricciones explicitas para uso comercial documentadas en la model card.
- Extremadamente poco uso registrado (0 descargas y 0 likes) y modelo recien publicado, por lo que no hay ecosistema, issues ni pruebas de comunidad.
- Los metadatos del Hub indican 973.749.504 parametros en los pesos, mientras que la model card cita 973.643.009 parametros entrenables; la diferencia (106.495) no se explica en la informacion disponible.
- No se documentan cuantizaciones oficiales ni versiones GGUF, lo que dificulta el despliegue en CPU o en hardware modesto sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guan-wang/EBFL-ClimbMix-974M
- Repositorio de codigo: https://github.com/datamllab/openebfm
- Coleccion de modelos EBFL: https://huggingface.co/collections/guan-wang/ebfl-models
- Coleccion de datos EBFL: https://huggingface.co/collections/guan-wang/ebfl-data
