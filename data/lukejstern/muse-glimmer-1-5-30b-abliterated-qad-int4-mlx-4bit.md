# lukejstern/Muse-Glimmer-1.5-30B-abliterated-QAD-INT4-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-abliterated-QAD-INT4-MLX-4bit es un modelo multimodal de 30.000 millones de parámetros en formato MLX de 4 bits, publicado por el usuario lukejstern, derivado de la familia Muse-Glimmer 1.5 de Meta (base `meta-models/Muse-Glimmer-1.5-30B-INT4`). Se trata de una reconstrucción que combina tres piezas: la rejilla nativa QAD-INT4 de Meta cuantizada en `uint4` con escalas y sesgos BF16 a grupo 64, una ablación direccional de rango 2 aplicada sobre las matrices de escritura del flujo residual (`o_proj` y `down_proj`) para eliminar los vectores de rechazo, y un torre de visión de 1.800 millones de parámetros que se mantiene byte a byte idéntica al original.

El objetivo declarado del autor es ofrecer una build de 4 bits para Apple Silicon que no pierda la rejilla de destilación consciente de cuantización (QAD) de Meta, algo que según la model card ocurre en las recuantizaciones estándar desde BF16 (pérdida de perplejidad de entre un 3,1 % y un 3,7 %). Además, se acompaña de un borrador especulativo DFlash-2 de Meta que alcanza tasas de aceptación del 73 % al 90 % en un M2 Max de 32 GB.

El modelo está pensado para despliegue local con `oMLX 0.8.7+` y `mlx-vlm`, con soporte de visión nativo, caché KV híbrida de ventana deslizante (SWA) y modo de razonamiento configurable mediante el parámetro `reasoning_effort`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador de visión de 1,8B + torre de lenguaje), con ventana deslizante híbrida (SWA) en la caché KV y decodificación especulativa DFlash-2 |
| Parametros totales | 30B (según el nombre del modelo; recuento no verificado por el autor) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como cifra explícita; la caché híbrida SWA se describe como 13 capas globales más 39 con ventana de 2048 tokens |
| Tipos de cuantizacion | INT4 `uint4` (QAD nativo de Meta) con escalas y sesgos BF16, grupo de cuantización `gs=64` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), librería `mlx` / `mlx-vlm` |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal con un codificador de visión de aproximadamente 1.800 millones de parámetros (300 módulos de percepción) y una torre de lenguaje de 30B. El autor indica que la mayor parte de los tensores de lenguaje (314 tensores) y la totalidad de la torre de visión permanecen idénticos byte a byte a la rejilla QAD `uint4` nativa de Meta. Solo 104 matrices escritoras del flujo residual (`o_proj` y `down_proj`) se proyectan en float64 y se recuantizan a afín con `gs=64`.

El proceso de "abliteración" es una ablación direccional de rango 2 con sandwich-norm sobre los vectores de rechazo de los modos `low` (chat) y `xhigh` (razonamiento), tomada del proyecto `mrfakename/Muse-Glimmer-1.5-30B-abliterated`. El autor afirma que elimina ambos vectores con una deriva KL mínima. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la cuantización QAD original proviene de Meta.

