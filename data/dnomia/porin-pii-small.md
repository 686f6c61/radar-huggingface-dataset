# dnomia/porin-pii-small

## Resumen

Porin-PII small es un modelo de clasificación de tokens (token classification, esquema BIO) desarrollado por dnomia para detectar datos personales en notas de pedido, mensajes de soporte e instrucciones de entrega del ámbito del comercio electrónico, en turco e inglés. Su propósito es permitir el enmascarado de información sensible antes de que el texto salga del navegador o del entorno local del usuario. Se distribuye como un único fichero ONNX de 18,6 MB que se ejecuta con onnxruntime-web (WebAssembly) sin necesidad de servidor.

El modelo parte de un cuerpo Multilingual MiniLMv2 L6-H384 (seis capas, dimensión oculta 384) con el vocabulario recortado a 24.000 piezas y la tabla de embeddings factorizada a rango 128, cuantizado a int8 dinámico por canal. Detecta cinco categorías: PERSON, ADDRESS, PHONE, EMAIL e ID_NUMBER. Las tres últimas se apoyan además en reglas de formato implementadas en JavaScript, de modo que el producto real es la combinación de modelo, decodificador y reglas, no el modelo aislado.

Es relevante porque aborda el enmascarado de PII en el cliente (navegador) con un coste de despliegue mínimo y una licencia permisiva (Apache-2.0), algo poco habitual en modelos de PII centrados en servidor. Ahora bien, sus propias mediciones son internas, no auditadas de forma independiente, y el entrenamiento se hizo exclusivamente con datos sintéticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLMv2 L6-H384 multilingüe), clasificación de tokens BIO sobre 11 clases |
| Parámetros totales | no disponible (fichero ONNX de 18.613.230 bytes) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la pipeline JS aplica ventaneo, sin cifra publicada) |
| Tipos de cuantización | int8 dinámico por canal; dos matrices de salida feed-forward (capas 0 y 2) en float32 |
| Idiomas soportados | turco (tr) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`) más vocabulario SentencePiece (`sentencepiece.bpe.model`) |
| Vocabulario | 24.000 piezas (SentencePiece podado) |
| Entradas | `input_ids`, `attention_mask` |
| Salidas | logits sobre 11 clases BIO |
| SHA-256 de `model.onnx` | `535d8944288ef22cc6b784718b99e90288ffd1adb127f3d9e5387feaa03723fa` |
| SHA-256 de `sentencepiece.bpe.model` | `b4075c9325aec89bb8d0e6f61ad3c2d75fdb442db3343fb8e65cf07604e45269` |

## Arquitectura y entrenamiento

El cuerpo es un encoder transformer MiniLMv2 multilingüe de seis capas y 384 dimensiones ocultas (base Microsoft Multilingual-MiniLMv2-L6-H384, licencia MIT). Sobre él se aplica una cabeza de clasificación de tokens con 11 etiquetas BIO. Para reducir tamaño, el vocabulario se podó a 24.000 piezas y la tabla de embeddings se factorizó a rango 128. La cuantización es int8 dinámica por canal, manteniendo en float32 las matrices de salida de las capas feed-forward 0 y 2.

Los datos de entrenamiento son exclusivamente notas de pedido sintéticas, generadas por los propios generadores de dnomia y por modelos de lenguaje locales, con personas, direcciones y contactos inventados; no se usó ningún dato de cliente real. No se documenta el número de tokens de entrenamiento ni si hubo RLHF o DPO (no disponible). La pipeline de referencia en JavaScript (`js/pipeline.js`) incluye tokenizador con offsets de byte, ventaneo, decodificador y reglas de formato; antes de la inferencia se eliminan caracteres invisibles y se normalizan espacios inusuales y caracteres de ancho completo, aunque las máscaras se reportan como offsets de byte del texto original.

## Capacidades

- Detección de nombres y apellidos de clientes, destinatarios y contactos (PERSON).
- Detección de la parte privada de una dirección: calle, número, edificio, piso, barrio, distrito y código postal (ADDRESS).
- Detección de teléfonos fijos y móviles (PHONE), apoyada en reglas de formato además del modelo.
- Detección de direcciones de correo electrónico (EMAIL), con reglas de formato.
- Detección de números de identidad nacional, fiscales, de pasaporte y de permiso de conducir (ID_NUMBER), con reglas de formato.
- Exclusión deliberada de ciudades y provincias, nombres de tiendas, marcas, transportistas y lugares o instituciones públicas, incluso cuando llevan nombre de persona, para que la nota siga siendo útil tras el enmascarado.
- Ejecución en navegador mediante onnxruntime-web (WebAssembly), sin servidor.
- Soporte bilingüe turco-inglés en un único modelo.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo de etiquetado, no generativo.

## Casos de uso

- Enmascarado de PII en el navegador antes de enviar notas de pedido a un backend o a un servicio de terceros: el fichero ONNX de 18,6 MB se carga en el cliente y la pipeline JS devuelve offsets de byte para sustituir los valores detectados, de modo que el texto sensible nunca abandona el dispositivo.
- Preprocesado de mensajes de soporte al cliente en turco e inglés: el modelo marca nombres, direcciones y contactos en conversaciones multi-turno antes de que el texto se almacene en un sistema de tickets o se procese con un LLM externo.
- Limpieza de instrucciones de entrega para logística: se detectan calle, número, piso y código postal, mientras se preservan transportista y ciudad, lo que permite enrutar el pedido sin exponer la dirección completa en los paneles de operaciones.
- Cumplimiento de minimización de datos en comercio electrónico: integrado como paso previo en un pipeline de analítica, reduce la exposición de datos personales en conjuntos de notas que se usan para métricas o entrenamiento interno.
- Filtrado previo en herramientas de atención al cliente basadas en LLM: se enmascaran teléfonos, correos y números de identidad antes de enviar el texto a una API externa, reduciendo el riesgo de transferencia de datos personales a terceros.
- Revisión de reseñas públicas: aunque el modelo está pensado para notas de pedido, las mediciones sobre reseñas sin datos personales (89 de 1.968 notas enmascaradas) permiten usarlo como primera pasada para detectar PII accidental en contenido generado por usuarios.
- Despliegue en extensiones de navegador o aplicaciones de escritorio con recursos limitados: al ser un modelo de 18,6 MB y ejecutarse en WebAssembly, cabe en entornos sin GPU y sin conexión permanente a un servidor de inferencia.

## Benchmarks y rendimiento

Las cifras siguientes son mediciones internas del autor, no auditadas de forma independiente, y corresponden al modelo junto con el decodificador y las reglas de formato tal como se implementan en `js/`. "Found" significa que se enmascaró cada carácter del valor.

| Conjunto | Valores encontrados | Daño (texto limpio enmascarado) |
|---|---|---|
| Notas de pedido independientes escritas por otro modelo, mitad de ajuste | 361 de 408 | 9 de 81 notas limpias |
| Mismo conjunto, mitad de control | 328 de 373 | no disponible |
| Conjunto de direcciones turcas | 135 de 157 direcciones | no disponible |
| Notas largas | 267 de 301 | 11 de 50 notas limpias |
| Reseñas públicas sin datos personales | no aplica | 89 de 1.968 enmascaradas |
| Notas con números de referencia empresariales, inglés | 56 de 56 valores personales | 34 de 296 números de referencia; 14 de 70 notas limpias |
| Mismo caso, turco | 22 de 22 valores personales | 18 de 144 números de referencia; 15 de 40 notas limpias |
| Notas turcas con ID y teléfonos reales mezclados con referencias | ID 101 de 101; teléfonos 84 de 85 | 33 de 141 números de referencia |
| 225 notas no vistas evaluadas por un equipo separado | PERSON 103 de 114; partes de ADDRESS 441 de 536 | 12 de 90 notas limpias |
| OpenPII inglés, 300 notas (EE. UU., GB), 1.069 valores | 881 de 1.069 (las tres entrenamientos dieron 891, 881 y 896); ID 178 de 253; 12,6 % de caracteres de datos personales no detectados | 0,5 % del resto del texto enmascarado |

El conjunto OpenPII corresponde a `ai4privacy/pii-masking-openpii-1.5m`, split de validación, CC BY 4.0, crédito a Ai4Privacy / Ai Suisse SA; no se usó para entrenamiento. Las etiquetas GIVENNAME/SURNAME se mapearon a PERSON, STREET/BUILDINGNUM/ZIPCODE a ADDRESS, TELEPHONENUM a PHONE, EMAIL y las de tipo ID a ID_NUMBER; el resto (CITY, DATE, AGE, números de tarjeta, etc.) quedó fuera del recuento.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia en CPU sin GPU: el modelo se ejecuta con onnxruntime-web (WebAssembly) en el navegador; el fichero ONNX ocupa 18,6 MB y no requiere acelerador.
- VRAM estimada: no aplica en el caso de uso previsto (WebAssembly en CPU); para despliegue con ONNX Runtime en GPU no se publica cifra.
- GPU recomendadas: no disponible; el tamaño del modelo (18,6 MB) permite ejecución en CPU de portátil y en dispositivos móviles.
- Cabe en cualquier GPU de consumo y en entornos sin GPU; no se requiere A100, H100 ni RTX 4090.
- Opciones de despliegue: onnxruntime-web (WebAssembly) con la pipeline JS de referencia; para servidor, ONNX Runtime nativo. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son entornos para modelos generativos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamaño | Licencia | Ejecución en navegador |
|---|---|---|---|---|---|
| dnomia/porin-pii-small | Clasificación de tokens PII, especializado en comercio electrónico | tr, en | 18,6 MB (ONNX int8) | Apache-2.0 | Sí (onnxruntime-web) |
| dnomia/porin-pii | Clasificación de tokens PII, versión mayor para servidor, del mismo autor | no disponible | no disponible | no disponible | no disponible |
| Modelos genéricos de PII de propósito general | Clasificación de tokens PII | generalmente en | mayor | variable | generalmente no |

La información disponible no incluye resultados comparativos con modelos de terceros de la misma categoría; la única comparación documentada es con la versión mayor del mismo autor, `dnomia/porin-pii`, para la que no se publican especificaciones en esta ficha.

## Limitaciones y advertencias

- Diseñado para texto corto de comercio electrónico en turco e inglés; en texto general en inglés un modelo de PII de propósito general encontrará más.
- Los números de pedido, seguimiento y factura deben permanecer visibles, pero aproximadamente uno de cada ocho se enmascara igualmente, casi siempre como ID_NUMBER.
- Fuera de alcance: fechas, edades, números de tarjeta, matrículas, números de dispositivo y de empleado, y números escritos con palabras.
- Números de cliente, de reclamación y de empleado, nombres de usuario y contraseñas no están contemplados y suelen quedar visibles.
- Puede no detectar nombres de pila sueltos en minúscula dentro de texto corrido y formas de nombre poco habituales; a veces enmascara palabras mayúsculas ordinarias como si fueran una persona.
- Entrenamiento y pruebas con datos sintéticos; no es una garantía de cumplimiento legal. Hay que revisar la salida antes de confiar en ella.
- Las métricas son internas y no auditadas de forma independiente.
- El modelo por sí solo no constituye el producto: los números reportados incluyen el decodificador y las reglas de formato de `js/`.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dnomia/porin-pii-small
- Versión mayor para servidor: https://huggingface.co/dnomia/porin-pii
- Conjunto de evaluación OpenPII: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- Modelo base: https://huggingface.co/microsoft/Multilingual-MiniLMv2-L6-H384
- onnxruntime-web: https://onnxruntime.ai/docs/tutorials/web/
