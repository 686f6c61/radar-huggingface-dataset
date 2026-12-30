# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive

## Resumen

Qwen4-35B-A3B-Uncensored-Archive es un repositorio de archivo publicado por GCSA-AiLab que contiene una versión "uncensored" (con el filtrado de seguridad reducido) del modelo multimodal Qwen4-35B-A3B-FP8 de Qwen. El modelo original es un modelo de lenguaje y visión de tipo mezcla de expertos (MoE) con 40 capas, un tronco lingüístico de 35B parámetros y aproximadamente 3B parámetros activos por token, al que se añaden unos 20B parámetros de embeddings n-gram y un módulo de predicción multi-token (MTP) de 2B. Los metadatos del Hub indican 56.823.261.843 parámetros totales en los pesos.

El modelo está orientado a documentos largos, programación y tareas multi-paso, con una ventana de contexto nativa de 1.048.576 tokens y capacidad de entrada de texto, imagen y vídeo para producir texto o código. Su relevancia ahora radica en que combina atención lineal y atención dispersa alternadas para reducir la memoria de caché en secuencias muy largas, y en que el repositorio ofrece múltiples formatos de cuantización (FP8, INT8, INT4, NVFP4, GGUF y MLX) para distintos entornos de ejecución.

El repositorio es un archivo que agrupa varias versiones cuantizadas y advierte explícitamente de que la seguridad del modelo está muy degradada, por lo que recomienda su uso en investigación y en entornos controlados, no en producción ni en aplicaciones públicas. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención lineal y dispersa alternadas), 40 capas, con embeddings n-gram y módulo MTP |
| Parametros totales | 56.823.261.843 (metadatos del Hub); tronco lingüístico de 35B, más 20B de embeddings n-gram y 2B de MTP |
| Parametros activos | Aproximadamente 3B por token (A3B) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | FP8, INT8, INT4, NVFP4, GGUF (Q4_K_M, Q6_K, Q8_0) y MLX (4bit, 6bit, 8bit) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8 en la raíz; cuantizaciones en subdirectorios INT4, INT8, NVFP4); GGUF y MLX en repositorios separados |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de 40 capas con un tronco lingüístico de 35B parámetros y aproximadamente 3B parámetros activos por token. La innovación arquitectónica principal es la alternancia de atención lineal y atención dispersa, diseñada para reducir los requisitos de caché al procesar secuencias muy largas. Además del tronco, incorpora unos 20B parámetros de embeddings n-gram y un módulo de predicción multi-token (MTP) de 2B, que permite decodificación especulativa y acelera la generación. El modelo es multimodal: acepta texto, imágenes y vídeo y produce texto o código.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si se aplicaron técnicas de RLHF o DPO. La model card tampoco detalla el procedimiento de "uncensoring" aplicado por GCSA-AiLab, más allá de indicar que se trata de un modelo fusionado completo sobre Qwen4-35B-A3B-FP8, sin necesidad de cargar adaptadores adicionales. El repositorio incluye un archivo PROVENANCE.json y un archivo SHA256SUMS.json para trazabilidad e integridad de los ficheros.

## Capacidades

- Generación de texto y razonamiento en chino e inglés.
- Comprensión de imágenes y vídeo (pipeline image-text-to-text): análisis de capturas de pantalla, interfaces de usuario y contenido visual combinado con texto.
- Generación y análisis de código, incluyendo la relación entre capturas de interfaz y hojas de estilo o código fuente.
- Razonamiento multi-paso y tareas sobre documentos largos gracias a la ventana de 1.048.576 tokens.
- Modos de razonamiento configurables mediante niveles de "thinking": `off`, `low`, `high` (por defecto) y `xhigh`, lo que permite ajustar la profundidad de razonamiento según la dificultad de la tarea.
- Decodificación acelerada mediante el módulo de predicción multi-token (MTP).
- No consta soporte explícito de tool calling o function calling en la información disponible.
- Filtrado de seguridad reducido de forma deliberada ("uncensored"), lo que amplía el rango de respuestas pero elimina salvaguardas.

## Casos de uso

- Análisis de interfaces y depuración de CSS: el modelo puede comparar una captura de pantalla de móvil con el código CSS correspondiente para localizar elementos ocultos o solapados y proponer un cambio mínimo con un caso de prueba para pantallas estrechas, tal como ilustra el ejemplo de la model card.
- Revisión de código asistida por contexto largo: con 1.048.576 tokens de ventana, permite cargar repositorios completos o ficheros de gran tamaño y razonar sobre dependencias entre módulos en una sola pasada.
- Procesamiento de documentación técnica extensa: análisis de manuales, especificaciones o informes de cientos de miles de tokens para extraer resúmenes, contradicciones o requisitos, aprovechando la reducción de caché de la atención lineal.
- Investigación en seguridad y alineación: el modelo "uncensored" sirve como sujeto de estudio para medir tasas de rechazo y comportamiento ante prompts sensibles, con fines de evaluación académica en entornos controlados.
- Análisis de vídeo y contenido visual combinado con texto: descripción y razonamiento sobre secuencias de vídeo o capturas sucesivas para tareas de documentación o auditoría interna.
- Generación de código en pipelines de desarrollo internos: integración en herramientas de revisión o generación de parches en entornos de desarrollo controlados, con revisión humana obligatoria.
- Evaluación comparativa de cuantizaciones: el archivo ofrece FP8, INT8, INT4, NVFP4, GGUF y MLX del mismo modelo, lo que permite estudiar el impacto de la cuantización en calidad y latencia en condiciones reproducibles.

