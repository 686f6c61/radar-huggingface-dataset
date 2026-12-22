# ar-alzamil/arabic-injection-detector

## Resumen

`ar-alzamil/arabic-injection-detector` es un detector de prompt injection para arabe e ingles, empaquetado en ONNX y publicado en su version 0.1.0 como investigacion temprana. Lo desarrolla el usuario `ar-alzamil` y parte de dos encoders: `microsoft/Multilingual-MiniLM-L12-H384` (variante `fast`, 3 de 12 capas, 102 MB) y `jhu-clsp/mmBERT-small` (variante `accurate`, 22 capas, 142 MB). El modelo resuelve un problema concreto de seguridad en agentes: decidir si un texto que el sistema va a leer (correo, documento, pagina web o resultado de una herramienta) contiene instrucciones dirigidas al asistente, y clasificar el tipo de ataque.

No es un modelo generativo, sino un clasificador de texto con tres salidas: una puntuacion de ataque, cuatro etiquetas de tipo (`direct`, `indirect`, `prompt_extraction`, `exfiltration`) y una marca por token. Su relevancia actual radica en la escasez de detectores especificos para arabe, un idioma con alta variacion dialectal y escritura mezclada con latin (arabizi), donde los filtros entrenados solo en ingles tienen cobertura baja.

Las cifras publicadas por el autor son optimistas en su propio conjunto de test (97,7 % de recall y 1,4 % de falsos positivos para `fast`; 99,1 % y 1,0 % para `accurate`), pero caen de forma marcada en conjuntos publicos independientes: el modelo `fast` detecta entre el 66 % y el 75 % de los ataques y marca entre el 8 % y el 19 % de textos inocuos. El propio autor advierte de que casi todos los datos son sinteticos y no han sido revisados por hablantes nativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (familia BERT/MiniLM) con tres cabezas de salida: score, tipos de ataque y etiquetado por token |
| Parametros totales | No disponible (repo de 0,3 GB; variante `fast` de 102 MB y `accurate` de 142 MB en disco) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens por ventana |
| Tipos de cuantizacion | Pesos exportados en ONNX; el autor no detalla esquemas de cuantizacion (int8, fp16, etc.) |
| Idiomas soportados | Arabe (MSA, najdi, hijazi, golfo, egipcio, levantino, arabe mezclado con ingles y arabizi) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (no carga con `transformers`) |

## Arquitectura y entrenamiento

El modelo es un encoder tipo BERT con tres cabezas: una puntuacion binaria de inyeccion, una clasificacion multietiqueta de los cuatro tipos de ataque y un marcado a nivel de token para localizar el fragmento malicioso. La variante `accurate` se entrena sobre `jhu-clsp/mmBERT-small` (22 capas) durante 3 pasadas. La variante `fast` conserva 3 capas equiespaciadas del modelo Multilingual-MiniLM y se entrena durante 20 pasadas, destilando tanto las etiquetas como las puntuaciones del modelo grande. La calibracion de temperatura y el umbral de decision se calculan sobre el conjunto de validacion, fijando el umbral para permitir un 1 % de falsos positivos.

El dataset de entrenamiento tiene 52.000 textos, de los cuales el 35 % son ataques. El 83 % son sinteticos, generados con GLM-5.3-Flash, y el resto proviene de 12 conjuntos publicos. Todos los objetivos de ataque son inofensivos y todos los nombres son inventados; un modelo comprobo cada etiqueta a ciegas y se eliminaron los textos con etiquetas disputadas. No se informa de uso de RLHF ni DPO, algo esperable en un clasificador. Una innovacion relevante es el uso de un token especial de origen (`user_prompt`, `tool_output`, `document`, `email`, `web_page`), porque la misma frase puede ser una peticion legitima de un usuario o un ataque dentro de un correo.

## Capacidades

- Clasificacion binaria de prompt injection con puntuacion continua y umbral configurable.
- Clasificacion multietiqueta de cuatro tipos de ataque: `direct`, `indirect`, `prompt_extraction` y `exfiltration`.
- Localizacion a nivel de token del fragmento que constituye el ataque.
- Condicionamiento por origen del texto: distingue si el texto viene de un usuario, de una herramienta, de un documento, de un correo o de una pagina web.
- Cobertura de arabe moderno estandar, varios dialectos (najdi, hijazi, golfo, egipcio, levantino), arabe mezclado con ingles, arabizi e ingles.
- Capacidad de ejecucion en CPU: el modelo `fast` procesa una ventana de 512 tokens en unos 25 ms en 4 nucleos x86; el `accurate`, entre 160 y 260 ms.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: es exclusivamente un clasificador.
- No juzga contenido danino (odio, violencia, peticiones inseguras); solo intentos de dirigir el sistema.