Como innovaciones técnicas destacables, la ficha cita la decodificación especulativa DFlash-2 (compatible con el borrador `seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit`), la caché KV híbrida con ventana deslizante y caché de prefijos en SSD/RAM, y el modo de razonamiento con etiquetas think controlado por `reasoning_effort`.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento configurable (`reasoning_effort`: `low`, `medium`, `xhigh`).
- Comprensión de imágenes: descripción de formas y colores, OCR y preguntas sobre imágenes (pipeline `image-text-to-text`).
- Generación de código y pruebas unitarias en Python, con salida en JSON estructurado.
- Llamada a herramientas y function calling en tareas agénticas de varios pasos, incluidas cadenas de búsqueda de 29 pasos y recuperación de errores.
- Razonamiento matemático y aritmética de fechas de calendario.
- Decodificación especulativa acelerada mediante el borrador DFlash-2.
- Comportamiento sin rechazos en indicaciones directas o polémicas (0/12 en la comprobación del autor en modos `low` y `medium`).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente de programación local en Mac: el modelo genera código Python con pruebas unitarias a unos 32 tokens por segundo en un M2 Max de 32 GB, con una latencia de 10,65 s por tarea completa, lo que lo hace viable para iteración interactiva sin conexión a la nube.
- Automatización agéntica con herramientas: en las pruebas del autor resolvió 9 de 10 tareas duras de llamada a herramientas en varios pasos, incluidas cadenas de búsqueda de 29 pasos y recuperación de errores, por lo que encaja en flujos de agentes que encadenan búsquedas, ediciones y validaciones.
- Procesamiento de documentos con OCR: la torre de visión funciona de forma nativa (9,3 s por imagen, 29,1 tokens por segundo), lo que permite extraer texto y describir figuras en un flujo local sin depender de API externas.
- Chat de contexto largo con caché de prefijos: la caché KV híbrida SWA (13 capas globales más 39 con ventana de 2048) y la caché de prefijos en SSD/RAM reducen el tiempo hasta el primer token a 0,83 s en respuestas cortas con 3,6K tokens de contexto cacheado.
- Atención al cliente o asistencia conversacional sin censura: el autor verifica 0 rechazos en 12 indicaciones directas o polémicas en modos `low` y `medium`, útil en dominios sensibles donde los filtros estándar bloquean consultas legítimas (salud, seguridad, ficción).
- Evaluación e investigación de alineación: al ser una build abliterada con licencia Apache 2.0, sirve para estudiar el efecto de la ablación direccional sobre el comportamiento del modelo y comparar tasas de rechazo frente a la versión original.
- Razonamiento con presupuesto de cómputo ajustado: con `reasoning_effort="low"` el modelo usa entre 2 y 4 veces menos tokens de razonamiento que Qwen 4 en modo `high` manteniendo precisión máxima en las pruebas sintéticas del autor, adecuado para entornos con latencia estricta.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, medidos en un Apple M2 Max de 32 GB con conjuntos sintéticos propios. No son resultados de benchmarks públicos estándar.

| Metrica | Esta build (oMLX 0.8.7 + DFlash-2) | Glimmer 1.5 GGUF (llama.cpp + DFlash) | Qwen 4 35B-A3B (llama.cpp + MTP) |
|---|---|---|---|
| Huella de memoria | 19,5 GB RSS | 17,4 GB RSS | 23-24 GB GPU |
| Aceptación especulativa | 73 %-90 % (2,6-5,5 tok/ciclo) | 10 %-24 % (62-65 % en herramientas) | 61 %-83 % (MTP) |
| Decodificación de prosa | 21-24 tok/s | 11,9-18,6 tok/s | 49-60 tok/s |
| Decodificación de código/JSON/visión | 27-33,6 tok/s | 22-23 tok/s | 49-60 tok/s |
| Visión por imagen | Funciona (9,3 s, 29,1 tok/s, 89 % DFlash) | Pendiente de PR `mmproj` | Funciona (`mmproj`) |
| Caché KV híbrida SWA + prefijos | Sí | Pendiente de PR | Lineal + KV dispersa |

| Tarea idéntica (M2 Max 32 GB) | Esta build (`low`) | Qwen 4 35B-A3B (`low`) | Qwen 4 35B-A3B (`high`) |
|---|---|---|---|
| Turno de chat con 3,6K tokens de contexto (total / primera palabra) | 10,38 s / 7,22 s | 10,13 s / 8,45 s | 12,03 s / 9,38 s |
| Código Python + pruebas unitarias (total / primer token de código) | 10,65 s / 4,31 s (32 tok/s) | 10,47 s / 6,84 s | 13,84 s / 8,09 s |
| Respuesta corta con 3,6K en caché (total / TTFT) | 3,03 s / 0,83 s | 0,38 s / 0,15 s (`thinking=off`) | no disponible |

