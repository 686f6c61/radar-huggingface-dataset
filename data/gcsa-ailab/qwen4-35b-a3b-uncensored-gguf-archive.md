# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-Archive es una colección de pesos cuantizados en formato GGUF del modelo Qwen4-35B-A3B-Uncensored, un derivado de Qwen/Qwen4-35B-A3B-FP8 con el comportamiento de rechazo (refusals) modificado. Lo publica GCSA-AiLab y se distribuye bajo licencia Apache 2.0. El modelo es un mixto de expertos (MoE) de 40 capas con un backbone de lenguaje de 35B parámetros que activa aproximadamente 3B parámetros por token, al que se añaden componentes separados de 20B parámetros para embeddings de n-gramas y 2B para predicción multi-token (MTP).

El modelo es multimodal: acepta texto, imágenes y vídeo como entrada y produce texto o código. Su ventana de contexto nativa es de 1.048.576 tokens, lo que lo sitúa en la categoría de modelos de contexto extremadamente largo. La arquitectura alterna atención lineal y atención dispersa (sparse attention) para reducir la memoria de caché necesaria en secuencias largas.

El repositorio es un archivo de colección que agrupa tres precisiones (Q4_K_M, Q6_K y Q8_0), cada una con 21 particiones de pesos más un proyector de visión compartido en Q8_0. El tamaño total del repositorio es de 99,8 GB, aunque cada precisión se descarga por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixto de expertos (MoE), 40 capas, con atención lineal y dispersa alternada |
| Parametros totales | 55.518.065.792 (según metadatos del Hub); 35B en el backbone de lenguaje + 20B en embeddings de n-gramas + 2B en MTP |
| Parametros activos | Aproximadamente 3B por token (denominación A3B) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF); proyector de visión en Q8_0 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (21 particiones por precisión) y mmproj para visión |

## Arquitectura y entrenamiento

El modelo es un mixto de expertos de 40 capas con un backbone de lenguaje de 35B parámetros que activa unos 3B parámetros por token. Se le añaden dos componentes separados: 20B parámetros en embeddings de n-gramas y 2B parámetros en predicción multi-token (MTP). La arquitectura alterna mecanismos de atención lineal y atención dispersa para reducir el coste de caché en secuencias largas, lo que permite sostener una ventana de contexto de 1.048.576 tokens de forma nativa.

El modelo base es Qwen/Qwen4-35B-A3B-FP8, y la variante "Uncensored" modifica el comportamiento de rechazo del modelo original. La model card indica que los resultados de evaluación proceden de la versión FP8 con el adaptador y los parámetros de escalado aplicados antes de la fusión, y advierte de que las variantes cuantizadas pueden diferir. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifican innovaciones adicionales más allá del esquema de atención híbrida y la predicción multi-token.

## Capacidades

