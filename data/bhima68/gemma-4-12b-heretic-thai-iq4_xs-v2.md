# Bhima68/gemma-4-12B-heretic-thai-IQ4_XS-v2

## Resumen

Gemma 4 12B Heretic Thai IQ4_XS v2 es una cuantizacion GGUF del modelo igorls/gemma-4-12B-it-qat-q4_0-unquantized-heretic, publicada por el usuario Bhima68. Se trata de una variante "heretic" (es decir, con el alineamiento de rechazo relajado respecto al modelo original) del Gemma 4 de 12B en version instruct, cuantizada en formato IQ4_XS con una matriz de importancia (imatrix) generada especificamente a partir de ficcion en tailandes. El objetivo declarado es ofrecer un modelo compacto y ejecutable en CPU que conserve buena calidad en tailandes.

El modelo cuenta con 11.907.350.576 parametros (aproximadamente 11,9B) y se distribuye como un unico fichero GGUF de 6,64 GB, con una tasa de 4,45 bits por peso. La model card recomienda una longitud de contexto de 16384 tokens y cache KV cuantizada en Q8_0, y documenta su funcionamiento en LM Studio en modo solo CPU con 16 GB de RAM, alcanzando unos 4,3 tokens por segundo en una GPU integrada Intel Iris Xe.

Su relevancia es acotada pero concreta: cubre el nicho de despliegue local de un modelo de ~12B especializado en tailandes sobre hardware sin GPU dedicada, algo poco habitual en el ecosistema de cuantizaciones, donde la mayoria de imatrix se construyen con corpus en ingles. No obstante, se trata de una publicacion con cero descargas y un unico "like" en el momento de la consulta, sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Gemma 4 12B instruct; detalles no especificados en la model card) |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 16384 tokens (recomendado por el autor) |
| Tipos de cuantizacion | IQ4_XS (4,45 BPW); cache KV en Q8_0 |
| Idiomas soportados | tailandes (th); el modelo base podria soportar mas, pero la ficha solo declara th |
| Licencia | other (terminos no detallados; hereda del modelo base) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no aporta informacion sobre la arquitectura interna del modelo base. Por el nombre y el linaje (igorls/gemma-4-12B-it-qat-q4_0-unquantized-heretic) se infiere que procede de un Gemma 4 de 12B en version instruct, con cuantizacion consciente del entrenamiento (QAT) en q4_0 y posteriormente desquantizado, y con un proceso de "abliteration" o "heretic" que reduce las respuestas de rechazo. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica de esta publicacion concreta es la cuantizacion IQ4_XS con imatrix calibrada sobre ficcion en tailandes: 400 fragmentos (chunks) que cubren aproximadamente el 80% del fichero fuente. Esto sesga la matriz de importancia hacia los patrones lexicos y sintacticos del tailandes literario, lo que en teoria preserva mejor la calidad en ese idioma que una imatrix generica en ingles. No se documentan tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en tailandes, con calidad presumiblemente reforzada por la imatrix especifica de ese idioma.
- Modo instruct heredado del modelo base (gemma-4-12B-it), orientado a dialogos multi-turno.
- Comportamiento "heretic": menor probabilidad de rechazo ante peticiones que el modelo original declinaria; conviene tratarlo como un cambio de alineamiento, no como una capacidad adicional.
- Ejecucion en CPU mediante llama.cpp y LM Studio, sin necesidad de GPU.
- Soporte de contexto de hasta 16384 tokens segun la configuracion recomendada.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Procesamiento de texto tailandes en local: resumen y reescritura de documentos en tailandes en equipos sin GPU dedicada, aprovechando la imatrix calibrada con ficcion para preservar vocabulario y estilo.
- Generacion creativa en tailandes: continuacion de relatos y ficcion, dado que la calibracion de la cuantizacion se hizo precisamente sobre corpus de ficcion tailandesa.
- Prototipado de asistentes conversacionales en tailandes: con 16384 tokens de contexto se pueden mantener conversaciones multi-turno con historial amplio en un portatil con 16 GB de RAM.
- Traduccion y localizacion asistida: borradores de traduccion th-es o th-en para revision humana, ejecutables en un portatil con GPU integrada a unos 4,3 tok/s.
- Experimentacion en investigacion sobre alineamiento: el linaje "heretic" permite estudiar el efecto de la ablacion de rechazos sobre el comportamiento del modelo en un entorno controlado y local.
- Despliegue de bajo coste en entornos con hardware restringido: servidores sin GPU o estaciones de trabajo modestas donde un modelo de 12B en FP16 seria inviable, usando llama.cpp como backend.
- Base para cuantizaciones o ajustes posteriores en tailandes: al ser un GGUF ligero, sirve como punto de partida para pruebas de fine-tuning o para generar variantes con otras imatrix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento documentado es la velocidad de inferencia: aproximadamente 4,3 tokens por segundo en modo solo CPU sobre una GPU integrada Intel Iris Xe con 16 GB de RAM.

