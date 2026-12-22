# L3Digital/Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt

## Resumen

Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt es un pack de pesos cuantizados en Q8_0 para el motor de inferencia Basalt, derivado del modelo Qwen4-35B-A3B-Unbound v2.0 de nokeep (una edición sin censura del Qwen4-35B-A3B original). Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, 40 capas con 256 expertos cada una, que acepta entradas de texto e imagen y soporta un contexto nativo de 1.048.576 tokens.

La conversión la ha realizado L3Digital de forma independiente, partiendo del checkpoint BF16 de nokeep, de modo que cada peso se redondea una sola vez. El pack incluye en un único archivo de 62,3 GB los pesos del modelo de lenguaje, el codificador de visión, un drafter DFlash 2 de RadixArk y el drafter MTP propio del modelo. Requiere una GPU NVIDIA Blackwell y Basalt 0.10.0 compilado con la familia `qwen4exp`.

Su relevancia actual es doble: por un lado, permite ejecutar un MoE multimodal de 35B con contexto de un millón de tokens en hardware profesional Blackwell; por otro, el autor advierte explícitamente de que la comparación de fidelidad frente a los packs MXFP8 y NVFP4 de nokeep está pendiente, por lo que la elección de este pack frente a los del autor original debe tomarse con cautela hasta que se publiquen esas mediciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto e imagen), con atención lineal, atención dispersa y ruta n-gram (per-layer embeddings), 40 capas con 256 expertos cada una |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | Q8_0 (expertos enrutados, proyecciones de atención, proyecciones de expertos compartidos, cabeza de salida, embedding de tokens y tabla n-gram); BF16 para routers, gates y proyecciones clave/valor de la ruta n-gram; INT8 para copias de las matrices de hiperconexión; FP32 para normas y vectores pequeños; FP16 para la convolución de la ruta n-gram |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (archivo único `.basalt`, 62.278.854.113 bytes) |
| Modelo base | nokeepai/Qwen4-35B-A3B-Unbound (v2.0, checkpoint BF16) |
| Motor de inferencia | Basalt 0.10.0 con familia `qwen4exp` |
| Hardware requerido | GPU NVIDIA Blackwell |
| Tamaño del repo | 62,3 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de 35B parámetros totales con 3B activos por token, organizado en 40 capas con 256 expertos por capa. Incorpora mecanismos de atención lineal, atención dispersa con indexadores y una ruta n-gram basada en embeddings por capa (PLE, *per-layer embedding*), que en Basalt se lee desde SSD. La parte multimodal consta de un codificador de visión y un proyector, ambos conservados en BF16 en este pack, con normas y sesgos en FP32.

La conversión se hizo desde el checkpoint BF16 de nokeep v2.0, sin partir de archivos ya cuantizados, para evitar doble redondeo. Los expertos enrutados y las proyecciones principales pasan a Q8_0 con una escala por cada 32 pesos; los routers, gates y proyecciones clave/valor de la ruta n-gram se mantienen en BF16; las normas y vectores pequeños en FP32. El pack incluye además dos drafters para decodificación especulativa: el DFlash 2 de RadixArk (creado para el Qwen4-35B-A3B sin editar) y el drafter MTP propio del modelo. El autor indica que el borrador está activado por defecto y que no alteró la salida en 7 de 7 prompts evaluados en modo greedy. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo original ni de la edición sin censura.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento (*thinking*) activable y desactivable.
- Comprensión de imágenes: pipeline `image-text-to-text`, con codificador de visión y proyector incluidos en el pack.
- Soporte de herramientas (*tool calling*) y function calling, según declara la model card (en verificación).
- Capacidades multilingües: inglés, chino y otros idiomas.
- Contexto muy largo: 1.048.576 tokens nativos, con recuperación de información a 1.000.000 de tokens en proceso de comprobación.
- Decodificación especulativa mediante dos drafters (DFlash 2 y MTP), activada por defecto.
- Modelo sin censura (*uncensored*), editado por nokeep a partir de Qwen4-35B-A3B.

## Casos de uso

- Análisis de documentos extensos y recuperación de información: con 1.048.576 tokens de contexto nativo, el modelo puede procesar libros completos, expedientes o bases de código sin trocear, y responder preguntas sobre partes concretas del documento.
- Atención al cliente automatizada multi-turno: el contexto de un millón de tokens permite mantener historiales largos de conversación y combinar con tool calling para consultar sistemas internos (pedidos, tickets, CRM) dentro de un mismo diálogo.
- Procesamiento de documentos con imágenes: al aceptar texto e imagen, sirve para extraer datos de facturas, formularios escaneados o capturas de pantalla y devolver la información estructurada.
- Generación y revisión de código en pipelines de CI/CD: el soporte de tool calling y el modo de pensamiento permiten integrarlo como agente que lee el repositorio, ejecuta herramientas y propone parches, con la ventaja de un contexto que cubre proyectos grandes.
- Investigación sobre modelos sin censura: útil para estudiar el comportamiento de modelos editados para eliminar rechazos, comparando respuestas frente a la versión original de Qwen4-35B-A3B.
- Evaluación de cuantización y motores de inferencia: este pack existe precisamente para comparar Q8_0 frente a MXFP8 y NVFP4 de nokeep en el motor Basalt, por lo que es un caso de uso directo en benchmarking de infraestructura.
- Asistentes con razonamiento multi-paso: el modo de pensamiento y los drafters permiten cadenas de razonamiento largas con latencia reducida gracias a la decodificación especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica explícitamente que la fidelidad, la precisión en tareas, los escenarios de herramientas y las tasas de rechazo están "not measured yet" (pendientes de medir).