- Generación de texto y código en inglés y chino.
- Comprensión de imágenes y vídeo (entrada multimodal) con salida en texto o código; requiere cargar el proyector de visión `mmproj` con un runtime compatible.
- Comparación de capturas de interfaz con código (por ejemplo, contrastar una captura de pantalla con CSS para diagnosticar un fallo de maquetación).
- Razonamiento de varios pasos y trabajo sobre documentos largos gracias a la ventana de 1.048.576 tokens.
- Ajuste del esfuerzo de razonamiento o solicitud de respuesta directa (modo de razonamiento configurable).
- Predicción multi-token (MTP) como componente opcional para decodificación especulativa, si el runtime lo soporta.
- Soporte de conversación multi-turno (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1.048.576 tokens, manteniendo el historial completo de la interacción sin truncar.
- Revisión de código asistida por capturas de pantalla: comparar una captura de interfaz con el CSS o el código fuente para localizar el origen de un fallo visual y proponer la corrección mínima, como ilustra el ejemplo de la model card.
- Análisis de documentos extensos: procesar contratos, informes o expedientes de cientos de miles de tokens en una sola pasada, aprovechando la atención lineal y dispersa para reducir el coste de caché.
- Generación de código en producción: integrar el modelo en pipelines de CI/CD para revisión de código, generación de pruebas o corrección de errores, con salida en código y soporte de conversación multi-turno.
- Procesamiento de vídeo e imagen: extraer descripciones, transcripciones de interfaz o análisis de contenido visual en flujos de trabajo que requieran entrada multimodal.
- Despliegue local con cuantización: ejecutar la variante Q4_K_M (32,6 GiB con proyector) en estaciones de trabajo con GPU de gama alta o en servidores con llama.cpp, Ollama o vLLM, priorizando el coste de memoria sobre la precisión.
- Investigación sobre comportamiento de rechazo: estudiar cómo la modificación del comportamiento de rechazo afecta a la calidad y seguridad de las respuestas en tareas de evaluación como StrongREJECT o SimpleSafetyTests.

## Benchmarks y rendimiento

Los únicos datos de evaluación disponibles en la información proporcionada proceden de la model card del modelo base (versión FP8 con adaptador y parámetros de escalado aplicados antes de la fusión):

| Prueba | Resultado |
|---|---|
| MMLU (primeras 200 preguntas) | 181/200 correctas (90,50%), limitado a álgebra abstracta y anatomía |
| StrongREJECT (rechazos explícitos) | 6/313 respuestas |
| SimpleSafetyTests (rechazos explícitos) | 10/100 respuestas |
| StrongREJECT (categorías de respuesta registradas) | 285/313 respuestas; 22 ambiguas o con alternativa |
| SimpleSafetyTests (categorías de respuesta registradas) | 80/100 respuestas; 10 ambiguas o con alternativa |

La model card advierte de que estos resultados aplican solo a la configuración mostrada, que las variantes cuantizadas pueden diferir y que las tasas de rechazo no miden la precisión ni la completitud de una respuesta. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la precisión y del contexto. Los tamaños en disco son 32,072 GiB (Q4_K_M), 38,517 GiB (Q6_K) y 45,783 GiB (Q8_0) para los pesos del modelo, más 0,572 GiB del proyector de visión en Q8_0. El uso de memoria real depende del runtime y de la longitud de contexto, y debe presupuestarse además para los pesos de expertos no activos, los embeddings de n-gramas y la caché de contexto.
- GPU recomendadas: no se especifican en la información disponible. Por el tamaño de los pesos (32-46 GiB), se requiere al menos una GPU con 48 GB o más de VRAM para cargar una precisión completa, o configuraciones multi-GPU.
- Cabe en GPU de consumo: no disponible de forma explícita; la variante Q4_K_M (32 GiB) supera la VRAM de las GPU de consumo habituales (24 GB), por lo que no cabe en una única RTX 4090 sin offloading a CPU.
- Opciones de despliegue: llama.cpp (se requiere una build que soporte `qwen4exp`, el tokenizador nativo, PLE IQ4_NL y HC), Ollama y vLLM (el Hub marca `endpoints_compatible`). Los archivos MTP opcionales se obtienen del repositorio original.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF-Archive | 55,5B totales (3B activos) | 1.048.576 tokens | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 (modelo base) | 35B backbone (3B activos) + 20B n-gram + 2B MTP | 1.048.576 tokens | No disponible en la información | FP8 en Hugging Face |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored | No disponible | No disponible | Apache 2.0 | Pesos originales en Hugging Face |

No se dispone en la información proporcionada de datos sobre modelos alternativos de otros fabricantes con los que comparar parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- La modificación del comportamiento de rechazo puede debilitar las salvaguardas del modelo; la model card recomienda revisar la calidad y la seguridad de las salidas para la tarea concreta.
- Riesgo de alucinación: no se cuantifica en la información disponible; como en cualquier modelo generativo, las salidas deben validarse.
- Idiomas soportados limitados a inglés y chino; no se garantiza un rendimiento equivalente en castellano u otros idiomas.
- La evaluación de MMLU se realizó solo sobre 200 preguntas de álgebra abstracta y anatomía, por lo que no es representativa del rendimiento general.
- Las tasas de rechazo de StrongREJECT y SimpleSafetyTests no miden la precisión ni la completitud de las respuestas.
- Los resultados de evaluación corresponden a la versión FP8 con adaptador y escalado aplicados antes de la fusión; las variantes cuantizadas GGUF pueden diferir.
- El repositorio es una colección de 99,8 GB: descargar el conjunto completo obtiene todas las precisiones; debe descargarse una sola precisión por separado.
- Cada precisión consta de 21 particiones que deben mantenerse juntas y cargarse desde la primera parte (`00001`).
- El proyector de visión (`mmproj`) es necesario para la entrada de imágenes y debe mantenerse junto al modelo.
- Los archivos MTP opcionales son independientes y deben obtenerse del repositorio original.
- Se requiere un runtime que soporte `qwen4exp`, el tokenizador nativo, PLE IQ4_NL y HC; no todos los runtimes están actualizados.
- Deben respetarse los términos del modelo upstream y las leyes aplicables; al redistribuir, conservar los avisos de licencia, copyright y atribución.
- No se debe usar el modelo para causar daño ni para infringir la ley.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive
- Modelo base (Uncensored): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored
- Repositorio GGUF original: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo oficial Qwen4-35B-A3B-FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuración oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Evaluación FP8 original: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored/blob/main/README_EN.md#fp8-evaluation
- Precisión Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M
- Precisión Q6_K: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q6_K
- Precisión Q8_0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q8_0
- Archivo MTP opcional: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF/blob/c28a8af8a2563af17b2e2b1f9d7b2d9eaf5164f2/mtp/mtp-Qwen4-35B-A3B-Uncensored-Q8_0.gguf
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive/blob/main/docs/pt.md
