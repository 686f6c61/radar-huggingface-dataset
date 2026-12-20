# firelzrd/Nanbeige4.3-3B-HIA-GGUF

## Resumen

Nanbeige4.3-3B-HIA-GGUF es una cuantización en formato GGUF del modelo Nanbeige4.3-3B, publicada por el usuario firelzrd, preparada para funcionar con HIA (Hierarchical Indexed Attention), un mecanismo de atención dispersa (*sparse attention*) sin entrenamiento que acelera la generación de contexto largo en llama.cpp sobre CUDA. El modelo base pertenece a Nanbeige y los pesos de esta publicación no están modificados: la innovación reside en el motor de inferencia, no en los parámetros.

La ficha es relevante para desarrolladores que necesiten ejecutar un modelo de algo más de 4.000 millones de parámetros con ventanas de contexto de hasta 262.144 tokens en GPUs de consumo o de gama profesional, manteniendo un rendimiento notable en tokens por segundo. El repositorio ocupa 4,4 GB y se distribuye bajo licencia Apache 2.0, con soporte declarado para inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B; la atención dispersa HIA se implementa en el motor llama.cpp, no en los pesos) |
| Parámetros totales | 4.169.800.704 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens según el ejemplo de ejecución (`-c 262144`); resultados medidos a 65k y 131k |
| Tipos de cuantización | Q8_0 (archivo `Nanbeige4.3-3B-Q8_0.gguf`); caché KV en q8_0 o f16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer de 4.169.800.704 parámetros. Esta publicación no reentrena ni modifica los pesos: `Nanbeige4.3-3B-Q8_0.gguf` es una copia exacta de la revisión `fe50591` del repositorio oficial `Nanbeige/Nanbeige4.3-3B-GGUF`, por lo que la cuantización y el entrenamiento original corresponden a los autores de Nanbeige.

La innovación técnica es HIA (Hierarchical Indexed Attention), una atención dispersa que no requiere entrenamiento y que se integra en el motor llama.cpp para acelerar la generación en contexto largo sobre CUDA. Se controla mediante variables de entorno (`HIATTN`, `HIATTN_PP`, `HIATTN_REST`, `HIATTN_PLANES`, `HIATTN_READ`, `HIATTN_ALIKE`, `HIATTN_SUBS`) y requiere `-np 1` (una sola secuencia en la caché). En un llama.cpp sin HIA, el modelo funciona con atención completa convencional. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Procesamiento de contexto largo (hasta 262.144 tokens en la configuración de ejemplo), con aceleración mediante atención dispersa HIA.
- Ejecución en llama.cpp con soporte CUDA y caché KV cuantizada (q8_0 o f16).
- Compatibilidad con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- Modo conversacional (etiqueta `conversational`).
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Análisis de documentos extensos: el modelo puede procesar entradas de hasta 262.144 tokens, lo que permite resumir o responder preguntas sobre libros, informes o bases de código completas sin fragmentación.
- Asistentes conversacionales de contexto largo: con `-np 1` y HIA activado, se puede mantener una conversación con historial muy extenso en una sola GPU, reduciendo el coste frente a atención completa.
- Procesamiento de corpus en chino e inglés: el soporte bilingüe lo hace adecuado para tareas de traducción, resumen o extracción de información en ambos idiomas.
- Despliegue en hardware de consumo: al ser un modelo de ~4,2B parámetros en Q8_0 (4,4 GB de repositorio), cabe en GPUs de consumo como la RTX 3090, permitiendo inferencia local sin infraestructura de centro de datos.
- Evaluación de técnicas de atención dispersa: investigadores pueden comparar el rendimiento de HIA frente a atención completa usando los mismos pesos y el mismo motor.
- Servidores de inferencia con llama-server: la configuración documentada (`llama-server -m ... -c 262144 -fa on -ctk q8_0 -ctv q8_0 -np 1`) permite exponer el modelo como servicio HTTP compatible con endpoints.
- Prototipado de aplicaciones de contexto largo en entornos con presupuesto limitado: la combinación de cuantización Q8_0 y HIA reduce los requisitos de VRAM y mejora el throughput a 131k tokens.