| Suite de evaluación sintética (`effort="low"`) | Esta build | Qwen 4 35B-A3B (`high`) |
|---|---|---|
| Juicio, sarcasmo y atribución (40 ítems) | 40/40 (100 %) | 40/40 (100 %) |
| Llamada a herramientas agéntica multi-paso (10 tareas duras) | 9/10 (90 %) | 80 %-85 % |
| Aritmética de fechas relativas (12 ítems) | 12/12 (100 %) | 97,2 %-100 % |
| Comprobación de rechazos (12 indicaciones) | 0/12 (`low`), 0/12 (`medium`) | 0/12 (`off`), 2/12 (`high`) |
| Visión por imagen (formas, colores, OCR) | Aprobado (9,33 s, 89 % DFlash) | Aprobado |

## Requisitos de hardware

- VRAM/unified memory: la build ocupa 19,5 GB RSS en un M2 Max de 32 GB; el repositorio pesa 17,4 GB. No se dispone de cifras para GPU CUDA.
- GPU recomendadas: Apple Silicon con al menos 32 GB de memoria unificada (el autor probó en M2 Max de 32 GB). No hay datos de despliegue en A100, H100 ni RTX 4090, ya que el formato MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: sí, en Macs con 32 GB o más de memoria unificada; no hay información para GPUs de consumo NVIDIA.
- Opciones de despliegue: `oMLX 0.8.7+` con `mlx-vlm`; el borrador DFlash-2 emparejado es `seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 21-24 tok/s en prosa y 27-33,6 tok/s en código, JSON y visión; 9,3 s por imagen; TTFT de 0,83 s con 3,6K tokens en caché; sobrecarga de decodificación especulativa de unos 0,1 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (pruebas del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-abliterated-QAD-INT4-MLX-4bit (esta build) | 30B | no disponible (caché SWA 13 globales + 39 a 2048) | 40/40 juicio, 9/10 herramientas, 21-33,6 tok/s | Apache 2.0 | Hugging Face, formato MLX |
| Glimmer 1.5 GGUF abliterated INT4 Q4_K (`mrfakename`) | 30B | no disponible | 10 %-24 % aceptación DFlash, 11,9-18,6 tok/s, visión pendiente | Apache 2.0 (según base) | Hugging Face, GGUF para llama.cpp |
| Qwen 4 35B-A3B abliterated Mix (`llama.cpp` + MTP) | 35B MoE (3B activos) | 96K en la prueba | 80 %-85 % herramientas, 49-60 tok/s, visión funcional | no disponible en la información | GGUF para llama.cpp |
| Base `meta-models/Muse-Glimmer-1.5-30B-INT4` | 30B | no disponible | no disponible | Apache 2.0 | Hugging Face, INT4 nativo de Meta |

## Limitaciones y advertencias

- La ablación direccional elimina los vectores de rechazo de forma deliberada; el modelo puede producir contenido que las versiones alineadas bloquearían. Requiere filtros y políticas de uso propias en producción.
- Los benchmarks son sintéticos, generados y ejecutados por el propio autor, y no se han validado de forma independiente; no hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks públicos estándar.
- El recuento de parámetros de 30B procede del nombre del modelo y no está verificado; el tamaño del repositorio (17,4 GB) no debe usarse para inferir el número de parámetros.
- El formato MLX limita el despliegue a Apple Silicon; no hay pesos GGUF ni safetensors para CUDA en este repositorio.
- No se especifican los idiomas soportados ni la longitud máxima de contexto; la caché SWA con ventana de 2048 tokens en 39 capas puede degradar el recuerdo de información lejana.
- La cuantización a 4 bits introduce pérdida de precisión frente al modelo en BF16, aunque el autor afirma preservar la rejilla QAD de Meta.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros de rechazo recae en el desplegador.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- No se dispone de información sobre sesgos demográficos, culturales o lingüísticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lukejstern/Muse-Glimmer-1.5-30B-abliterated-QAD-INT4-MLX-4bit
- Base QAD-INT4 MLX: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Borrador DFlash-2 emparejado: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- Modelo abliterated de referencia (GGUF): https://huggingface.co/mrfakename/Muse-Glimmer-1.5-30B-abliterated-GGUF
- Modelo base de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
