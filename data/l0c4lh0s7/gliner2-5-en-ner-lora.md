# l0c4lh0s7/gliner2.5-en-ner-lora

## Resumen

`gliner2.5-en-ner-lora` es un adaptador LoRA para el modelo base `fastino/gliner2.5-base-v1` (arquitectura de frontera GLiNER2.5 basada en DeBERTa-v3-base) que realiza reconocimiento de entidades nombradas (NER) en ingles con seis etiquetas en lenguaje natural: persona, ubicacion, organizacion, entidad nombrada miscelanea, numero y fecha u hora. Lo desarrolla el usuario de Hugging Face `l0c4lh0s7` como componente de la metrica de entidades del sistema Syrinx-3B, participante en Inter IIT Tech Meet 15.0 (Sarvam), para evaluar traduccion de voz a voz en streaming de hindi a ingles.

El adaptador resuelve un problema concreto: detectar en el texto ingles de referencia y en la salida del sistema los nombres, numeros y fechas pronunciados, de modo que la metrica pueda penalizar tanto las entidades omitidas como las falsas. Se entrena con un enfoque orientado a la precision, con un unico umbral de 0,5 para las seis etiquetas y normalizacion de guiones a espacios como preprocesado.

Es relevante porque demuestra que un adaptador pequeno (10,9 MB, 2.715.664 parametros entrenables, el 1,38 % del total) sobre un modelo base publico con licencia Apache-2.0 puede superar ampliamente a reglas ajustadas y a extractores previos en un dominio especializado. **Importante:** el repositorio solo contiene codigo y model card; los pesos del adaptador no estan publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2.5 (arquitectura de frontera) sobre DeBERTa-v3-base, con adaptador LoRA (rango 16, alpha 32, dropout 0,05) |
| Parametros totales | 196.297.255 (modelo base mas adaptador) |
| Parametros activos | No es MoE; 2.715.664 parametros entrenables (1,38 %) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptador LoRA de 10,9 MB; pesos no publicados en el repositorio; el modelo base se descarga de `fastino/gliner2.5-base-v1` |

## Arquitectura y entrenamiento

El modelo parte de `fastino/gliner2.5-base-v1`, un modelo de la familia GLiNER2.5 basado en DeBERTa-v3-base. GLiNER2 es una arquitectura guiada por esquema (schema-driven): las etiquetas se pasan como texto en lenguaje natural en cada llamada, lo que permite definir seis tipos de entidad sin reentrenar la cabeza. Sobre esa base se aplica un adaptador LoRA (rango 16, alpha 32, dropout 0,05) que alcanza su mejor punto en la epoca 4 de 10 como maximo, con parada temprana (paciencia 3) segun la perdida de validacion (108,1). El entrenamiento se hizo en una unica NVIDIA T4 durante unos 290 segundos, en fp16, con tasa de aprendizaje 5e-4, planificador coseno y warm-up del 0,1; el adaptador tiene 10,9 MB.

Los datos proceden de un conjunto de 55.892 clips (lado ingles del Final-Dataset del equipo). Se etiquetaron 2.142 frases procedentes de 1.696 clips, con 5.020 entidades en total: LOC 1.390 (27,7 %), NUMEX 1.091 (21,7 %), PER 901 (17,9 %), ORG 761 (15,2 %), TIMEX 636 (12,7 %) y MISC 241 (4,8 %). El 27 % de las frases no contiene entidades, de modo que el adaptador aprende que una frase puede no tener ninguna. El etiquetado lo genero un LLM siguiendo una hoja de reglas escrita, con comprobacion manual. Los conjuntos se separan por clip (nunca por frase) para evitar solapamiento de ponentes: entrenamiento 1.456 frases, validacion 245 (hash MD5 de `source|speaker` mod 100 < 15) y Test B 441 frases de 400 clips reservados por fuente (shrutilipi 160, gramvaani 160, respin 80). Las reglas incluyen contar cada mencion (un nombre repetido se etiqueta dos veces), tratar marcas y aplicaciones como ORG, identificadores y esquemas gubernamentales como MISC, lugares numerados como LOC, y no etiquetar pronombres, titulos sin nombre, palabras de parentesco, sustantivos genericos ni nombres de idioma. En entrenamiento se declaran las seis etiquetas incluso en frases sin entidades, y se normalizan los guiones a espacios en texto y spans (220 spans dorados contenian guiones).

## Capacidades

- Reconocimiento de entidades nombradas en ingles con seis etiquetas en lenguaje natural: `person`, `location`, `organization`, `miscellaneous named entity`, `number`, `date or time`.
- Clasificacion por tokens (pipeline `token-classification`) con umbral unico de 0,5 para las seis etiquetas.
- Deteccion de entidades en frases conversacionales cortas, propias de traducion de voz, con nombres, lugares, cantidades y fechas de origen indio.
- Capacidad de devolver cero entidades: se entreno con un 27 % de frases sin entidades.
- Normalizacion de guiones a espacios como parte del preprocesado de entrada.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No se documenta vision ni audio: el modelo opera sobre texto.
- Multilingue: no, solo ingles.

## Casos de uso

