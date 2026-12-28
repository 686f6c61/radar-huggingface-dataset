# abishek-aiml/ada-pii-55m

## Resumen
ada-pii-55m es un modelo de etiquetado de tokens (token classification) especializado en detectar y redactar datos personales sensibles en texto: numeros de telefono y numeros Aadhaar, ademas de cuentas bancarias, tarjetas, PAN, codigos de acceso y direcciones de correo electronico. Lo desarrolla el usuario de Hugging Face abishek-aiml y se distribuye bajo licencia CC BY 4.0, con un tamano de 55 millones de parametros y un peso de descarga de 60 MB en formato ONNX.

El modelo deriva de google/muril-base-cased, recortado a 7 capas y a los tokens necesarios para 13 idiomas. Esta disenado para ejecutarse en CPU convencional (unos 13 ms por frase en 4 hilos), de modo que la redaccion ocurra en local sin enviar el texto a terceros. Soporta 11 idiomas indios declarados (ingles, hindi, bengali, marathi, telugu, tamil, urdu, kannada, odia, malayo y assamese).

Es relevante ahora porque los pipelines de cumplimiento de privacidad (RGPD, DPDP indio) necesitan redactar PII antes de almacenar o compartir texto, y este modelo ofrece una alternativa pequena, ejecutable en CPU y con precision competitiva frente a modelos abiertos de tamano similar (17M a 58M).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado de MuRIL-base-cased, recortado a 7 capas |
| Parametros totales | 55 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos ONNX (tamano de descarga 60 MB); cuantizacion adicional no disponible |
| Idiomas soportados | en, hi, bn, mr, te, ta, ur, kn, or, ml, as (11 idiomas; gujarati y punyabi medidos pero no soportados) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX; libreria principal: ada-speech; ejecucion con onnxruntime |
| Modelo base | google/muril-base-cased |
| Tarea (pipeline) | token-classification |
| Tamano del repositorio | 0.1 GB |

## Arquitectura y entrenamiento
El modelo es un etiquetador de secuencias basado en un encoder MuRIL (Google) recortado: se conservan 7 capas y solo los tokens necesarios para cubrir los 13 idiomas. La salida es una etiqueta por token (BIO/entity tagging) para categorias como PHONE, AADHAAR y otras entidades de PII.

El entrenamiento se realizo con frases generadas especificamente para el proyecto (con ayuda de un modelo de IA) con numeros ficticios insertados en frases cotidianas; todas las cifras privadas del conjunto son inventadas. Tambien se emplearon respuestas de ada-pii-93m (el modelo hermano de mayor tamano) como parte de la supervision. Tras el modelo se aplican dos reglas: una que exige un numero minimo de digitos (escritos o hablados) para marcar telefono o Aadhaar, y otra que oculta de forma integra cifras con patrones reconocibles (por ejemplo, grupos de digitos 4-4-4 separados por guiones). No se informa de RLHF ni DPO.

## Capacidades
- Deteccion y redaccion de numeros de telefono y numeros Aadhaar en texto plano.
- Deteccion adicional de cuentas bancarias, tarjetas, PAN, codigos de acceso y direcciones de correo electronico.
- Soporte multilingue en 11 idiomas indios, tanto en su grafia nativa como transliterados a alfabeto latino y mezclas.
- Ejecucion local en CPU mediante ONNX Runtime, sin salida de datos a la red.
- Modo de funcionamiento dual: `find` (devuelve las entidades con etiqueta, texto y offsets) y `hide` (sustituye por marcadores como [PHONE] o [AADHAAR]).
- No soporta tool calling, function calling, agentes, vision ni audio (es un modelo de token classification).
- No orientado a numeros dictados/hablados (texto de transcripcion de voz): pensado solo para texto tecleado.

## Casos de uso
- Redaccion de logs y chats antes de almacenarlos: el modelo reemplaza telefonos y Aadhaar por marcadores, de modo que los registros cumplen politicas de privacidad sin salida de datos.
- Cumplimiento de privacidad en formularios y correos: procesar mensajes entrantes y ocultar PAN, tarjetas y codigos de acceso antes de pasarlos a sistemas de ticketing.
- Despliegue en el borde o en servidores sin GPU: con 60 MB y ~13 ms por frase en 4 hilos CPU, puede empotrarse en un servicio PHP/Python/Go que procese texto en tiempo real.
- Higiene de datos para entrenamiento de modelos: redactar PII en corpus indios multilingues antes de usarlos para fine-tuning o analisis.
- Atencion al cliente automatizada: preprocesar conversaciones multi-turno que contengan telefonos o identificadores indios antes de pasarlas a un LLM.
- Deteccion de fugas en repositorios y documentos compartidos: integrar el modelo en pipelines de CI que analicen ficheros de texto y marquen entidades sensibles.
- Analisis de riesgo de privacidad: usar `find` para obtener las entidades localizadas (offsets) y auditar que tipo de PII aparece en un lote de documentos.

## Benchmarks y rendimiento

Prueba publica sobre IndicPIIDetX (conjunto de 8.028 documentos ficticios en 13 idiomas, partes de test no vistas en entrenamiento). Metrica: porcentaje de numeros de telefono/Aadhaar perdidos y porcentaje de documentos limpios modificados por error.

| Modelo | Parametros | Numeros perdidos | Documentos limpios modificados por error |
|---|---|---|---|
| ada-pii-55m | 55M | 3.4% | 2.3% |
| Modelo abierto | 17M | 8.0% | 3.7% |
| Modelo abierto | 32M | 10.3% | 1.9% |
| Modelo abierto | 36M | 6.2% | 4.5% |
| Modelo abierto | 58M | 4.8% | 4.3% |

