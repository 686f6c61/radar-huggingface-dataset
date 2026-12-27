# Jekoor/jekoor-tokenizer-32k

## Resumen

`Jekoor/jekoor-tokenizer-32k` no es un modelo de lenguaje, sino un artefacto de tokenizer BPE de nivel de byte (byte-level BPE) publicado por el autor Jekoor (usuario `Jekoor` en Hugging Face) para su pipeline de entrenamiento y ajuste de modelos en indonesio e ingles. Su funcion es convertir texto limpio en identificadores numericos (token IDs) y viceversa, con un vocabulario base BPE de 32.768 tokens que se amplia a 32.832 tras anadir 64 tokens especiales.

El problema que resuelve es el contrato sin perdida de bytes: la version v2.0.0, congelada el 27 de diciembre de 2026, usa el alfabeto completo de 256 bytes en la fase inicial del BPE, de modo que ningun caracter Unicode cae en `<unk>`. La version anterior dejaba 48 tokens de byte sin cubrir y provocaba 854 puntos de codigo mapeados a `<unk>`; en la actual, el barrido completo de 1.112.064 puntos de codigo arroja 0 coincidencias con `<unk>` y una tasa de ida y vuelta (roundtrip) de 1.0.

Es relevante porque fija las convenciones de tokens especiales que necesitara cualquier modelo de lenguaje entrenado sobre el pipeline de Jekoor: IDs heredados (`<pad>` 0, `<eos>` 1, `<unk>` 2, `<bos>` 3) para el preentrenamiento, y un bloque canonico a partir de 32768 con tokens de chat, razonamiento y llamadas a herramientas. El arquitecto de datos o de entrenamiento puede fijar estos IDs por revision y garantizar reproducibilidad entre checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer BPE de nivel de byte (byte-level BPE) con pre-tokenizacion por regex |
| Parametros totales | No aplica (no es un modelo de lenguaje; sin pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | `model_max_length` = 1.000.000 (dato de configuracion del artefacto, no atribuible a un modelo) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Indonesio (`id`) e ingles (`en`) como idiomas de entrenamiento del vocabulario; cobertura de bytes completa para cualquier codepoint Unicode |
| Licencia | MIT |
| Formato de pesos | No aplica; artefacto de tokenizer (`tokenizers` / `tokenizer.json`, `tokenizer_config.json`, `special_tokens_map.json`, `chat_template.jinja`) |

Datos adicionales del artefacto:

| Parametro | Valor |
|---|---|
| Vocabulario base BPE | 32.768 |
| Vocabulario del artefacto | 32.832 (32.768 base + 64 tokens anadidos) |
| Entradas `added_tokens` en `tokenizer.json` | 68 (4 especiales base + 64 nuevos) |
| Alfabeto inicial de bytes | 256/256 |
| ID maximo | 32.831 |
| Tokens desconocidos en barrido Unicode completo | 0 de 1.112.064 codepoints |
| `pre_tokenizer.add_prefix_space` | `False` |
| `decoder.add_prefix_space` | `False` |
| `use_regex` | `True` |
| `trim_offsets` | `True` |
| Version del artefacto | v2.0.0 (entrenado el 27/12/2026) |
| Tamano de muestra de entrenamiento | 120.001 documentos, aproximadamente 64 MB |

## Arquitectura y entrenamiento

El tokenizer emplea BPE de nivel de byte con el alfabeto completo de 256 bytes como conjunto inicial (`initial_alphabet=ByteLevel.alphabet()`), con semilla 42 y `min_frequency=1`. La pre-tokenizacion usa regex y `add_prefix_space=False` en pre-tokenizer y decoder, con `trim_offsets=True`. El vocabulario base tiene 32.768 entradas, cuatro de ellas los tokens especiales legacy del pipeline de preentrenamiento (`<pad>` 0, `<eos>` 1, `<unk>` 2, `<bos>` 3).

La muestra de entrenamiento de esta version consta de 120.001 documentos extraidos de dos shards: 100.000 documentos de `data/id/deepclean-indo4b/train-00000.parquet` y 20.000 documentos de `data/en/fineweb-edu/train-00000.parquet`. El script de entrenamiento es `scripts/train_artifact_tokenizer.py`. Se reservo un conjunto de evaluacion de 1.600 documentos (800 en indonesio y 800 en ingles, filas posteriores de los mismos shards) sin uso en entrenamiento. El autor senala que un reentrenamiento sobre el corpus completo (siete fuentes) seria una version nueva y cambiaria merges e IDs.

Por encima del vocabulario BPE se anaden 64 tokens adicionales: 4 canonicos base (`<|endoftext|>` 32768, `<|bos|>` 32769, `<|pad|>` 32770, `<|unk|>` 32771), 8 de chat, razonamiento y herramientas (`<|im_start|>` 32772, `<|im_end|>` 32773, `<|think|>` 32774, `<|/think|>` 32775, `<|tool_call|>` 32776, `<|/tool_call|>` 32777, `<|tool_response|>` 32778, `<|/tool_response|>` 32779), 32 reservados (`<|reserved_0|>` a `<|reserved_31|>`, IDs 32780-32811) y 20 sin usar (`<|unused_0|>` a `<|unused_19|>`, IDs 32812-32831). Todos son `special: true` y `normalized: false`; no son merges BPE aprendidos, sino tokens anadidos que requieren entradas de embedding en cualquier modelo de lenguaje que los use.

## Capacidades

- Tokenizacion y detokenizacion sin perdida de bytes: ida y vuelta de valor 1.0 en holdout y en pruebas con emoji, codigo y pares indonesio/ingles.
- Cobertura Unicode completa: 0 de 1.112.064 puntos de codigo mapeados a `<unk>`; `\r` (ID 205) y `\x00` (ID 192) son tokens normales.
- Contrato dual de tokens especiales: IDs legacy para pipelines de preentrenamiento y bloque canonico para SFT, chat, razonamiento y llamadas a herramientas.
- Plantilla de chat disponible (`chat_template.jinja`) para formatear conversaciones y secuencias de herramientas.
- Soporte de tokens de razonamiento y de invocacion de herramientas mediante las etiquetas think (`<|think|>`, `<|/think|>`) y los pares `<|tool_call|>`/`<|/tool_call|>` y `<|tool_response|>`/`<|/tool_response|>`.
- Sin capacidades de generacion, vision, audio ni matematica: el artefacto no contiene pesos ni logica de inferencia.

## Casos de uso

- Tokenizacion de corregir sin perdida para corpus de preentrenamiento en indonesio e ingles: fijando el tokenizer a una revision concreta, se garantiza que el mismo texto produzca exactamente los mismos IDs entre ejecuciones y entre versiones del pipeline, algo critico cuando se entrenan modelos sobre 20-50 mil millones de tokens.
- Preparacion de datos para SFT y chat: el bloque canonico (32768-32831) permite serializar turnos con `<|im_start|>`/`<|im_end|>` y separar la fase de razonamiento mediante las etiquetas think, de modo que el script de formateo de datos no tenga que inventar convenciones ad hoc.
- Construccion de evaluaciones de herramientas: los tokens `<|tool_call|>`, `<|tool_response|>` y sus cierres permiten construir conjuntos de evaluacion de function calling de forma determinista, con IDs estables que sobreviven a reentrenamientos del vocabulario BPE.
- Auditoria de calidad de un pipeline de datos: con la metrica de 2,0451 tokens por palabra y 3,0412 caracteres por token en el holdout (1.389.459 tokens sobre 4.225.677 caracteres y 679.412 palabras), un equipo puede presupuestar coste de contexto y comprobar que un corpus nuevo tiene una distribucion de longitudes compatible con la del entrenamiento.
- Comparticion de vocabulario entre modelos: los 32 tokens reservados permiten anadir mas adelante tokenes de control sin reentrenar el BPE ni cambiar los IDs existentes, lo que simplifica la migracion a versiones futuras del modelo.
- verificacion de compatibilidad antes de entrenar: con `AutoTokenizer.from_pretrained` y una revision fijada, se puede validar en un paso de CI que los checkpoints existentes esperan los IDs legacy (pad 0, eos 1, unk 2, bos 3) y no los canonicos, evitando errores silenciosos en el padding y en el calculo de la perdida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelo en la informacion disponible: este repositorio contiene unicamente un tokenizer, sin pesos ni capacidades de inferencia. Las metricas disponibles son de evaluacion del artefacto, no de un modelo de lenguaje:

| Metrica | Resultado |
|---|---|
| Documentos en holdout | 1.600 (800 `id`, 800 `en`) |
| Tasa de desconocidos en holdout | 0,0 |
| Roundtrip en holdout y fixture | 1,0 |
| Sweep Unicode completo (1.112.064 codepoints) | 0 mapeados a `<unk>` (antes: 854) |
| Tokens totales en holdout | 1.389.459 |
| Palabras en holdout | 679.412 |
| Caracteres en holdout | 4.225.677 |
| Tokens por palabra | 2,0451 |
| Caracteres por token | 3,0412 |
| Muestras extra (emoji, codigo, ID/EN, NUL/CR) | 6/6 sin perdida, roundtrip 1,0 |

## Requisitos de hardware

- VRAM para inferencia: no aplica; el artefacto es un tokenizer y no requiere GPU. El consumo de memoria se limita al propio fichero `tokenizer.json` y a las estructuras en RAM del proceso de tokenizacion.
- GPU recomendadas: no aplica. Cualquier CPU es suficiente para codificar y decodificar.
- Cabe en GPU de consumo: si, pero es irrelevante, porque no hay pesos que cargar.
- Despliegue: la libreria `tokenizers` de Hugging Face, `transformers` (`AutoTokenizer.from_pretrained`) o cualquier implementacion compatible con `tokenizer.json`. No procede `vLLM`, `llama.cpp`, `Ollama` ni `TGI`, ya que no hay modelo de lenguaje en este repositorio.
- Latencia y throughput: no disponibles como cifras publicadas; dependen del proceso de tokenizacion, que es la operacion comun de lectura de JSON y aplicacion del pre-tokenizador regex.

## Comparativa con modelos similares

No se han encontrado comparativas publicadas en la informacion disponible. Por categoria de artefacto, los puntos de referencia razonables serian tokenizers genericos de proposito general (por ejemplo, los de familias de modelos abiertos con vocabularios de 32.000 a 100.000 entradas), pero el repositorio no ofrece datos de comparacion y no se dispone de tablas de conformidad frente a ellos en el material proporcionado.

| Criterio | `Jekoor/jekoor-tokenizer-32k` | Alternativas |
|---|---|---|
| Vocabulario | 32.832 tras tokens anadidos (32.768 base) | No disponible en la informacion proporcionada |
| Cobertura de bytes | 256/256, 0 `<unk>` en 1.112.064 codepoints | No disponible |
| Tokens/word en holdout | 2,0451 | No disponible |
| Idiomas objetivo | Indonesio e ingles | No disponible |
| Tokens de chat y herramientas | Si (canonicos 32768-32831) | No disponible |
| Licencia | MIT | No disponible |
| Disponibilidad | Publico en Hugging Face | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: el repositorio no contiene pesos, script de entrenamiento, corpus, checkpoint ni configuracion de generacion. No se puede usar para generar texto.
- La rama `main` no es apta para produccion, segun indica el propio autor; debe fijarse una revision o etiqueta en cada uso (`AutoTokenizer.from_pretrained(..., revision=...)`).
- El contrato dual de tokens especiales puede provocar errores silenciosos: `AutoTokenizer` aplica por defecto los IDs legacy (`<pad>` 0, `<eos>` 1, `<unk>` 2, `<bos>` 3), no los canonicos. Para SFT y chat hay que declarar explicitamente `eos_token="<|endoftext|>"` y similares, o usar `chat_template.jinja`.
- Los 64 tokens anadidos no son merges BPE aprendidos; cualquier modelo de lenguaje que los utilice necesita entradas de embedding para esos IDs. El tokenizer no aporta esas entradas.
- El vocabulario se entreno sobre una muestra de 120.001 documentos de dos fuentes (`deepclean-indo4b` y `fineweb-edu`); el reentrenamiento sobre el corpus completo de siete fuentes, si se hace, cambiara merges e IDs y rompera la compatibilidad.
- Los corpus `Jekoor/jekoor-corpus` y `Jekoor/jekoor-tokens` son privados hasta la version 1.0.0 (objetivo de 20 a 50 mil millones de tokens), por lo que la reproducibilidad del entrenamiento no es verificable externamente en la fecha de esta ficha.
- El modelo no tiene sesgos de comportamiento propios al no generar texto, pero el vocabulario hereda la distribucion de las fuentes de entrenamiento (texto educativo en ingles y limpieza profunda en indonesio), lo que puede penalizar la eficiencia de tokenizacion en dominios alejados de esas fuentes.
- La cobertura de idiomas de entrenamiento es solo indonesio e ingles; aunque a nivel de bytes no hay perdidas, la eficiencia (caracteres por token) en otros idiomas no esta medida en la documentacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jekoor/jekoor-tokenizer-32k
- Dataset (privado hasta v1.0.0): https://huggingface.co/datasets/Jekoor/jekoor-corpus
- Dataset de tokens (privado hasta v1.0.0): https://huggingface.co/datasets/Jekoor/jekoor-tokens
- Revision congelada citada por el autor: `3b7c53fdda5783f5bf1df399cf6cf433046bb5ec`
- No se han encontrado en la informacion proporcionada papers, blogs ni demostraciones adicionales.