- Evaluacion de traduccion de voz a voz en streaming: extraer nombres, numeros y fechas del texto ingles de referencia y de la salida del sistema para verificar si se conservaron las entidades dichas; es el uso original para el que se construyo el adaptador.
- Metrica de entidades en sistemas de traduccion automatica (hindi a ingles): calcular precision y recall de entidades entre la referencia y la hipotesis, penalizando tanto omisiones como falsas detecciones.
- Extraccion de informacion en transcripciones de atencion al cliente: detectar nombres de personas, importes, fechas y empresas en dialogos cortos de usuario.
- Anonimizacion o enmascarado de datos personales en textos en ingles: localizar nombres de persona, organizaciones y lugares numerados antes de almacenar o publicar una transcripcion.
- Analisis de consultas ciudadanas en ingles (servicios publicos): identificar esquemas e identificadores gubernamentales (MISC), ubicaciones y fechas para encaminar la consulta a un departamento.
- Construccion de pipelines de extraccion de entidades con esquema personalizable: al ser un modelo guiado por esquema, se pueden reenviar las seis etiquetas en cada llamada como contrato fijo de extraccion.
- Prototipado rapido de NER en ingles: el adaptador es pequeno (10,9 MB) y se puede intercambiar sobre el modelo base sin reentrenar la arquitectura completa.

## Benchmarks y rendimiento

Table de resultados del conjunto Test A (conjunto separado, evaluacion de nombres) y puntuaciones agregadas:

| Metrica | Resultado |
|---|---|
| Test A (nombres): precision | 0,882 |
| Test A (nombres): recall | 0,903 |
| Test A (nombres): F1 | 0,893 |
| Base model con reglas y ajustes tuneados (Test A F1) | 0,780 |
| Finder anterior de la evaluacion (Test A F1) | 0,391 |
| Macro F1 (cuatro conjuntos) | 0,923 |
| Precision macro (cuatro conjuntos) | 0,942 |
| Recall macro (cuatro conjuntos) | 0,906 |
| F1 con las seis etiquetas juntas | 0,947-0,961 (en todos los conjuntos) |

Tiempo de entrenamiento: aproximadamente 290 s en una NVIDIA T4. No se han publicado resultados de MMLU, HumanEval o GSM8K; este modelo no realiza tareas generativas generales.

## Requisitos de hardware

- Inferencia sobre el modelo base de 196,3 millones de parametros mas el adaptador LoRA de 10,9 MB; la huella de memoria en fp16 ronda los 0,4 GB solo en pesos, sin contar activaciones.
- Cabe en GPU de consumo; se ha entrenado en una NVIDIA T4 (16 GB), y por tamano es viable en tarjetas desde 8 GB en adelante para inferencia.
- GPU recomendadas: NVIDIA T4, RTX 3060, RTX 4090, A10, A100 o H100 para inferencia en lote a gran volumen.
- Opciones de despliegue: libreria `gliner2` (la declarada por el modelo); para servirlo como pipeline de token-classification se podria usar cualquier servidor que cargue el base con el adaptador LoRA, aunque no se documenta compatibilidad explicita con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el entrenamiento tardo unos 290 s en una T4, pero no se publican cifras de inferencia.
- Nota critica: los pesos del adaptador no estan publicados, por lo que el despliegue no es posible hasta que el autor libere el adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado NER | Licencia | Pesos publicados |
|---|---|---|---|---|---|
| `gliner2.5-en-ner-lora` | 196,3 M (2,7 M entrenables) | No disponible | F1 0,893 en Test A; macro F1 0,923 | Apache-2.0 | No (solo codigo y model card) |
| `fastino/gliner2.5-base-v1` | No disponible en la informacion | No disponible | F1 0,780 en Test A con reglas y ajustes tuneados | Apache-2.0 | Si |
| Finder anterior de la evaluacion | No disponible | No disponible | F1 0,391 en Test A | No disponible | No disponible |

El adaptador mejora al modelo base con reglas tuneadas en 0,113 puntos de F1 en el conjunto Test A (0,893 frente a 0,780) y supera al finder anterior en 0,502 puntos (0,391). No hay informacion sobre otros comparables con la misma tarea y tamano.

## Limitaciones y advertencias

- **Los pesos no estan publicados**: el repositorio contiene codigo y model card, pero no el adaptador; los ejemplos que cargan `cryptic-mortal/gliner2.5-en-ner-lora` no funcionaran hasta que se publiquen.
- Solo soporta ingles; el dominio de entrenamiento son frases conversacionales cortas de traducion de voz con entidades de origen indio, por lo que el rendimiento fuera de ese dominio no esta garantizado.
- La evaluacion reportada se centra en cuatro conjuntos derivados del mismo corpus; no se han publicado pruebas en corpus de NER generalistas como CoNLL-2003.
- Es un modelo de extraccion por esquema: las etiquetas se pasan en cada llamada y deben coincidir con las cadenas exactas documentadas; un cambio de redaccion puede alterar el comportamiento.
- Riesgo de alucinacion de entidades no medido de forma independiente; el diseño prioriza precision, pero no se detallan tasas de error en dominios fuera de los conjuntos de evaluacion.
- La licencia Apache-2.0 del adaptador permite uso comercial, pero los pesos no estan liberados, lo que impide su uso en produccion.
- No se documentan sesgos conocidos ni limitaciones de longitud de contexto.
- El etiquetado de los datos lo genero un LLM con revision manual parcial; no se cuantifica la tasa de error de las etiquetas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/l0c4lh0s7/gliner2.5-en-ner-lora
- Modelo base: https://huggingface.co/fastino/gliner2.5-base-v1
- Proyecto Syrinx-3B: https://huggingface.co/cryptic-mortal/syrinx-3B
- Repositorio alternativo mencionado en la model card: https://huggingface.co/cryptic-mortal/gliner2.5-en-ner-lora
