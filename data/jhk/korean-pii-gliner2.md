# jhk/korean-pii-gliner2

## Resumen

korean-pii-gliner2 es un adaptador LoRA publicado por el usuario jhk que adapta el modelo base fastino/gliner2-privacy-filter-PII-multi a la deteccion de informacion personal (PII) en coreano, entrenado sobre el conjunto KDPII v1. Pertenece a la familia GLiNER2, un enfoque de reconocimiento de entidades nombradas de tipo zero-shot y condicionado por etiquetas: en lugar de una cabeza fija, el modelo recibe en inferencia el conjunto de etiquetas deseadas y devuelve los tramos de texto que las satisfacen. El repositorio no contiene pesos completos, solo el adaptador (`adapter_config.json` y `adapter_model.safetensors`, 13,2 MB), pensado para cargarse sobre el checkpoint base fijado a una revision concreta.

El interes practico esta en que resuelve un problema muy concreto de las empresas que operan en Corea del Sur: detectar y redactar datos personales en textos coreanos antes de almacenarlos o enviarlos a terceros. El modelo define un esquema de 60 etiquetas canonicas (42 heredadas del modelo base y 18 anadidas especificas del coreano), con `max_width=8` tokens de espacio en blanco por tramo. Se distribuye con licencia Apache 2.0 y tiene dimensiones muy reducidas en comparacion con LLM generalistas, lo que permite ejecutarlo en CPU.

La relevancia es sobre todo documental: el autor publica una evaluacion rigurosa sobre una particion de test congelada, con resultados modestos pero medidos (F1 de 0,3841 frente a 0,1480 del baseline zero-shot). El modelo es un ejemplo de adaptacion ligera de bajo coste para una tarea de privacidad regulatory-driven, no un sistema de redaccion automatizado listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2 (codificador transformer con cabeza de prediccion de tramos condicionada por etiquetas) + adaptador LoRA |
| Parametros totales | no disponible (el adaptador ocupa 13,2 MB; los parametros del modelo base no se detallan) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (limite de tramo `max_width=8` tokens de espacio en blanco) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (solo adaptador LoRA; requiere el modelo base full precision) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `fastino/gliner2-privacy-filter-PII-multi`, fijado a la revision `bb79244e189b0b5ae62b0abe00922b5931800864`. GLiNER2 es una arquitectura de extraccion de entidades que se condiciona por las etiquetas que se le pasan en inferencia: el modelo no tiene una lista cerrada de clases, sino que puntua tramos de texto frente a las descripciones de etiqueta que se le proporcionan, lo que permite usar cualquier subconjunto de las 60 etiquetas canonicas del esquema. La configuracion del adaptador es `r=16`, `lora_alpha=15.68`, `use_rslora=false`, con 10 epocas de entrenamiento. El autor aplica una escala de adaptador de 0,49 seleccionada unicamente en validacion. El SHA256 verificado de los pesos del adaptador es `0074ec625298a068fa52213d723a3e2875627401d43136d69856db77d5ec4b18`.

El entrenamiento se realizo sobre KDPII v1, un conjunto de entidades PII en coreano, con un esquema de 60 etiquetas canonicas: 42 nombres conservados del modelo base Fastino y 18 anadidos especificos del coreano, cada uno con descripcion en coreano. La evaluacion se hizo sobre una particion de test congelada (`test.json`, 4.891 filas, 2.210 triples gold unicos y 2.211 tramos, SHA256 de secuencia de texto `e5813a8a3a04bcaee144ac6d11e69ac725d960e4d4784bb0c0d416c2a7fd0ee8`, umbral 0,5), disjunta de train y validacion. No se documenta en la informacion disponible el volumen de tokens ni la composicion del dataset de entrenamiento, ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento de entidades nombradas (NER) orientado a PII en coreano, con esquema configurable de 60 etiquetas canonicas.
- Extraccion condicionada por etiquetas: en inferencia se puede pasar cualquier subconjunto de las 60 clases y el modelo puntua en funcion de ellas.
- Deteccion de entidades en texto mixto hangul-latin, incluyendo correos electronicos con dominio coreano.
- Devuelve tramos con offsets exactos de caracter (`start`, `end`, `label`, `confidence`) utilizables para redaccion, enmascarado o sustitucion.
- Soporta clasificacion de tipo `token-classification` con `AutoExtractor` de la libreria gliner2 (>=2.2.0).
- No hay constancia en la informacion disponible de soporte de tool calling, modo agente, razonamiento multi-paso, vision, audio ni capacidades multilingues mas alla del coreano.

## Casos de uso

- Redaccion de datos personales en documentos internos: el modelo permite extraer nombres, correos, direcciones y fragmentos de ciudad con offsets exactos, de modo que un pipeline de preprocesado puede sustituir esos tramos por marcadores antes de persistir el texto.
- Cumplimiento normativo en texto de servidores de atencion al cliente: en paises con legislacion estricta de privacidad (Corea del Sur), se usa como filtro previo para detectar identificadores antes de archivar conversaciones o enviarlas a analitica.
- Enmascarado previo a entrenamiento de modelos: las pipelines de NLP pueden pasar por este extractor los corpus coreanos para eliminar PII antes de usarlos como datos de entrenamiento, reduciendo riesgo regulatorio.
- Construccion de conjuntos de datos anotados: al recibir un subconjunto de etiquetas en inferencia, el modelo sirve para pre-etiquetar corpus con las 60 clases y luego revisar manualmente solo los aciertos dudosos.
- Verificacion de liberaciones de texto: integrado en un flujo de CI antes de publicar articulos, transcripciones o foros, devuelve avisos por etiqueta sensible.
- Analisis forense y auditoria de privacidad: identificar que tipos de identificadores aparecen y con que confianza en un lote, para priorizar que porciones se redactan.

