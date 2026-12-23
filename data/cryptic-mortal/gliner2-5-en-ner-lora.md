# cryptic-mortal/gliner2.5-en-ner-lora

## Resumen

gliner2.5-en-ner-lora es un adaptador LoRA sobre el modelo base `fastino/gliner2.5-base-v1` (arquitectura GLiNER2.5 con encoder DeBERTa-v3-base) desarrollado por el usuario cryptic-mortal como componente del sistema Syrinx-3B, presentado en el Inter IIT Tech Meet 15.0 (Sarvam). Su funcion es la extraccion de entidades nombradas (NER) en texto en ingles: detecta nombres de personas, ubicaciones, organizaciones, entidades miscelaneas, numeros y fechas u horas mediante un esquema de seis etiquetas en lenguaje natural.

El adaptador se diseno especificamente para evaluar traduccion de voz en streaming hindi-ingles: la metrica comprueba si un sistema de traduccion conserva los nombres, numeros y fechas pronunciados, y este LoRA localiza esas entidades tanto en la referencia en ingles como en la salida del sistema. El entrenamiento prioriza la precision, ya que una entidad falsa penaliza tanto como una omitida.

El adaptador ocupa 10,9 MB en disco, entrena el 1,38 % de los parametros (2.715.664 de 196.297.255 totales con el adaptador) y se entreno en unos 290 segundos sobre una unica NVIDIA T4. Es relevante porque demuestra que un ajuste LoRA ligero sobre un modelo base Apache-2.0 puede superar ampliamente a heuristicas ajustadas en una tarea de extraccion de entidades en dominio acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2.5 (boundary architecture) con encoder DeBERTa-v3-base; adaptador LoRA |
| Parametros totales | 196.297.255 (incluyendo adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | adaptador LoRA (10,9 MB); pesos del adaptador no publicados en el repositorio |

## Arquitectura y entrenamiento

El modelo base `fastino/gliner2.5-base-v1` emplea la arquitectura GLiNER2.5, un modelo de extraccion de entidades guiado por esquema (schema-driven) construido sobre un encoder DeBERTa-v3-base. Sobre el se aplica un adaptador LoRA de rango 16, alpha 32 y dropout 0,05, con un total de 2.715.664 parametros entrenables (1,38 % del total). El checkpoint utilizado corresponde a la epoca 4 de la ejecucion `r16 / lr 5e-4`, seleccionada por menor perdida de validacion.

El entrenamiento uso 1.456 frases de entrenamiento (467 sin entidades) y 245 de validacion, extraidas de un pool de 55.892 clips en ingles; los splits se hicieron por clip, nunca por frase. El conjunto etiquetado contiene 2.142 frases de 1.696 clips con 5.020 entidades: LOC 1.390 (27,7 %), NUMEX 1.091 (21,7 %), PER 901 (17,9 %), ORG 761 (15,2 %), TIMEX 636 (12,7 %) y MISC 241 (4,8 %). Las etiquetas se generaron con un LLM siguiendo una hoja de reglas escrita, con comprobaciones manuales. Se normalizaron los guiones a espacios en texto y spans (220 spans dorados contenian guiones). Hiperparametros: tasa de aprendizaje 5e-4 con schedule coseno y warm-up 0,1, batch size 8, precision fp16, hasta 10 epocas con early stopping (paciencia 3), parada en la epoca 4 con perdida de validacion 108,1. El entrenamiento declara las seis etiquetas en todas las frases, incluidas las negativas, para conservar los ejemplos sin entidades.

## Capacidades

- Extraccion de entidades nombradas en ingles con seis etiquetas: `person` (PER), `location` (LOC), `organization` (ORG), `miscellaneous named entity` (MISC), `number` (NUMEX) y `date or time` (TIMEX).
- Esquema guiado por lenguaje natural: las etiquetas se pasan como cadenas de texto en cada llamada, siguiendo el diseno schema-driven de GLiNER2.
- Diseno orientado a precision: umbral unico de 0,5 para las seis etiquetas, con normalizacion de guiones a espacios.
- Optimizado para ingles conversacional de traduccion de voz, con nombres, lugares, importes y fechas de origen indio.
- Manejo de frases sin entidades: el 27 % del entrenamiento no contiene entidades, de modo que el modelo aprende a devolver listas vacias.
- No dispone de generacion de texto, razonamiento generativo, codigo, vision, tool calling ni capacidades de agente: es un clasificador de tokens (token-classification).

## Casos de uso

- Evaluacion de traduccion de voz en streaming: el adaptador se usa como buscador de entidades dentro de la metrica de entidades del sistema Syrinx-3B, comparando las entidades de la referencia en ingles con las de la salida traducida para comprobar que se conservan nombres, numeros y fechas.
- Control de calidad de subtitulos y transcripciones: detectar automaticamente nombres propios, cifras y fechas en transcripciones en ingles para verificar que no se han perdido ni corrompido durante el proceso.
- Extraccion de informacion en dominios con nombres indios: telefonos de atencion al cliente, actas o notas de reunion donde aparecen nombres, lugares, importes y fechas; el modelo se entreno especificamente con ese tipo de entidades.
- Anonimizacion y enmascarado de PII: localizar nombres de personas, lugares y numeros en textos en ingles antes de aplicar redaccion o seudonimizacion, aprovechando su diseno orientado a precision.
- Indexacion y busqueda estructurada de documentos: poblar campos de metadatos (persona, organizacion, fecha, importe) en pipelines de information extraction sobre corpus en ingles.
- Analisis de conversaciones de soporte: extraer entidades de turnos cortos y conversacionales, escenario para el que el adaptador fue ajustado, y alimentar paneles o alertas con los datos extraidos.
- Filtrado previo en pipelines de datos: descartar o priorizar frases que contienen entidades concretas (por ejemplo, fechas o importes) antes de un procesamiento posterior mas costoso.

## Benchmarks y rendimiento

| Conjunto / metrica | Precision | Recall | F1 |
|---|---|---|---|
| Nombres (PER) en Test A (dataset separado) | 0,882 | 0,903 | 0,893 |
| Base model con reglas y ajustes afinados (PER, Test A) | no disponible | no disponible | 0,780 |
| Buscador anterior de la evaluacion (PER, Test A) | no disponible | no disponible | 0,391 |
| Macro F1 en cuatro conjuntos de evaluacion | 0,942 | 0,906 | 0,923 |
| Seis tipos juntos, todos los conjuntos | no disponible | no disponible | 0,947-0,961 |

Los datos publicados en la model card indican que el adaptador supera al modelo base con reglas y ajustes afinados (F1 0,893 frente a 0,780 en nombres sobre Test A) y al buscador anterior de la evaluacion (0,391). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base DeBERTa-v3-base con 196,3 M de parametros totales mas un adaptador de 10,9 MB es ligero y cabe con holgura en GPU de consumo.
- GPU recomendadas: NVIDIA T4 (hardware usado para el entrenamiento, unos 290 s); cualquier GPU con al menos unos pocos GB de VRAM es suficiente para inferencia.
- Cabe en GPU de consumo: si, por el tamano del modelo base y del adaptador.
- Opciones de despliegue: libreria `gliner2` (pipeline `token-classification`); no se detallan opciones como vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (PER, Test A) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gliner2.5-en-ner-lora (este) | 196,3 M (1,38 % entrenable) | no disponible | F1 0,893 | apache-2.0 | Adaptador no publicado en el repositorio |
| fastino/gliner2.5-base-v1 con reglas afinadas | no disponible | no disponible | F1 0,780 | apache-2.0 (segun model card del autor) | Publico en Hugging Face |
| Buscador anterior de la evaluacion | no disponible | no disponible | F1 0,391 | no disponible | no disponible |

## Limitaciones y advertencias

- Los pesos del adaptador no estan publicados en el repositorio: la model card indica que solo contiene codigo y documentacion, por lo que los snippets que cargan `cryptic-mortal/gliner2.5-en-ner-lora` no funcionan sin los pesos.
- El script de entrenamiento LoRA no se conservo, lo que dificulta reproducir el ajuste.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- El modelo esta especializado en ingles conversacional de traduccion de voz con entidades de origen indio; su rendimiento en otros dominios o registros no esta documentado.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion de entidades: el diseno prioriza precision, pero no se publican tasas de falsos positivos fuera de los conjuntos de evaluacion descritos.
- Restricciones de licencia: apache-2.0, sin restricciones comerciales conocidas; el modelo base debe descargarse de su propio repositorio al cargar.
- Caveat para produccion: el adaptador se valido sobre conjuntos pequenos (Test B con 441 frases de 400 clips; Test A como dataset separado) y su comportamiento con esquemas distintos de las seis etiquetas no esta documentado.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/cryptic-mortal/gliner2.5-en-ner-lora
- Modelo base: https://huggingface.co/fastino/gliner2.5-base-v1
- Proyecto Syrinx-3B: https://huggingface.co/cryptic-mortal/syrinx-3B
