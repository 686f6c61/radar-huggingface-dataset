# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una colección de cuantizaciones GGUF publicada por GCSA-AiLab a partir de su archivo del modelo Qwen4-35B-A3B-Uncensored, una variante sin censura del modelo oficial Qwen/Qwen4-35B-A3B-FP8. El modelo es un vision-language de tipo mixture of experts (MoE) con 40 capas, un backbone de lenguaje de 35.000 millones de parámetros que activa aproximadamente 3.000 millones por token, y componentes adicionales de 20.000 millones de parámetros para embeddings de n-gramas y 2.000 millones para predicción multi-token (MTP).

El modelo está orientado a documentos largos, programación y tareas de varios pasos, con una ventana de contexto nativa de 1.048.576 tokens y capacidad de entrada de texto, imágenes y vídeo. La colección GGUF facilita el despliegue en runtimes locales como llama.cpp u Ollama, ofreciendo variantes Q4_K_M, Q6_K y Q8_0, además de un archivo MTP opcional para runtimes con soporte de decodificación especulativa.

Su relevancia actual radica en que combina una ventana de contexto de un millón de tokens con atención lineal y dispersa alternada, lo que reduce el tamaño de la caché KV en secuencias largas, y en que la variante "Uncensored" elimina las restricciones de contenido del modelo original, algo relevante para investigadores que necesitan evaluar el comportamiento del modelo sin filtros de alineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE), 40 capas, con atención lineal y dispersa alternada |
| Parametros totales | 55.518.065.792 (metadatos del Hub); 35B backbone de lenguaje + 20B embeddings de n-gramas + 2B MTP |
| Parametros activos | ~3B por token (A3B) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | GGUF Q4_K_M, Q6_K, Q8_0; MTP opcional en Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (21 shards por variante + archivo mmproj para visión) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos con 40 capas en el backbone de lenguaje, que activa aproximadamente 3.000 millones de parámetros por token sobre un total de 35.000 millones. A esto se añaden dos componentes separados: 20.000 millones de parámetros para embeddings de n-gramas y 2.000 millones para predicción multi-token (MTP). La innovación técnica principal es la alternancia de atención lineal y atención dispersa, que reduce la memoria necesaria para la caché KV en secuencias muy largas y permite sostener una ventana nativa de 1.048.576 tokens.

El modelo es multimodal: acepta texto, imágenes y vídeo como entrada y produce texto o código. Para la entrada de imagen requiere cargar el proyector de visión (mmproj) correspondiente con un runtime compatible. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos figuran como no disponibles en la información proporcionada. El modelo base es Qwen/Qwen4-35B-A3B-FP8, y la variante "Uncensored" fue producida por GCSA-AiLab.

## Capacidades

- Generación de texto conversacional y de propósito general en inglés y chino.
- Razonamiento de varios pasos con esfuerzo de razonamiento ajustable: el usuario puede solicitar mayor profundidad de razonamiento o una respuesta directa.
- Generación y análisis de código, incluyendo comparación de capturas de interfaz con código CSS.
- Procesamiento de documentos largos gracias a la ventana de 1.048.576 tokens.
- Entrada multimodal: texto, imágenes y vídeo; salida de texto o código.
- Soporte de predicción multi-token (MTP) opcional para decodificación especulativa en runtimes compatibles.
- Capacidad de agentes y razonamiento multi-paso orientada a tareas de programación y trabajo iterativo.
- No se menciona soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Análisis de documentos extensos: el modelo puede procesar contratos, informes o bases de código de cientos de miles de tokens en una sola pasada gracias a su ventana nativa de 1.048.576 tokens, sin necesidad de trocear el contenido.
- Revisión de interfaces y código: a partir de una captura de pantalla y el CSS correspondiente, el modelo puede diagnosticar por qué un elemento (por ejemplo, un botón de pago) no se muestra y proponer el cambio mínimo y una prueba para pantallas estrechas.
- Asistencia en programación en local: con las cuantizaciones Q4_K_M o Q6_K y un runtime como llama.cpp u Ollama, se puede desplegar en estaciones de trabajo para autocompletado, refactorización y explicación de código sin depender de la nube.
- Investigación sobre alineamiento y censura: al ser una variante "Uncensored", es útil para estudiar diferencias de comportamiento respecto al modelo oficial Qwen4-35B-A3B-FP8 en tareas sensibles, con fines de evaluación académica.
- Procesamiento de vídeo e imagen para descripción y extracción de información: el modelo acepta vídeo e imagen como entrada y puede generar descripciones o código asociado, útil en pipelines de análisis de contenido multimedia.
- Evaluación de decodificación especulativa: el archivo MTP opcional permite medir ganancias de throughput en runtimes que soportan predicción multi-token, como banco de pruebas para optimización de inferencia.
- Chat multi-turno en inglés y chino: adecuado para asistentes conversacionales bilingües en esos dos idiomas, aunque no cubre español.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (tamaño de pesos): Q4_K_M ~32,6 GiB, Q6_K ~39,1 GiB, Q8_0 ~46,4 GiB, más memoria adicional para la caché de contexto y el runtime. El archivo MTP Q8_0 añade ~1,88 GiB.
- El tamaño del repo completo es de 101,9 GB, pero solo hay que descargar una variante (21 shards) más el mmproj si se usa visión.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño de pesos, Q4_K_M requiere al menos ~33 GiB de VRAM, lo que exige GPUs de clase profesional (A100 40/80 GB, H100, L40S) o configuraciones multi-GPU; no cabe en una RTX 4090 de 24 GB con la variante más pequeña.
- No cabe en GPUs de consumo de 24 GB o menos con las cuantizaciones publicadas; sería necesario un quant más agresivo no incluido en esta colección.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; para visión, un runtime que soporte el proyector mmproj; para MTP, un runtime con soporte de predicción multi-token.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 35B MoE (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 (oficial) | 35B MoE (3B activos) | 1.048.576 | no disponible en la información | FP8 en Hugging Face |
| Qwen4-35B-A3B-Uncensored-Archive (FP8) | 35B MoE (3B activos) | 1.048.576 | Apache 2.0 | FP8 en Hugging Face |
| Qwen4-35B-A3B-Uncensored-MLX-Archive | 35B MoE (3B activos) | 1.048.576 | Apache 2.0 | MLX en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La variante "Uncensored" elimina las restricciones de contenido del modelo original; esto implica riesgo de generar contenido sensible o inapropiado y responsabilidad legal para el desplegador.
- Riesgo de alucinación no cuantificado: no se han publicado benchmarks en la información disponible.
- Idiomas limitados a inglés y chino; no hay soporte declarado de español.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base oficial Qwen4-35B-A3B-FP8 tiene una licencia no especificada en esta ficha; conviene verificar los términos del modelo original antes de producción.
- El modelo requiere memoria para los pesos de todos los expertos, los embeddings de n-gramas y la caché de contexto; el hecho de activar solo 3B parámetros por token no reduce el requisito de VRAM de los pesos.
- Para entrada de imagen es imprescindible cargar el mmproj correspondiente de la misma variante; mezclar versiones puede fallar.
- Los archivos GGUF están divididos en 21 shards; hay que descargar todos y cargar el primero.
- No se menciona soporte de tool calling, lo que limita su uso en pipelines de agentes que dependan de function calling.

## Enlaces

- Repositorio GGUF: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF
- Variante Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M
- Variante Q6_K: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q6_K
- Variante Q8_0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q8_0
- MTP opcional Q8_0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0
- Archivo original (FP8): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Variante MLX: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive
- Modelo oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuración oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Evaluación FP8: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md
