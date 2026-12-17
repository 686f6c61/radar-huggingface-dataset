# kokuren/Hakkyo-Qwen

## Resumen

Hakkyo-Qwen es un modelo derivado experimental de generación de texto en japonés, publicado por el usuario kokuren en Hugging Face. Se construye a partir de dos modelos base: Qwen/Qwen3.5-9B (denso, 9B) y google/gemma-4-26B-A4B-it (MoE, 26B totales con 4B activos). El autor edita directamente los pesos de ambos modelos para inducir un estilo conversacional propio de una jerga japonesa concreta ("発狂界隈") e incorpora 143 entradas de un diccionario de esa jerga en la plantilla de chat del GGUF.

La relevancia es acotada: se trata de un experimento de edición de pesos sin reentrenamiento (sin actualizaciones por gradiente), distribuido únicamente en formato GGUF para llama.cpp. No es un modelo de propósito general, sino una prueba de concepto de manipulación de representaciones internas (correcciones de bajo rango en capas FFN) combinada con inyección de conocimiento en la plantilla de conversación.

El repositorio ocupa 25,8 GB e incluye tres ficheros GGUF con cuantizaciones distintas (Q4_K_M, UD-IQ2_XXS y UD-Q4_K_M para la variante Gemma).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer; variante densa (Qwen3.5-9B) y MoE (Gemma 4 26B A4B) |
| Parametros totales | 25.233.142.046 (metadatos del Hub) |
| Parametros activos | 4B en la variante Gemma 4 26B A4B (MoE); no aplica a la variante Qwen |
| Longitud de contexto | 2048 tokens probados en la variante ligera de Qwen; no disponible para el resto |
| Tipos de cuantizacion | Q4_K_M, UD-Q4_K_M, UD-IQ2_XXS (con tensores internos en IQ2_S, IQ3_S y IQ2_XXS) |
| Idiomas soportados | ja (japonés) |
| Licencia | Apache-2.0 para los pesos base; derechos del texto del diccionario reservados al autor original |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero ni se ajusta con fine-tuning convencional. En la variante Qwen, el autor parte del BF16 de Qwen3.5-9B y aplica correcciones de bajo rango sobre la matriz `down_proj` de las capas FFN 12, 19 y 25 (índice base 0), calculadas a partir de la diferencia entre representaciones internas con entrada normal y con ejemplos de estilo. No hay actualizaciones por gradiente. La cuantización Q4_K_M emplea una matriz de importancia medida con datos del dataset kokuren/Pierrot-8.94k.

En la variante Gemma 4 26B A4B, el autor parte del UD-Q4_K_M de Unsloth y añade una corrección de rango 2 sobre la matriz de salida FFN compartida de las capas 11, 17 y 23 (índice base 0), convertidas de BF16 a Q8_0. El router y los expertos individuales se mantienen intactos. La plantilla de chat incorpora las 143 entradas del diccionario de jerga, y el autor reporta comparaciones de log-verosimilitud negativa media en los primeros 6 tokens de 16 diálogos (6,813 sin editar frente a 6,803 en la versión distribuida), valores que el propio autor califica como selección de candidatos y no como evaluación independiente de calidad.

## Capacidades

