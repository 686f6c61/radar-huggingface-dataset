# bisectgroup/NovoMolGen_t5gemma_5m_safe_atomwise_1a75f1cd

## Resumen

NovoMolGen_t5gemma_5m_safe_atomwise_1a75f1cd es un checkpoint de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo t5gemma (una variante encoder-decoder de Gemma adaptada a la arquitectura T5Gemma) orientado a generacion de moleculas a partir de texto, con un total de 4.855.040 parametros y un tamano de repositorio de 0,3 GB. La variante "safe_atomwise" sugiere un entrenamiento orientado a la generacion atomo a atomo con criterios de seguridad quimica.

El modelo se entrena bajo parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384, lo que implica que la capa de readout debe escalarse por logit_mult = 384 / d_model. Para este checkpoint, con d_model = 160, el multiplicador es 2,4. Este detalle es critico para la inferencia: si se carga directamente con las clases estandar de transformers sin aplicar el hook de escalado de readout, la temperatura efectiva de los logits sera incorrecta.

Es relevante ahora porque representa un ejemplo de modelos pequenos (5M parametros) especializados en quimica generativa, disenados para ser ejecutados con requisitos minimos de hardware y con un flujo de carga especifico (load_novomolgen) que gestiona la correccion muP. La licencia Apache 2.0 facilita su uso comercial y su integracion en pipelines de descubrimiento de farmacos o materiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer) |
| Parametros totales | 4.855.040 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura t5gemma, una adaptacion encoder-decoder de la familia Gemma a la estructura T5. El checkpoint pertenece a la familia NovoMolGen y esta especializado en generacion de moleculas (text2text-generation). El nombre "safe_atomwise" indica un regimen de entrenamiento atomo a atomo con restricciones de seguridad quimica, aunque no se proporcionan detalles sobre el dataset, el numero de tokens de entrenamiento ni si se aplico RLHF o DPO.

La innovacion tecnica destacable es el entrenamiento bajo parametrizacion muP con anchura base d_base = 384. En este checkpoint, d_model = 160, por lo que el multiplicador de readout es 384 / 160 = 2,4. La model card advierte explicitamente de que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar dicho multiplicador, ya que los logits a anchuras distintas de 384 tendrian una temperatura efectiva incorrecta. La carga correcta se realiza mediante la funcion load_novomolgen, que instala automaticamente el hook de escalado de readout.

## Capacidades

- Generacion de texto orientada a quimica: produccion de representaciones de moleculas (por ejemplo, cadenas SMILES u otras notaciones, aunque no se especifica el formato exacto) a partir de prompts textuales.
- Generacion atomo a atomo ("atomwise") con criterios de seguridad quimica ("safe"), segun el nombre del checkpoint.
- Tarea text2text-generation dentro del pipeline de transformers.
- Compatible con endpoints (tag "endpoints_compatible").
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de moleculas candidatas en pipelines de descubrimiento temprano: el modelo puede recibir una descripcion textual de propiedades deseadas y devolver moleculas candidatas, gracias a su especializacion text2text-generation en quimica.
- Filtrado previo de compuestos en entornos con recursos limitados: con 4,85M de parametros y 0,3 GB de repo, puede ejecutarse en CPU o en GPUs de gama baja para generar y descartar candidatos antes de pasar a simulaciones costosas.
- Integracion en servicios de generacion via endpoints: el tag "endpoints_compatible" permite desplegarlo detras de una API de inferencia gestionada.
- Experimentacion academica en modelos quimicos pequenos: util como linea base para comparar tecnicas de generacion atomo a atomo o de entrenamiento muP frente a modelos de mayor tamano.
- Generacion de variantes estructurales seguras: la variante "safe" puede emplearse para proponer analogos de una molecula de referencia con restricciones de seguridad quimica.
- Prototipado de pipelines de quimica generativa en transformers: al cargarse con load_novomolgen, sirve como ejemplo reproducible de integracion de modelos muP en flujos estandar de la libreria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4,85M de parametros en precision completa (FP32) el peso ocupa aproximadamente 19,4 MB, y en FP16 unos 9,7 MB, por lo que la huella de memoria es minima.
- GPU recomendadas: cualquier GPU consumer es suficiente; no se requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers con carga via load_novomolgen; el tag "endpoints_compatible" sugiere soporte en endpoints gestionados. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se indica "no disponible" para la comparativa.

## Limitaciones y advertencias

- Riesgo de inferencia incorrecta si no se aplica el multiplicador muP de readout (logit_mult = 2,4 para d_model = 160): la temperatura efectiva de los logits sera erronea si se carga con clases estandar de transformers.
- Es obligatorio usar load_novomolgen para instalar el hook de escalado de readout; la model card lo advierte de forma explicita.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no documentado; en generacion de moleculas, la validez quimica de las salidas no esta garantizada por la informacion disponible.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y sin garantias.
- Caveat para produccion: el modelo tiene solo 4,85M de parametros y 0 descargas/0 likes en el Hub; no hay evidencia publica de validacion en produccion ni benchmarks reportados.
- La carga requiere codigo especifico (src.utils.runtime) que no forma parte del repositorio estandar de transformers; es necesario disponer de ese modulo para el flujo recomendado.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_5m_safe_atomwise_1a75f1cd
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
