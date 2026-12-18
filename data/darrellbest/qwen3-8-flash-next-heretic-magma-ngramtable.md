# darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable

## Resumen

`darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable` es un repositorio de cuantizaciones GGUF y MLX de la tabla de búsqueda n-gram (PLE, *per-layer embedding*) del modelo Qwen3.8-Flash-Next, en su variante "abliterated" (decensurada) publicada por trohrbaugh mediante la herramienta Heretic. No es un modelo completo: contiene únicamente los pesos de la tabla n-gram de 320.001.536 filas x 160 dimensiones (51.200 millones de parámetros) en distintos niveles de cuantización, pensados para sustituir la tabla BF16 que ya viene incluida en los repositorios GGUF de la misma familia.

El interés de estos ficheros es puramente práctico: la tabla BF16 ocupa 102,4 GB y el repositorio completo asciende a 486,4 GB, de modo que las variantes Q8_0 (54,4 GB), Q5_0 (35,2 GB), Q4_0 (28,8 GB) e IQ4_NL (28,8 GB) permiten reducir el espacio en disco a costa de una degradación medible en la distribución de probabilidades. Según las mediciones del autor, incluso la tabla Q8_0 cambia el token top-1 en el 7 % de las posiciones, por lo que la recomendación explícita es usar BF16 desde una unidad NVMe rápida siempre que el almacenamiento lo permita.

El modelo subyacente es un Qwen3.8-Flash-Next de arquitectura MoE con tabla PLE, pero el repositorio no documenta su configuración completa (número de capas, expertos activos, contexto, etc.), y la información disponible se limita a los datos de la tabla n-gram y a la licencia Qwen Community License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.8-Flash-Next (MoE con tabla n-gram PLE); el repo solo contiene la tabla n-gram |
| Parametros totales | 51.200 millones en la tabla n-gram (320.001.536 filas x 160); total del modelo base no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (102,4 GB), Q8_0 (54,4 GB), Q5_0 (35,2 GB), Q4_0 (28,8 GB), IQ4_NL (28,8 GB); tambien ficheros `mlx-*/ngram_table.bin` |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (`license: other`, `license_name: qwen-community-1.0`) |
| Formato de pesos | GGUF (shard unico que se integra como shard "3 of 6") y `ngram_table.bin` para MLX |

## Arquitectura y entrenamiento

La tabla n-gram es una tabla de búsqueda de embeddings por capa (*per-layer embedding*, PLE) con 320.001.536 filas de 160 dimensiones, equivalente a 51.200 millones de parámetros. En inferencia funciona como una consulta indexada: solo se leen las filas correspondientes a los n-gramas activos en cada paso, por lo que la tabla puede permanecer en disco sin cargarse completa en memoria. Las filas miden 160 elementos, lo que restringe las cuantizaciones posibles a tipos de bloque de 32 (Q8_0, Q5_0, Q4_0, IQ4_NL), aplicadas fila a fila con el cuantizador de llama.cpp.

No se aplica imatrix a esta tabla: al ser una búsqueda de embeddings (las filas se recolectan, nunca se multiplican por activaciones), `llama-imatrix` no registra estadísticas para ella. Ni la imatrix recalculada del modelo heretic ni la del modelo base contienen una entrada `per_layer_token_embd`, por lo que pasar cualquiera de las dos al cuantizador produciría los mismos bytes; la recalculación de la imatrix afecta a los pesos del modelo, no a esta tabla.

La abliteración de Heretic (fork personalizado v1.3.0+custom de trohrbaugh) no modificó la tabla: los 128 shards comparados son idénticos byte a byte a la tabla original de Qwen3.8-Flash-Next, de modo que estos ficheros funcionan también con cualquier otro GGUF de Qwen3.8-Flash-Next con el mismo diseño de 6 shards. La tabla Q8_0 procede de Unsloth. No hay información sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.8-Flash-Next (capacidades concretas no documentadas en este repositorio).
- Orientación declarada a uso en programación y agentes: el autor indica que la calibración de las cuantizaciones se realizó "for coding and agent use".
- Sustitución de la tabla n-gram BF16 en modelos GGUF de 6 shards para reducir el espacio en disco.
- Compatibilidad con paquetes MLX mediante los ficheros `mlx-*/ngram_table.bin` (sustituyen el `ngram_table.bin` del paquete; `mlx-bf16` es el que viene de serie).
- No es un modelo autónomo: no genera texto por sí mismo, requiere un modelo Qwen3.8-Flash-Next completo que lo cargue.
- Soporte de tool calling, agentes multi-paso, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en disco limitado de un Qwen3.8-Flash-Next GGUF: sustituir la tabla BF16 (102,4 GB) por la Q8_0 (54,4 GB) o Q5_0 (35,2 GB) permite ejecutar el modelo en máquinas con menos almacenamiento, asumiendo una pérdida de calidad medible (top-1 idéntico al BF16 en el 92,7 % y 92,4 % de posiciones, respectivamente).
- Inferencia con tabla en disco: al ser una búsqueda que solo lee las filas de los n-gramas activos, la tabla puede residir en un NVMe y no ocupar VRAM, lo que libera memoria para los pesos del modelo y la caché KV.
- Sustitución en paquetes MLX en macOS: los ficheros `mlx-*/ngram_table.bin` reemplazan el `ngram_table.bin` de un paquete MLX existente para reducir su tamaño sin tocar el resto del modelo.
- Reutilización cruzada entre GGUF: como la tabla es byte-idéntica a la original de Qwen3.8-Flash-Next, estos shards sirven para cualquier GGUF de esa familia con diseño de 6 shards, lo que facilita estandarizar una única tabla cuantizada en un catálogo interno de modelos.
- Evaluación de impacto de cuantización en tablas PLE: los datos de KLD (mediana 0,0023 en Q8_0; 0,0030 en Q4_0) y de coincidencia top-1 permiten a un equipo decidir el compromiso calidad/disco antes de desplegar.
- Entornos de investigación sobre modelos abliterated: el repositorio acompaña a la variante heretic de trohrbaugh, útil para estudiar el efecto de la abliteración con tablas n-gram cuantizadas en lugar de BF16.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas de fidelidad de cada tabla cuantizada frente a la tabla BF16, evaluadas con el mismo modelo (el quant Q5) sobre un conjunto held-out de código y agentes de 43 fragmentos de 4.096 tokens, de modo que el efecto medido es exclusivamente el de la tabla:

