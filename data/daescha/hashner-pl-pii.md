# daescha/hashner-pl-pii

## Resumen

hashner-pl-pii es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de informacion personal identificable (PII) en texto en polaco. Lo desarrolla el autor independiente daescha y se distribuye en el formato de exportacion propio de su libreria hashner, un runtime en Rust para modelos NER. El modelo cubre tres tipos de entidad: PERSON, LOCATION y ORGANIZATION.

El modelo parte del checkpoint multilingue spaCy `xx_ent_wiki_sm` y se ha afinado sobre texto de Wikipedia en polaco etiquetado con GLiNER, complementado con spans dorados del dataset OpenPII 1.5M de Ai4Privacy. Su proposito es servir como componente de anonimizacion y enmascarado de datos personales en pipelines que procesan texto polaco, un idioma con menos cobertura en las herramientas comerciales de PII.

La relevancia es acotada: se trata de un modelo de investigacion con cero descargas en el momento de la consulta, sin pipeline declarado en Hugging Face y cuya unica via de uso documentada es la libreria hashner. No es un modelo generativo ni un LLM, sino un clasificador de tokens, por lo que las secciones sobre contexto, cuantizacion o tool calling no aplican en sentido estricto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NER sobre base spaCy `xx_ent_wiki_sm` (transformer/CNN de spaCy), exportado a formato hashner |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por la ventana del modelo spaCy base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | formato de exportacion hashner (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del pipeline NER de spaCy `xx_ent_wiki_sm`, un modelo multilingue de entidades entrenado originalmente sobre Wikipedia. Sobre esa base se ha realizado un fine-tuning supervisado para tres etiquetas: PERSON, LOCATION y ORGANIZATION. La exportacion se realiza al formato binario propio de hashner, la libreria en Rust del autor, por lo que no se distribuyen pesos en safetensors ni en GGUF.

El entrenamiento combina dos fuentes: texto de Wikipedia en polaco etiquetado automaticamente con GLiNER (destilacion de etiquetas) y spans dorados del dataset OpenPII 1.5M de Ai4Privacy. El codigo de entrenamiento y la preparacion de datos estan publicados en el repositorio `daescha/pii-distill`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, algo por otra parte poco habitual en tareas NER.

## Capacidades

- Deteccion de entidades de tipo PERSON (nombres de personas) en texto polaco.
- Deteccion de entidades de tipo LOCATION (lugares) en texto polaco.
- Deteccion de entidades de tipo ORGANIZATION (organizaciones) en texto polaco.
- Etiquetado a nivel de token orientado a tareas de enmascarado y anonimizacion de PII.
- Integracion con la libreria hashner en Rust mediante `hashner::Model::load`.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al polaco segun la model card, pese a partir de un checkpoint multilingue.

## Casos de uso

- Anonimizacion de textos en polaco antes de enviarlos a un LLM de terceros: el modelo detecta nombres, lugares y organizaciones y permite sustituirlos por placeholders, reduciendo la exposicion de datos personales en prompts.
- Cumplimiento de RGPD en pipelines de datos: integrado como paso previo al almacenamiento o al entrenamiento, permite marcar y enmascarar PII en corpus polacos, apoyandose en las etiquetas PERSON, LOCATION y ORGANIZATION.
- Preprocesado de expedientes y formularios en polaco: extraccion de entidades para indexar documentos por persona u organizacion manteniendo un registro separado de los identificadores.
- Redaccion de documentos legales o medicos: deteccion de nombres de pacientes o partes implicadas para generar versiones redactadas antes de su publicacion o comparticion.
- Construccion de datasets de entrenamiento libres de PII: uso del modelo como filtro sobre Wikipedia en polaco u otras fuentes para descartar o enmascarar spans sensibles antes de reutilizar el texto.
- Moderacion y revision de contenido generado por usuarios: marcado automatico de menciones a personas y organizaciones en foros o comentarios en polaco para su revision por moderadores.
- Enriquecimiento de buscadores internos: indexacion de entidades para permitir busquedas por nombre de persona u organizacion en corpus documentales en polaco.

## Benchmarks y rendimiento

Resultados de recall/precision reportados por el autor con la libreria hashner sobre el split de validacion de OpenPII:

| Modelo | OpenPII PER (recall/precision) | OpenPII LOC (recall/precision) |
|---|---|---|
| xx_ent_wiki_sm | 0,653 / 0,605 | 0,427 / 0,490 |
| hashner-pl-pii | 0,924 / 0,961 | 0,955 / 0,972 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, algo esperable al no tratarse de un modelo generativo. Tampoco se reportan metricas para la etiqueta ORGANIZATION.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del modelo base spaCy (`xx_ent_wiki_sm`), es previsible que quepa en CPU y en cualquier GPU consumer, pero no se confirma en la informacion disponible.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: probablemente si, aunque no se especifica.
- Opciones de despliegue: la unica via documentada es la libreria hashner (Rust) con `hashner::Model::load`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Entidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hashner-pl-pii | NER especializado en PII | pl | PERSON, LOCATION, ORGANIZATION | CC-BY-SA-4.0 | Hugging Face, formato hashner |
| spaCy `xx_ent_wiki_sm` | NER multilingue generico | multilingue | PERSON, LOCATION, ORGANIZATION, MISC | MIT | spaCy, ampliamente extendido |
| GLiNER | NER zero-shot | multilingue | configurable por prompt | no disponible en esta ficha | Hugging Face y libreria propia |

No se dispone de datos comparativos de rendimiento frente a otras alternativas especializadas en PII en polaco en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion con cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Solo cubre tres tipos de entidad (PERSON, LOCATION, ORGANIZATION); no detecta emails, telefonos, direcciones, numeros de documento ni otros identificadores habituales en tareas de PII.
- Solo soporta polaco; no debe asumirse comportamiento fiable en otros idiomas pese al origen multilingue del modelo base.
- Las etiquetas de entrenamiento proceden en parte de destilacion con GLiNER, lo que puede propagar sesgos y errores del etiquetador automatico.
- Riesgo de falsos negativos en nombres poco frecuentes, transliteraciones o entidades ambiguas; conviene combinarlo con reglas y validacion humana en entornos sensibles.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion y obliga a compartir bajo la misma licencia las obras derivadas; conviene revisar la compatibilidad con el producto antes de integrarlo.
- El formato de pesos es propietario de la libreria hashner, lo que limita la portabilidad a otros runtimes y aumenta el riesgo de dependencia de una herramienta con mantenimiento incierto.
- No se especifican requisitos de contexto ni limites de longitud de entrada; textos muy largos requeriran troceado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daescha/hashner-pl-pii
- Libreria hashner: https://github.com/daescha/hashner
- Codigo de entrenamiento y preparacion de datos: https://github.com/daescha/pii-distill
- Dataset OpenPII 1.5M (Ai4Privacy): https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- Dataset Wikipedia (Wikimedia): https://huggingface.co/datasets/wikimedia/wikipedia
- Modelo base spaCy `xx_ent_wiki_sm`: https://huggingface.co/spacy/xx_ent_wiki_sm
