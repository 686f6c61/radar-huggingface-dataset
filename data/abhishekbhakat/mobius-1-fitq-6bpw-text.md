# abhishekbhakat/mobius-1-fitq-6bpw-text

## Resumen

Mobius-1 FITQ 6 bpw text es una version cuantizada del modelo base vllm-sr/mobius-1, una arquitectura etiquetada en el Hub como muse_glimmer y descrita por su autor como un modelo de decision (decision-model) orientado a tareas de clasificacion zero-shot. El autor, abhishekbhakat, distribuye este derivado con el backbone de texto cuantizado mediante FITQ 2.0 a un objetivo de 6 bits por peso y una conversion rapida, manteniendo intacta la configuracion de decision y los pesos de lectura del modelo original. El paquete excluye los pesos de vision y las extensiones opcionales, por lo que las entradas previstas son exclusivamente texto con preguntas de tipo Choice, Yes/No y Score.

La model card declara 26.51 mil millones de parametros para el modelo completo, mientras que los metadatos del Hub registran 7.76 mil millones de parametros en los pesos publicados; esta discrepancia no se detalla en la informacion disponible. El repositorio ocupa 20.3 GB en seis shards, y la verificacion FITQ paso para los 834 tensores. Su principal relevancia hoy es documental y experimental: introduce un formato de pesos empaquetado que no cargan ni Transformers estandar ni el loader nativo de Mobius en Semantic Router, y el propio autor advierte de que la calidad de decision frente a BF16 no esta establecida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | muse_glimmer (arquitectura de texto con modulo de decision); detalles no disponibles |
| Parametros totales | 26.51 B segun model card; 7.76 B segun metadatos de pesos del Hub (discrepancia no resuelta) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 empaquetado a objetivo de 6 bits por peso (6 bpw); verificado en los 834 tensores |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en formato FITQ (requiere lector FITQ), seis shards, 20.3 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base vllm-sr/mobius-1: no se especifica si es un transformer denso, MoE o hibrido, ni los datos de entrenamiento, numero de tokens, composicion del dataset o tecnicas de alineamiento como RLHF o DPO. Los tags del repositorio indican muse_glimmer y decision-model, y la estructura del nombre de tensor empleado en el ejemplo de lectura (model.language_model.embed_tokens.weight, con dimension de embedding 6656) confirma un backbone de lenguaje convencional de embeddings de tokens.

La innovacion tecnica de este derivado es la cuantizacion FITQ 2.0: un esquema de pesos empaquetado con objetivo de 6 bits por peso y conversion rapida que preserva byte a byte la configuracion de decision y los readout weights del modelo original. El paquete elimino los pesos de vision y las extensiones opcionales, y no incluye un runtime que expanda los pesos empaquetados para ejecutar decisiones: el codigo de referencia en runtime/mobius/ no implementa carga de pesos FITQ. Los scripts que importen los modulos Python raiz del repositorio original deben fijar la revision 8c06ce991bf8708d8869b3be6d92b8972de762bd.

## Capacidades

- Clasificacion zero-shot en tareas de decision con preguntas de tipo Choice (varias opciones con criterios), Yes/No y Score.
- Decision API (model.decide) en el modelo BF16 original, no validada sobre estos pesos FITQ empaquetados.
- Extraccion de filas de embeddings de tokens en CPU mediante HxFile (el ejemplo de la model card lee tres filas, forma (3, 6656)).
- Verificacion de integridad del checkpoint con el comando fitq verify.
- Capacidades de generacion de texto libre, codigo, matematicas, tool calling o agentes: no documentadas en la informacion disponible.
- Capacidad de vision: excluida de este paquete.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Clasificacion de incidencias de soporte: usar la decision API del modelo BF16 para etiquetar, por ejemplo, si una reclamacion se resolvio con refund o replacement, con preguntas Choice y criterios explicitos; la formulacion de la model card (frase del cliente mas esquema de resolucion) encaja con este flujo.
- Enrutado de tickets o correos: preguntas Yes/No sobre si un mensaje requiere escalado humano o si cumple una politica, aprovechando el formato de decision sin generar texto libre.
- Moderacion o triaje de contenido: puntuacion Score sobre textos mediante el paquete de pesos, si el pipeline incluye el lector FITQ; valido como experimento hasta que se valide la calidad frente a BF16.
- Inventario y auditoria de pesos cuantizados: uso del lector HxFile y fitq verify para comprobar integridad de los 834 tensores y extraer embeddings concretos en CPU, util en pipelines internos de CI que gestionan checkpoints FITQ.
- Investigacion en cuantizacion de modelos de decision: comparar la calidad de FITQ 2.0 a 6 bpw frente a BF16 en tareas de clasificacion con etiquetas controladas, dado que la card afirma que la diferencia no esta medida.
- Prototipado de clasificadores sin entrenamiento: definir criterioss en un diccionario y obtener directamente la etiqueta para una frase; encaja en风险评估 de clientes o categorizacion de documentos cortos.
- Analisis de embeddings con fine-tuning posterior: extraer la matriz de embeddings con fitq y trabajar offline; requiere implementar la carga empaquetada en el propio framework.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la calidad de decision frente a BF16 no esta establecida y que la inferencia directa de decisiones desde estos pesos empaquetados no ha sido validada. No hay filas de MMLU, HumanEval, GSM8K ni otros resultados.