## Benchmarks y rendimiento

Los resultados publicados en la model card se evaluan con coincidencia exacta de entidad sobre el triple `(start, end, label)` en la particion de test congelada de KDPII v1, agregado a nivel micro, umbral 0,5:

| Modelo | TP | FP | FN | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|
| Baseline zero-shot (modelo base) | 436 | 3245 | 1774 | 0,1184 | 0,1973 | 0,1480 |
| LoRA escala 0,49 | 638 | 474 | 1572 | 0,5737 | 0,2887 | 0,3841 |

Mejora absoluta de F1: +0,2361 (`0.3841059602649007` frente a `0.14802240706161943`). Entorno de medida: gliner2 2.2.2, transformers 5.8.0, torch 2.11.0+cu130, CUDA, batch 8.

Desglose en etiquetas coreanas consideradas dificiles por el paper de KDPII (misma particion de test):

| Etiqueta | Precision | Recall | F1 | Soporte | TP |
|---|---:|---:|---:|---:|---:|
| `name` | 0,4174 | 0,2712 | 0,3288 | 177 | 48 |
| `nickname` | 0,4091 | 0,0928 | 0,1513 | 97 | 9 |
| `military_camp` | 0,6333 | 0,5938 | 0,6129 | 32 | 19 |
| `club` | 0,6341 | 0,1940 | 0,2971 | 134 | 26 |
| `position` | 0,5882 | 0,0806 | 0,1418 | 124 | 10 |
| `workplace` | 0,6500 | 0,3451 | 0,4509 | 113 | 39 |
| `place` | 0,5208 | 0,2336 | 0,3226 | 107 | 25 |

Los datos detallados por etiqueta de las 60 clases estan en `docs/kdpii-v1-lora-scaled-result.json` en el repositorio de codigo del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato explicito; el modelo se ha probado en CPU con gliner2 2.2.0 y map_location="cpu", y el adaptador pesa 13,2 MB, por lo que el cuello de botella es el tamano del checkpoint base (no detallado en la informacion proporcionada).
- GPU recomendadas: no disponibles datos de referencia publicados por el autor; por las pruebas con CUDA y batch 8, cualquier GPU consumer con suficiente VRAM para el modelo base es suficiente.
- Cabe en GPU consumer: si, segun las pruebas publicadas en CPU; el modelo base no tiene una cifra de parametros explicita.
- Opciones de despliegue: libreria gliner2 (`AutoExtractor`), con transformers; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No hay suficiente informacion en los datos proporcionados para construir una comparativa cuantitativa con alternativas de la misma categoria. Se dispone unicamente del baseline zero-shot del propio modelo base:

| Modelo | Tipo | Idioma | Licencia | Contexto | F1 en KDPII v1 test (UMBRAL 0,5) |
|---|---|---|---|---|---|
| jhk/korean-pii-gliner2 | LoRA sobre GLiNER2 | coreano | Apache 2.0 | no disponible | 0,3841 |
| fastino/gliner2-privacy-filter-PII-multi | GLiNER2 base multi-PII (zero-shot) | multi-PII (no detail) | no disponible | no disponible | 0,1480 |

Otras alternativas como modelos NER dedicados (por ejemplo, GLiNER original, Presidio o modelos NER coreanos) no estan documentadas en la informacion disponible.

## Limitaciones y advertencias

- Requiere cargar el checkpoint base fijado a la revision `bb79244e189b0b5ae62b0abe00922b5931800864`; no es un modelo autonomo.
- Los valores absolutos de precision y recall son bajos: F1 de 0,3841 significa que mas de la mitad de las entidades gold no se detectan y que hay una tasa de falsos positivos apreciable (474 FP frente a 638 TP). No es suficiente por si solo para redaccion automatica sin revision humana.
- El ejemplo documentado muestra omisiones relevantes: en un texto mixto de 91 caracteres pierde el telefono `010-1234-5678`, la calle `테헤란로 123번지` y la empresa `코리아테크`.
- Etiquetas dependientes del contexto como `nickname` (F1 0,1513), `position` (0,1418) y `name` (0,3288) tienen un recall muy bajo (por debajo de 0,10 para nickname y position).
- El esquema de 60 etiquetas canonicas puede requerir pasar un subconjunto apropiado; pasar todas las etiquetas puede aumentar falsos positivos por ambiguedad.
- No se documenta la longitud de contexto del modelo base; textos muy largos pueden requerir troceado previo.
- Aunque la licencia declarada es Apache 2.0, la model card no detalla condiciones de los datos de entrenamiento (KDPII v1) ni del modelo base, lo que es un caveat a revisar antes de uso comercial.
- Sesgos: no hay informacion disponible sobre sesgos en la informacion proporcionada.

## Enlaces

- Repositorio del modelo: https://huggingface.co/jhk/korean-pii-gliner2
- Modelo base: https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi
- Modelo base, revision fijada: https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi/tree/bb79244e189b0b5ae62b0abe00922b5931800864
- Paper KDPII v1 (referencia en model card): https://arxiv.org/abs/2605.09973
