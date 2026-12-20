# firelzrd/Qwen2.5-14B-Instruct-1M-HIA-GGUF

## Resumen

Qwen2.5-14B-Instruct-1M-HIA-GGUF es una cuantización GGUF del modelo Qwen2.5-14B-Instruct-1M de Alibaba (Qwen), publicada por el desarrollador firelzrd, pensada para su uso con HIA (Hierarchical Indexed Attention), un mecanismo de atención dispersa *training-free* implementado en el motor llama.cpp sobre CUDA. Su objetivo es acelerar la generación en contextos largos (hasta 256.000 tokens en la configuración documentada) sin modificar los pesos del modelo.

El modelo base es un transformer denso de 14.770.033.664 parámetros con una ventana de contexto nativa de 1M de tokens, orientado a instrucciones y conversación. La cuantización publicada en este repositorio es IQ4_NL, importada sin cambios desde el repositorio de bartowski, e incluye una matriz de importancia (imatrix) para mejorar la calidad de la cuantización.

La relevancia de esta ficha es doble: por un lado, ofrece una vía práctica de ejecutar un modelo de 14B con contexto de cientos de miles de tokens en hardware de consumo (se reportan 28,7 tokens/s a 256k en una RTX 3090 con 23,6 GB de VRAM); por otro, advierte de que el beneficio de rendimiento proviene del motor (hiattn) y no del archivo de pesos, por lo que en un llama.cpp estándar el modelo funciona con atención completa y sin aceleración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), decodificación autorregresiva; inferencia con atención dispersa jerárquica HIA en el motor |
| Parametros totales | 14.770.033.664 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M de tokens en el modelo base; 262.144 tokens en el ejemplo de ejecución con HIA |
| Tipos de cuantizacion | IQ4_NL (GGUF); en el ejemplo de ejecución se usan cachés KV en q8_0 |
| Idiomas soportados | Inglés (etiqueta `en` en el repositorio); el modelo base Qwen2.5 soporta múltiples idiomas, aunque esta ficha no documenta la lista |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B-Instruct-1M es un transformer denso de 14,77 mil millones de parámetros ajustado para instrucciones y con extensión de contexto hasta 1M de tokens. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

La innovación de este repositorio no reside en los pesos, sino en el motor: HIA (Hierarchical Indexed Attention) es una atención dispersa jerárquica que no requiere entrenamiento y que se aplica en tiempo de inferencia dentro de un fork de llama.cpp. Los pesos son una copia exacta de la cuantización IQ4_NL de bartowski (revisión `f9f8282`), con imatrix. La configuración de HIA se controla mediante variables de entorno (`HIATTN`, `HIATTN_PP`, `HIATTN_REST`, `HIATTN_PLANES`, `HIATTN_READ_GROUPS`, `HIATTN_ALIKE`, `HIATTN_SUBS`) y requiere `-np 1` (un único texto en la caché). En un llama.cpp sin HIA, el modelo se ejecuta con atención completa estándar.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y respuesta en contextos muy largos, hasta 1M de tokens en el modelo base y 262.144 tokens en la configuración de ejemplo con HIA.
- Procesamiento de documentos extensos: la ventana de 1M permite ingerir libros, bases de código o expedientes completos sin troceado.
- Ejecución local en llama.cpp con soporte CUDA y aceleración opcional mediante atención dispersa HIA.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingües del modelo base Qwen2.5: no documentadas en esta ficha; el repositorio declara únicamente inglés.
- Tool calling / function calling, agentes y modo de razonamiento extendido: no documentados en la información disponible para esta cuantización.

## Casos de uso

- Análisis de documentos legales o contractuales: con 1M de tokens de contexto, el modelo puede ingerir un expediente completo y responder preguntas sobre cláusulas concretas sin recuperación externa; HIA reduce el coste de generación a partir de 131k tokens.
- Revisión de bases de código extensas: el contexto de 1M permite cargar repositorios medianos completos y localizar dependencias o inconsistencias entre ficheros.
- Resumen y extracción de información en corpus largos: informes anuales, transcripciones de reuniones o artículos de investigación que superan la ventana típica de 32k-128k.
- Asistente conversacional con memoria de sesión prolongada: la ventana de 262k tokens en la configuración HIA permite mantener historiales muy largos sin truncar.
- Despliegue local en estación de trabajo con GPU de consumo: con IQ4_NL y cachés KV en q8_0, el modelo cabe en una RTX 3090 a 256k tokens (23,6 GB de VRAM y ~12 GB de RAM según el autor).
- Evaluación de técnicas de atención dispersa: el repositorio sirve como banco de pruebas para medir el impacto de HIA frente a atención completa en tareas de recuperación de información en contexto largo (el autor reporta 118 de 120 códigos ocultos recuperados a 256k, igual que con atención completa).
- Procesamiento por lotes de textos largos en servidor: mediante `llama-server` con `-np 1` y HIA activado, para cargas donde la latencia de generación en contextos de 100k+ tokens es crítica.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad de generación (tokens/s) en RTX 3090, medidas una sola vez cada una. La atención completa se ejecuta en una GPU salvo que se indique lo contrario.

