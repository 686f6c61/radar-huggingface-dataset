# alea-institute/alea-sw64k-tokenizer

## Resumen

`alea-sw64k-tokenizer` es un repositorio independiente de Hugging Face que contiene únicamente los ficheros del tokenizador BPE de superpalabras (multi-word superword) SW64K, con un vocabulario de 65.536 tokens, desarrollado por alea-institute. No es un modelo de lenguaje en sí, sino el componente de tokenización que utilizan los modelos de la familia ALEA Foundations v2, en concreto `alea-institute/alea-qwen35-1.5b-foundations-v2-125b`.

El repositorio existe por un motivo técnico concreto: en `transformers >= 5.x`, la arquitectura `qwen3_5_moe_text` está incluida en `MODELS_WITH_INCORRECT_HUB_TOKENIZER_CLASS`. Al cargar el tokenizador directamente desde un repositorio de modelo con `AutoTokenizer.from_pretrained(...)`, la librería sobrescribe `tokenizer_config.json` y fuerza `Qwen3_5Tokenizer`, sustituyendo el pre-tokenizador de superpalabras de SW64K por la expresión regular de palabra única de Qwen3.5, lo que degrada silenciosamente la perplejidad y las métricas posteriores.

Al tratarse de un repositorio que solo contiene ficheros de tokenizador y carece de `config.json`, `AutoTokenizer.from_pretrained("alea-institute/alea-sw64k-tokenizer")` resuelve limpiamente a `TokenizersBackend` con paridad bit a bit respecto a `tokenizers.Tokenizer`, sin necesidad de `trust_remote_code=True`. Es relevante para cualquiera que despliegue o evalúe modelos de la familia ALEA Foundations v2 con vLLM, SGLang o `lm-eval`, ya que permite fijar el tokenizador correcto de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE de superpalabras (multi-word superword), no es un modelo de lenguaje |
| Parametros totales | no disponible (no aplica: es un tokenizador) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica al tokenizador) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | en |
| Licencia | cc-by-4.0 |
| Formato de pesos | Ficheros de tokenizador (`tokenizer.json`, `tokenizer_config.json`); no hay pesos en safetensors ni GGUF |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Tamano de vocabulario | 65.536 tokens |
| Libreria | transformers |
| Tags | transformers, tokenizer, superword, bpe, sw64k, alea, en, endpoints_compatible |
| Descargas | 0 |
| Likes | 0 |
| Pipeline | no disponible |
| Fecha de creacion | 2026-12-31 |
| Fecha de actualizacion | 2026-12-31 |
| SHA-256 de `tokenizer.json` | `7f0054fd7d07a9c3bbd061f4a5891d046db17b77825d3d281bd581c7f37a26fe` |
| SHA-256 de `tokenizer_config.json` | `897d9187889f063b208a7d500667b125ea35f078c964ffc4c1c3e1d0a5fd2d92` |

Tokens de control documentados:

| ID | Token |
|---|---|
| 0 | `<|start|>` |
| 1 | `<|end|>` |
| 2 | `<|pad|>` |
| 7 | `<|eot|>` |
| 8 | `<|system|>` |
| 9 | `<|user|>` |
| 10 | `<|assistant|>` |
| 24 | `<|think|>` |
| 25 | `<|/think|>` |

## Arquitectura y entrenamiento

El componente es un tokenizador BPE (Byte Pair Encoding) con un esquema de pre-tokenización de "superpalabras" (multi-word superword), que agrupa varias palabras en una unidad de pre-tokenización en lugar de segmentar por palabra individual como hace la expresión regular de Qwen3.5. El vocabulario resultante tiene exactamente 65.536 entradas, con tokens de control reservados para roles de chat (`<|system|>`, `<|user|>`, `<|assistant|>`) y para el modo de razonamiento (etiquetas think: `<|think|>` y `<|/think|>`).

El tokenizador está asociado a la familia de modelos ALEA Foundations v2, en concreto al modelo `alea-institute/alea-qwen35-1.5b-foundations-v2-125b`, cuya arquitectura base es `qwen3_5_moe_text`. No se dispone de información sobre el corpus de entrenamiento del tokenizador, el número de tokens utilizados para construirlo, la composición del dataset ni si hubo etapas de ajuste (RLHF, DPO) en los modelos asociados. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal en este repositorio.

La innovación técnica destacable de este repositorio es de ingeniería de compatibilidad: al no incluir `config.json`, evita el override de `transformers >= 5.x` sobre `MODELS_WITH_INCORRECT_HUB_TOKENIZER_CLASS` y garantiza que el pre-tokenizador de superpalabras se aplique correctamente. El autor documenta además aserciones de paridad bit a bit para validar la carga: `len(tok) == 65536`, `tok.encode("\n", add_special_tokens=False) == [424]`, `tok.encode("\n\n", add_special_tokens=False) == [1429]` y `tok.encode(" 2", add_special_tokens=False) == [572]`.

## Capacidades

