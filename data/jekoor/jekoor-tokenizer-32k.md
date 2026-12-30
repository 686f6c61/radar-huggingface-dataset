# Jekoor/jekoor-tokenizer-32k

## Resumen

Jekoor Tokenizer 32k es un artefacto de tokenizador byte-level BPE de vocabulario 32.768 (ampliado a 32.832 con tokens añadidos), desarrollado por Jekoor como pieza del pipeline de tokenización de su familia de modelos de lenguaje. No es un modelo de lenguaje: el repositorio no contiene pesos, script de entrenamiento, corpus ni configuración de generación. Su función es convertir texto limpio en indonesio e inglés en identificadores de token y reconstruirlo de forma sin pérdida.

La versión 0.1.8, reentrenada el 27 de diciembre de 2026 sobre una muestra de 120.001 documentos (100.000 en indonesio procedentes de deepclean-indo4b y 20.000 en inglés de fineweb-edu), corrige la limitación anterior de alfabeto incompleto: cubre ahora los 256 valores de byte y el barrido completo de los 1.112.064 puntos de código Unicode no produce ningún `<unk>`, con una tasa de roundtrip de 1,0.

Su relevancia actual es acotada pero concreta: establece un contrato de tokenización reproducible (con revisión fijada por commit) y dos capas de tokens especiales —IDs heredados 0-3 para pretraining y tokens canónicos 32768-32831 para chat, razonamiento y llamadas a herramientas— que cualquier modelo futuro de Jekoor deberá respetar para mantener compatibilidad de embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (librería `tokenizers`), `use_regex=True`, `trim_offsets=True`, `add_prefix_space=False` en pre-tokenizador y decodificador |
| Parametros totales | No aplica (artefacto de tokenizador; sin pesos de modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | `model_max_length` = 1.000.000 (dato de configuración del artefacto, no del modelo) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Indonesio (id) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | `tokenizer.json`, `tokenizer_config.json`, `special_tokens_map.json`, `chat_template.jinja` |
| Vocabulario base BPE | 32.768 |
| Vocabulario del artefacto | 32.832 (32.768 base + 64 tokens añadidos) |
| Alfabeto de bytes | 256/256 completo |
| ID máximo | 32.831 |
| Tokens especiales heredados | `<pad>` 0, `<eos>` 1, `<unk>` 2, `<bos>` 3 |
| Tokens canónicos | `<|endoftext|>` 32768, `<|bos|>` 32769, `<|pad|>` 32770, `<|unk|>` 32771, `<|im_start|>` 32772, `<|im_end|>` 32773, `<|think|>` 32774, `<|/think|>` 32775, `<|tool_call|>` 32776, `<|/tool_call|>` 32777, `<|tool_response|>` 32778, `<|/tool_response|>` 32779 |
| Rangos reservados | `<|reserved_0|>`–`<|reserved_31|>` (32780–32811), `<|unused_0|>`–`<|unused_19|>` (32812–32831) |
| Version | 0.1.8 (reentrenado 2026-12-27) |
| Revision recomendada | `3b7c53fdda5783f5bf1df399cf6cf433046bb5ec` |

## Arquitectura y entrenamiento

El tokenizador emplea byte-level BPE con alfabeto inicial completo de 256 bytes (`initial_alphabet=ByteLevel.alphabet()`), semilla 42 y `min_frequency=1`. El vocabulario base de 32.768 entradas se entrenó sobre 120.001 documentos (aproximadamente 64 MB) extraídos de dos shards de un snapshot antiguo del corpus: 100.000 documentos de `data/id/deepclean-indo4b/train-00000.parquet` y 20.000 de `data/en/fineweb-edu/train-00000.parquet`. El script de entrenamiento es `scripts/train_artifact_tokenizer.py`.

Sobre ese vocabulario base se añadieron 64 tokens como `added_tokens` (no como merges BPE entrenados): 4 canónicos base, 8 de chat/razonamiento/herramientas, 32 reservados y 20 sin uso. `tokenizer.json` contiene 68 entradas añadidas en total (las 4 especiales heredadas más las 64 nuevas), todas marcadas `special: true` y `normalized: false`. La evaluación de calidad se realizó sobre un holdout de 1.600 documentos (800 en indonesio y 800 en inglés) procedentes de filas posteriores de los mismos shards, no utilizadas durante el entrenamiento.

Los resultados del holdout son: tasa de desconocidos 0,0, roundtrip 1,0, 1.389.459 tokens para 679.412 palabras y 4.225.677 caracteres, lo que da 2,0451 tokens por palabra y 3,0412 caracteres por token. Un barrido adicional sobre los 1.112.064 puntos de código Unicode confirma 0 asignaciones a `<unk>`; `\r` y `\x00` se resuelven como tokens normales (IDs 205 y 192).

## Capacidades

- Tokenización y detokenización sin pérdida de texto en indonesio e inglés.
- Cobertura completa del alfabeto de bytes (256/256) y de todos los puntos de código Unicode sin tokens desconocidos.
- Tokens de chat y agente mediante etiquetas `im_start`/`im_end`, más plantilla de conversación en `chat_template.jinja`.
- Soporte de marcas de razonamiento mediante las etiquetas think (`<|think|>` y `<|/think|>`, IDs 32774 y 32775).
- Soporte de llamadas a herramientas y respuestas de herramientas con los tokens 32776–32779.
- Doble capa de tokens especiales: IDs heredados 0-3 para pipelines de pretraining y IDs canónicos 32768+ como `additional_special_tokens` para SFT y chat.
- 32 ranuras reservadas y 20 sin uso para extensiones futuras sin romper el contrato de IDs.
- No incluye ninguna capacidad de generación, razonamiento, visión o audio: no es un modelo de lenguaje.

## Casos de uso

- **Preprocesado de corpus para pretraining**: el tokenizador define el contrato de IDs del pipeline Jekoor y permite tokenizar textos en indonesio e inglés de forma reproducible fijando el commit de revisión, lo que evita derivas en los IDs al reproducir un entrenamiento.
- **Preparación de datos de SFT y chat**: los tokens `<|im_start|>` y `<|im_end|>` y los tokens de razonamiento y herramientas permiten serializar conversaciones multi-turno y trayectorias de agente con un vocabulario explícito y sin colisiones con las marcas BPE base.
- **Construcción de datasets para function calling**: los tokens `<|tool_call|>`, `<|tool_response|>` y sus cierres permiten delimitar de forma unívoca peticiones y respuestas de herramientas, lo que simplifica el parseo y la validación posterior de los conjuntos de datos.
- **Auditoría de cobertura Unicode**: instituciones que procesen corpus con emojis, caracteres de control (`\x00`, `\r`) o alfabetos no latinos pueden verificar con este tokenizador que ninguna cadena se colapsa en `<unk>`; la card reporta 0 de 1.112.064 puntos de código sin cobertura.
- **Investigación en compresión de tokens para lenguas indonésicas**: la mezcla 100k indonesio / 20k inglés y las métricas publicadas (2,0451 tokens/palabra, 3,0412 caracteres/token) sirven como referencia cuantitativa al comparar tokenizadores alternativos para indonesio.
- **Compatibilidad de embeddings al migrar versiones**: la distinción entre IDs heredados 0-3 y canónicos 32768+ documenta qué IDs deben mantener las matrices de embeddings de cualquier checkpoint futuro de Jekoor, útil para validar exportaciones de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos cuantitativos aportados en la model card son métricas internas de calidad del tokenizador, recogidas en la tabla siguiente.

| Metrica | Valor |
|---|---|
| Tasa de `<unk>` en holdout (1.600 docs) | 0,0 |
| Roundtrip en holdout y fixtures | 1,0 |
| Puntos de codigo Unicode sin cobertura | 0 de 1.112.064 |
| Tokens totales en holdout | 1.389.459 |
| Palabras en holdout | 679.412 |
| Caracteres en holdout | 4.225.677 |
| Tokens por palabra | 2,0451 |
| Caracteres por token | 3,0412 |
| Muestras adicionales (emoji, codigo, ID/EN, NUL/CR) | 6 de 6 sin perdida |

## Requisitos de hardware

- VRAM para inferencia: no aplica; un tokenizador BPE no requiere GPU ni memoria de acelerador significativa.
- GPU recomendadas: no aplica; la inferencia del tokenizador se ejecuta en CPU.
- Cabe en GPU consumer: no aplica, no hay pesos de red neuronal.
- Opciones de despliegue: biblioteca `transformers` (`AutoTokenizer.from_pretrained`), biblioteca `tokenizers` de Hugging Face y cualquier runtime con soporte de `tokenizer.json`; no se documentan despliegues con vLLM, TGI, llama.cpp u Ollama porque no existe modelo que servir.
- Latencia y throughput: no disponibles; dependen del hardware y del texto, pero al ser operaciones BPE en CPU se esperan rendimientos de millones de tokens por segundo en hardware moderno. No se publican mediciones.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Alfabeto Unicode | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jekoor Tokenizer 32k | 32.832 (32.768 base + 64 añadidos) | id, en | 0 `<unk>` en 1.112.064 puntos de código | MIT | Hugging Face (`Jekoor/jekoor-tokenizer-32k`) |
| Baltic Sea Tokenizer | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |
| Spoiler: alternativas comparables | No disponibles en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros tokenizadores comparables en los datos proporcionados, por lo que la comparativa queda limitada a la entrada de Jekoor.

## Limitaciones y advertencias

- Es un artefacto de tokenizador, no un modelo de lenguaje: no genera texto ni ofrece capacidades de conversación.
- La rama `main` no está destinada a producción; la documentación pide fijar siempre un commit o etiqueta de revisión.
- El entrenamiento se realizó sobre una muestra de 120.001 documentos; un reentrenamiento completo sería una versión nueva y cambiaría merges e IDs, rompiendo la compatibilidad.
- Los tokens canónicos 32768–32831 son `added_tokens` y no merges BPE; un modelo de lenguaje necesita entradas de embedding para esos IDs, que este repositorio no proporciona.
- `AutoTokenizer` devuelve por defecto los IDs heredados (pad 0, eos 1, unk 2, bos 3); para SFT y chat hay que declarar explícitamente los tokens canónicos o usar `chat_template.jinja`, o se usarán los IDs del pipeline de pretraining.
- Los datos de entrenamiento solo cubren indonesio e inglés; el rendimiento en otras lenguas no está documentado y el alfabeto cubre todos los bytes, pero no hay métricas de compresión fuera de esos dos idiomas.
- Licencia MIT: permite uso comercial y modificación sin restricciones relevantes, siempre que se conserve el aviso de copyright y de permiso.
- No hay corpus, pesos ni configuración de generación en el repositorio, por lo que no puede reproducirse el entrenamiento del tokenizador a partir del propio artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jekoor/jekoor-tokenizer-32k
- Revisión fijada: https://huggingface.co/Jekoor/jekoor-tokenizer-32k/commit/3b7c53fdda5783f5bf1df399cf6cf433046bb5ec
- Script de entrenamiento referenciado en la model card (`scripts/train_artifact_tokenizer.py`): no se proporciona enlace directo en la informacion disponible
- Conjunto `data/id/deepclean-indo4b/train-00000.parquet` y `data/en/fineweb-edu/train-00000.parquet`: no se proporciona enlace directo en la informacion disponible