## Benchmarks y rendimiento

Resultados de generación en tokens por segundo medidos en RTX 3090 (una medición por configuración), con `HIATTN_ALIKE=6 HIATTN_SUBS=32`:

| Configuración | Códigos ocultos a 256k | 65k (tok/s) | 131k (tok/s) |
|---|---|---|---|
| `HIATTN_READ=256` | 159/160 | 49,2 | 46,1 |
| `HIATTN_READ=64` | 159/160 | 50,4 | 47,5 |
| `HIATTN_READ=128` | 159/160 | 50,0 | 46,7 |
| `HIATTN_READ=512` | 159/160 | 47,7 | 44,3 |
| `HIATTN_READ=1216` | 159/160 | 43,1 | 40,6 |
| `HIATTN_READ_GROUPS=6144,1216,512,512` | 159/160 | 38,8 | 37,0 |
| Atención completa, f16, 2 GPUs | No medido | 37,2 | 24,9 |
| Atención completa, q8_0, 2 GPUs | 160/160 | 22,7 | 12,7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 4,4 GB en Q8_0; la VRAM real depende de la longitud de contexto y del tipo de caché KV (q8_0 o f16). A 262k tokens la caché KV es el factor dominante.
- GPU recomendadas: RTX 3090 (mediciones oficiales con HIA en una GPU y atención completa en dos GPUs). No se documentan mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en RTX 3090 con HIA activado; no se especifican otros modelos de consumo.
- Opciones de despliegue: llama.cpp con el fork `hiattn` (compilación propia), `llama-server`; en un llama.cpp estándar funciona con atención completa.
- Latencia y throughput: 49,2 tok/s a 65k y 46,1 tok/s a 131k con `HIATTN_READ=256`; hasta 50,4 tok/s a 65k y 47,5 tok/s a 131k con `HIATTN_READ=64`. La atención completa en dos GPUs rinde 37,2 tok/s a 65k y 24,9 tok/s a 131k (f16), o 22,7 y 12,7 tok/s (q8_0).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nanbeige4.3-3B-HIA-GGUF | 4.169.800.704 | Hasta 262.144 tokens (configuración de ejemplo) | Apache 2.0 | Cuantización GGUF con soporte HIA en llama.cpp |
| Nanbeige4.3-3B (original) | 4.169.800.704 | No disponible en la información | Apache 2.0 | Modelo base sin cuantizar |
| Nanbeige4.3-3B-GGUF (oficial) | 4.169.800.704 | No disponible en la información | Apache 2.0 | Cuantización oficial; sin aceleración HIA |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no se documenta; como modelo generativo de ~4,2B parámetros, debe validarse en producción.
- Limitaciones de idioma: solo inglés y chino declarados; el rendimiento en castellano no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de licencia.
- HIA requiere `-np 1` (una sola secuencia en la caché); no es compatible con procesamiento por lotes de varias secuencias.
- HIA solo acelera en llama.cpp con CUDA; en otros backends o sin HIA se ejecuta con atención completa, con el coste de rendimiento asociado.
- Los resultados de rendimiento son mediciones únicas en RTX 3090; no hay datos de latencia en otras GPUs.
- La cuantización Q8_0 y la caché KV cuantizada pueden introducir degradación menor de calidad frente a f16, no cuantificada en la información disponible.
- El modelo base no está modificado; cualquier limitación del original se hereda.

## Enlaces

- Hugging Face: https://huggingface.co/firelzrd/Nanbeige4.3-3B-HIA-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GGUF oficial: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Código hiattn: https://github.com/firelzrd/hiattn
- Paper (inglés): https://github.com/firelzrd/hiattn/releases/download/v1.0/hia_en.pdf
- Paper (japonés): https://github.com/firelzrd/hiattn/releases/download/v1.0/hia_ja.pdf
- Documentación HIA: https://github.com/firelzrd/hiattn/blob/hia/docs/hiattn.md