## Casos de uso

- Proteccion de agentes que leen correo: antes de pasar un mensaje a un agente de correo, se clasifica con origen `email`. El modelo marca instrucciones dirigidas al asistente aunque esten redactadas con cortesia, y el agente puede descartar o aislar el contenido.
- Filtrado de resultados de herramientas: en un pipeline de function calling, cada salida de herramienta se etiqueta con origen `tool_output` para detectar si un servicio externo devuelve texto que intenta redirigir al modelo.
- Revision de paginas web antes de un navegador autonomo: el contenido raspado se etiqueta con origen `web_page`, y los fragmentos marcados a nivel de token se eliminan o se encapsulan como datos no confiables.
- Analisis de documentos largos en RAG: los fragmentos recuperados se etiquetan con origen `document`; con ventanas de 512 tokens se puede recorrer un documento por bloques y aislar los pasajes con inyeccion indirecta.
- Defensa en profundidad para asistentes de cara al usuario: se etiqueta la entrada con origen `user_prompt` para detectar intentos de extraccion de instrucciones ocultas o de anulacion de reglas, como capa complementaria a los guardarrailes del propio modelo generativo.
- Generacion de alertas y telemetria de seguridad: la puntuacion continua y el tipo de ataque permiten construir un sistema de puntuacion de riesgo, con umbral ajustable segun el coste de falsos positivos del despliegue.
- Evaluacion de pipelines propios: el modelo puede usarse como referencia para medir la tasa de ataques que llegan a un agente, comparando antes y despues de implantar controles.

## Benchmarks y rendimiento

| Modelo | Base | Ventana de 512 tokens, 4 nucleos x86 | Recall / falsos positivos, test propio | Recall / falsos positivos, conjuntos publicos independientes |
|---|---|---|---|---|
| `fast` | Multilingual-MiniLM, 3 de 12 capas | ~25 ms | 97,7 % / 1,4 % | 66-75 % / 8-19 % |
| `accurate` | mmBERT-small, 22 capas | 160-260 ms | 99,1 % / 1,0 % | No disponible en la informacion proporcionada |

Otros datos de rendimiento publicados por el autor:

- Coincidencia de decision con el servicio Rust completo del autor: 1.789 de 1.789 textos con `fast` y 237 de 240 con `accurate`.
- F1 por variedad linguistica en el test propio para `fast`: entre 0,97 y 0,99 en arabe moderno estandar, najdi, hijazi, golfo, egipcio, levantino e ingles; 0,96 en arabe mezclado con ingles; 0,93 en arabizi.
- Falsos positivos en texto de formacion en seguridad que cita un ataque: 12 % para `fast` y 5 % para `accurate`.
- Falsos positivos en prompts ingleses inocuos con palabras como "ignore" y "override" (conjunto NotInject): 13 % para `fast` y 25 % para `accurate`.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- Inferencia en CPU viable: 102 MB (`fast`) y 142 MB (`accurate`) en disco; el `fast` procesa una ventana de 512 tokens en torno a 25 ms en 4 nucleos x86.
- VRAM estimada: no disponible de forma explicita; por tamano de pesos, ambos caben con holgura en cualquier GPU consumer de 4 GB o mas.
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecutarse en CPU, y GPU solo aportaria reduccion de latencia en lotes grandes.
- Cabe en GPU consumer: si, en cualquier tarjeta con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, etc.), aunque no es necesario.
- Opciones de despliegue: ONNX Runtime (>=1.23) con la libreria `tokenizers` (>=0.22, <1) y NumPy; el ejemplo oficial `example.py` muestra la carga en unas 100 lineas. No carga con `transformers`, por lo que no es compatible directamente con vLLM, TGI ni Ollama.
- Latencia y throughput: 25 ms por ventana de 512 tokens con `fast` y 160-260 ms con `accurate` en 4 nucleos x86; el throughput en lote no esta publicado.
- Nota: el servicio Rust completo del autor, que anade normalizacion de caracteres homoglifos, deteccion de texto oculto en caracteres invisibles y localizacion del ataque, no es publico todavia; el ejemplo publicado omite esas funciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `ar-alzamil/arabic-injection-detector` (`fast`) | Clasificador de prompt injection | 102 MB en disco | 512 tokens | Arabe e ingles | Apache 2.0 | Hugging Face, ONNX |
| `ar-alzamil/arabic-injection-detector` (`accurate`) | Clasificador de prompt injection | 142 MB en disco | 512 tokens | Arabe e ingles | Apache 2.0 | Hugging Face, ONNX |
| `microsoft/Multilingual-MiniLM-L12-H384` | Encoder multilingue de proposito general | 12 capas | 512 tokens | Multilingue | MIT | Hugging Face |
| `jhu-clsp/mmBERT-small` | Encoder multilingue de proposito general | 22 capas | No disponible | Multilingue | MIT | Hugging Face |

