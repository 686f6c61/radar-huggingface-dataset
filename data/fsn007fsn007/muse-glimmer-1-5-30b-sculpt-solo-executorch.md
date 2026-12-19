# fsn007fsn007/Muse-Glimmer-1.5-30B-Sculpt-solo-ExecuTorch

## Resumen

Muse-Glimmer-1.5-30B-Sculpt-solo-ExecuTorch es una exportación cuantizada a INT4 del modelo base Muse-Glimmer-1.5-30B (Meta) para el backend CUDA de ExecuTorch, publicada por el usuario fsn007fsn007. Añade SculptAttention, un mecanismo de atención dispersa aplicado únicamente en la fase de prefill de las 13 capas de atención global, mientras que las capas de decodificación y de ventana deslizante permanecen sin cambios.

El objetivo es reducir el tiempo hasta el primer token (TTFT) en contextos muy largos (hasta 270.336 tokens) sobre una única GPU de consumo, en concreto una RTX 4090 de 24 GB, manteniendo una caché KV en bf16 y sin decodificación especulativa. El repositorio ocupa 14,5 GB e incluye un fichero `model.pte` (62 MB) y un blob CUDA `aoti_cuda_blob.ptd` (14,37 GB), ambos con hashes SHA-256 publicados.

La relevancia radica en que demuestra que es posible servir un modelo de 30B en INT4 con ventanas de contexto de cientos de miles de tokens en hardware de consumo, a costa de una pérdida de calidad medible en tareas de recuperación con múltiples agujas y distractores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida: 13 capas de atención global con SculptAttention en prefill y capas de ventana deslizante sin modificar; detalles completos del backbone no disponibles |
| Parametros totales | 30B (según el nombre del modelo base; recuento exacto no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 270.336 tokens (máximo de secuencia exportado); 2 secuencias KV máximas |
| Tipos de cuantizacion | INT4 (pesos); caché KV en bf16; activaciones en bfloat16 |
| Idiomas soportados | no disponible (la model card indica "text-only", sin lista de idiomas) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | ExecuTorch: `model.pte` + `aoti_cuda_blob.ptd` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de 30B con un patrón de atención híbrido: 13 capas de atención global y el resto de capas con ventana deslizante. Sobre ese backbone, esta exportación introduce SculptAttention, una atención dispersa que se aplica exclusivamente en el prefill de las capas globales; la fase de decode y las capas de ventana deslizante no se modifican. La exportación se realizó con `--backend cuda`, activaciones bfloat16, caché KV offgraph en bf16 con layout por secuencia, `--max-seq-len 270336`, `--max-kv-seqs 2`, tamaños de forward 1, 2, 4, 8, 16 y 32, y `--max-step-tokens 4096`. Se usó el commit `3c0b0e2a0cee5d5915c3f3c3ab3261b74d01d574` de ExecuTorch más un parche de integración, con torch 2.15.0+cu132 y CUDA 13.2, y receta de fallback PTX (`TORCH_CUDA_ARCH_LIST=8.0`), por lo que compila JIT en el primer arranque.

No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada. La exportación no incluye decodificación especulativa (`--no-dflash`) y difiere del método SculptAttention publicado en tres aspectos: no hay enlazado de n-gramas, no hay cola densa exacta de las últimas 2048 filas del prompt y la selección se hace por cada paso de prefill de 512 filas.

## Capacidades

- Generación de texto en modalidad solo texto (text-only).
- Razonamiento y recuperación de información en contextos muy largos, hasta 270.336 tokens.
- Atención dispersa en prefill para acelerar el TTFT en prompts de decenas o cientos de miles de tokens.
- Inferencia con caché KV en bf16 y dos secuencias KV simultáneas como máximo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (sin lista de idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles; la model card indica explícitamente que es solo texto.
- Ejecución en una única GPU con una petición cada vez (`--concurrency 1`).

## Casos de uso

- Recuperación de aguja en documentos extensos: el modelo permite consultar prompts de hasta 270.336 tokens con una única pasada de prefill; en pruebas de single-needle retrieval con SculptAttention se alcanzó 100/100 entre 32K y 512K, lo que lo hace adecuado para preguntas sobre contratos, expedientes o codebases completos.
- Análisis de repositorios de código de gran tamaño: con ventanas de 130K tokens o más y un TTFT de 22,61 s frente a 33,59 s del gemelo denso, resulta viable indexar y preguntar sobre proyectos enteros en una estación de trabajo con RTX 4090.
- Resumen y extracción de información de corpus legales o académicos: la ventana de 270K tokens permite procesar libros o conjuntos de artículos en una sola llamada, reduciendo la necesidad de pipelines de chunking y recuperación.
- Evaluación de modelos de atención dispersa en investigación: el repositorio incluye receta de exportación, parche y resultados medidos, lo que lo convierte en una referencia reproducible para comparar métodos de atención dispersa frente a un gemelo denso con idénticos flags.
- Servicio local de asistencia sobre documentación técnica: con `muse-inference serve --context 135000` y una sola GPU de consumo, se puede desplegar un endpoint local para consultas sobre manuales extensos sin depender de la nube.
- Prototipado de agentes de contexto largo en entornos con presupuesto de VRAM limitado: la cuantización INT4 y la caché KV en bf16 permiten cargar el modelo en 24 GB, aunque con concurrencia 1 y sin decodificación especulativa.

## Benchmarks y rendimiento

Resultados medidos en una RTX 4090 (24 GB), sin draft, 2 repeticiones, comparados con un gemelo denso con flags idénticos:

| Prompt tokens | Dense bf16 | This export | Ratio |
|---|---|---|---|
| 32.612 | 5,81 s | 5,45 s | 0,94 [0,91; 0,97] |
| 65.168 | 13,35 s | 11,08 s | 0,83 [0,79; 0,87] |
| 129.261 | 33,59 s | 22,61 s | 0,67 [0,67; 0,68] |

Velocidad de decodificación sin cambios entre ambas variantes: 59 / 58 / 55 tokens/s a 32K / 65K / 130K. Un prompt de 260K no cabe con caché KV en bf16 en una tarjeta de 24 GB, ni siquiera en la exportación densa; para esa longitud debe usarse la exportación q4.

Calidad en recuperación: en single-needle retrieval, SculptAttention iguala a la exportación publicada (100/100 entre 32K y 512K). En casos más difíciles (claves distractor, agujas multi-valor y multi-query), la calidad se mantiene cercana al denso pero es inferior: 71-94/100 con la configuración por defecto y 89,5/100 de media sobre los 34 casos. Con el ajuste más denso (presupuesto de expansión x=0,20) se alcanza 99,3/100 con una aceleración menor.

Resultados de la evaluación propia con n=6 casos fáciles y 9 difíciles por celda (puntuación media):

| Longitud | Fácil | Difícil |
|---|---|---|
| 32K | 0,83 | 0,93 |
| 65K | 1,00 | 0,73 |
| 130K | 0,67 | 0,89 |

El gemelo denso obtiene 1,00 en todas las celdas. Las diferencias emparejadas que excluyen el cero son -0,27 a 65K difícil y -0,11 a 130K difícil. No se midió la calidad a 260K.

## Requisitos de hardware

- VRAM estimada: el blob CUDA ocupa 14,37 GB, por lo que el modelo INT4 cabe en una GPU de 24 GB junto con la caché KV en bf16 para prompts de hasta ~130K tokens; a 260K no cabe ni en la variante densa.
- GPU recomendadas: RTX 4090 (24 GB), que es el hardware de referencia de las pruebas; el export usa fallback PTX con `TORCH_CUDA_ARCH_LIST=8.0`, por lo que compila JIT en el primer arranque.
- Cabe en GPU de consumo: sí, en RTX 4090 de 24 GB; no hay datos para tarjetas de menor VRAM.
- Opciones de despliegue: `muse-inference` 0.1.0rc6 con `muse-inference serve --model sculpt_solo/model.pte --port 8765 --context 135000 --prefix-cache-entries 0 --concurrency 1 --no-dflash`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato ExecuTorch.
- Latencia y throughput: TTFT de 5,45 s / 11,08 s / 22,61 s a 32K / 65K / 130K; decodificación de 59 / 58 / 55 tokens/s en esas mismas longitudes; concurrencia 1 y una sola GPU.
- Almacenamiento: repositorio de 14,5 GB; ambos ficheros (`model.pte` y `aoti_cuda_blob.ptd`) deben residir en el mismo directorio y verificarse con `sha256sum -c SHA256SUMS`.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos de la misma categoría. La única referencia directa es el gemelo denso del mismo modelo base sin SculptAttention, con los resultados de la tabla de benchmarks anterior. No hay datos de parámetros, contexto, rendimiento ni licencia de alternativas como para construir una comparativa fiable.

## Limitaciones y advertencias

- Pérdida de calidad con la configuración por defecto: en el conjunto de agujas autogenerado (n=6 fáciles / 9 difíciles por celda) las medias fueron 0,83 / 1,00 / 0,67 en fácil y 0,93 / 0,73 / 0,89 en difícil a 32K / 65K / 130K, frente a 1,00 en todas las celdas del gemelo denso. Las respuestas de aguja única no se pierden, pero las de múltiples agujas pierden valores individuales.
- Las diferencias emparejadas que excluyen el cero son -0,27 a 65K difícil y -0,11 a 130K difícil; la evaluación es de escala reducida y no se ha hecho una evaluación a gran escala de estos casos.
- El ajuste más denso (x=0,20, export `solo_sculpt270_x200`, fuera de esta model card) restaura la calidad a 0,98-1,00 en la misma prueba con el 78 % del TTFT denso a 130K, pero es un único punto sin ajustar.
- Diferencias respecto al método SculptAttention publicado: sin enlazado de n-gramas, sin cola densa exacta de las últimas 2048 filas del prompt y selección por paso de prefill de 512 filas. La calidad a 260K no se midió.
- Solo texto; una GPU y una petición cada vez (concurrencia 1), lo que limita el despliegue en producción con múltiples usuarios.
- Un prompt de 260K no cabe con caché KV en bf16 en 24 GB; hay que usar la exportación q4.
- Riesgo de alucinación y sesgos: no hay información específica en la documentación proporcionada; al ser una cuantización INT4 de un modelo base de 30B, cabe esperar los sesgos y errores del modelo original, pero no se documentan.
- Restricciones de licencia: Apache-2.0, heredada del modelo base `meta-models/Muse-Glimmer-1.5-30B`; ExecuTorch es BSD-3-Clause (Meta Platforms, Inc. y afiliados) y el código de integración es Apache-2.0 según el repositorio y su `NOTICE`.
- El autor declara no estar afiliado ni respaldado por Meta Platforms, Inc.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no incluye lista de idiomas ni detalles de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/fsn007fsn007/Muse-Glimmer-1.5-30B-Sculpt-solo-ExecuTorch
- Repositorio de código, parche y receta de compilación: https://github.com/fsn007fsn007/sculptattention-executorch
- Método SculptAttention y paper: https://github.com/fsn007fsn007/sculptattention
- DOI del paper: https://doi.org/10.5281/zenodo.24794081
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card; sin URL directa en la información proporcionada)
