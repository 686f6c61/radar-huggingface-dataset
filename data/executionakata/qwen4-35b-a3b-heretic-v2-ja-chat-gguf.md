# executionakata/Qwen4-35B-A3B-Heretic-v2-ja-chat-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-v2-ja-chat-GGUF es una compilación de cuantizaciones GGUF publicada por el usuario executionakata sobre el modelo base OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF, que a su vez deriva del Qwen4-35B-A3B de Qwen. El objetivo declarado es ofrecer una variante sin censura orientada a chat y escritura creativa en japonés, con un ajuste específico para evitar la fuga de inglés, chino y otros idiomas en la prosa generada. La relevancia actual radica en que aplica una optimización de la capa de salida sin reentrenamiento, manteniendo intactas todas las capas del transformer.

El modelo conserva la arquitectura MoE del Qwen4-35B-A3B original (40 bloques `blk.0..39` y embeddings por capa PLE en el segundo shard), y el autor verifica que esas partes son idénticas bit a bit al modelo base. El único cambio es en `output.weight`, donde se aplican cero estricto y atenuación condicional sobre filas de vocabulario para bloquear rutas de escape hacia otros idiomas. Se distribuye en tres cuantizaciones dinámicas (UD-Q4_K_XL, UD-Q5_K_XL y UD-Q8_K_XL) con licencia Apache 2.0.

El proyecto se enmarca en un ecosistema más amplio del mismo autor (ja-kit, variante ja-coding) y está pensado para ejecutarse en llama.cpp, LM Studio, Ollama y Strata. Incluye requisitos de muestreo muy específicos (temperature 1.0, top_k 20) y una gestión de presupuesto de razonamiento para evitar que las etiquetas think se alarguen en exceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con embeddings por capa (PLE), 40 bloques `blk.0..39` |
| Parametros totales | 56.376.690.560 (dato de safetensors del modelo base) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (36,24 GB), UD-Q5_K_XL (43,20 GB), UD-Q8_K_XL (62,29 GB) |
| Idiomas soportados | ja (japonés), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards por cuantizacion) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) derivada de Qwen4-35B-A3B, con 40 bloques transformer y embeddings por capa (PLE) distribuidos en el segundo shard. La intervención de executionakata no modifica ninguna capa del transformer ni la PLE: el autor afirma que `blk.0..39` y `per_layer_token_embd.weight` son 100% idénticos bit a bit al modelo base. El único elemento alterado es `output.weight`, sobre el que se aplica una optimización condicional sin entrenamiento.

Esa optimización consiste en tres operaciones sobre las filas del vocabulario de salida: cero estricto en 53.492 filas (incluidas 252 de prefijos UTF-8 estáticos incompletos), atenuación condicional en 134.316 filas (inglés, rutas de escape simbólicas, acentos europeos, prefijos UTF-8 suaves y caracteres del grupo A chino) y mantenimiento bit a bit de 60.512 filas (japonés, abreviaturas cotidianas y tokens especiales). Se aplica mediante el kit v0.5.0 con el perfil `novel` y la sonda `probe_ja_v2_heretic.npz`, con CVEC desactivado. No hay fine-tuning sobre datasets de novela ni RLHF/DPO documentado en esta variante.

## Capacidades

- Generación de texto en japonés e inglés, orientada a chat y escritura creativa.
- Escritura de prosa larga en japonés con supresión de fugas a otros idiomas (inglés, chino, acentos europeos y rutas de escape simbólicas).
- Modo de razonamiento con etiquetas think, con presupuesto configurable (`reasoning_budget_tokens`).
- Conversación multi-turno y role-play.
- Generación de código y tareas de agente (el autor remite a una variante ja-coding separada para uso intensivo de programación).
- Soporte de tool calling y function calling heredado del modelo base (no detallado en la model card de esta variante).
- Capacidad de visión opcional mediante un `mmproj` obtenido del modelo base sin modificar.
- Protección de unidades y términos cotidianos japoneses (LINE, SNS, OK, 500kcal, 100cm, Wi-Fi, números romanos, resoluciones como 1920×1080, topónimos como Tōkyō).

## Casos de uso

- Escritura creativa y novela en japonés: el ajuste de `output.weight` reduce a cero las fugas de inglés y chino en prosa larga (medido en 107.964 tokens con 0/0 fugas), lo que lo hace adecuado para generar capítulos y relatos coherentes en japonés.
- Chat de rol y conversación multi-turno: mantiene el estilo y el idioma a lo largo de la conversación, con protección explícita de términos cotidianos y unidades en contextos realistas.
- Asistencia editorial en japonés: revisión y generación de borradores con control estricto del idioma de salida, útil cuando se necesita evitar mezclas léxicas no deseadas.
- Despliegue local en estaciones de trabajo: las cuantizaciones UD-Q4_K_XL (36,24 GB) y UD-Q5_K_XL (43,20 GB) permiten ejecución en llama.cpp, LM Studio u Ollama con GPU de gama alta.
- Prototipado de agentes conversacionales en japonés: combina el modo de razonamiento con etiquetas think y un presupuesto de tokens para tareas de varios pasos.
- Generación con restricciones de idioma en producción: la verificación de cero filas prohibidas en Top-64 (0/5.994) y la ausencia de U+FFFD permiten usar el modelo en pipelines donde la limpieza lingüística es un requisito.
- Experimentación con visión (opcional): cargando el `mmproj` del modelo base sin modificar, se pueden probar tareas multimodales sobre esta variante.

