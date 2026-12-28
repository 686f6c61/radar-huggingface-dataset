# abishek-aiml/ada-pii-93m

## Resumen

ada-pii-93m es un modelo de etiquetado de tokens (token classification) especializado en la deteccion y redaccion de datos personales identificables (PII) en texto, con enfasis en numeros de telefono y numeros Aadhaar indios. Lo desarrolla el usuario abishek-aiml y se distribuye en Hugging Face bajo licencia CC BY 4.0. Su proposito es localizar y ocultar informacion sensible en chats, correos, formularios y transcripciones de llamadas antes de que el texto se almacene o comparta.

El modelo deriva de google/muril-base-cased, recortado a 9 capas y a los vocabularios necesarios para 13 lenguas indias. Cuenta con 93,4 millones de parametros, ocupa 99 MB en formato ONNX y se ejecuta en CPU convencional con una latencia aproximada de 18 ms por frase en 4 hilos, sin enviar texto a servidores externos.

Es relevante porque cubre un hueco poco atendido: la deteccion de PII en lenguas indias en sus propios alfabetos, en alfabeto latino y en texto mixto, con un modelo lo bastante pequeno para desplegarse en entornos con recursos limitados y con requisitos de privacidad estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado de MuRIL (google/muril-base-cased), recortado a 9 capas |
| Parametros totales | 93,4 millones (93M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX; el tamano de 99 MB sugiere cuantizacion, pero no se detalla) |
| Idiomas soportados | 13: en, hi, bn, mr, te, ta, gu, ur, kn, or, ml, pa, as |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo es un etiquetador de tokens basado en MuRIL, el encoder multilingue de Google preentrenado para lenguas indias. El autor recorta el modelo base a 9 capas y reduce el vocabulario a las piezas necesarias para las 13 lenguas cubiertas. Sobre esa base se entrena una cabeza de clasificacion por token que asigna etiquetas como PHONE o AADHAAR, entre otras categorias de PII (cuentas bancarias, tarjetas, PAN, codigos de acceso y direcciones de correo).

El entrenamiento se realizo con frases sinteticas generadas para el proyecto con ayuda de un modelo de IA, con numeros inventados inmersos en oraciones ordinarias; todos los numeros privados del dataset son ficticios. La version publicable del conjunto esta en ada-pii-train. Tras el modelo se aplican dos reglas heuristicas: una exige un minimo de digitos (escritos o hablados) para aceptar un telefono o Aadhaar, y otra oculta entero un numero con forma caracteristica, como 4-4-4 separado por guiones. El modelo de 93M es el mayor de una familia de cuatro y se uso para ensenar a los tres mas pequenos (20M, 34M y 55M).

## Capacidades

- Deteccion y redaccion de numeros de telefono y numeros Aadhaar en texto, incluidos numeros escritos en palabras ("nine eight four double zero").
- Deteccion adicional de cuentas bancarias, tarjetas, PAN, codigos de acceso y direcciones de correo.
- Etiquetado de tokens con posiciones de inicio y fin (metodos hide y find), apto para redaccion automatica.
- Cobertura multilingue de 13 lenguas indias en sus alfabetos propios, en alfabeto latino y en texto mixto.
- Ejecucion local en CPU sin salida de datos a servicios externos.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de vision o audio segun la informacion disponible.

## Casos de uso

- Redaccion de PII en chats de atencion al cliente: el modelo sustituye telefonos y Aadhaar por marcadores ([PHONE], [AADHAAR]) antes de almacenar o reenviar conversaciones, procesando cada frase en unos 18 ms en CPU.
- Limpieza de correos y formularios: se integra como filtro previo a bases de datos para eliminar cuentas bancarias, tarjetas, PAN y correos con posiciones exactas de cada entidad.
- Cumplimiento en transcripciones de llamadas: en combinacion con un motor de voz a texto, detecta numeros dictados oralmente (6,3% de omisiones en la prueba en tamil e ingles).
- Anonimizacion de conjuntos de datos de investigacion: permite preparar corpus multilingues que cumplan requisitos de privacidad antes de compartirlos o publicarlos.
- Despliegue en kioscos y equipos de sobremesa: al ejecutarse en ONNX sobre CPU con 99 MB, encaja en entornos sin GPU en los que no se permite enviar texto a terceros.
- Filtrado en tuberias de registro (logging): actua como paso intermedio que oculta PII en logs de aplicaciones antes de centralizarlos.

## Benchmarks y rendimiento

Evaluacion en la particion de test de IndicPIIDetX (CobuildX, CC BY 4.0), 8.028 documentos sinteticos en 13 lenguas, sin entrenar sobre ella:

