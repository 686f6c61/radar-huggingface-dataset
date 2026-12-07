# Mozilla/form-autofill-embed

## Resumen

form-autofill-embed es un codificador de texto (encoder) desarrollado por Mozilla para el autocompletado de formularios de direcciones en Firefox. No es un modelo generativo, sino un modelo de extraccion de caracteristicas (feature-extraction) que se combina con un cabezal de clasificacion separado, `Mozilla/form-autofill-head`, para predecir la semantica de cada campo de un formulario web (nombre, calle, codigo postal, telefono, etc.) dentro de una taxonomia de 66 etiquetas.

Tecnicamente es una version podada de Multilingual-MiniLM reducida a 4 capas y un vocabulario de 14.596 tokens. La version 1.0.0 sustituye a los tres modelos anteriores (multilingue v0.3.4, aleman v0.3.5 e ingles v0.3.6) con un unico modelo worldwide. El conjunto completo en int8 ocupa 17,62 MB (encoder 13,30 MB, tokenizer 1,24 MB y head 3,05 MB), lo que lo hace apto para ejecutarse en el navegador mediante transformers.js y ONNX.

Su relevancia radica en que resuelve el autocompletado de direcciones de forma local y privada, sin enviar datos del formulario a un servidor, y con una mejora sustancial en idiomas distintos del ingles: 94,1% en japones frente al 79,1% de la version multilingue anterior, y 96,8% en aleman frente al 92,9%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (Multilingual-MiniLM podado a 4 capas) |
| Parametros totales | no disponible (repo de 0,5 GB; encoder int8 de 13,30 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (per-channel + reduce_range, range-checked); q4 evaluado y descartado |
| Idiomas soportados | worldwide (entrenado y evaluado en japones, aleman, polaco, ingles y 41 locales de cola) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (transformers.js); int8 para el encoder |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia BERT, derivado de Multilingual-MiniLM y podado a 4 capas con un vocabulario reducido de 14.596 tokens. Se usa en modo de extraccion de caracteristicas: el pooling es una media enmascarada (masked mean) sobre `last_hidden_state`. El contrato del modelo indica que `useml.features = ["regex_hint", "select_option", "input_attributes"]` y que se trata de un modelo con pistas (hinted model).

El cabezal asociado es de doble salida (`twoHead = true`) y recibe una entrada fusionada de 1920 dimensiones, resultado de concatenar cinco representaciones: `concat[cur, prev, next, cur−prev, cur−next]`. La clasificacion cubre una taxonomia de 66 etiquetas. La cuantizacion int8 se aplica por canal con reduce_range y verificacion de rango (50 tensores INT8 dentro de ±64); segun la model card es practicamente sin perdida, con una desviacion maxima de 0,11 puntos sobre unas 26.000 filas de validacion. La cuantizacion de 4 bits se evaluo y se rechazo porque omite la tabla de embeddings, lo que hace que q4 ocupe 28,4 MB, mas que int8, sin ganancia de precision.

No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, mas alla de las particiones de evaluacion (japones con 951 filas, 101 formularios y 62 dominios; aleman con 16.113 filas y 2.479 formularios disjuntos por dominio; polaco con 7.838 filas; idiomas de cola con 3.577 filas en 41 locales; ingles con 878 filas).

## Capacidades

- Extraccion de caracteristicas de texto para clasificacion de campos de formulario de direcciones.
- Prediccion de etiquetas semanticas dentro de una taxonomia de 66 clases (nombre, calle, ciudad, codigo postal, telefono, etc.).
- Uso de pistas del formulario: expresiones regulares de pista (`regex_hint`), opciones de select (`select_option`) y atributos de entrada (`input_attributes`).
- Clasificacion contextual de cada campo usando los campos vecinos (anterior y siguiente) mediante la fusion de cinco representaciones.
- Cobertura multilingue worldwide: sustituye a los modelos especificos de aleman e ingles y a la version multilingue anterior.
- Ejecucion en el navegador mediante transformers.js y ONNX, sin inferencia en servidor.
- Gestion deliberada de campos de lectura de nombre en japones (furigana, フリガナ / セイ / メイ), que se clasifican como `other` porque Firefox no tiene una ranura para la lectura del nombre y rellenarlos escribiria kanji en un campo kana.
- No dispone de generacion de texto, razonamiento general, codigo, matematicas, vision, audio, tool calling ni modo de razonamiento.

## Casos de uso

- Autocompletado de direcciones en Firefox: el encoder genera las representaciones de cada campo y el cabezal las clasifica para rellenar automaticamente direcciones guardadas, todo en local dentro del navegador.
- Extensiones y aplicaciones web con transformers.js: cualquier desarrollador puede integrar el par encoder + head en un flujo de autocompletado sin backend, gracias al formato ONNX y al tamano de 17,62 MB en int8.
- Formularios multilingues en produccion: con coberturas del 94,1% en japones, 96,8% en aleman y 96,3% en polaco, es adecuado para sitios con usuarios en multiples locales sin desplegar un modelo por idioma.
- Privacidad de datos sensibles: al ejecutarse en el cliente, los datos de direccion y telefono no salen del dispositivo, lo que encaja con requisitos de proteccion de datos en formularios de registro o checkout.
- Clasificacion de campos en herramientas de accesibilidad: puede etiquetar semanticamente inputs de formularios mal estructurados para mejorar la navegacion asistida y el relleno por voz.
- Procesamiento por lotes de formularios en pipelines de datos: al ser un encoder pequeno y cuantizado, permite clasificar grandes volumenes de formularios en CPU sin GPU dedicada.
- Deteccion de campos no rellenables: la clasificacion explicita de campos de lectura de nombre en japones como `other` evita errores de escritura en formularios que separan nombre y furigana.

## Benchmarks y rendimiento

Precision en datos reservados (held-out), segun la model card:

| Particion | v1.0.0 | v0.3.4 (multilingue) |
|---|---|---|
| Japones (951 filas, 101 formularios, 62 dominios) | 94,1% | 79,1% |
| Aleman (16.113 filas, 2.479 formularios disjuntos por dominio) | 96,8% | 92,9% |
| Polaco (7.838 filas) | 96,3% | 90,3% |
| Idiomas de cola (3.577 filas, 41 locales) | 90,4% | 90,0% |
| Tail gold (1.375 filas, 1.092 formularios) | 71,1% | 66,9% |
| Ingles (878 filas) | 95,3% | 95,6% |

En aleman, el modelo queda estadisticamente empatado con el especialista aleman v0.3.5 en los unicos datos limpios para ambos (789 filas, p=0,81), por lo que tambien cubre el locale `de`. La cuantizacion int8 presenta una desviacion maxima de 0,11 puntos sobre unas 26.000 filas reservadas.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo completo en int8 ocupa 17,62 MB (encoder 13,30 MB + tokenizer 1,24 MB + head 3,05 MB), por lo que cabe en memoria de CPU y en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; esta disenado para ejecutarse en el navegador y en CPU. Cualquier GPU consumer (por ejemplo, RTX 4090) lo ejecutaria con holgura, pero no es el escenario previsto.
- Cabe en GPU consumer: si, en todas; tambien en dispositivos moviles y en el propio navegador.
- Opciones de despliegue: transformers.js con ONNX Runtime Web; el par encoder + head debe usarse con la revision correspondiente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mozilla/form-autofill-embed v1.0.0 | Multilingual-MiniLM podado, 4 capas, vocab 14.596 | no disponible | 94,1% japones, 96,8% aleman, 96,3% polaco | Apache 2.0 | ONNX, transformers.js |
| Mozilla form-autofill v0.3.4 (multilingue) | Multilingual-MiniLM | no disponible | 79,1% japones, 92,9% aleman, 90,3% polaco | Apache 2.0 | ONNX, transformers.js |
| Mozilla form-autofill v0.3.5 (aleman) | especialista aleman | no disponible | empatado con v1.0.0 en aleman (789 filas, p=0,81) | Apache 2.0 | ONNX, transformers.js |
| Mozilla form-autofill v0.3.6 (ingles) | especialista ingles | no disponible | no disponible frente a v1.0.0 (ingles 95,3% en v1.0.0) | Apache 2.0 | ONNX, transformers.js |

Las alternativas comparables son las versiones anteriores del mismo autor, ya que no se dispone de informacion sobre otros modelos de autocompletado de formularios en la busqueda realizada.

## Limitaciones y advertencias

- Modelo especializado: solo clasifica campos de formulario dentro de una taxonomia fija de 66 etiquetas; no sirve para generacion de texto ni tareas generales.
- Dependencia del cabezal: debe usarse junto con `Mozilla/form-autofill-head` en la revision correspondiente; mezclar revisiones puede romper el contrato de entrada de 1920 dimensiones.
- Sesgos por idioma: aunque la cobertura es worldwide, el rendimiento en idiomas de cola baja al 90,4% y al 71,1% en la particion tail gold, muy por debajo de las cifras de japones o aleman.
- Riesgo de clasificacion incorrecta: una etiqueta erronea puede provocar que Firefox escriba datos en el campo equivocado; el caso de los campos de lectura de nombre en japones se mitiga clasificandolos como `other`.
- Limitaciones de contexto: la longitud de contexto no esta disponible en la informacion proporcionada; el modelo depende de los campos vecinos (anterior y siguiente) para la clasificacion.
- Cuantizacion: q4 se descarto por tamano y falta de ganancia; int8 es la opcion recomendada y practicamente sin perdida.
- Licencia Apache 2.0: permite uso comercial y modificacion, con las obligaciones habituales de atribucion y aviso de licencia.
- Cifras de precision: proceden de la model card del autor y de particiones de evaluacion concretas; no se han verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mozilla/form-autofill-embed
- Cabezal asociado: https://huggingface.co/Mozilla/form-autofill-head
- Firefox (Mozilla): https://www.mozilla.org/fr/firefox/all/
- Mozilla: https://www.mozilla.org/fr/
- Descarga de Firefox (Clubic): https://www.clubic.com/telecharger-fiche11003-mozilla-firefox.html
