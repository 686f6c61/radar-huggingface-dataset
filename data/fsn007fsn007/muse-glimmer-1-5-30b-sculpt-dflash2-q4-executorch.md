# fsn007fsn007/Muse-Glimmer-1.5-30B-Sculpt-dflash2-q4-ExecuTorch

## Resumen

Muse-Glimmer-1.5-30B-Sculpt-dflash2-q4-ExecuTorch es una exportación en formato ExecuTorch para GPU CUDA del modelo base Muse-Glimmer-1.5-30B de Meta, publicada por el usuario fsn007fsn007. La exportación cuantiza los pesos a INT4 (esquema q4_gs32_zpf16 para la caché KV global), habilita un contexto de hasta 1.048.576 tokens, soporta 16 secuencias KV simultáneas e incorpora decodificación especulativa mediante el borrador dflash-2.

La modificación principal respecto a la receta publicada de ExecuTorch es el uso de SculptAttention, un método de atención dispersa (sparse attention) aplicado únicamente a la fase de prefill de las 13 capas de atención global; las 39 capas restantes, la decodificación, los pasos de verificación de dflash y el borrador no se alteran. El objetivo es reducir el coste del prefill en contextos muy largos manteniendo la calidad en recuperación de aguja simple.

La relevancia de esta ficha es doble: por un lado, demuestra que es posible ejecutar un modelo de 30.000 millones de parámetros en INT4 con contexto de un millón de tokens en una única RTX 4090 de 24 GB; por otro, documenta de forma transparente el compromiso entre velocidad y calidad que introduce la atención dispersa en tareas de recuperación multi-aguja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 52 capas de atención (13 globales + 39 de ventana deslizante), según el log de exportación "[sculpt] global layers swapped: 13; kept: 39" |
| Parametros totales | 30B (según nombre del modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (max-seq-len) |
| Tipos de cuantizacion | INT4 con esquema q4_gs32_zpf16 para la caché KV global; activaciones en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ExecuTorch: `model.pte` (93.538.272 bytes) y `aoti_cuda_blob.ptd` (16.130.275.456 bytes) |

## Arquitectura y entrenamiento

La exportación parte de Muse-Glimmer-1.5-30B, un transformer de 30.000 millones de parámetros con 52 capas de atención, de las cuales 13 son de atención global y 39 de ventana deslizante. La caché KV se almacena fuera del grafo (`--use-offgraph-kv-cache`) con diseño por secuencia (`sequence`) y cuantización q4_gs32_zpf16, lo que permite mantener hasta 16 secuencias KV concurrentes con una longitud máxima de 1.048.576 tokens.

El pipeline de inferencia combina dos innovaciones. Primero, SculptAttention, que sustituye la atención densa en el prefill de las 13 capas globales por una selección dispersa por bloques de 512 filas; según la documentación, se omiten el enlazado de n-gramas, la cola densa exacta de las últimas 2048 filas del prompt y la selección se realiza por cada paso de prefill de 512 filas. Segundo, dflash-2, un mecanismo de decodificación especulativa con un borrador que verifica hasta 15 tokens por paso (`--dflash-n-draft 15`, `--max-draft-owners 4`). La exportación se compiló con `--forward-sizes 1,2,4,8,16,32` y `--max-step-tokens 4096`, sobre ExecuTorch commit `3c0b0e2a0cee5d5915c3f3c3ab3261b74d01d574` con el parche `integrate/sculpt_integration.patch`, torch 2.15.0+cu132 y CUDA 13.2. No se dispone de información sobre el dataset de entrenamiento, tokens vistos ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto autoregresiva con ventana de contexto de hasta 1.048.576 tokens.
- Recuperación de información en contexto largo (single-needle retrieval): 100/100 en pruebas de 32K a 512K según el autor.
- Decodificación especulativa con borrador dflash-2 integrada en el runtime.
- Atención dispersa SculptAttention en prefill para las capas globales.
- Procesamiento de hasta 16 secuencias KV concurrentes en el runtime (aunque las pruebas se hicieron con concurrencia 1).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión: no disponibles; el autor indica explícitamente que la exportación es solo texto ("no vision path was built").
- Capacidades de audio: no disponibles.

## Casos de uso

- Análisis de documentos extensos en una sola pasada: el modelo puede procesar prompts de hasta 1.048.576 tokens, lo que permite introducir libros completos, expedientes o bases de código enteras sin trocear. El coste de prefill se reduce entre 1,08x y 3,51x gracias a SculptAttention según la longitud del prompt.
- Recuperación de aguja simple (single-needle) sobre corpus largos: el autor reporta 100/100 de acierto entre 32K y 512K, por lo que es adecuado para localizar un dato concreto dentro de un contexto muy grande cuando la consulta es una única pregunta.
- Asistente de código con contexto de repositorio: con 1M de tokens de contexto se pueden cargar múltiples ficheros y mantener el historial de la sesión; la decodificación especulativa con dflash-2 alcanza 98-116 tokens/s en RTX 4090 según las mediciones del autor.
- Servicio de inferencia en una sola GPU de consumo: la exportación cabe en una RTX 4090 de 24 GB con un pico de 23,1 GB a 260K tokens y 24,8 GB a 512K, lo que permite desplegar un modelo de 30B en INT4 en hardware de gama alta de consumo.
- Procesamiento por lotes de prompts largos en H100 80 GB: con 1M de tokens el prefill baja de 761,6 s a 216,7 s (3,51x) respecto a la exportación publicada, lo que reduce el coste por documento en pipelines offline.
- Evaluación de técnicas de atención dispersa: el repositorio de GitHub y el paper asociado permiten reproducir los experimentos de SculptAttention sobre este export, útil para investigadores que comparan métodos de sparse attention en contexto largo.
- Prototipado de aplicaciones con ExecuTorch: al usar el runtime `muse-inference` 0.1.0rc6 y el formato `.pte`, sirve como base para integrar el modelo en entornos que ya usan el stack de ExecuTorch en CUDA.

## Benchmarks y rendimiento

TTFT (time to first token) con dflash-2 en una RTX 4090 (caché de prefijo desactivada, decodificación greedy, 2 repeticiones), comparando la exportación publicada sin Sculpt con esta exportación:

| Tokens de prompt | Exportación publicada | Esta exportación | Aceleración |
|---|---|---|---|
| 32.612 | 6,28 s | 5,84 s | 1,08x |
| 65.168 | 14,15 s | 11,95 s | 1,18x |
| 129.261 | 34,67 s | 24,32 s | 1,43x |
| ~260.000 | 99,04 s | 51,24 s | 1,93x |

Contextos más largos en una H100 80 GB (una ejecución cronometrada tras un warm-up de longitud completa, sin contar el arranque en frío):

| Tokens de prompt | Exportación publicada + dflash-2 | + Sculpt (por defecto) | Aceleración |
|---|---|---|---|
| 520.906 | 216,46 s | 89,18 s | 2,43x |
| ~1.033.600 | 761,6 s | 216,7 s | 3,51x |

Memoria GPU pico con Sculpt: 24,8 GB a 512K y 28,7 GB a 1M (exportación publicada: 24,0 GB y 28,0 GB). A 260K el pico es de 23,1 GB. La velocidad de decodificación con el borrador es de 98-116 tokens/s en estas ejecuciones, aunque el autor advierte que depende del texto generado y no es evidencia sobre Sculpt.

Calidad: en recuperación de aguja simple, SculptAttention iguala a la exportación publicada (100/100 entre 32K y 512K). En casos más difíciles (claves distractoras, agujas multi-valor y multi-consulta), la calidad se mantiene cerca de la atención densa pero es inferior: 71-94/100 con el ajuste por defecto y 89,5/100 de media sobre los 34 casos. Con el ajuste más denso (x=0,20) se alcanza 99,3/100 con menor aceleración. En experimentos emparejados en bf16, Sculpt por defecto perdió recuperación en prompts multi-aguja difíciles (diferencia emparejada de -0,27 a 65K y -0,11 a 130K). La calidad a 260K no se midió.

## Requisitos de hardware

- VRAM estimada: 23,1 GB a 260K tokens, 24,8 GB a 512K y 28,7 GB a 1M con SculptAttention.
- GPU recomendadas: RTX 4090 (24 GB) para contextos de hasta ~260K; H100 80 GB para contextos de 512K a 1M.
- Cabe en GPU de consumo: sí, en RTX 4090 de 24 GB, siempre que el contexto se mantenga por debajo de ~260K tokens. La exportación se compiló con `TORCH_CUDA_ARCH_LIST=8.0` (receta PTX-fallback), por lo que se compila JIT en el primer arranque en la RTX 4090.
- Opciones de despliegue: runtime `muse-inference` 0.1.0rc6 mediante `muse-inference serve --model sculpt_q4/model.pte --port 8765 --context 270000 --prefix-cache-entries 0 --concurrency 1 --dflash --dflash-n-draft 15`. No se mencionan otras opciones (vLLM, llama.cpp, Ollama, TGI) para este formato `.pte`.
- Latencia y throughput: TTFT de 5,84 s a 32K y 51,24 s a 260K en RTX 4090; 89,18 s a 520K y 216,7 s a 1M en H100. Decodificación de 98-116 tokens/s en RTX 4090 con el borrador dflash-2.
- Restricciones de ejecución: una sola GPU y una petición a la vez (`--concurrency 1`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Sculpt-dflash2-q4-ExecuTorch (esta ficha) | 30B | 1.048.576 | Apache-2.0 | Hugging Face, formato ExecuTorch (.pte + .ptd) | INT4, atención dispersa en prefill, dflash-2 |
| Muse-Glimmer-1.5-30B (exportación publicada de ExecuTorch, sin Sculpt) | 30B | 1.048.576 | Apache-2.0 | Referenciada en la model card | Misma cuantización q4, sin SculptAttention; TTFT de 99,04 s a 260K y 761,6 s a 1M |
| Muse-Glimmer-1.5-30B (modelo base, bf16) | 30B | no disponible | Apache-2.0 | meta-models/Muse-Glimmer-1.5-30B | Pesos sin cuantizar; no ejecutable en RTX 4090 de 24 GB |

No se dispone de datos de benchmarks de terceros ni de comparaciones con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La calidad no es sin pérdidas con el ajuste por defecto: SculptAttention pierde recuperación en prompts multi-aguja difíciles (diferencias emparejadas de -0,27 a 65K y -0,11 a 130K en bf16). El conjunto de evaluación de esta exportación q4 + dflash-2 es pequeño (n=4 fáciles / n=6 difíciles por celda) y los resultados son inconcluyentes por celda, aunque con la misma dirección.
- La calidad a 260K tokens no se midió; la aceleración de 1,93x a esa longitud es solo un resultado de velocidad.
- La tasa de aceptación de dflash-2 no se midió porque el runtime CUDA no expone contador.
- Diferencias respecto al método SculptAttention publicado: sin enlazado de n-gramas, sin cola densa exacta de las últimas 2048 filas del prompt y selección por cada paso de prefill de 512 filas.
- Solo texto: no se construyó ruta de visión.
- Una sola GPU y una petición a la vez; no apto para servir múltiples usuarios concurrentes sin adaptar el runtime.
- No afiliado ni respaldado por Meta Platforms, Inc.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación en la información disponible; al tratarse de un modelo de 30B en INT4 con atención dispersa, se recomienda validar salidas en producción.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: Apache-2.0, heredada del modelo base; el código de integración también es Apache-2.0 y ExecuTorch es BSD-3-Clause. Se debe respetar el aviso de atribución del repositorio GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/fsn007fsn007/Muse-Glimmer-1.5-30B-Sculpt-dflash2-q4-ExecuTorch
- Repositorio de código, parche y receta de compilación: https://github.com/fsn007fsn007/sculptattention-executorch
- Método y paper: https://github.com/fsn007fsn007/sculptattention
- DOI del paper: https://doi.org/10.5281/zenodo.24794081
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card; no se proporciona URL directa)