## Benchmarks y rendimiento

Resultados reportados por el autor, comparados con el modelo base Heretic-v2 sin el ajuste (misma configuración, CVEC desactivado):

| Metrica | v0.5.0 Track B | Base Heretic-v2 |
|---|---|---|
| `code` Top-1 / KL / PPL | 98,30% / 0,00246 / 1,973 | 1,980 (PPL) |
| `english` Top-1 / KL / PPL | 97,40% / 0,00180 / 5,482 | no disponible |
| `agent` Top-1 / KL | 99,30% / 0,00216 | no disponible |
| `ja_novel` PPL | 36,684 (-6,36%) | 39,177 |
| `ja_novel` inglés por 1k tokens (k=20) | 0,58 (-81,8%) | 3,18 |
| Top-64 palabras prohibidas | 0 / 5.994 | 1.361 |

Pruebas adicionales reportadas: en `llama-server` con CUDA 13 y `UD-Q4_K_XL`, carga en 6,5 s y 12,2–13,0 tok/s. En el anexo con PLE Q8_0, `ja_novel` PPL 36,754 (-6,27%), inglés por 1k de 0,38 (-85,4%) y 0/5.994 palabras prohibidas. En generación larga de 12.369 tokens de entrada con temperature 1.0 y presupuesto 4.096, se reportan 114,2 y 124,2 tok/s con cero fugas de idioma.

## Requisitos de hardware

- VRAM estimada: al menos 36,24 GB para UD-Q4_K_XL, 43,20 GB para UD-Q5_K_XL y 62,29 GB para UD-Q8_K_XL (tamaño de los dos shards).
- GPU recomendadas: A100 80 GB, H100, o configuraciones multi-GPU con 48 GB o más para las cuantizaciones mayores.
- En GPU de consumo: UD-Q4_K_XL (36,24 GB) no cabe en una RTX 4090 de 24 GB sin offloading a CPU o reparto entre varias GPU; requiere al menos 48 GB efectivos.
- Opciones de despliegue: llama.cpp (verificado con `llama-server` CUDA 13, versión 2.86.1), LM Studio, Ollama y Strata.
- Rendimiento observado: 12,2–13,0 tok/s en la prueba de humo con UD-Q4_K_XL y 114,2–124,2 tok/s en generación larga con la configuración del anexo; la latencia exacta depende del hardware, no disponible de forma general.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-v2-ja-chat (este) | 56,38 B totales | no disponible | Apache 2.0 | GGUF, ajuste de salida para japonés sin fugas |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2 | 56,38 B totales | no disponible | Apache 2.0 | Modelo base sin ajuste japonés; referencia de los benchmarks |
| executionakata/Qwen4-35B-A3B-ja-coding | no disponible | no disponible | Apache 2.0 | Variante del mismo autor orientada a código y uso general |
| Qwen/Qwen4-35B-A3B | 56,38 B totales | no disponible | Apache 2.0 | Modelo original de Qwen, presumiblemente con censura |

## Limitaciones y advertencias

- El ajuste está optimizado para japonés e inglés; otros idiomas no están soportados y pueden degradarse.
- El modelo base es una variante sin censura (uncensored): puede generar contenido sensible y requiere moderación en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de veracidad.
- El modo de razonamiento con etiquetas think puede alargarse en exceso en textos largos o tareas con restricciones estrictas de longitud; se recomienda fijar `reasoning_budget_tokens` (1536–2048 en textos cortos, 4096 en largos).
- Requiere parámetros de muestreo concretos (temperature 1.0, top_p 0.95, top_k 20 o min_p ≥ 0.01); bajar la temperatura a 0.6 en contextos de más de 12K puede provocar bucles de repetición simbólica.
- Las cuantizaciones UD-Q5_K_XL y UD-Q8_K_XL solo han pasado verificación de diferencias (248.320 filas, 0 errores), no benchmarks de generación en GPU real.
- El tamaño mínimo de 36,24 GB limita el despliegue a hardware de gama alta; no cabe en GPU de consumo de 24 GB sin offloading.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza sin censura traslada al operador la responsabilidad sobre el contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/executionakata/Qwen4-35B-A3B-Heretic-v2-ja-chat-GGUF
- Modelo base (sin censura): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante de código: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-coding-GGUF
- Kit de herramientas: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-kit
- Repositorio del kit en GitHub: https://github.com/executionakata/Qwen4-35B-A3B-ja-kit
