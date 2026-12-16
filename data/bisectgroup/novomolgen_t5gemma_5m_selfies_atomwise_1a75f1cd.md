# bisectgroup/NovoMolGen_t5gemma_5m_selfies_atomwise_1a75f1cd

## Resumen

NovoMolGen_t5gemma_5m_selfies_atomwise_1a75f1cd es un checkpoint preentrenado de la familia NovoMolGen, un modelo de lenguaje quimico basado en la arquitectura t5gemma (encoder-decoder de la familia Gemma adaptado a seq2seq) desarrollado por bisectgroup. Esta orientado a la generacion de moleculas representadas en formato SELFIES (Self-Referencing Embedded Strings), una codificacion de cadenas que garantiza la validez sintactica de las moleculas generadas.

El modelo tiene 6.344.320 parametros totales (aproximadamente 6,3 millones) y una anchura de modelo (d_model) de 160, lo que lo situa en la gama de modelos ligeros para tareas especializadas de quimica computacional. Se distribuye bajo licencia Apache 2.0 en formato safetensors compatible con la libreria transformers.

Su relevancia radica en dos aspectos: por un lado, aplica la parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384, lo que exige aplicar un multiplicador de lectura (logit_mult = 384 / 160 = 2,4) para muestrear correctamente; por otro, el tag "atomwise" sugiere un enfoque de generacion o evaluacion a nivel de atomo, relevante para tareas de diseno molecular de novo. El checkpoint aparece con 0 descargas y 0 likes en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer, familia Gemma adaptada a seq2seq) |
| Parametros totales | 6.344.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 160 |
| Anchura base muP (d_base) | 384 |
| Multiplicador de lectura muP (logit_mult) | 2,4 |
| Biblioteca | transformers |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder de la familia Gemma de Google adaptada para tareas de generacion texto-a-texto (text2text-generation). Con d_model = 160 y 6,3 millones de parametros, se trata de una configuracion compacta orientada a eficiencia en inferencia y a entrenamiento con parametrizacion muP.

La parametrizacion muP (maximal-update parameterization) permite transferir hiperparametros de entrenamiento entre anchuras de modelo: los modelos se entrenan con anchura base d_base = 384 y la lectura final de logits se escala por el factor 384 / d_model. Para este checkpoint, ese factor es 2,4. Es critico aplicar este escalado en inferencia; de lo contrario, la temperatura efectiva de muestreo sera incorrecta. La model card indica explicitamente que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador, y que debe cargarse mediante la funcion load_novomolgen, que instala el hook de escalado automaticamente.

El sufijo "selfies_atomwise" indica que el modelo trabaja con representaciones SELFIES y un enfoque atomwise, aunque la model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO. No se dispone de informacion sobre innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de moleculas en formato SELFIES a partir de texto o representaciones de entrada (tarea text2text-generation).
- Generacion condicionada de estructuras moleculares (el tag "atomwise" sugiere control o evaluacion a nivel de atomo, aunque no se detalla el mecanismo).
- Modelado de lenguaje quimico especializado en cadenas SELFIES, que garantizan validez sintactica de las moleculas generadas.
- Compatibilidad con la libreria transformers y con endpoints compatibles (tag endpoints_compatible).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues en lenguaje natural.
- No se documentan modos de pensamiento (thinking mode), vision ni audio.

## Casos de uso

- Diseno molecular de novo: generar moleculas candidatas en formato SELFIES a partir de prompts o condiciones, aprovechando que SELFIES garantiza validez sintactica y reduce el descarte por moleculas invalidas en pipelines de cribado virtual.
- Filtrado y generacion condicionada en drug discovery: integrar el modelo en un pipeline que genere bibliotecas de moleculas y las filtre posteriormente por propiedades fisicoquimicas (peso molecular, logP, reglas de Lipinski) antes de pasar a docking o simulacion.
- Aumento de datos para modelos predictivos de quimica: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos de prediccion de propiedades (ADMET, toxicidad, solubilidad) cuando los datos reales son escasos.
- Exploracion de espacio quimico en investigacion academica: muestrear regiones del espacio de moleculas SELFIES para estudiar distribuciones y sesgos del modelo, dado su tamano reducido (6,3 M de parametros) que permite experimentacion rapida en GPU consumer.
- Prototipado de pipelines de generacion molecular en entornos con recursos limitados: su reducido tamano (0,4 GB de repositorio) permite desplegarlo en una unica GPU consumer o incluso en CPU para pruebas de concepto.
- Base para fine-tuning en dominios quimicos especificos: al ser un checkpoint preentrenado con licencia Apache 2.0, puede adaptarse mediante fine-tuning a familias de compuestos concretas (por ejemplo, inhibidores de quinasas o materiales organicos) partiendo de un modelo ya entrenado en SELFIES.
- Evaluacion comparativa de parametrizaciones muP en modelos quimicos: servir como referencia reproducible para estudiar el efecto del escalado de lectura (logit_mult = 2,4) en la calidad del muestreo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 6,3 millones de parametros en precision completa (fp32), los pesos ocupan aproximadamente 25 MB; en fp16/bf16, unos 13 MB. La VRAM real dependera del tamano de lote y de la longitud de secuencia, pero es previsible que quepa holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; no se requieren A100 ni H100. Una RTX 3060, RTX 4090 o incluso una GPU integrada con soporte CUDA pueden ejecutar el modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con CUDA, y tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (carga via load_novomolgen, obligatorio para aplicar el escalado muP); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El tag endpoints_compatible sugiere compatibilidad con endpoints gestionados de Hugging Face.
- Latencia y throughput estimados: no disponibles. Dado el tamano reducido, se espera latencia baja, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. No obstante, por categoria (modelos de lenguaje quimico para generacion molecular en SELFIES/SMILES), podrian considerarse alternativas como ChemGPT, MolGPT o modelos basados en transformers quimicos, pero no se dispone de datos verificados de parametros, contexto, rendimiento ni licencia de esos modelos en la informacion disponible, por lo que no se incluye comparativa numerica.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_5m_selfies_atomwise_1a75f1cd | 6.344.320 | no disponible | apache-2.0 | Hugging Face (0 descargas) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Escalado muP obligatorio: muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar logit_mult = 2,4 produce logits con temperatura efectiva incorrecta. Debe usarse load_novomolgen.
- Sesgos conocidos: no se documentan, pero al ser un modelo entrenado en un corpus quimico no especificado, puede reflejar sesgos del dataset (sobrerrepresentacion de ciertas familias de compuestos, infrarepresentacion de otras).
- Riesgo de alucinacion: aunque SELFIES garantiza validez sintactica, el modelo puede generar moleculas quimicamente inverosimiles o no sintetizables; se requiere validacion posterior con herramientas quimicas (RDKit, filtros de estabilidad, docking).
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto; el modelo no esta orientado a lenguaje natural, por lo que no debe esperarse soporte multilingue ni conversacional.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; revisar obligaciones de la licencia en produccion.
- Caveat de produccion: el checkpoint tiene 0 descargas y 0 likes en el Hub, lo que sugiere un modelo reciente o poco validado por la comunidad; no hay benchmarks publicados que respalden su rendimiento.
- Dependencia de codigo externo: la carga requiere la funcion load_novomolgen del repositorio del autor (src.utils.runtime), no incluida en el paquete transformers estandar, lo que anade una dependencia de codigo a mantener.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_5m_selfies_atomwise_1a75f1cd
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