| Modelo | Parametros | Numeros omitidos | Documentos limpios alterados erroneamente |
|---|---|---|---|
| ada-pii-93m | 93M | 2,1% | 2,3% |
| Modelo abierto 1 | 17M | 8,0% | 3,7% |
| Modelo abierto 2 | 32M | 10,3% | 1,9% |
| Modelo abierto 3 | 36M | 6,2% | 4,5% |
| Modelo abierto 4 | 58M | 4,8% | 4,3% |

Resultados por lengua (numeros omitidos / documentos limpios alterados):
- Ingles: 2,4% / 1,9%; hindi: 1,8% / 3,5%; bengali: 4,6% / 1,6%; marati: 0,8% / 3,8%; telugu: 0,9% / 0,0%; tamil: 2,0% / 0,0%; gujarati: 4,8% / 0,0%; urdu: 1,6% / 2,6%; kannada: 1,3% / 3,1%; odia: 1,0% / 0,0%; malayalam: 1,2% / 4,9%; punjabi: 2,5% / 4,3%; assames: 2,0% / 1,2%.

Prueba de numeros dictados (solo tamil e ingles, 554 frases sintetizadas por voz y transcritas): 6,3% de numeros hablados omitidos (limite del autor: 8%). En la misma prueba, con 694 frases escritas y 800 limpias, se omitio el 0,0% de numeros escritos y se altero el 0,4% de frases limpias.

## Requisitos de hardware

- Inferencia en CPU: 99 MB de modelo ONNX, aproximadamente 18 ms por frase con 4 hilos.
- No requiere GPU; cabe en cualquier equipo de sobremesa o portatil actual.
- Opciones de despliegue: onnxruntime con tokenizers, descargando el repo via huggingface_hub; tambien puede anadirse un motor de voz a texto para procesar audio.
- Latencia y rendimiento estimados: 18 ms/frase en CPU (4 hilos) para la variante de 93M; las variantes 20M, 34M y 55M requieren 4, 7 y 13 ms/frase respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Descarga | Omitidos (test publico) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ada-pii-93m | 93M | 99 MB | 2,1% | CC BY 4.0 | Hugging Face (abishek-aiml) |
| ada-pii-55m | 55M | 60 MB | 3,4% | CC BY 4.0 (no confirmada en la informacion) | Hugging Face (abishek-aiml) |
| ada-pii-34m | 34M | 37 MB | 2,8% | CC BY 4.0 (no confirmada en la informacion) | Hugging Face (abishek-aiml) |
| ada-pii-20m | 20M | 22 MB | 5,7% | CC BY 4.0 (no confirmada en la informacion) | Hugging Face (abishek-aiml) |

El autor compara ademas con cuatro modelos abiertos de la misma tarea (17M, 32M, 36M y 58M), de los que no detalla nombre ni licencia. Dentro de la propia familia, ada-pii-93m es el unico que cumple los umbrales del autor en las 13 lenguas.

## Limitaciones y advertencias

- Omite parte de los numeros (2,1% en el test publico; 6,3% en numeros hablados); el autor advierte de que no debe usarse como unica medida de proteccion de datos sensibles.
- No oculta nombres, segun la model card.
- Los resultados por lengua se basan en 40 a 143 documentos limpios por idioma, por lo que las diferencias pequenas tienen poca significancia estadistica.
- El entrenamiento se realizo con frases generadas por IA y numeros ficticios, lo que puede no reflejar la distribucion real de PII en produccion.
- Las pruebas de numeros hablados solo cubren tamil e ingles; en el resto solo se evaluaron numeros escritos.
- Licencia CC BY 4.0: permite uso comercial con atribucion; no impone restricciones adicionales segun la informacion disponible.
- La documentacion sobre longitud de contexto y cuantizaciones es insuficiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abishek-aiml/ada-pii-93m
- Dataset IndicPIIDetX: https://huggingface.co/datasets/CobuildX-AI/IndicPIIDetX
- Dataset de entrenamiento: https://huggingface.co/datasets/abishek-aiml/ada-pii-train
- Dataset de benchmark: https://huggingface.co/datasets/abishek-aiml/ada-pii-bench
- Perfil del autor: https://huggingface.co/abishek-aiml
- Variantes: https://huggingface.co/abishek-aiml/ada-pii-20m, https://huggingface.co/abishek-aiml/ada-pii-34m, https://huggingface.co/abishek-aiml/ada-pii-55m
- Modelo base: https://huggingface.co/google/muril-base-cased
