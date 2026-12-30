# abalol/Salita-PLaMo-JA-TL-GGUF

## Resumen

Salita-PLaMo-JA-TL es un conjunto de modelos de traduccion japones-tagalo (japones-filipino) derivados de la familia PLaMo 3 de Preferred Networks (PFN), distribuidos en formato GGUF Q4_0 para inferencia local con llama.cpp. El desarrollo lo firma el usuario abalol como una adaptacion comunitaria no oficial: los pesos y el tokenizador son identicos a los originales de PFN; el unico cambio es la plantilla de chat Jinja embebida, que anade una heuristica sencilla de deteccion de direccion de traduccion y un mecanismo de control de idioma de salida mediante prefijos (`/ja`, `/tl`).

El repositorio ofrece dos variantes del modelo base: una de 0,8 mil millones de parametros (890.344.960 parametros segun los metadatos del Hub, fichero Q4_0 de 548 MB) orientada a ahorrar recursos, y otra de 2 mil millones (fichero Q4_0 de 1,70 GB) orientada a precision. El tamano total del repositorio es de 2,2 GB. Su relevancia radica en que permite traduccion bidireccional ja-tl completamente offline, sin llamadas a servicios externos, con un flujo de uso reducido a la ultima entrada del usuario y temperatura 0.

El modelo esta pensado exclusivamente para traduccion de frases cortas en formato conversacional. No es un modelo de proposito general: la plantilla ignora el historial y las instrucciones de sistema, y traduce solo el ultimo turno. La licencia aplicable es la PLaMo Community License, no una licencia permisiva estandar, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia PLaMo 3 de PFN; arquitectura concreta no detallada en la informacion disponible) |
| Parametros totales | 890.344.960 (variante 0.8B); no disponible para la variante 2B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2048 tokens en el ejemplo de despliegue con `-c 2048`; no se especifica el maximo nativo |
| Tipos de cuantizacion | Q4_0 (GGUF) |
| Idiomas soportados | japones (ja), tagalo (tl) |
| Licencia | PLaMo Community License (`plamo-community-license`) |
| Formato de pesos | GGUF (llama.cpp) |
| Pipeline | translation |
| Modelos base | `pfnet/plamo-3-translate-0.8b-GGUF`, `pfnet/plamo-3-translate-2b-GGUF` |
| Commit de origen | 0.8B: `437115d67f543bcf630eac1cdc0735f8cdee4b2e`; 2B: `784723518cc5a92bdca184a79b4b9934c9543b2d` |
| Plantilla de chat | Jinja embebida en el GGUF (`chat_template.jinja`) |

## Arquitectura y entrenamiento

No se dispone de la arquitectura detallada del modelo base en la informacion proporcionada. Los pesos proceden de los GGUF oficiales de PFN `plamo-3-translate-0.8b-GGUF` y `plamo-3-translate-2b-GGUF`, cuantizados a Q4_0. La modificacion realizada por el autor del repositorio se limita a `tokenizer.chat_template`: los pesos y el tokenizador son identicos a los originales. No se aportan datos sobre tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO.

La plantilla anade dos funcionalidades en tiempo de inferencia: una heuristica de deteccion de direccion (si la entrada contiene caracteres japoneses, traduce a tagalo; en caso contrario, a japones) y la posibilidad de forzar el idioma de salida con prefijos (`/ja ` para japones, `/tl ` para tagalo). Este mecanismo puede equivocarse en entradas ambiguas como Taglish o nombres japoneses escritos en romaji. Ademas, la plantilla no incluye la comprobacion de calidad de traduccion de la aplicacion original de PFN. La inferencia debe realizarse con temperatura 0, usando el formato de prompt embedido con tokens especiales como `<|plamo:bos|>`, `<|plamo:tag|>`, `<|plamo:msg|>`, `<|plamo:key|>` y `<|plamo:val|>`.

## Capacidades

- Traduccion bidireccional japones-tagalo y tagalo-japones de frases cortas.
- Deteccion automatica de direccion basada en la presencia de caracteres japoneses en la entrada.
- Control explicito del idioma de destino mediante prefijos (`/ja `, `/tl `).
- Inferencia offline: sin dependencia de servicios externos ni conexion a red.
- Compatible con la API de chat de OpenAI servida por `llama-server`.
- Conversacional en formato chat mediante plantilla Jinja embebida.
- Solo procesa el ultimo mensaje del usuario; ignora historial e instrucciones de sistema.
- No ofrece tool calling, function calling, capacidades de agente ni razonamiento multietapa segun la informacion disponible.

## Casos de uso