## Requisitos de hardware

- VRAM/RAM: el fichero GGUF ocupa 6,64 GB; con contexto de 16384 y cache KV en Q8_0 se recomienda al menos 16 GB de RAM en modo CPU. Para offload parcial a GPU, una GPU con 8 GB de VRAM permite cargar la mayor parte de las capas.
- GPU recomendadas: no hay datos especificos del autor; por tamano, una RTX 3060 de 12 GB o superior permite offload completo; A100 y H100 no tienen sentido para este formato, orientado a hardware de consumo.
- Cabe en GPU de consumo: si, en modelos con 8-12 GB de VRAM mediante offload parcial o total en llama.cpp.
- Opciones de despliegue: llama.cpp, LM Studio (probado por el autor), y cualquier frontend compatible con GGUF. No se menciona compatibilidad con vLLM ni TGI.
- Latencia y throughput: ~4,3 tok/s en CPU (Iris Xe, 16 GB RAM). No se documenta throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Bhima68/gemma-4-12B-heretic-thai-IQ4_XS-v2 | ~11,9B | 16384 | IQ4_XS (4,45 BPW) | other | Imatrix en tailandes; solo CPU probado |
| igorls/gemma-4-12B-it-qat-q4_0-unquantized-heretic (base) | ~11,9B | no disponible | q4_0 desquantizado | other | Modelo de origen, sin especializacion th |
| Otras cuantizaciones GGUF de Gemma 4 12B it | ~11,9B | segun configuracion | Q4_K_M, Q5_K_M, etc. | otras | Imatrix generalmente en ingles; no disponibles en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- El modelo es una variante "heretic": el alineamiento de seguridad esta relajado respecto al original, lo que aumenta el riesgo de generar contenido que el modelo base rechazaria. No es adecuado para produccion sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de ~12B, agravado por la cuantizacion agresiva a 4,45 BPW y por el sesgo de la imatrix hacia ficcion.
- La imatrix calibrada solo con ficcion tailandesa puede degradar el rendimiento en otros dominios (tecnico, legal, medico) y en otros idiomas distintos del tailandes.
- La licencia "other" no detalla condiciones de uso comercial; hay que remitirse a los terminos del modelo base (Gemma) antes de cualquier despliegue productivo.
- El contexto recomendado es de 16384 tokens, inferior a las ventanas de modelos mas recientes; conversaciones muy largas requeriran truncado o resumen.
- Publicacion con cero descargas y sin validacion de la comunidad: no hay evidencia independiente de calidad ni de que la cuantizacion no haya introducido artefactos.
- Solo se ha probado en CPU con LM Studio; el comportamiento en GPU o con otros backends no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bhima68/gemma-4-12B-heretic-thai-IQ4_XS-v2
- Modelo base: https://huggingface.co/igorls/gemma-4-12B-it-qat-q4_0-unquantized-heretic
- llama.cpp (backend de inferencia): https://github.com/ggml-org/llama.cpp
- LM Studio (entorno de prueba del autor): https://lmstudio.ai
