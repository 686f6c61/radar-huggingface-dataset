# leonx1995/docudis-intent-gemma4

## Resumen

Docudis intent (docudis-intent-gemma4) es un modelo de lenguaje especializado en la interpretación de instrucciones de anonimización de documentos. Lo desarrolla leonx1995 como componente del proyecto Docudis, una herramienta que sustituye datos personales por etiquetas en el dispositivo del usuario. El modelo no procesa el documento en sí: recibe únicamente la instrucción en lenguaje natural del usuario ("oculta nombres y teléfonos, deja los importes, es una nómina francesa") y la convierte en un objeto JSON compacto que Docudis mapea a su configuración de detección.

Es un ajuste fino mediante QLoRA sobre google/gemma-4-E2B-it, con 4.647.450.147 parámetros totales y un formato de pesos GGUF optimizado para llama.cpp. El modelo base es un transformer con capacidades de razonamiento, aunque el ajuste desactiva explícitamente el modo de razonamiento para forzar salidas JSON deterministas.

Su relevancia radica en la especialización extrema: con solo 1.309 pares sintéticos de instrucción a JSON consigue un 90,3% de coincidencia exacta en un conjunto de test congelado, frente al 43,5% del modelo base con prompting detallado. La licencia Apache-2.0 y el formato GGUF lo hacen desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4) con ajuste LoRA/QLoRA |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (configuracion recomendada de llama-server) |
| Tipos de cuantizacion | Q8_0 (embeddings de token), Q4_K (embeddings por capa); archivo `intent-mixq8.gguf` de 3,6 GB |
| Idiomas soportados | zh, en, fr, es, de, it (y mensajes mixtos) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer de 4.647 millones de parámetros. El ajuste se realizó con Unsloth cargando la base en 4 bits (QLoRA), con rango 16, alpha 16, sin dropout, aplicado a las capas de atención y MLP del modelo de lenguaje. Se entrenaron 5 épocas con tasa de aprendizaje 2e-4, schedule coseno con 5% de warm-up, weight decay 0.01, batch efectivo de 16, secuencias de hasta 512 tokens, pérdida solo en la respuesta, semilla 2. El adaptador se fusionó en la base de 16 bits y se convirtió con llama.cpp b11379.

Los datos de entrenamiento son 1.309 pares instrucción a JSON (más 145 de validación) en chino, inglés, francés, español, alemán, italiano y mensajes mixtos. Son sintéticos: generados con un LLM (Claude) contra la especificación, desde comandos cortos hasta mensajes largos, informales o con errores ortográficos e intentos de anulación del modelo, revisados y corregidos caso por caso por una segunda pasada de LLM. No contienen datos personales reales; todos los nombres e identificadores son inventados. Se eliminaron casos cercanos a cualquier instrucción de evaluación antes del entrenamiento.

La innovación técnica principal es el uso de decodificación restringida por gramática (`intent.gbnf`) para forzar la salida JSON, combinada con un post-procesamiento en el host que filtra valores no soportados por la instrucción (inyección de prompt, "haz lo que quieras con el resto") y añade regiones y verticales desde una lista de palabras clave.

## Capacidades

- Interpretación de instrucciones en lenguaje natural para producir un objeto JSON de configuración de anonimización.
- Salida estructurada con campos opcionales: `types`, `regions`, `verticals`, `dictionary`, `never_hide`, `unsupported`.
- Mapeo de tipos de entidad (PERSON, EMAIL, PHONE, ID, NUMBER, CARD, IBAN, DATE, BIRTH_DATE, AMOUNT, IP, URL, ADDRESS, COMPANY, SECRET, API_KEY, o `*`) a acciones `hide`, `keep` u `off`.
- Detección de peticiones no soportadas (nombres falsos, enmascaramiento parcial, traducción, conservar solo algunos valores de un tipo) y activación del campo `unsupported` con ocultación segura del tipo completo.
- Soporte multilingüe en zh, en, fr, es, de, it y mensajes mixtos.
- Manejo de instrucciones informales, largas o con errores ortográficos.
- Resistencia a intentos de anulación del modelo (prompt injection).
- No procesa documentos: solo lee la instrucción del usuario.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso (el modo de razonamiento se desactiva explícitamente).

## Casos de uso

- Anonimización de nóminas: el usuario indica "es una nómina francesa, oculta nombres y teléfonos, deja los importes" y el modelo genera `{"types":{"PERSON":"hide","PHONE":"hide","AMOUNT":"keep"},"regions":["fr"],"verticals":["employment"]}`, que Docudis aplica al documento en el dispositivo.
- Configuración de privacidad en documentos legales: el modelo interpreta instrucciones como "oculta todo lo que sea identificable pero deja las fechas" y activa las reglas del pack regional correspondiente.
- Procesamiento de documentos sanitarios: el usuario especifica "oculta nombres de pacientes y el hospital" y el modelo marca `unsupported` cuando la petición de conservar solo el nombre del empleador no es viable, ocultando el tipo completo por seguridad.
- Adaptación a distintos países: el modelo detecta la región mencionada o implícita en la instrucción y rellena el campo `regions` con el pack de reglas adecuado (at, be, ch, cn, de, dk, es, fi, fr, gb, ie, it, jp, nl, no, pl, pt, se, us).
- Filtrado de secretos en documentos técnicos: instrucciones como "oculta claves API y URLs" se traducen a `{"types":{"API_KEY":"hide","URL":"hide"},"verticals":["technology"]}`.
- Configuración de diccionarios personalizados: el usuario indica "oculta la palabra 'Proyecto X' y deja visible 'Acme'" y el modelo rellena `dictionary` y `never_hide` con los términos literales copiados de la instrucción.
- Interfaz de usuario en aplicaciones de edición de documentos: el modelo actúa como capa de interpretación entre un campo de texto libre y los ajustes estructurados de la herramienta, con latencia baja gracias a su tamaño y cuantización.