Rendimiento por idioma (numeros perdidos / documentos limpios modificados):

| Idioma | Numeros perdidos | Documentos limpios modificados |
|---|---|---|
| Ingles | 1.4% | 0.9% |
| Hindi | 3.1% | 2.1% |
| Bengali | 4.6% | 1.6% |
| Marathi | 4.2% | 5.0% |
| Telugu | 4.6% | 0.8% |
| Tamil | 4.8% | 0.0% |
| Urdu | 1.9% | 3.9% |
| Kannada | 0.8% | 3.1% |
| Odia | 2.0% | 1.4% |
| Malayo | 5.0% | 4.9% |
| Assamese | 2.0% | 2.4% |
| Gujarati (no soportado) | 5.2% | 0.0% |
| Punjabi (no soportado) | 5.4% | 2.6% |

Otras medidas relevantes:
- Texto hablado (Tamil e ingles, 554 frases de voz sintetica): 8.1% de numeros perdidos; el modelo falla el umbral interno del 8% y no se recomienda para transcripciones. En el mismo test, sobre texto tecleado (694 frases y 800 frases limpias) se pierde el 0.0% y se cambia por error el 0.1% de frases limpias.
- Latencia: aproximadamente 13 ms por frase en CPU de 4 hilos.

## Requisitos de hardware
- VRAM estimada: no aplica para ejecucion en CPU; el modelo ocupa 60 MB en disco (pesos ONNX).
- GPU recomendada: no requerida; el modelo esta pensado para CPU.
- Cabe en cualquier CPU consumer; en GPU, cualquier tarjeta con al menos 1 GB de VRAM es sobrada, pero el caso de uso no la justifica.
- Opciones de despliegue: onnxruntime con los scripts Python provistos (snapshot_download + pii.PrivacyFilter); no se publican integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~13 ms/frase en CPU de 4 hilos. Throughput no publicado.
- Se requiere lo siguiente en el entorno: `onnxruntime`, `tokenizers<1`, `numpy`, `huggingface_hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Descarga | Numeros perdidos (test publico) | Latencia/frase | Idiomas dentro del umbral | Licencia |
|---|---|---|---|---|---|---|
| ada-pii-55m | 55M | 60 MB | 3.4% | 13 ms | 11 de 13 | CC BY 4.0 |
| ada-pii-20m | ~20M | 22 MB | 5.7% | 4 ms | 7 de 13 | CC BY 4.0 |
| ada-pii-34m | ~34M | 37 MB | 2.8% | 7 ms | 12 de 13 | CC BY 4.0 |
| ada-pii-93m | ~93M | 99 MB | 2.1% | 18 ms | 13 de 13 | CC BY 4.0 |
| Modelo abierto 17M | 17M | no disponible | 8.0% | no disponible | no disponible | no disponible |
| Modelo abierto 32M | 32M | no disponible | 10.3% | no disponible | no disponible | no disponible |
| Modelo abierto 36M | 36M | no disponible | 6.2% | no disponible | no disponible | no disponible |
| Modelo abierto 58M | 58M | no disponible | 4.8% | no disponible | no disponible | no disponible |

Los cuatro "modelos abiertos" de referencia no se identifican por nombre en la model card; la comparativa se realiza con sus codigos publicados segun el autor.

## Limitaciones y advertencias
- No es apto para texto hablado/transcripciones (8.1% de numeros perdidos en la prueba de voz, por encima del umbral de 8% del autor). Para transcripciones se recomienda ada-pii-93m (6.3%).
- Gujarati y punyabi se midieron y no cumplen los umbrales del autor (numeros perdidos > 5%); no declararlos como soportados.
- Los tamanos de muestra por idioma son pequenos (40 a 143 documentos limpios por idioma): las diferencias pequenas entre idiomas no son concluyentes.
- Las etiquetas de entidades no representadas en el articulo (cuentas bancarias, tarjetas, PAN, codigos) no tienen metricas publicadas; el test publico se centra en telefono y Aadhaar.
- Riesgo de falso negativo del 3.4% en telefono/Aadhaar (o 3.1% si se cuentan numeros ya tachados), y del 2.3% de falsos positivos sobre documentos limpios.
- Modelo derivado de datos sinteticos: el rendimiento en dominios muy especificos (por ejemplo, formularios legales reales con formatos atipicos) puede diferir del test.
- Licencia CC BY 4.0: permite uso comercial con atribucion; revisar terminos de uso del modelo base google/muril-base-cased.
- No ofrece soporte de agentes, tool calling ni capacidades multimodales; su uso es estricto para etiquetado de texto.
- El repositorio se creo el 2026-12-28 y tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de produccion aun.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/abishek-aiml/ada-pii-55m
- Perfil del autor: https://huggingface.co/abishek-aiml
- Modelo hermano ada-pii-93m: https://huggingface.co/abishek-aiml/ada-pii-93m
- Modelo hermano ada-pii-20m: https://huggingface.co/abishek-aiml/ada-pii-20m
- Modelo hermano ada-pii-34m: https://huggingface.co/abishek-aiml/ada-pii-34m
- Modelo base google/muril-base-cased: https://huggingface.co/google/muril-base-cased
- Conjunto de test IndicPIIDetX (CobuildX-AI, CC BY 4.0): https://huggingface.co/datasets/CobuildX-AI/IndicPIIDetX
- Benchmark de resultados por documento: https://huggingface.co/datasets/abishek-aiml/ada-pii-bench
- Conjunto de entrenamiento publico: https://huggingface.co/datasets/abishek-aiml/ada-pii-train
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
