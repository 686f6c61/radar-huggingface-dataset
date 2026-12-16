# bisectgroup/NovoMolGen_t5gemma_5m_selfies_atomwise_d810b7fb

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado del tipo t5gemma, desarrollado por bisectgroup, orientado a la generacion de moleculas representadas en formato SELFIES (representaciones de cadena auto-referenciales de moleculas). El checkpoint concreto, `NovoMolGen_t5gemma_5m_selfies_atomwise_d810b7fb`, es un modelo encoder-decoder de unos 6,34 millones de parametros con una anchura de modelo (`d_model`) de 160, entrenado bajo parametrizacion muP (maximal-update parameterization) con anchura base 384 y objetivo de prediccion atomwise sobre tokens SELFIES.

El modelo resuelve la tarea de generacion y modelado de moleculas validas mediante un enfoque seq2seq con un tokenizador SELFIES a nivel de atomo. Su relevancia radica en que permite experimentar con generacion molecular de bajo coste computacional (pocos millones de parametros, repo de 0,4 GB) y en que documenta de forma explicita un detalle critico de implementacion: la escala de readout muP (`logit_mult = 384 / d_model = 2,4` para `d_model = 160`), que debe aplicarse obligatoriamente para que la temperatura efectiva de muestreo sea correcta.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors, compatible con la libreria transformers y con endpoints. No se dispone de datos publicados sobre benchmarks, idiomas soportados ni resultados de evaluacion en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder tipo Transformer, seq2seq) bajo muP |
| Parametros totales | 6.344.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de lenguaje quimico sobre SELFIES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Detalles adicionales relevantes: `d_model = 160`, `d_base = 384`, `logit_mult = 384 / 160 = 2,4`. Tamano del repo: 0,4 GB. Tags: chemistry, molecular-generation, mup, novomolgen.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura t5gemma, un diseno encoder-decoder de tipo Transformer adaptado del ecosistema Gemma a la familia T5, y se entrena bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`. En muP, la escala de los logits de salida debe corregirse por el factor `384 / d_model`; para este checkpoint con `d_model = 160`, el multiplicador de readout es `2,4`. La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar dicho multiplicador, ya que la temperatura efectiva de los logits seria incorrecta en anchuras distintas de 384. La carga debe hacerse mediante `load_novomolgen`, que instala automaticamente el hook de escalado de readout muP.

El entrenamiento se realiza sobre moleculas codificadas en SELFIES con un esquema de tokenizacion a nivel de atomo (atomwise) y un objetivo de generacion seq2seq. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset quimico, ni de si se aplicaron tecnicas de RLHF, DPO u otras fases de ajuste. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de moleculas validas en formato SELFIES mediante decodificacion seq2seq.
- Modelado de lenguaje quimico a nivel de atomo (tokenizacion atomwise sobre SELFIES).
- Generacion condicionada por prefijo o contexto de entrada (encoder-decoder), util para tareas de continuacion o transformacion de representaciones moleculares.
- Compatibilidad con la libreria transformers y con endpoints de inferencia.
- Soporte de muP readout scaling integrado via `load_novomolgen`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles (el dominio es quimico, no lenguaje natural).

## Casos de uso

- Generacion de librerias de moleculas candidatas: el modelo puede muestrear un gran numero de moleculas SELFIES validas para cribado virtual, aprovechando su bajo coste computacional (6,3 M de parametros) para generar lotes amplios en GPU de gama media.
- Filtrado y priorizacion en descubrimiento temprano de farmacos: dado un prefijo o fragmento SELFIES, el encoder-decoder puede completar estructuras quimicamente plausibles que luego se evaluan con predictores de propiedades (ADMET, docking).
- Data augmentation quimica: generar variantes moleculares para aumentar datasets de entrenamiento de modelos predictivos de propiedades, reduciendo el sesgo hacia las moleculas escasas del conjunto original.
- Investigacion en parametrizacion muP: el checkpoint sirve como caso de estudio reproducible para validar tecnicas de escalado de logits en anchuras pequenas (`d_model = 160` frente a `d_base = 384`), util en laboratorios que estudian transferencia de hiperparametros.
- Prototipado rapido en entornos academicos: con 0,4 GB de repo y licencia Apache 2.0, es adecuado para experimentos de generacion molecular en entornos con recursos limitados, sin necesidad de GPUs de gran memoria.
- Generacion condicionada de analogos estructurales: usar el encoder para codificar una molecula de referencia y el decoder para producir variantes SELFIES, integrable en pipelines de quimica medicinal para exploracion de espacio quimico.
- Base para fine-tuning especifico de dominio: al ser un checkpoint preentrenado pequeno, puede ajustarse con datasets propios (por ejemplo, moleculas de una familia terapeutica concreta) con coste de entrenamiento bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint tiene 6,34 M de parametros; en fp32 ocupa aproximadamente 25 MB de pesos, y en fp16/bf16 unos 13 MB. Con overhead de activaciones y cache, cabe holgadamente en menos de 1 GB de VRAM para lotes pequenos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para inferencia de lotes pequenos. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: transformers con `load_novomolgen` (obligatorio para aplicar el escalado muP); endpoints compatibles segun los tags del Hub. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo pertenece a la categoria de modelos de lenguaje quimico seq2seq de baja escala (millones de parametros) basados en SELFIES, pero no se han facilitado resultados de alternativas como ChemGPT, MolT5 o modelos SELFIES comparables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_5m (este) | 6,34 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo critico de uso incorrecto: muestrear con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP (`logit_mult = 2,4` para `d_model = 160`) produce logits con temperatura efectiva incorrecta. Es obligatorio cargar con `load_novomolgen`.
- Sesgos conocidos: no documentados, pero al ser un modelo entrenado sobre un dataset quimico no especificado, puede estar sesgado hacia las familias moleculares dominantes en dicho corpus.
- Riesgo de alucinacion: como modelo generativo, puede producir cadenas SELFIES sintacticamente validas pero quimicamente inestables o no deseadas; toda molecula generada debe validarse con herramientas quimicas (RDKit, filtros de estabilidad, reglas de Lipinski).
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el modelo no esta orientado a lenguaje natural, por lo que no debe usarse para tareas de texto general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: el modelo es un checkpoint de preentrenamiento de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publicada de robustez en produccion ni evaluaciones de validez molecular. El API de carga (`src.utils.runtime`, `load_novomolgen`) no forma parte del paquete estandar de transformers, por lo que requiere codigo adicional del autor.
- No se documentan idiomas soportados ni tipos de cuantizacion; la cuantizacion no es necesaria dado el tamano del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_5m_selfies_atomwise_d810b7fb
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