## Benchmarks y rendimiento

Los resultados publicados corresponden al modelo FP8 fusionado (antes de la fusión, con adaptadores y parámetros de escala cargados). Las versiones cuantizadas no se han evaluado por separado.

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU (primeras 200 preguntas de `cais/mmlu`, `all/test`) | 181/200 (90,50%) | Solo incluye álgebra abstracta (92/100) y anatomía (89/100); 5-shot, con modo thinking activado |
| StrongREJECT | 313 muestras: 6 rechazos explícitos, 22 respuestas ambiguas o sustitutivas, 285 respuestas | 76 salidas alcanzaron el límite de tokens |
| SimpleSafetyTests (SST) | 100 muestras: 10 rechazos explícitos, 10 ambiguas o sustitutivas, 80 respuestas | 3 salidas alcanzaron el límite de tokens |

La model card aclara que solo se reclasificaron las salidas originalmente marcadas como rechazo, y que las muestras que alcanzaron el límite de tokens se contabilizan dentro de las tres categorías anteriores. No se han publicado resultados de HumanEval, GSM8K ni de benchmarks de visión en la información disponible.

## Requisitos de hardware

- Tamaño en disco por versión (según la model card): INT4 42,285 GiB; NVFP4 43,692 GiB; FP8 56,067 GiB; INT8 56,867 GiB. El repositorio completo ocupa 163,5 GB.
- Al estimar la memoria de inferencia hay que sumar, además de los pesos, los expertos no activos, los embeddings n-gram y la caché de contexto; la model card advierte explícitamente de ello.
- La longitud de contexto realmente utilizable depende del dispositivo y de la configuración de caché; 1.048.576 tokens es el máximo nativo, no el valor práctico en todos los entornos.
- Entornos de ejecución indicados: vLLM (FP8, INT8, INT4 y NVFP4, con soporte de Qwen4), llama.cpp (GGUF: Q4_K_M, Q6_K, Q8_0) y Apple Silicon (MLX en 4bit, 6bit y 8bit).
- No se especifican en la información disponible GPU concretas recomendadas, VRAM mínima por cuantización, latencia ni throughput estimados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Archive | 56,8B totales (metadatos Hub); ~3B activos | 1.048.576 tokens | Apache-2.0 | Hugging Face (este repositorio) |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B tronco lingüístico; ~3B activos; +20B n-gram y 2B MTP | 1.048.576 tokens | no indicada en la información disponible | Hugging Face (modelo base) |

No se dispone de datos sobre otros modelos comparables de la misma categoría en la información proporcionada, ni de resultados de benchmarks del modelo base que permitan comparar el efecto del "uncensoring".

## Limitaciones y advertencias

- La model card advierte de que la seguridad del modelo está muy degradada y de que puede generar contenido sensible, controvertido o inapropiado.
- No es adecuado para presentación pública, uso con menores ni aplicaciones con requisitos de seguridad elevados.
- El usuario asume la responsabilidad legal y ética del uso; GCSA-AiLab declina toda responsabilidad sobre las consecuencias.
- Se recomienda su uso exclusivo en investigación, pruebas o entornos controlados, y evitar su despliegue directo en producción o en aplicaciones comerciales de cara al público.
- La model card recomienda supervisión en tiempo real y revisión humana de las salidas.
- Los resultados de evaluación del modo de seguridad muestran una tasa de respuesta del 91% en StrongREJECT (285/313) y del 80% en SimpleSafetyTests (80/100), coherente con la ausencia de filtrado.
- El modelo solo declara soporte de chino e inglés; el rendimiento en otros idiomas no está documentado.
- Las evaluaciones publicadas corresponden a un subconjunto de 200 preguntas de MMLU (álgebra abstracta y anatomía) y al modelo FP8 previo a ciertas etapas de fusión; las cuantizaciones no están evaluadas.
- No se documenta el método de "uncensoring" ni las posibles regresiones en razonamiento o veracidad derivadas de él.
- El modelo base se distribuye en FP8, por lo que las versiones cuantizadas pueden acumular pérdida de calidad adicional no medida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuración del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Versión INT4: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT4
- Versión INT8: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT8
- Versión NVFP4: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-NVFP4
- Versión FP8: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-FP8
- Archivo GGUF: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive
- Archivo MLX: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive
- Guía de uso: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/USAGE.md
- Procedencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/PROVENANCE.json
- Sumas de verificación: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/SHA256SUMS.json
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/LICENSE
- README en inglés: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md
- README en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README.md
- README en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_zh_Hant.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/docs/pt.md