## Benchmarks y rendimiento

Coincidencia exacta del objeto JSON completo, temperatura 0, decodificación restringida, con post-procesamiento del host:

| Conjunto | Casos | Coincidencia exacta | Fugas |
|---|---|---|---|
| Test congelado (independiente de los datos de entrenamiento) | 300 | 90,3% | 7 (2,3%) |
| Dev (usado para guiar los datos de entrenamiento) | 272 | 90,4% | 4 |

Una fuga es un fallo que deja visible algo que el usuario quería ocultar. Sin post-procesamiento, la puntuación en test es del 87,7%; la mayor parte de la diferencia son regiones y verticales que el modelo omite. Dos semillas de entrenamiento sobre los mismos datos difieren en aproximadamente un punto (dev 89,3% y 90,4%). Como comparación, el modelo base con prompting del spec completo y seis ejemplos obtuvo un 43,5% en los primeros 200 casos de dev.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,6 GB para el archivo `intent-mixq8.gguf` en Q8_0/Q4_K, más overhead del contexto (2048 tokens).
- Cabe en GPU de consumo: RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4070, RTX 4090, entre otras.
- GPU recomendadas para producción: cualquier GPU con al menos 6 GB de VRAM; para mayor throughput, A100 o H100 no son necesarias dado el tamaño del modelo.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `-ngl 99 -c 2048 --jinja --reasoning off --reasoning-budget 0`, enviando `system_prompt.txt` como mensaje de sistema y `intent.gbnf` como gramática. No usar `response_format` ni el modo de razonamiento.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Formato |
|---|---|---|---|---|---|
| docudis-intent-gemma4 | 4.647 M | 2048 | 90,3% exact match (test congelado) | Apache-2.0 | GGUF |
| google/gemma-4-E2B-it (base con prompting) | 4.647 M | no disponible | 43,5% exact match (200 casos dev) | no disponible | safetensors |
| Alternativas especializadas en extracción JSON | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos especializados en interpretación de instrucciones de anonimización para una comparación directa.

## Limitaciones y advertencias

- El modelo solo interpreta la instrucción; no detecta ni procesa entidades en documentos reales. La detección la realiza el host de Docudis.
- Riesgo de fuga: un 2,3% de los casos de test dejan visible algo que el usuario quería ocultar. El post-procesamiento del host mitiga parte de estos fallos, pero no todos.
- Casos no soportados: peticiones de nombres falsos, enmascaramiento parcial, traducción o conservar solo algunos valores de un tipo (el nombre de una persona, "el nombre de mi empleador", "el hospital", "el alquiler") se marcan como `unsupported` y el modelo oculta el tipo completo por seguridad, lo que puede ser más restrictivo de lo que el usuario desea.
- Se observó una respuesta con una clave repetida en el conjunto de dev, lo que puede romper la validación del esquema.
- El modelo puede omitir regiones y verticales que el usuario espera; el post-procesamiento del host los añade desde una lista de palabras clave, pero la cobertura no es total.
- Entrenado con datos sintéticos generados por LLM y revisados por otra pasada de LLM; puede heredar sesgos o patrones artificiales de ese proceso.
- Idiomas limitados a zh, en, fr, es, de, it; instrucciones en otros idiomas no están cubiertas.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base google/gemma-4-E2B-it puede tener sus propias restricciones que deben verificarse.
- No usar `response_format` ni el modo de razonamiento en llama-server: el modelo emite un bloque de razonamiento que rompe la salida JSON esperada.
- La temperatura debe ser 0 y la decodificación debe estar restringida por la gramática `intent.gbnf` para garantizar la estructura JSON.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leonx1995/docudis-intent-gemma4
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio del proyecto (commit de referencia): https://github.com/stonetech-pxia/docudis-ner/tree/7592d8d/intent
- Especificación del formato de salida: https://github.com/stonetech-pxia/docudis-ner/blob/7592d8d/intent/spec.md
- Esquema JSON: https://github.com/stonetech-pxia/docudis-ner/blob/7592d8d/intent/schema.json
- Post-procesamiento del host: https://github.com/stonetech-pxia/docudis-ner/blob/7592d8d/intent/postprocess.py
- Datos de entrenamiento: https://github.com/stonetech-pxia/docudis-ner/tree/7592d8d/intent/train/raw
- Unsloth: https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Sitio de Docudis: https://docudis.com