## Requisitos de hardware

- VRAM estimada para inferencia en formato FITQ 6 bpw: aproximadamente 20.3 GB solo de pesos; con overhed de runtime, reservar al menos 24 GB.
- Equivalente en BF16 del modelo base: con 26.51 B parametros a 2 bytes por peso serian unos 53 GB, lo que exige mas de una GPU de 80 GB o particionado.
- GPU recomendadas: para el checkpoint FITQ, una sola GPU de 24 GB (RTX 4090 o similar) podria alojar los pesos si existiera y estuviera validado un runtime de inferencia empaquetada, que la informacion disponible no documenta. Para el modelo BF16 original, A100 80 GB o H100 80 GB.
- Uso en CPU: la model card demuestra lectura de filas de embeddings en CPU con el lector FITQ; no se documenta inferencia completa en CPU.
- Opciones de despliegue: no estan disponibles para este paquete. Transformers estandar y el loader nativo de Semantic Router exigen soporte FITQ; el repositorio incluye runtime/mobius/ pero sin soporte de pesos empaquetados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---:|---|---|---|
| abhishekbhakat/mobius-1-fitq-6bpw-text | 7.76 B segun metadatos (26.51 B segun card) | no disponible | Apache 2.0 | Repo safetensors FITQ, 0 descargas | Derivado cuantizado de Mobius-1, solo texto |
| vllm-sr/mobius-1 | 26.51 B (BF16) | no disponible | Apache 2.0 | Modelo base, API de decision funcional | Incluye vision y extensiones opcionales |
| vLLM Semantic Router (Mobius nativo) | no disponible | no disponible | Apache 2.0 | Runtime del modelo | No carga shards FITQ empaquetados |

## Limitaciones y advertencias

- Desajuste de parametros entre la model card (26.51 B) y los metadatos del Hub (7.76 B); debe verificarse antes de dimensionar hardware.
- Calidad de decision frente a BF16 no establecida; no se conoce el impacto de la cuantizacion a 6 bpw en tareas de clasificacion.
- La inferencia de decisiones directamente desde los pesos FITQ empaquetados no ha sido validada; no use este repositorio como sustituto en el quick start del modelo BF16.
- El formato FITQ no lo cargan Transformers estandar ni el loader nativo de Semantic Router; requiere el lector fitq (commit 60e3442) y un runtime que la informacion disponible no proporciona.
- Excluye pesos de vision y extensiones opcionales: no sirve para entradas multimodales.
- Sesgos conocidos, riesgo de alucinacion e idiomas soportados no documentados.
- Licencia Apache 2.0 heredada del modelo original; el autor solo declara haber cambiado el formato de pesos y limitado el paquete a texto.
- Repositorio con 0 descargas y 0 likes y actualizado el mismo dia de creacion: riesgo alto de artefacto experimental sin soporte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abhishekbhakat/mobius-1-fitq-6bpw-text
- Modelo base: https://huggingface.co/vllm-sr/mobius-1
- Revision del modelo base referenciada: https://huggingface.co/vllm-sr/mobius-1/tree/e8a96166e1260f4b3fde02396505a7c369d44ea6
- Quick start oficial del modelo base: https://huggingface.co/vllm-sr/mobius-1#quick-start
- Lector FITQ: https://github.com/abhishekbhakat/fitq (commit 60e3442)
- Documentacion de Semantic Router: no disponible en la informacion proporcionada
