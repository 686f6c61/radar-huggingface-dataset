# bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_b31926f9

## Resumen

NovoMolGen_t5gemma_32m_smiles_atomwise_b31926f9 es un checkpoint preentrenado de un modelo de lenguaje quimico basado en la arquitectura t5gemma, desarrollado por bisectgroup dentro del proyecto NovoMolGen. El modelo esta especializado en generacion de moleculas representadas como cadenas SMILES con tokenizacion atomwise, y se distribuye bajo licencia Apache 2.0.

Con aproximadamente 30,8 millones de parametros de pesos completos y una anchura de modelo (`d_model`) de 384, se trata de un modelo compacto orientado a tareas de generacion molecular en pipelines de quimica computacional. Su relevancia radica en que aplica una parametrizacion maximal-update (muP) con un factor de escala en la lectura de logits (`logit_mult = 384 / d_model`), lo que exige cargar el modelo mediante el cargador especifico `load_novomolgen` para preservar la temperatura efectiva correcta durante el muestreo.

El checkpoint fue creado y actualizado en diciembre de 2026, no registra descargas ni likes en el Hub en el momento de la consulta, y el repositorio ocupa 1,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer, text2text-generation) |
| Parametros totales | 30.829.056 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (dominio quimico, cadenas SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder del transformer adaptada para tareas de generacion texto-a-texto. En este caso, la tarea objetivo es la generacion de moleculas en notacion SMILES con tokenizacion atomwise, es decir, tokenizando la representacion molecular a nivel de atomo.

El entrenamiento se realizo bajo parametrizacion maximal-update (muP) con anchura base `d_base = 384`. Para este checkpoint concreto, `d_model = 384`, por lo que el multiplicador de lectura de logits es `logit_mult = 384 / 384 = 1`. La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP, ya que en anchuras distintas de 384 los logits tendrian una temperatura efectiva incorrecta. El numero de tokens de entrenamiento, la composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de moleculas en notacion SMILES con tokenizacion atomwise.
- Modelado de lenguaje quimico en formato texto-a-texto (encoder-decoder).
- Compatibilidad con la libreria transformers y con endpoints compatibles.
- Soporte de parametrizacion muP mediante el cargador `load_novomolgen`, que instala automaticamente el hook de escalado de logits.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles (el dominio es quimico y las salidas son cadenas SMILES).

## Casos de uso

- Generacion de librerias de moleculas candidatas: el modelo puede muestrear cadenas SMILES validas para alimentar cribados virtuales en descubrimiento de farmacos, aprovechando su entrenamiento especifico en tokenizacion atomwise.
- Filtrado y priorizacion en pipelines de quimica computacional: integrado como generador en un flujo donde las moleculas generadas se evaluan posteriormente con descriptores o modelos de propiedad, al ser un modelo compacto de ~31M parametros facil de desplegar.
- Aumento de datos para modelos de propiedad molecular: generar moleculas sinteticas que amplien datasets de entrenamiento de modelos downstream de prediccion de propiedades.
- Exploracion de espacio quimico en entornos con recursos limitados: su tamano reducido permite ejecutarlo en GPU consumer o incluso en CPU para experimentacion rapida.
- Prototipado de modelos de lenguaje quimico: servir como checkpoint base o punto de partida para fine-tuning en tareas especificas de generacion molecular.
- Reproduccion de experimentos muP: al estar entrenado bajo muP con `d_base = 384`, es util para estudiar el escalado de hiperparametros en modelos de lenguaje de dominio cientifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~31M parametros, en precision FP32 ocuparia aproximadamente 123 MB de pesos; en FP16/BF16 unos 62 MB. La VRAM total dependera del contexto y del batch, pero es previsible que quepa en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en GPUs integradas.
- Opciones de despliegue: transformers con el cargador `load_novomolgen` del repositorio del proyecto; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, se trata de un modelo de ~31M parametros basado en t5gemma, de tamano comparable a modelos encoder-decoder pequenos, pero no hay benchmarks publicados que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_32m_smiles_atomwise_b31926f9 | 30.829.056 | no disponible | apache-2.0 | Hugging Face (bisectgroup) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere cargarse mediante `load_novomolgen` para aplicar el escalado muP de logits; el muestreo directo con clases estandar de transformers produce temperaturas efectivas incorrectas en anchuras distintas de 384.
- Sesgos conocidos: no disponibles, pero al ser un modelo entrenado en un dominio quimico concreto puede reflejar los sesgos del dataset de moleculas utilizado.
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas que no correspondan a moleculas quimicamente validas; se recomienda validacion posterior.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada y el modelo no esta orientado a texto general ni a tareas multilingues.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar los terminos completos de la licencia.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un checkpoint reciente o poco validado por la comunidad; conviene evaluar su calidad antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_b31926f9
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