- Traduccion local en dispositivos offline: desplegar el Q4_0 de 0.8B en un portatil o equipo sin GPU para traducir mensajes y notas en japones-tagalo sin enviar datos a servidores de terceros.
- Pruebas de integracion con API OpenAI-compatible: ejecutar `llama-server` en local y consumir el endpoint `/v1/chat/completions` desde aplicaciones existentes que ya usan el formato OpenAI, sustituyendo un servicio cloud.
- Prototipado de traduccion comunitaria en escenarios humanitarios o academicos donde no se puede asumir conexion estable o se requiere soberania de datos.
- Traduccion de mensajes conversacionales en apps de mensajeria: usar la variante 2B Q4_0 (1,70 GB) para mayor precision en interlocucion de contexto corto.
- Ajuste de umbrales de longitud o direccion: emplear el prefijo `/tl` o `/ja` en clientes que enrutan entradas ambiguas (nombres en romaji, Taglish) a la direccion correcta.
- Evaluacion comparativa de cuantizaciones: medir el impacto de Q4_0 frente al modelo original de PFN en pares ja-tl de referencia antes de adoptar la cuantizacion en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica verificacion descrita por el autor es un prueba funcional en un Mac con Apple M5 usando llama.cpp b13810 en modo CPU, con 8 entradas de prueba y ambas variantes (0.8B y 2B). No se reportan BLEU, COMET ni latencias numericas.

## Requisitos de hardware

- VRAM/RAM para inferencia: no publicada de forma explicita; el autor advierte que el modelo necesita mas memoria de ejecucion que el tamano del fichero GGUF. Como referencia, los ficheros Q4_0 son de 548 MB (0.8B) y 1,70 GB (2B), por lo que se requiere al menos esa cantidad mas el margen de contexto y sobrecarga de `llama-server`.
- Caben en CPU de escritorio o portatil sin GPU dedicada; el autor valido en CPU de Apple M5.
- GPU hardware recomendado: no disponible. No se documenta ejecucion en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no verificada en la informacion disponible; el GGUF es compatible con llama.cpp, pero el autor no garantece el funcionamiento solo por el soporte de GGUF.
- Opciones de despliegue: `llama-server` con `--jinja` y `-c 2048` (ejemplo del autor), llama.cpp en general. No se mencionan vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: no disponibles. Solo se indica que la verificacion se realizo con 8 entradas de ejemplo en un Apple M5 por CPU.
- Entorno de inferencia requerido: soporte de la arquitectura y tokenizador de PLaMo 3, y de plantillas Jinja embebidas. En entornos que no lean la plantilla embebida debe indicarse `chat_template.jinja` o tokenizar manualmente con el formato `<|plamo:bos|>...<|plamo:msg|>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Salita-PLaMo-JA-TL 0.8B Q4_0 | 890.344.960 | 2048 en ejemplo de despliegue (maximo nativo no disponible) | GGUF Q4_0 | PLaMo Community License | HF (`abalol/Salita-PLaMo-JA-TL-GGUF`) |
| Salita-PLaMo-JA-TL 2B Q4_0 | no disponible | 2048 en ejemplo de despliegue (maximo nativo no disponible) | GGUF Q4_0 | PLaMo Community License | HF (`abalol/Salita-PLaMo-JA-TL-GGUF`) |
| `pfnet/plamo-3-translate-0.8b-GGUF` | 0.8B (oficial) | no disponible | GGUF | PLaMo Community License | HF (PFN) |
| `pfnet/plamo-3-translate-2b-GGUF` | 2B (oficial) | no disponible | GGUF | PLaMo Community License | HF (PFN) |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: la plantilla ignora historial e instrucciones de sistema y traduce solo la ultima entrada.
- La heuristica de deteccion de direccion puede fallar con Taglish, nombres japoneses en romaji o texto mezclado.
- La variante ligera (0.8B) puede confundir horas o personas gramaticales segun el autor; conviene revisar traducciones en contenido sensible.
- La plantilla no incluye la verificacion de traduccion que si tiene la aplicacion original de PFN.
- La inferencia directa por tokens (sin plantilla Jinja) no activa la deteccion de direccion ni el prefijo de idioma.
- Requiere temperatura 0 para un comportamiento determinista, segun las instrucciones del autor.
- Las pruebas solo se realizaron en un entorno concreto (Mac Apple M5, llama.cpp b13810, CPU); otros entornos no estan validados.
- La licencia PLaMo Community License no es una licencia permisiva estandar: hay que revisar `LICENSE/ja` y `LICENSE/en` antes de cualquier uso comercial.
- El modelo base esta en cuantizacion Q4_0; no se documentan perdidas de calidad respecto a los pesos originales de PFN.
- Para asuntos criticos como pagos o fechas, el autor recomienda verificar manualmente las traducciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de redactar la ficha; no existe evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/abalol/Salita-PLaMo-JA-TL-GGUF
- Modelo base 0.8B (PFN, commit referenciado): https://huggingface.co/pfnet/plamo-3-translate-0.8b-GGUF/tree/437115d67f543bcf630eac1cdc0735f8cdee4b2e
- Modelo base 2B (PFN, commit referenciado): https://huggingface.co/pfnet/plamo-3-translate-2b-GGUF/tree/784723518cc5a92bdca184a79b4b9934c9543b2d
- Licencia PLaMo Community License (EN): https://plamo.preferredai.jp/info/plamo-community-license-en
- Plantilla de chat: `chat_template.jinja` (en el repositorio del modelo)
- Licencias locales en el repositorio: `LICENSE/ja`, `LICENSE/en`
