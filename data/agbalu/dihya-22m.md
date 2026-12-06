# agbalu/Dihya-22M

## Resumen

Dihya-22M es un modelo de identificación de lengua (language identification) de 21.999.616 parámetros publicado por el usuario agbalu en Hugging Face. Se trata de un Conv-Transformer a nivel de byte que clasifica texto en veintidós clases que cubren el continuo dialectal bereber (amazigh) en escritura latina y neo-tifinag, los dialectos árabes del norte de África en escritura árabe y en arabizi latino, el árabe estándar moderno y varias lenguas internacionales. Es la evolución del checkpoint anterior Dihya-5M, del que amplía el inventario de siete a veintidós clases.

El problema que aborda es estructural: los identificadores de lengua de amplia cobertura, como `lid218e` de NLLB o GlotLID, colapsan las variedades bereberes hermanas en kabyle, lo que contamina silenciosamente los corpus web y paralelos que se filtran con esas etiquetas. Dihya-22M reduce drásticamente esa fuga: la confusión de tamazight del Atlas central hacia kabyle baja del 16,0 % al 2,58 %, y la de tamasheq del 7,3 % al 0,16 %. Sobre un conjunto de test estratificado de 14.247 frases alcanza un 91,90 % de accuracy y un 0,9180 de macro-F1 sobre las veintidós clases.

El modelo incorpora además predicción conformal con un cuantil de 0,9526 a una cobertura nominal del 99,0 %, de modo que puede devolver un conjunto de etiquetas en lugar de una sola cuando el texto cae sobre el continuo y carece de marcadores distintivos. Está publicado bajo licencia Apache 2.0 y se distribuye en formato safetensors para la librería transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conv-Transformer a nivel de byte (byte-level) |
| Parámetros totales | 21.999.616 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | kab, shi, rif, taq, tzm, shy, mzb, arq, ary, ara, fra, eng, spa, zho (22 clases, 5 sistemas de escritura) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Dihya-22M es un Conv-Transformer a nivel de byte, es decir, opera directamente sobre bytes en lugar de sobre tokens de un vocabulario subword. Esta decisión es coherente con el problema: permite cubrir sin fragmentación el alfabeto latino, el neo-tifinag, la escritura árabe y el arabizi latino dentro de un mismo espacio de entrada, algo que un tokenizador subword entrenado en corpus de altos recursos penalizaría. El modelo tiene 21.999.616 parámetros publicados y una arquitectura convolutional combinada con atención, según la descripción de la model card.

El entrenamiento se realizó sobre un conjunto de 113.974 frases de entrenamiento y 7.145 de desarrollo, con un conjunto de test de 14.247 frases repartidas en 36 celdas de `(lengua, dominio)`, completamente disjunto de train y dev. La model card no detalla la composición exacta del dataset ni si hubo etapas de RLHF o DPO, algo esperable en un modelo de clasificación. La innovación técnica destacable es la capa de predicción conformal: se calcula un cuantil de conformal split de 0,9526 a una cobertura nominal del 99,0 %, que alcanza una cobertura empírica del 98,28 %, permitiendo devolver conjuntos de etiquetas con garantía estadística cuando la evidencia lingüística es ambigua.

## Capacidades

- Identificación de lengua y dialecto en veintidós clases sobre cinco sistemas de escritura.
- Cobertura de trece variedades amazigh, incluyendo kabyle, shawiya, tarifit, tashelhit, tamazight del Atlas central, tamasheq y tumzabt, tanto en latín como en neo-tifinag.
- Distinción entre dariya argelina (`arq`) y marroquí (`ary`), y detección de arabizi latino.
- Clasificación de árabe estándar moderno y de lenguas internacionales (francés, inglés, español, chino).
- Predicción conformal: devuelve un conjunto de etiquetas con cobertura garantizada en lugar de una única clase cuando el texto es ambiguo.
- Extracción de características (`feature-extraction`) además de la clasificación.
- No se documentan capacidades de generación de texto, tool calling, agentes ni visión.

## Casos de uso

- Filtrado de corpus multilingües para entrenamiento: el modelo etiqueta frases bereberes y árabes del norte de África antes de incluirlas en un dataset, evitando la contaminación que producen los identificadores de amplia cobertura al etiquetar erróneamente shawiya o tarifit como kabyle.
- Construcción de corpus paralelos por variedad: al distinguir trece variedades amazigh en dos escrituras, permite separar pares de traducción por dialecto en lugar de agregarlos bajo una etiqueta genérica de "bereber".
- Enrutamiento lingüístico en aplicaciones de atención al cliente: un sistema que recibe texto en dariya argelina, marroquí o arabizi puede derivar la conversación al modelo o al agente adecuado según la variedad detectada.
- Análisis sociolingüístico y estudios de vitalidad: la clasificación por dialecto y escritura permite medir la presencia relativa de cada variedad en un corpus de redes sociales o prensa digital.
- Normalización de metadatos en bibliotecas digitales y archivos: asignar etiquetas de lengua y escritura a documentos históricos en tifinag o en árabe dialectal.
- Moderación y análisis de contenido en plataformas regionales: detectar la variedad lingüística de los mensajes para aplicar políticas o recursos de revisión específicos por comunidad.
- Preprocesamiento para pipelines de OCR o ASR: etiquetar la lengua de un fragmento antes de pasarlo al modelo de reconocimiento correspondiente, dado que las variedades bereberes requieren modelos distintos de los del árabe estándar.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados de forma independiente). Conjunto de test: 14.247 frases en 36 celdas de `(lengua, dominio)`.

