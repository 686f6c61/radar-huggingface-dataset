# haribomalibu/kotokenlab-tokenizers

## Resumen

KoTokenLab tokenizers es una colección de 11 variantes del tokenizador de Qwen2.5, publicada por el usuario haribomalibu como artefacto derivado del proyecto de investigación KoTokenLab. No es un modelo de lenguaje en sentido estricto: es un conjunto de tokenizadores modificados mediante cirugía de vocabulario (vocabulary surgery) sobre el tokenizador original de Qwen/Qwen2.5-0.5B. El objetivo es adaptar la tokenización al coreano, reduciendo el número de tokens necesarios para representar texto en ese idioma.

La colección se organiza en dos familias de experimentos. La familia T2a elimina N tokens poco usados del vocabulario original, mientras que la familia T2b reemplaza esos mismos N huecos con merges de coreano minados del corpus, manteniendo el tamaño del vocabulario constante. Cada variante se publica en una subcarpeta independiente con los ficheros `tokenizer.json`, `tokenizer_config.json` e `id_map.json`, este último con la correspondencia entre los identificadores originales de Qwen y los nuevos.

El resultado principal declarado es que la variante `kot2b_v2_n30000` reduce los tokens coreanos aproximadamente un 30% (tok/char −30,2%) respecto a Qwen, mantiene el rendimiento en inglés y reduce un 0,8% en código. Sin embargo, el propio autor advierte que, pese a la compresión, el BPB en coreano empeoró frente al vocabulario original tras el entrenamiento continuado, por lo que el artefacto tiene valor principalmente como material de investigación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador derivado de Qwen2.5 (no es un modelo de lenguaje) |
| Parametros totales | No aplica (artefacto de tokenización); modelo base asociado: Qwen2.5-0.5B |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo base Qwen2.5-0.5B) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json`, `tokenizer_config.json`, `id_map.json` (no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

El artefacto no entrena un transformer, sino que modifica el vocabulario del tokenizador de Qwen2.5. La variante T2a (subcarpetas `kot2a_v1_n10000`, `n20000`, `n30000`, `n50000`) elimina N tokens raramente utilizados del vocabulario original. La variante T2b (subcarpetas `kot2b_v2_n10000`, `n20000`, `n30000`) sustituye esos mismos N huecos por merges de coreano minados del corpus, preservando el tamaño total del vocabulario. Existe además una versión T2b v1 (`kot2b_v1_*`) que el autor marca explícitamente como no utilizable, porque el minado de donantes no verificaba los límites del pretokenizador y muchos slots quedaron sin activar; se conserva solo como registro histórico.

La variante principal es `kot2b_v2_n30000`, que es la que emplearon los checkpoints experimentales. El proyecto incluye un `MANIFEST.tsv` con hashes sha256 por fichero y la comparación con el registro de experimentos (`experiments/artifacts.tsv`), distinguiendo entre carpetas verificadas (`match`) y carpetas de barrido de N no registradas (`unregistered`). El código y el informe están en el repositorio GitHub jinsan02/kotokenlab, bajo la etiqueta `p3-closed`.

## Capacidades

- Tokenización de texto en coreano e inglés con un vocabulario adaptado al coreano.
- Reducción de la longitud de secuencia en coreano: aproximadamente un 30% menos de tokens por carácter (tok/char −30,2%) con `kot2b_v2_n30000`.
- Mantenimiento del rendimiento en inglés y reducción marginal del 0,8% en código respecto al tokenizador original.
- Correspondencia de identificadores entre el vocabulario original de Qwen y el nuevo mediante `id_map.json`, lo que facilita el remapeo de embeddings.
- No incluye generación de texto, razonamiento, tool calling ni capacidades de agente por sí mismo: esas capacidades dependen del modelo base o de los checkpoints entrenados con este tokenizador.
- No soporta visión ni audio.

## Casos de uso

- Investigación en tokenización multilingüe: permite reproducir y comparar las estrategias T2a y T2b sobre un vocabulario conocido (Qwen2.5) para estudiar el efecto de la cirugía de vocabulario en la eficiencia de tokenización.
- Evaluación de la relación entre compresión y calidad: sirve para medir empíricamente si reducir tokens por carácter en coreano mejora o empeora el BPB tras entrenamiento continuado, un resultado que el autor documenta como negativo.
- Remapeo de embeddings en modelos Qwen2.5: el `id_map.json` permite reasignar las filas de la matriz de embeddings del modelo base a los nuevos identificadores antes de un fine-tuning.
- Experimentos de eficiencia en inferencia para coreano: una secuencia un 30% más corta reduce el coste de atención y el número de pasos de decodificación en modelos que usen este tokenizador.
- Base para barridos de N: las subcarpetas con N = 10.000, 20.000, 30.000 y 50.000 permiten estudiar la curva de compromiso entre agresividad de la cirugía y degradación del modelo.
- Auditoría de artefactos de investigación: el `MANIFEST.tsv` con hashes sha256 permite verificar la integridad y trazabilidad de cada variante frente al registro de experimentos.

## Benchmarks y rendimiento

| Metrica | Resultado declarado |
|---|---|
| Tokens por carácter en coreano (kot2b_v2_n30000 vs Qwen) | −30,2% |
| Tokens por carácter en inglés | Sin cambios |
| Tokens por carácter en código | −0,8% |
| BPB en coreano tras entrenamiento continuado | Peor que el vocabulario original (sin cifra publicada en la información disponible) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el artefacto es un tokenizador y no un modelo evaluable.

## Requisitos de hardware

- El tokenizador en sí no requiere GPU: se carga con `transformers.AutoTokenizer` y ocupa aproximadamente 0,1 GB en disco.
- Para usar los checkpoints entrenados con este tokenizador (haribomalibu/kotokenlab-cpt, basados en Qwen2.5-0.5B), la inferencia cabe holgadamente en cualquier GPU de consumo con 4 GB o más de VRAM en FP16.
- GPU recomendadas para el modelo base de 0,5B: RTX 3060, RTX 4060, RTX 4090, A100 o H100; cualquiera con suficiente VRAM para un modelo de ese tamaño.
- Opciones de despliegue del modelo base: transformers, llama.cpp, Ollama, vLLM y TGI, siempre que se cargue el tokenizador correcto junto con los pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Artefacto | Base | Estrategia | Idiomas | Licencia |
|---|---|---|---|---|
| kot2b_v2_n30000 (este) | Qwen2.5 | Sustitución de N=30.000 slots por merges coreanos | ko, en | Apache-2.0 |
| kot2a_v1_n30000 (este) | Qwen2.5 | Eliminación de N=30.000 tokens | ko, en | Apache-2.0 |
| Tokenizador original Qwen2.5 | Qwen2.5 | Sin modificar | multilingüe | Apache-2.0 |

No se dispone en la información proporcionada de comparativas con otros tokenizadores adaptados al coreano (por ejemplo, variantes de Llama o de EXAONE); se indica como no disponible.

## Limitaciones y advertencias

- El propio autor reporta que, pese a la compresión del 30% en coreano, el BPB en coreano empeoró frente al vocabulario original tras el entrenamiento continuado: la compresión no se traduce en mejor calidad.
- Cambiar solo el tokenizador rompe la correspondencia con los embeddings del modelo: es obligatorio usar los checkpoints entrenados con el nuevo vocabulario o remapear los embeddings con `id_map.json`.
- La familia `kot2b_v1_*` está marcada explícitamente como no utilizable por un fallo en el minado de donantes; solo tiene valor de registro.
- El artefacto no es un modelo de lenguaje: no genera texto ni razona por sí mismo, y no debe evaluarse como tal.
- Cobertura limitada a coreano e inglés; no hay evidencia de comportamiento en otros idiomas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación externa de la comunidad.
- Licencia Apache-2.0 heredada del tokenizador base Qwen2.5-0.5B, lo que permite uso comercial del artefacto, pero no garantiza la calidad del modelo resultante.

## Enlaces

- Hugging Face: https://huggingface.co/haribomalibu/kotokenlab-tokenizers
- Checkpoints entrenados con el tokenizador: https://huggingface.co/haribomalibu/kotokenlab-cpt
- Repositorio de investigación (código e informe, etiqueta `p3-closed`): https://github.com/jinsan02/kotokenlab
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