Los únicos datos de rendimiento publicados son de memoria y velocidad:

| Metrica | Valor |
|---|---|
| VRAM tras la carga (RTX PRO 6000 Blackwell, 96 GB, configurado para 1.048.576 tokens, caché vacía) | 36.776 MiB |
| VRAM al final del test de velocidad | 38.340 MiB |
| Prompt más largo probado (solo velocidad) | 133.120 tokens nominales |
| Consistencia del drafter (greedy, 7 prompts) | Salida sin cambios en 7 de 7 |
| Throughput y latencia detallados | No disponibles en la información proporcionada |

## Requisitos de hardware

- GPU obligatoria: NVIDIA Blackwell (el motor Basalt 0.10.0 con familia `qwen4exp` lo exige).
- VRAM medida: 36.776 MiB tras la carga en una RTX PRO 6000 Blackwell de 96 GB, configurado para 1.048.576 tokens con caché vacía; 38.340 MiB al final del test de velocidad.
- No cabe en GPU de consumo: el pack pesa 62,3 GB y el requisito de Blackwell descarta tarjetas como la RTX 4090 (Ada Lovelace).
- RAM del sistema: el autor indica que está "being measured" (pendiente de medir), ya que la tabla n-gram se lee desde SSD.
- Despliegue: exclusivamente mediante el motor Basalt (versión 0.10.0 con familia `qwen4exp`). No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: el archivo `.basalt` ocupa 62.278.854.113 bytes; conviene SSD por la lectura de la tabla n-gram.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt (este pack) | 35B totales / 3B activos | 1.048.576 | Q8_0 | Apache 2.0 | Conversión independiente de L3Digital desde BF16; 58,0 GiB; 36.776 MiB VRAM tras carga |
| nokeepai/Qwen4-35B-A3B-Unbound-Basalt (MXFP8) | 35B / 3B | 1.048.576 | MXFP8 (expertos), INT8 (atención y cabeza), Q8_0 o IQ4_NL (tabla n-gram) | Apache 2.0 | Pack del autor original; 55,6 GiB; 35.880 MiB VRAM tras carga |
| jesdga/Qwen4-35B-A3B-Basalt | 35B / 3B | 1.048.576 | No disponible | Apache 2.0 | Versión sin editar publicada por el autor de Basalt |
| ajgazin/Qwen4-35B-A3B-Unbound-Q8_0-Basalt (v1.2 y v1.4) | 35B / 3B | No disponible | Q8_0 | Apache 2.0 | Packs Q8_0 de versiones anteriores, hechos desde los GGUF de nokeep |

La comparación de fidelidad entre el pack Q8_0 y el MXFP8 de nokeep está pendiente según el propio autor, por lo que no puede afirmarse cuál reproduce mejor los pesos originales.

## Limitaciones y advertencias

- Fidelidad no verificada: la comparación frente a los packs MXFP8 y NVFP4 de nokeep no está hecha; el autor no afirma que Q8_0 sea más fiel.
- Precisión en tareas no medida: no hay benchmarks de MMLU, HumanEval, GSM8K ni similares, ni evaluación de escenarios de tool calling.
- Recuperación a 1.000.000 de tokens en comprobación: el prompt más largo probado fue de 133.120 tokens nominales y solo para medir velocidad.
- Capacidades en verificación: texto, modo de pensamiento, herramientas e imágenes están marcados como "being checked".
- Modelo sin censura: la edición de nokeep elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido inapropiado o dañino y exige filtros externos en producción.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin benchmarks publicados no puede acotarse su magnitud.
- Sesgos: no se documentan sesgos conocidos en la información disponible, pero al tratarse de una edición sin censura los sesgos del modelo base pueden aflorar con menos contención.
- Restricción de hardware: requiere GPU NVIDIA Blackwell y Basalt 0.10.0; no es desplegable en infraestructura convencional ni en GPU de consumo.
- Licencia Apache 2.0: permite uso comercial, pero el pack es una conversión independiente no avalada por el equipo de Qwen, nokeep, RadixArk ni el autor de Basalt.
- Idiomas: la model card declara inglés, chino y multilingüe, sin lista detallada ni evaluación por idioma.
- Dependencia de SSD: la tabla n-gram se lee desde disco, lo que puede afectar la latencia según el almacenamiento.

## Enlaces

- Hugging Face (este pack): https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Packs Basalt de nokeep: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Colección Basalt Model Packs de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Versión sin editar en Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Packs Q8_0 de ajgazin (v1.2): https://huggingface.co/ajgazin/Qwen4-35B-A3B-Unbound-Q8_0-Basalt
- Packs Q8_0 de ajgazin (v1.4): https://huggingface.co/ajgazin/Qwen4-35B-A3B-Unbound-v1.4-Q8_0-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Sitio de nokeep: https://nokeep.ai
