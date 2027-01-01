# jke-kang/showme-1.5b-v7-gguf

## Resumen

ShowMe-1.5B-v7 GGUF es la conversión a formato GGUF (cuantización Q8_0) del modelo ShowMe-1.5B-v7 de Null Labs, un modelo de 1.543.714.304 parámetros derivado de Qwen2.5-Coder-1.5B-Instruct y ajustado para proponer cálculos de hojas de cálculo como pequeños programas JSON. No genera fórmulas de Excel verificadas: su salida es una propuesta de programa que el usuario o una capa de software debe interpretar y validar.

La versión GGUF está empaquetada para ejecución en CPU mediante llama.cpp, con un archivo de 1.646.572.864 bytes y una ventana de contexto que el autor ejemplifica en 8192 tokens. El caso de uso diferencial es la reparación de cálculos: dado un borrador de fórmula y un cambio en una o pocas filas, el modelo indica si el resultado debería cambiar, sin que el usuario tenga que introducir el valor esperado.

Es relevante porque demuestra un enfoque de "programas JSON en lugar de fórmulas" para tareas de hoja de cálculo, ejecutable en hardware de consumo. El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha, y la model card incluye avisos explícitos sobre sus límites y sobre la naturaleza diagnóstica (no held-out) de sus métricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Coder-1.5B-Instruct; etiqueta qwen2) |
| Parametros totales | 1.543.714.304 (~1,5 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de la model card; no se especifica máximo oficial) |
| Tipos de cuantizacion | Q8_0 (única incluida en este repo) |
| Idiomas soportados | No disponible (la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base está en fp16 fusionado |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de ~1,5 B de parámetros heredado de Qwen2.5-Coder-1.5B-Instruct. Según la model card, Null Labs partió de los pesos fp16 fusionados del modelo ShowMe-1.5B-v7 (step 522, jobs 189/193) y los convirtió a GGUF Q8_0 con `convert_hf_to_gguf.py` de llama.cpp (commit `6a1e889f728c662bff50916d71152465b059c69f`, job 196). No hubo entrenamiento adicional durante la conversión: la cuantización es la única transformación aplicada respecto al modelo padre.

Los detalles de entrenamiento del modelo padre (datos sintéticos, composición del dataset, posible RLHF/DPO) se remiten a la model card de ShowMe-1.5B-v7, que no se incluye en la información proporcionada. La salida del modelo son programas JSON que expresan agregados, estadísticas agrupadas, filtros, aritmética y algunas búsquedas de valor único. El tokenizador del modelo padre, la cuantización Q8_0 y el runtime de llama.cpp influyen en las predicciones; el autor advierte explícitamente de no transferir afirmaciones de precisión entre backends.

## Capacidades

- Generación de programas JSON que representan cálculos de hoja de cálculo (agregados, estadísticas agrupadas, filtros, aritmética y búsquedas de valor único).
- Reparación de cálculos: dado un borrador de fórmula y un cambio en filas concretas, indica si el resultado debería cambiar (comprobación "Same"/"Different" simulada en los ejemplos del autor).
- Sugerencia de fórmulas alternativas cuando el borrador es incorrecto.
- Capacidad de abstenerse devolviendo un array vacío `[]` cuando no hay sugerencia (aunque el autor advierte de que también puede emitir sugerencias inapropiadas en lugar de abstenerse).
- Conversación de un solo turno por consulta y una sola tabla pequeña cada vez (limitación declarada).
- Soporte de tool calling / function calling: no disponible como capacidad documentada.
- Capacidades de agentes y razonamiento multi-paso: no disponible como capacidad documentada (el modelo está pensado para una consulta puntual).
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales: salida estructurada en JSON; sin modo de pensamiento, visión ni audio documentados.

## Casos de uso

- Reparación de fórmulas en hojas de cálculo: el modelo recibe el borrador de fórmula, un cambio en una o dos filas y la instrucción de si el resultado debe mantenerse o cambiar, y devuelve una propuesta de programa JSON. Es adecuado porque evita que el usuario tenga que calcular el valor esperado manualmente.
- Sugerencia de cálculos agregados sobre tablas pequeñas: por ejemplo, contar valores distintos de una columna o calcular medias agrupadas. El modelo expresa el cálculo como programa JSON que una capa de software puede interpretar y validar.
- Integración en un asistente de hoja de cálculo local (ShowMe Space / wheel de Python 0.5.0): el ejemplo `example.py` arranca un `llama-server` local en CPU y combina las propuestas del modelo con ediciones locales de fórmulas (`combine='union'`), descartando las propuestas que fallan la comprobación guardada.
- Validación de cambios por lotes en pipelines de datos: dado un cambio simulado en filas concretas, el modelo puede señalar si el resultado agregado debería cambiar, útil para detectar fórmulas que no responden a los datos de entrada.
- Despliegue en entornos con CPU únicamente: al ser GGUF Q8_0, puede servirse con llama.cpp en un equipo sin GPU (el autor midió 8,15 s de mediana por llamada en un AMD Ryzen 9 9900X con 4 hilos, incluyendo preprocesado del prompt, generación, parseo y filtrado, pero no el arranque).
- Experimentación con salida estructurada de bajo coste: el modelo es pequeño (~1,5 B), con licencia Apache 2.0 y ejecución en CPU, lo que permite iterar sobre el diseño de programas JSON sin depender de GPU ni de servicios externos.

## Benchmarks y rendimiento

La model card incluye un diagnóstico de desarrollo (job 196, ShowMe `b00c426`, script `scripts/eval_relation_repair_dev.py --gguf FILE --samples 2 --set A --neural-sources model`) que el autor califica explícitamente como **no held-out**. Se tomaron 50 fórmulas propuestas por el modelo en el split de entrenamiento WikiTableQuestions del grupo de desarrollo que coincidían con la respuesta original pero eran rechazadas por una comprobación Same/Different simulada; se respondieron hasta tres vistas más desde una intención sustituta (una fórmula que coincidía con la respuesta publicada) y se comparó la propuesta final contra esa intención en sondas finitas.

| Propuestas de reparación | Sondas coincidentes | En desacuerdo | Sin retorno |
|---|---:|---:|---:|
| Este GGUF | 29 | 6 | 15 |
| Ediciones locales | 28 | 22 | 0 |
| Ambas, local primero | 40 | 10 | 0 |

El autor advierte de que estos números no son tasas de éxito end-to-end, no son 50 preguntas independientes, el script de desarrollo usa primero las propuestas locales mientras que el ejemplo de Python usa primero el modelo, y la intención sustituta puede estar equivocada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño del archivo Q8_0: 1.646.572.864 bytes (~1,53 GiB); VRAM/RAM estimada para inferencia en Q8_0 en torno a ese tamaño más el overhead del runtime (no publicado).
- GPU recomendadas: no disponible en la información proporcionada; el ejemplo oficial usa `--n-gpu-layers 0`, es decir, ejecución completamente en CPU.
- Cabe en GPU de consumo con cuantizaciones iguales o menores; no obstante, no se han publicado pruebas con GPU concretas.
- Opciones de despliegue: `llama-server` de llama.cpp b13747 (ejemplo del autor: `llama-server -m showme-1.5b-v7-q8_0.gguf -c 8192 -np 1 -t 4 --n-gpu-layers 0 --host 127.0.0.1 --port 8788 --cors-origins localhost`); la librería declarada en el Hub es `llama.cpp`. No se documentan otros runtimes (vLLM, TGI, Ollama).
- Latencia: mediana de 8,15 s por llamada de modelo en Linux con AMD Ryzen 9 9900X, 4 hilos y llama.cpp b13747, sobre más de 50 llamadas (greedy + dos muestras; incluye preprocesado, generación, parseo y filtrado; no incluye arranque). El autor señala que la caché de prompt, el hardware y la longitud de salida afectan a los tiempos.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShowMe-1.5B-v7 GGUF (este modelo) | 1,543.714.304 | 8192 en el ejemplo | Diagnóstico dev no held-out: 29/50 matched, 6 disagreed, 15 sin retorno | Apache 2.0 | Hub, 0 descargas / 0 likes |
| ShowMe-1.5B-v7 (fp16, base) | ~1,5 B | No disponible | No disponible en la información proporcionada | Apache 2.0 | Hub |
| Qwen2.5-Coder-1.5B-Instruct | ~1,5 B | No disponible en la información proporcionada | No disponible en la información proporcionada | Apache 2.0 (heredada) | Hub (harness de referencia) |
| Ediciones locales de fórmulas (baseline de software) | N/A | N/A | Diagnóstico dev: 28/50 matched, 22 disagreed, 0 sin retorno | N/A | ShowMe Space |

La comparativa con modelos de terceros de la misma categoría no está disponible en la información proporcionada; los únicos puntos de comparación publicados son los de la propia model card.

## Limitaciones y advertencias

- Tablas pequeñas y de una sola tabla; una respuesta por vez. El modelo no gestiona múltiples tablas ni preguntas compuestas.
- El lenguaje de fórmulas cubre agregados, estadísticas agrupadas, filtros, aritmética y algunas búsquedas de valor único; algunas preguntas no se pueden expresar.
- Riesgo de alucinación: una sugerencia puede encajar en todas las comprobaciones dadas y aun así ser incorrecta sobre datos cambiados. El autor recomienda verificar el significado y probar casos adicionales antes de confiar en cualquier fórmula.
- Puede emitir JSON inválido, programas no soportados o sugerencias inapropiadas en lugar de abstenerse.
- Tokenizador, cuantización y runtime afectan las predicciones; no se deben transferir afirmaciones de precisión entre backends.
- La salida es una propuesta de programa JSON, no una fórmula de Excel verificada: la petición por sí sola no parsea, comprueba, ejecuta ni aclara las sugerencias.
- Sesgos conocidos: no se documentan en la información proporcionada.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingüe.
- Licencia Apache 2.0, uso comercial permitido; consultar LICENSE y NOTICE para atribución y modificaciones.
- El ejemplo local arranca un `llama-server` sin autenticación: el servidor recibe prompts y datos y puede registrarlos o cachearlos; usar solo archivos y máquinas de confianza de usuario único.
- Las métricas publicadas son de diagnóstico de desarrollo, no de un test held-out, y no deben interpretarse como tasas de éxito end-to-end ni como evidencia sobre respuestas humanas.
- En el caso de ejemplo, la búsqueda combinada (modelo + ediciones locales) devolvió una propuesta que daba cero en ambos ejemplos: pasaba la comprobación "Same" pero el recuento era incorrecto.
- El ejemplo de Python usa la API experimental de ShowMe (versión 0.5.0) y el navegador usa solo ediciones locales para la reparación, aunque el GGUF se utilice para sugerencias iniciales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jke-kang/showme-1.5b-v7-gguf
- Modelo base (ShowMe-1.5B-v7): https://huggingface.co/jke-kang/showme-1.5b-v7
- Modelo de referencia (Qwen2.5-Coder-1.5B-Instruct): https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- ShowMe Space: https://huggingface.co/spaces/jke-kang/showme
- Release de llama.cpp b13747: https://github.com/ggml-org/llama.cpp/releases/tag/b13747