- Generación de texto conversacional en japonés con estilo de jerga específica.
- Consulta de entradas del diccionario embebido en la plantilla de chat (búsqueda por encabezado o alias en el último turno).
- Conversación multiturno con plantilla Jinja integrada en el GGUF.
- Compatibilidad con endpoints de llama.cpp (`--jinja --reasoning off`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso.
- El autor menciona que la versión ligera presenta repeticiones y errores en fechas y cálculos.

## Casos de uso

- Experimentación con edición de pesos en modelos abiertos: útil para investigadores que quieran reproducir o comparar técnicas de corrección de bajo rango sobre capas FFN sin reentrenamiento.
- Estudio de inyección de conocimiento en plantillas de chat: permite evaluar hasta qué punto incluir un diccionario en el prompt del sistema altera la generación sin modificar los pesos.
- Prototipado de personajes o estilos conversacionales en japonés: el modelo puede emplearse como base para demos locales de diálogo con un registro muy concreto.
- Evaluación comparativa de cuantizaciones GGUF: los tres ficheros permiten medir el impacto de Q4_K_M frente a UD-IQ2_XXS en calidad y tamaño (5,68 GB frente a 3,19 GB).
- Pruebas de despliegue en CPU con llama-server: el autor documenta un pico de 3,69 GiB de memoria residente con entrada de 512 tokens en Linux CPU para la variante ligera.
- Investigación sobre sesgos y jerga: el modelo puede servir como caso de estudio de cómo el vocabulario coloquial y potencialmente ofensivo se filtra en la generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor solo reporta métricas internas de log-verosimilitud negativa media en los primeros 6 tokens:

| Modelo | Diálogos de jerga (16) | Preguntas generales (8) |
|---|---|---|
| Gemma 4 sin editar | 6,813 | 4,488 |
| Gemma 4 distribuido | 6,803 | 4,470 |
| Candidato alternativo (capas 0, 1, 12) | 6,837 | 4,478 |

El propio autor advierte de que estos valores son para selección de candidatos y no constituyen una evaluación independiente de calidad.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,7 GB para Q4_K_M (5,68 GB de fichero más overhead), 3,2 GB para UD-IQ2_XXS y 17 GB para UD-Q4_K_M de Gemma 4.
- GPU recomendadas: no disponibles en la documentación; por tamaño, caben en RTX 3060 12 GB o superiores para Q4_K_M, y en GPUs de 24 GB para la variante Gemma.
- Cabe en GPU de consumo: sí, la variante Qwen Q4_K_M en tarjetas de 8 GB o más; la variante Gemma requiere 24 GB o más.
- Despliegue: llama.cpp con `llama-server -m <fichero> --jinja --reasoning off -c 4096 --host 127.0.0.1`. El autor indica que la versión ligera no está verificada en smartphones.
- Latencia y throughput: no disponibles. El autor reporta 3,69 GiB de pico residente en CPU Linux con entrada de 512 tokens para la variante ligera.
- Parámetros de muestreo probados en la variante Qwen ligera: contexto 2048, temperature 0,65, top_p 0,9, repeat_penalty 1,13, presence_penalty 0,4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hakkyo-Qwen (variante Qwen) | 9B (base) | 2048 probados | Apache-2.0 (pesos base) | GGUF en Hugging Face |
| Qwen/Qwen3.5-9B | 9B | no disponible | no disponible | Hugging Face |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | no disponible | Hugging Face |
| Unsloth Qwen3.5-9B GGUF | 9B | no disponible | no disponible | GGUF en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Contenido potencialmente ofensivo: el autor advierte de que el modelo puede generar jerga, expresiones agresivas, sesgos y afirmaciones factualmente incorrectas.
- Alucinación: el diccionario embebido es material de referencia de la jerga, y el autor señala que se produce un uso incorrecto del léxico incluso en conversación normal.
- Errores observados: repeticiones, errores en fechas y cálculos, especialmente en la versión ligera UD-IQ2_XXS.
- Evaluación incompleta: no hay evaluación exhaustiva de rendimiento; las métricas reportadas son internas y de selección de candidatos.
- Restricciones de licencia: los pesos base son Apache-2.0, pero el texto del diccionario conserva los derechos del autor original, lo que limita la redistribución del contenido embebido.
- Dependencia de la plantilla: sobrescribir la plantilla de chat desde la aplicación anula la consulta al diccionario.
- Contexto limitado: solo se han probado 2048 tokens en la variante ligera; no hay datos sobre el resto.
- Idioma: únicamente japonés; no se documenta soporte multilingüe.
- Estado experimental: el propio autor etiqueta el modelo como experimental y no verificado en dispositivos móviles.

## Enlaces

- Hugging Face: https://huggingface.co/kokuren/Hakkyo-Qwen
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base Gemma 4: https://huggingface.co/google/gemma-4-26B-A4B-it
- GGUF de Unsloth (Gemma 4): https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF/tree/c099eb48e663fd284577b04978a94ffccb261841
- GGUF de Unsloth (Qwen3.5-9B): https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/tree/3885219b6810b007914f3a7950a8d1b469d598a5
- Dataset Pierrot-8.94k: https://huggingface.co/datasets/kokuren/Pierrot-8.94k
- Diccionario de jerga (nota del autor original): https://note.com/lunatic_peacock/n/nf506af7901eb
