# daescha/hashner-nl-pii

## Resumen

hashner-nl-pii es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de informacion personal identificable (PII) en neerlandes. Lo desarrolla el autor daescha y se distribuye en el formato de exportacion de la libreria hashner, un runtime propio escrito en Rust. El modelo parte de la base multilingue `xx_ent_wiki_sm` de spaCy, afinada para las categorias PERSON, LOCATION y ORGANIZATION, que son las etiquetas tipicas de un sistema de anonimizacion o enmascarado de datos.

El modelo resuelve un problema concreto: la deteccion de nombres de personas, lugares y organizaciones en texto neerlandes para tareas de privacidad, cumplimiento normativo (RGPD) y preprocesado de datos. Frente al modelo base multilingue, el ajuste fino reporta mejoras sustanciales de recall y precision en todos los conjuntos de evaluacion, especialmente en LOC y ORG, donde el modelo base tenia un rendimiento muy bajo.

Es relevante por su enfoque de destilacion: se ha entrenado a partir de etiquetas generadas por GLiNER sobre texto de Gretel y Wikipedia neerlandesa, combinadas con spans dorados de OpenPII. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo es de 0.0 GB, lo que sugiere pesos muy ligeros o que el artefacto no esta completamente subido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NER basado en spaCy `xx_ent_wiki_sm` (transformer/CNN multilingue de spaCy), exportado en formato hashner |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | neerlandes (nl) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | formato de exportacion hashner (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo se construye sobre `xx_ent_wiki_sm`, el modelo NER multilingue de spaCy entrenado originalmente sobre Wikipedia. Sobre esa base se realiza un ajuste fino supervisado para las etiquetas PERSON, LOCATION y ORGANIZATION, especifico para neerlandes. El resultado se exporta al formato binario propio de hashner, que se carga mediante la API `hashner::Model::load` en Rust.

El entrenamiento combina tres fuentes de datos: etiquetas generadas por GLiNER sobre texto de Gretel, texto de Wikipedia neerlandesa (CC-BY-SA-4.0) y spans dorados del dataset OpenPII 1.5M de Ai4Privacy / Ai Suisse SA (CC-BY-4.0). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO. La innovacion principal es el pipeline de destilacion de etiquetas (GLiNER como profesor) y la integracion con un runtime de inferencia en Rust.

## Capacidades

- Reconocimiento de entidades nombradas en neerlandes para las categorias PERSON, LOCATION y ORGANIZATION.
- Deteccion de PII orientada a tareas de anonimizacion y enmascarado de datos.
- Inferencia mediante la libreria hashner en Rust, con carga de modelo desde directorio local.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta capacidad de generacion de texto: es un modelo discriminativo de etiquetado de tokens.
- No se documentan capacidades multilingues mas alla del neerlandes.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Anonimizacion de documentos legales en neerlandes: el modelo detecta nombres de personas, lugares y organizaciones para sustituirlos por marcadores antes de compartir contratos o expedientes, reduciendo el riesgo de fuga de datos personales.
- Cumplimiento del RGPD en pipelines de datos: integrado como paso previo al almacenamiento o al entrenamiento de otros modelos, permite enmascarar PII en corpus neerlandeses de forma automatizada.
- Preprocesado de registros de atencion al cliente: deteccion de nombres y organizaciones en transcripciones o correos para redactar logs antes de su analisis o envio a terceros.
- Curacion de datasets de investigacion: limpieza de corpus de Wikipedia u otras fuentes neerlandesas para eliminar referencias a personas reales antes de su publicacion.
- Enriquecimiento de datos estructurados: extraccion de entidades PERSON, LOC y ORG de texto libre neerlandes para poblar bases de datos o grafos de conocimiento.
- Moderacion y filtrado de contenido: identificacion de entidades en textos generados por usuarios para aplicar politicas de privacidad o de contenido.
- Integracion en servicios backend en Rust: al cargarse con la libreria hashner, encaja en servicios de alto rendimiento escritos en Rust que necesiten etiquetado de entidades en linea.

## Benchmarks y rendimiento

Los resultados publicados en la model card son de recall/precision con la libreria hashner, comparando el modelo base `xx_ent_wiki_sm` con este ajuste fino:

| Modelo | Gretel PER | Gretel LOC | Gretel ORG | OpenPII PER | OpenPII LOC |
|---|---|---|---|---|---|
| xx_ent_wiki_sm | .644/.315 | .528/.133 | .481/.229 | .707/.711 | .385/.495 |
| this model | .748/.555 | .851/.548 | .688/.505 | .876/.862 | .834/.943 |

La evaluacion de OpenPII procede del split de validacion, por lo que no solapa con los textos de entrenamiento. No se publican resultados de MMLU, HumanEval ni GSM8K, que no aplican a un modelo NER.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al derivar de un modelo spaCy ligero, se espera un consumo muy bajo, aunque el dato no esta confirmado.
- GPU recomendadas: no disponible; probablemente funcione en CPU sin problema dado el tamano reducido del modelo base.
- Cabe en GPU consumer: previsiblemente si, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: libreria hashner (Rust) mediante `hashner::Model::load`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hashner-nl-pii | no disponible | no disponible | Gretel PER .748/.555; OpenPII PER .876/.862 (recall/precision) | CC-BY-SA-4.0 | Hugging Face |
| spaCy `xx_ent_wiki_sm` | no disponible | no disponible | Gretel PER .644/.315; OpenPII PER .707/.711 | MIT | spaCy / Hugging Face |
| GLiNER (profesor) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros modelos NER neerlandeses especializados en PII en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre neerlandes; no se garantiza su rendimiento en otros idiomas aunque el modelo base sea multilingue.
- Se limita a tres categorias (PERSON, LOCATION, ORGANIZATION); no detecta otras PII como numeros de telefono, IBAN, correos o documentos de identidad.
- Riesgo de alucinacion y falsos positivos inherente a los modelos NER, especialmente en nombres ambiguos o toponimos que coinciden con palabras comunes.
- Posibles sesgos heredados del modelo base y de los datos de entrenamiento (Wikipedia, Gretel, OpenPII), que pueden infrarepresentar ciertos nombres o variantes regionales.
- Licencia CC-BY-SA-4.0: permite uso comercial pero exige atribucion y compartir bajo la misma licencia las obras derivadas; conviene revisar la compatibilidad con el producto.
- El formato de pesos es propietario de hashner, lo que limita la portabilidad a otros runtimes (no hay safetensors ni GGUF).
- Repositorio con 0 descargas y 0 likes, y tamano de 0.0 GB: conviene verificar la integridad y el contenido real del artefacto antes de usarlo en produccion.
- No se han documentado evaluaciones de robustez frente a texto ruidoso, abreviaturas o errores ortograficos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daescha/hashner-nl-pii
- Repositorio hashner: https://github.com/daescha/hashner
- Codigo de entrenamiento y preparacion de datos: https://github.com/daescha/pii-distill
- Dataset OpenPII 1.5M: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