- Tokenización y detokenización BPE con vocabulario de 65.536 tokens y pre-tokenizador de superpalabras multi-word.
- Compatibilidad con `AutoTokenizer.from_pretrained` en `transformers` 4.x y 5.x, resolviendo a `TokenizersBackend` sin `trust_remote_code`.
- Paridad bit a bit con `tokenizers.Tokenizer` y con `PreTrainedTokenizerFast.from_pretrained` cargado directamente desde el repositorio del modelo SW64K.
- Tokens de control para plantillas de chat con roles system, user y assistant.
- Tokens de control para modo de razonamiento (etiquetas think: `<|think|>` y `<|/think|>`).
- Uso como `--tokenizer` explícito en servidores de inferencia (vLLM, SGLang) y en harness de evaluación (`lm-eval`).
- Soporte de idioma inglés únicamente, según el campo `language: en` de la model card.
- No incluye capacidades de generación, visión, audio, tool calling ni agentes: es exclusivamente un tokenizador.

## Casos de uso

- Despliegue de modelos ALEA Foundations v2 en vLLM: pasar `--tokenizer alea-institute/alea-sw64k-tokenizer` al servir `alea-institute/alea-qwen35-1.5b-foundations-v2-125b` evita que `transformers` 5.x sustituya el pre-tokenizador de superpalabras por el regex de Qwen3.5 y mantiene la perplejidad esperada.
- Evaluación con `lm-eval` y otros harness: fijar este repositorio como tokenizador de referencia garantiza que las métricas de los benchmarks se calculan con la segmentación correcta, sin degradación silenciosa de resultados.
- Integración en pipelines de `transformers` 4.x y 5.x: `AutoTokenizer.from_pretrained("alea-institute/alea-sw64k-tokenizer")` resuelve a `TokenizersBackend` sin `trust_remote_code`, lo que simplifica entornos con restricciones de código remoto.
- Validación de paridad en CI: las aserciones documentadas (`len(tok) == 65536`, codificación de `"\n"`, `"\n\n"` y `" 2"`) permiten comprobar en integración continua que una actualización de `transformers` no ha alterado la tokenización.
- Auditoría de reproducibilidad: los SHA-256 publicados de `tokenizer.json` y `tokenizer_config.json` permiten verificar que el tokenizador desplegado coincide exactamente con el publicado por el autor.
- Investigación sobre tokenización multi-word: el repositorio sirve como referencia aislada para estudiar el efecto del pre-tokenizador de superpalabras frente a la segmentación por palabra única en modelos de la familia Qwen3.5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un tokenizador, no requiere GPU y su huella en memoria es mínima (ficheros `tokenizer.json` y `tokenizer_config.json`).
- GPU recomendadas: no aplica; el componente funciona en CPU.
- Cabe en cualquier equipo, incluidos portátiles sin GPU dedicada.
- Opciones de despliegue: `transformers` (4.x y 5.x) mediante `AutoTokenizer` o `PreTrainedTokenizerFast`; vLLM y SGLang pasando el repositorio con `--tokenizer`; `lm-eval` como tokenizador de referencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre tokenizadores comparables en la informacion proporcionada. La comparativa se limita a la alternativa de usar el tokenizador por defecto de `transformers` 5.x para `qwen3_5_moe_text`, que fuerza `Qwen3_5Tokenizer` y sustituye el pre-tokenizador de superpalabras por un regex de palabra única.

| Aspecto | alea-sw64k-tokenizer | Tokenizador por defecto de Qwen3.5 en transformers 5.x |
|---|---|---|
| Vocabulario | 65.536 tokens | no disponible |
| Pre-tokenizador | Superpalabras multi-word (SW64K) | Regex de palabra única de Qwen3.5 |
| Resolución con `AutoTokenizer` | `TokenizersBackend`, paridad bit a bit | `Qwen3_5Tokenizer` forzado por `MODELS_WITH_INCORRECT_HUB_TOKENIZER_CLASS` |
| Efecto en métricas | Preserva perplejidad y scores downstream | Degrada silenciosamente perplejidad y scores downstream |
| Licencia | cc-by-4.0 | no disponible |
| Requiere `trust_remote_code` | No | No |

## Limitaciones y advertencias

- Solo soporta inglés (`language: en`); no hay evidencia de cobertura multilingüe.
- No es un modelo de lenguaje: no genera texto, no razona y no ejecuta tool calling; su uso está limitado a tokenizar y detokenizar.
- Riesgo de regresión silenciosa si se carga el tokenizador desde el repositorio del modelo en `transformers >= 5.x` en lugar de usar este repositorio independiente; la degradación de perplejidad no produce errores visibles.
- Los SHA-256 publicados deben verificarse tras cualquier actualización del repositorio para garantizar reproducibilidad.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se documenta el corpus de entrenamiento del tokenizador ni posibles sesgos derivados de él.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario cumplir los términos de atribución de Creative Commons.
- No hay información sobre compatibilidad con cuantizaciones ni formatos GGUF, ya que no contiene pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alea-institute/alea-sw64k-tokenizer
- Modelo asociado citado en la model card: `alea-institute/alea-qwen35-1.5b-foundations-v2-125b` (no se proporciona URL directa en la informacion disponible)
- Resultados de busqueda web no relacionados con el modelo (descartados por no corresponder a alea-institute): https://www.aleaoffice.com/fr/, https://www.mathalea.fr/alea/, https://aleaonline.com/