| Tabla | GB | KLD mediana vs BF16 | KLD media | KLD p99 | Top-1 igual que BF16 | Nota |
|---|---|---|---|---|---|---|
| BF16 | 102,4 | 0,0000 | 0,000 | 0,00 | 100,0 % | sin pérdida, recomendada (incluida en cada modelo); leer desde NVMe |
| Q8_0 | 54,4 | 0,0023 | 0,089 | 1,59 | 92,7 % | tabla Q8_0 original de Unsloth |
| Q5_0 | 35,2 | 0,0027 | 0,100 | 1,84 | 92,4 % | |
| Q4_0 | 28,8 | 0,0030 | 0,111 | 2,03 | 92,0 % | |
| IQ4_NL | 28,8 | 0,0029 | 0,113 | 2,06 | 92,0 % | |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: la tabla puede permanecer en disco porque solo se leen las filas de los n-gramas activos; la VRAM necesaria corresponde a los pesos del modelo base y la caché KV, no a la tabla.
- Almacenamiento: 102,4 GB para BF16, 54,4 GB para Q8_0, 35,2 GB para Q5_0 y 28,8 GB para Q4_0/IQ4_NL; el repositorio completo ocupa 486,4 GB.
- Unidad recomendada: NVMe rápido para la tabla BF16; el autor recomienda explícitamente BF16 desde NVMe salvo que el espacio en disco lo impida.
- GPU recomendadas: no disponible (depende del modelo base, no documentado en este repositorio).
- ¿Cabe en GPU de consumo? No disponible; la tabla en sí no necesita cargarse en GPU.
- Opciones de despliegue: llama.cpp (formato GGUF, el shard se nombra como shard 3 del conjunto de 6) y MLX (ficheros `ngram_table.bin`). vLLM, Ollama o TGI no están mencionados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros de la tabla | Tamaño en disco | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tabla BF16 (incluida en cada modelo) | 51.200 M | 102,4 GB | Referencia (100 % top-1) | Qwen Community License 1.0 | Incluida en los repositorios GGUF de la familia |
| Este repo, Q8_0 | 51.200 M | 54,4 GB | KLD mediana 0,0023; 92,7 % top-1 | Qwen Community License 1.0 | Hugging Face (darrellbest) |
| Este repo, Q5_0 | 51.200 M | 35,2 GB | KLD mediana 0,0027; 92,4 % top-1 | Qwen Community License 1.0 | Hugging Face (darrellbest) |
| Este repo, Q4_0 / IQ4_NL | 51.200 M | 28,8 GB | KLD mediana 0,0030 / 0,0029; 92,0 % top-1 | Qwen Community License 1.0 | Hugging Face (darrellbest) |

No se dispone de información sobre otras cuantizaciones de la misma tabla fuera de las listadas (Q8_0 de Unsloth es la única referencia externa mencionada).

## Limitaciones y advertencias

- El repositorio no contiene un modelo utilizable por sí solo: solo la tabla n-gram; requiere un Qwen3.8-Flash-Next completo en diseño de 6 shards.
- La cuantización de la tabla degrada la calidad: incluso Q8_0 cambia el token top-1 en el 7 % de posiciones y las tablas de 4 bits en el 8 %; el autor recomienda BF16 salvo restricción de disco.
- El modelo base está abliterated (decensurado con Heretic): según el propio aviso, los modelos abliterated cumplen solicitudes dañinas con mucha más frecuencia que el original, y la responsabilidad de uso recae en el usuario.
- Cuantización comunitaria no oficial: no está afiliada ni respaldada por Qwen/Alibaba ni por los autores de Heretic.
- Licencia Qwen Community License 1.0: hay que conservar el aviso; un producto con más de 100 M de usuarios activos mensuales o 20 M USD de ingresos mensuales debe mostrar el nombre del modelo; un negocio de Model-as-a-Service o AI Work Assistant necesita una licencia separada de Qwen antes del uso comercial. El resumen no es asesoramiento legal; prevalece el texto de `LICENSE`.
- No se aplica imatrix a la tabla; no debe esperarse mejora de calidad por esa vía.
- No hay datos de idiomas soportados, contexto, benchmarks de tareas ni requisitos de GPU en la información disponible.
- Repositorio con 0 descargas y 2 likes en el momento de la consulta: ecosistema muy reducido, sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable
- Modelo base (abliterated): https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio GGUF asociado: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-GGUF
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