| Contexto | Atención completa, q8_0 | Atención completa, f16 | HIA (1 GPU, q8_0) |
|---|---|---|---|
| 65k | 25,7 (2 GPU) | 38,1 (2 GPU) | 34,6 |
| 131k | 14,5 (2 GPU) | 24,5 (2 GPU) | 33,0 |
| 256k | 7,0 (2 GPU) | No cabe | 28,7 |

A 256k tokens, HIA y atención completa encontraron 118 de 120 códigos ocultos. HIA utilizó 23,6 GB de VRAM y unos 12 GB de RAM en ese punto. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 23,6 GB a 256k tokens con IQ4_NL, cachés KV en q8_0 y HIA activado (dato del autor); el repositorio ocupa 8,5 GB en disco.
- GPU recomendadas: RTX 3090 (mediciones del autor); cualquier GPU con ≥24 GB de VRAM para el contexto máximo documentado; para contextos menores, GPU de 16-24 GB.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantización IQ4_NL; a 256k sin HIA no cabe en una sola GPU con caché f16.
- Opciones de despliegue: llama.cpp con el fork hiattn (obligatorio para la aceleración HIA); llama.cpp estándar, Ollama o vLLM pueden cargar el GGUF pero sin HIA, con atención completa.
- Latencia y throughput: 28,7 tokens/s a 256k, 33,0 tokens/s a 131k y 34,6 tokens/s a 65k con HIA en una RTX 3090; la atención completa cae a 7,0 tokens/s a 256k usando dos GPU.
- Restricción operativa: `-np 1` obligatorio con HIA (un solo texto en la caché).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-14B-Instruct-1M-HIA-GGUF (esta ficha) | 14,77B | 1M (262k en ejemplo HIA) | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-14B-Instruct-1M (base) | 14,77B | 1M | Apache 2.0 | Safetensors y GGUF (bartowski) |
| Qwen2.5-14B-Instruct (sin 1M) | 14,77B | 128k | Apache 2.0 | Safetensors y GGUF |
| Mistral Small 3 / 24B (referencia de tamaño similar) | ~24B | 32k-128k | Apache 2.0 | Safetensors y GGUF |

La ventaja diferencial de esta ficha frente al modelo base es el rendimiento en contextos largos con HIA (28,7 tokens/s a 256k frente a 7,0 tokens/s con atención completa en dos GPU). Frente a alternativas de contexto más corto, la ventana de 1M es el principal diferenciador. No hay datos de benchmarks de calidad comparativos en la información disponible.

## Limitaciones y advertencias

- La aceleración HIA solo está disponible en el fork hiattn de llama.cpp; en motores estándar el modelo se ejecuta con atención completa y sin las ventajas de velocidad documentadas.
- HIA requiere `-np 1`; no admite múltiples secuencias simultáneas en la caché.
- Las mediciones de rendimiento son de una sola ejecución en RTX 3090 y no constituyen una evaluación exhaustiva.
- El repositorio declara únicamente inglés; el soporte multilingüe del modelo base no está verificado en esta ficha.
- Riesgo de alucinación inherente a los modelos de 14B, especialmente en contextos muy largos donde la atención dispersa puede degradar la recuperación de información; el autor reporta 118/120 códigos recuperados a 256k, pero no hay evaluación de calidad general.
- Licencia Apache 2.0: permite uso comercial con atribución; los pesos provienen de bartowski/Qwen2.5-14B-Instruct-1M-GGUF y del modelo Qwen original, cuyos términos deben respetarse.
- Cuantización IQ4_NL: pérdida de calidad frente a f16 no cuantificada en la información disponible.
- El repositorio tiene 17 descargas y 0 likes en el momento de la consulta; es un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/firelzrd/Qwen2.5-14B-Instruct-1M-HIA-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Cuantización original (bartowski): https://huggingface.co/bartowski/Qwen2.5-14B-Instruct-1M-GGUF
- Código hiattn: https://github.com/firelzrd/hiattn
- Documentación HIA: https://github.com/firelzrd/hiattn/blob/hia/docs/hiattn.md
- Paper (inglés): https://github.com/firelzrd/hiattn/releases/download/v1.0/hia_en.pdf
- Paper (japonés): https://github.com/firelzrd/hiattn/releases/download/v1.0/hia_ja.pdf