| Sistema | Accuracy | Clases que puede nombrar | Cobertura amazigh | Darija y arabizi |
|---|---|---|---|---|
| Dihya-22M | 91,90 % | 22 de 22 | 13 variedades (latín y tifinag) | `arq`, `ary`, arabizi |
| Dihya-5M | 85,52 % | 7 de 22 | 6 variedades (solo latín) | ninguna |
| GlotLID | 41,78 % | 3 de 22 | 3 variedades (solo latín) | conflacionadas / sin arabizi |
| NLLB `lid218e` | 28,33 % | 2 de 22 | 2 variedades (solo latín) | conflacionadas / sin arabizi |

Métricas globales declaradas: accuracy 0,919 y macro-F1 0,918 sobre las veintidós clases. Todas las clases alcanzan un recall de al menos el 71,4 %, y el peor recall por grupo es del 63,33 % en la celda más escasa de shawiya.

Fuga de variedades hermanas hacia la etiqueta kabyle (porcentaje de texto etiquetado erróneamente como kabyle):

| Lengua real | Escritura | Dihya-22M | Dihya-5M | GlotLID | `lid218e` |
|---|---|---|---|---|---|
| Tashelhit | Latín | 1,38 % | 2,0 % | 17,3 % | 79,3 % |
| Tarifit | Latín | 1,38 % | 6,7 % | 90,0 % | 80,7 % |
| Tumzabt | Latín | 1,88 % | no disponible | no disponible | no disponible |
| Tamazight del Atlas central | Latín | 2,58 % | 16,0 % | 66,7 % | 73,3 % |
| Shawiya | Latín | 21,43 % | 19,3 % | 96,0 % | 91,3 % |
| Tamasheq | Latín | 0,16 % | 7,3 % | 0,0 % | 6,7 % |
| Tashelhit | Tifinag | 0,50 % | no disponible | no disponible | no disponible |
| Tamazight del Atlas central | Tifinag | 0,00 % | no disponible | no disponible | no disponible |
| Tarifit | Tifinag | 0,00 % | no disponible | no disponible | no disponible |
| Tamazight estándar marroquí | Tifinag | 2,12 % | no disponible | no disponible | no disponible |
| Tamasheq | Tifinag | 0,00 % | no disponible | no disponible | no disponible |

Métricas por clase declaradas para las clases con datos completos en la información disponible:

| Etiqueta | Lengua / dialecto | Escritura | Soporte | Precisión | Recall | F1 |
|---|---|---|---|---|---|---|
| `kab_Latn` | Kabyle | Latín | 800 | 0,900 | 0,925 | 0,912 |
| `kab_Tfng` | Kabyle | Neo-tifinag | 800 | 0,971 | 0,879 | 0,923 |
| `shy_Latn` | Shawiya | Latín | 98 | 0,86 | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: con 21.999.616 parámetros en precisión de 32 bits, los pesos ocupan aproximadamente 88 MB; en float16, unos 44 MB; en int8, unos 22 MB. El repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas con 4 GB o más de VRAM, e incluso puede ejecutarse en CPU para lotes moderados.
- Cabe en GPU consumer: sí, en cualquier RTX de la serie 20 o superior y en GPUs integradas con suficiente memoria del sistema.
- Opciones de despliegue: transformers con `trust_remote_code=True` (la model card declara `custom_code`), y exportación a ONNX o a formatos de inferencia ligeros para CPU.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en CPU y muy alto en GPU para clasificación por lotes.

## Comparativa con modelos similares

| Modelo | Parámetros | Clases | Contexto | Accuracy declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Dihya-22M | 21.999.616 | 22 | no disponible | 91,90 % | Apache 2.0 | Hugging Face |
| Dihya-5M | no disponible | 7 | no disponible | 85,52 % | no disponible | Hugging Face |
| GlotLID | no disponible | 3 (en este test) | no disponible | 41,78 % | no disponible | público |
| NLLB `lid218e` | no disponible | 2 (en este test) | no disponible | 28,33 % | no disponible | integrado en NLLB |

La comparación se limita a los sistemas evaluados por el autor en el mismo test; no se dispone de datos de otros identificadores de lengua especializados en bereber para ampliar la tabla.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- El recall en shawiya es la debilidad principal: la peor celda de grupo baja al 63,33 %, y la fuga de shawiya hacia kabyle en latín es del 21,43 %, muy superior a la del resto de variedades.
- La distinción entre variedades con vocabulario compartido depende de evidencia afijal, fonotáctica y de clíticos; frases cortas sin marcadores dialectales son genuinamente ambiguas y el modelo puede devolver un conjunto de etiquetas en lugar de una sola.
- El modelo está diseñado para identificación de lengua, no para generación, razonamiento ni tareas de agente; no debe esperarse comportamiento conversacional.
- No se documentan sesgos específicos ni la composición del corpus de entrenamiento, lo que dificulta evaluar el equilibrio entre dominios y variedades.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos de los del test declarado.
- El uso de `custom_code` implica ejecutar código del repositorio al cargar el modelo con transformers; conviene revisarlo antes de desplegarlo en producción.
- La longitud de contexto no está documentada; para documentos largos habrá que segmentar y agregar las predicciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Dihya-22M
- Paper de referencia sobre identificación de lengua en contextos de bajos recursos: arXiv:1906.07413
- Paper de referencia sobre identificación de lengua: arXiv:1911.08731
- Paper de referencia sobre predicción conformal: arXiv:2506.15304