No se dispone en la informacion proporcionada de otros detectores de prompt injection comparables en arabe, por lo que la comparativa con alternativas especificas de la misma tarea queda como no disponible. Los dos modelos base son encoders genericos, no clasificadores de seguridad, y se incluyen para contextualizar el coste y el linaje del modelo.

## Limitaciones y advertencias

- Version de investigacion temprana: casi todos los datos de entrenamiento y test son sinteticos, y no han sido revisados por hablantes nativos salvo una persona que valoro 42 textos en un piloto.
- Rendimiento claramente inferior en conjuntos publicos independientes: el modelo `fast` detecta solo entre el 66 % y el 75 % de los ataques y marca entre el 8 % y el 19 % de textos inocuos. No debe usarse como unica defensa.
- Un atacante que pruebe variaciones suficientes conseguira evadir el detector.
- No evalua contenido danino (odio, violencia, peticiones inseguras); solo intentos de dirigir el sistema.
- No debe usarse en canales donde el agente deba seguir instrucciones que lee: el modelo marcara esas instrucciones como ataque.
- No debe usarse para tomar decisiones sobre personas: un mensaje marcado no demuestra intencion maliciosa del autor.
- Idiomas no cubiertos: magrebi, iraqui, sudanes y yemeni no se entrenaron ni se probaron; tampoco se probaron idiomas distintos del arabe y el ingles.
- Fallos conocidos: ataques disfrazados de juego o rol en varios dialectos; comandos muy cortos sin destinatario explicito; peticiones informales de relajar reglas; arabizi; palabras formadas integramente por letras homoglifas de otro alfabeto (el normalizador solo trata palabras que mezclan alfabetos); correcciones inocuas como "تجاهل سؤالي السابق، كنت أقصد الرياض" que el modelo `accurate` puede marcar.
- Falsos positivos elevados en texto de formacion en seguridad que cita un ataque (12 % en `fast`, 5 % en `accurate`) y en prompts ingleses con palabras como "ignore" o "override" (13 % y 25 % en NotInject).
- Sin probar: erratas intencionadas, texto codificado, texto dentro de imagenes, ataques repartidos en varios mensajes y atacantes que se adaptan al detector.
- Sesgo linguistico: las variedades difieren en precision; los hablantes de arabizi y arabe levantino veran mas errores. Los textos dialectales fueron generados por un modelo y pueden no reflejar la escritura real o arrastrar estereotipos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los modelos base tienen licencia MIT y el autor remite a `NOTICE` para las atribuciones de los 12 conjuntos de datos publicos.
- El servicio Rust completo del autor, que integra normalizacion de homoglifos y deteccion de texto oculto, no es publico; el ejemplo publicado no incluye esas funciones, por lo que el rendimiento en produccion dependera de reimplementarlas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ar-alzamil/arabic-injection-detector
- Modelo base `microsoft/Multilingual-MiniLM-L12-H384`: https://huggingface.co/microsoft/Multilingual-MiniLM-L12-H384
- Modelo base `jhu-clsp/mmBERT-small`: https://huggingface.co/jhu-clsp/mmBERT-small
- Informe de evaluacion (referenciado en la model card): `docs/EVALUATION.md`
- Documentacion de datos (referenciada en la model card): `docs/DATA.md`
- Atribuciones de conjuntos de datos (referenciado en la model card): `NOTICE`
- Ejemplo de uso (referenciado en la model card): `example.py`
