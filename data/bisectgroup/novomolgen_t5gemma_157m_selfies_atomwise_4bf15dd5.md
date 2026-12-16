# bisectgroup/NovoMolGen_t5gemma_157m_selfies_atomwise_4bf15dd5

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico preentrenados por bisectgroup, orientados a la generacion de moleculas. Este checkpoint concreto, `NovoMolGen_t5gemma_157m_selfies_atomwise_4bf15dd5`, emplea la arquitectura T5Gemma (encoder-decoder basada en Gemma 2) con aproximadamente 163 millones de parametros y se ha entrenado sobre representaciones SELFIES con tokenizacion atomwise. El modelo resuelve la tarea de text2text-generation aplicada a quimica computacional: transformar descripciones o representaciones en cadenas SELFIES validas de moleculas.

La relevancia tecnica principal es su entrenamiento bajo maximal-update parameterization (muP) con ancho base `d_base = 384`. Para este checkpoint, con `d_model = 768`, el multiplicador de lectura logit es `384 / 768 = 0.5`, lo que obliga a cargar el modelo mediante `load_novomolgen` para instalar el hook de escalado de logits; de lo contrario, la temperatura efectiva de muestreo sera incorrecta. Se distribuye bajo licencia Apache 2.0 en formato safetensors con libreria transformers, con un tamano de repo de 6,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder-decoder transformer, familia Gemma 2) |
| Parametros totales | 163.201.536 (segun metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura T5Gemma, una variante encoder-decoder de Gemma 2 adaptada para tareas seq2seq, con `d_model = 768` y unos 163 millones de parametros totales. Esta entrenado bajo muP (maximal-update parameterization) con ancho base `d_base = 384`, una tecnica de parametrizacion que permite transferir hiperparametros de optimizacion entre anchos de modelo. El checkpoint se ha entrenado sobre representaciones SELFIES (Self-Referencing Embedded Strings) con tokenizacion atomwise, un enfoque que garantiza que las cadenas generadas sean moleculas quimicamente validas por construccion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El sufijo `4bf15dd5` del identificador sugiere un identificador de experimento o configuracion de entrenamiento, pero no se detalla su significado en la informacion disponible. Como innovacion tecnica destacable, el modelo requiere aplicar el multiplicador de lectura muP (`logit_mult = 384 / d_model = 0.5`) para el muestreo correcto, algo que el cargador `load_novomolgen` gestiona automaticamente.

## Capacidades

- Generacion de moleculas en formato SELFIES mediante tarea text2text-generation.
- Tokenizacion atomwise, que asegura validez quimica de las cadenas generadas.
- Modelo encoder-decoder, adecuado para tareas de transformacion condicionada (texto a molecula).
- Soporte de carga via transformers con `AutoModelForSeq2SeqLM` (aunque se recomienda `load_novomolgen` por el escalado muP).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se dispone de informacion sobre tool calling, razonamiento multi-paso, capacidades multilingues ni modos especiales de pensamiento.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo transforma descripciones o restricciones en cadenas SELFIES validas, que pueden convertirse a SMILES y evaluarse con docking o cribado virtual. La validez garantizada por SELFIES reduce el descarte por errores de sintaxis quimica.
- Optimizacion de librerias combinatorias: dado un conjunto de condiciones (scaffolds, fragmentos, propiedades objetivo), el modelo genera variantes SELFIES que se filtran posteriormente por propiedades calculadas (logP, peso molecular, TPSA).
- Generacion condicionada por texto en pipelines de quimica generativa: integracion en flujos donde una descripcion en lenguaje natural o una representacion intermedia se traduce a moleculas, aprovechando la naturaleza seq2seq del modelo.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas validas para ampliar datasets de entrenamiento de modelos QSAR o de prediccion de toxicidad.
- Exploracion de espacio quimico en investigacion academica: muestreo controlado de moleculas fuera de librerias comerciales, util para estudiar regiones poco cubiertas del espacio quimico.
- Prototipado de agentes quimicos: el modelo puede servir como componente generador dentro de un agente que itera entre generacion, evaluacion y refinamiento de moleculas, siempre que se aplique el escalado muP correcto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,33 GB de pesos (163 M parametros x 2 bytes), mas overhead de activaciones y KV cache; en la practica, entre 1 y 2 GB de VRAM para inferencia por lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. El modelo es pequeno y no requiere GPUs de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 20xx en adelante) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: transformers con `load_novomolgen` (recomendado), endpoints de Hugging Face; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia estructural, la familia T5Gemma de Google sirve de base arquitectonica, pero no se han encontrado datos de rendimiento comparativo para este checkpoint.

## Limitaciones y advertencias

- El muestreo directo con `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP (`logit_mult = 0.5` para `d_model = 768`) produce logits con temperatura efectiva incorrecta; es obligatorio usar `load_novomolgen`.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni limitaciones de contexto o idioma.
- La licencia Apache 2.0 permite uso comercial, pero se desconoce si existen restricciones adicionales derivadas de los datos de entrenamiento.
- No hay informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset, lo que dificulta evaluar la cobertura del espacio quimico.
- El modelo esta especializado en generacion de moleculas en SELFIES; no es un modelo de proposito general y su uso fuera de quimica computacional no esta documentado.
- El identificador del checkpoint (`4bf15dd5`) sugiere una configuracion de experimento concreta; no se documenta si existen variantes con mejor rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_selfies_atomwise_4bf15dd5
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
