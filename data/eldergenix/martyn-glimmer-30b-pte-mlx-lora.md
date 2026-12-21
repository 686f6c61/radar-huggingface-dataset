# eldergenix/Martyn-Glimmer-30B-PTE-MLX-LoRA

## Resumen

Martyn-Glimmer-30B-PTE-MLX-LoRA es un adaptador LoRA de rango 8 publicado por el usuario eldergenix sobre el modelo base meta-models/Muse-Glimmer-1.5-30B-ExecuTorch. No es un modelo completo: el archivo principal ocupa 216.319.808 bytes (unos 0,2 GB) y requiere el checkpoint base en formato ExecuTorch (metal-int4-text/model.pte) junto con un decodificador propio que ejecuta la red en Apple MLX y aplica el adaptador GGUF a escala 0,5. El recuento de 30B parámetros pertenece al modelo base, no al adaptador.

El proyecto se orienta a experimentos de generación de texto en inglés y programación en Python sobre un único Mac con Apple Silicon (M3 Max de 36 GB). La model card documenta una evaluación comparativa frente a un adaptador padre compartido, con resultados mixtos (6/12 en el antiguo holdout, 10/10 en regresión original, 6/6 en confirmación adicional) y una prueba de equipo con 5 de 6 reparaciones multi-rol verificadas.

Su relevancia es limitada y muy específica: sirve como referencia reproducible de ajuste fino con LoRA sobre pesos ExecuTorch ejecutados vía MLX en hardware Apple, no como modelo de propósito general. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador) sobre transformer decoder de 52 capas del modelo base; 417 pares de matrices, alpha 16, rango 8 |
| Parametros totales | 30B en el modelo base; el adaptador es un sidecar de 216.319.808 bytes (rango 8) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (contexto probado) |
| Tipos de cuantizacion | Base en Metal INT4 (metal-int4-text/model.pte); adaptador en GGUF |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (adaptador) + ExecuTorch PTE (base); librería MLX |

Otros datos técnicos declarados: escala de runtime 0,5; SHA-256 del adaptador `728064c2507353b2c9e135ecb2881c06b1f241294cca627bd515d5e07ea9c51e`; revisión fijada del base `e290bb1556dce9ffc4d90b19ee819ea3b5ad89f9`.

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 con alpha 16 que se inyecta sobre las 52 capas decoder del modelo base Muse-Glimmer 1.5 30B. El decodificador propio lee los segmentos de tensores nombrados del archivo PTE, ejecuta la red en Apple MLX y suma el adaptador GGUF con escala 0,5. El ejecutable nativo de Muse no carga este sidecar; los coeficientes empaquetados del base permanecen sin cambios.

El entrenamiento documentado consta de dos fases. La primera usó Adam durante 12 pasos con learning rate 5e-5, pérdida sobre respuesta y token de fin, rango 8 y base GGUF congelada. La segunda, una continuación de dos pasos, empleó una solución de fusión de intervalos y su objetivo de enrutamiento con learning rate 5e-7. Ambas fases calcularon gradientes desde el backbone GGUF; la variante transferida se validó después sobre la ruta PTE/MLX. El código de entrenamiento y el protocolo completo están publicados en el repositorio hermano Martyn-Glimmer-30B-GGUF-LoRA.

## Capacidades

- Generación de texto en inglés con presupuesto de 768 tokens por caso en las evaluaciones.
- Programación en Python: la model card incluye ejemplos de generación de funciones (por ejemplo, devolver la última línea no vacía de una cadena).
- Razonamiento con control explícito de esfuerzo mediante el parámetro `reasoning_effort` en la API de chat (valor `low` en el ejemplo).
- Servidor HTTP local sobre socket Unix con endpoints compatibles con la API de chat de OpenAI (`/v1/chat/completions`) y consulta de adaptadores (`/lora-adapters`).
- Soporte de decodificación greedy con temperatura 0.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Reproducción de investigación en ajuste fino LoRA: el repositorio incluye `verify.py`, `serve.py`, manifiesto con hashes y datos de casos, lo que permite replicar el experimento de transferencia de un adaptador GGUF a la ruta PTE/MLX en un Mac Apple Silicon.
- Generación asistida de funciones Python en local: el modelo base cuantizado en INT4 más el adaptador cabe en un M3 Max de 36 GB y genera código con contexto de 8.192 tokens, útil para prototipado offline sin conexión.
- Evaluación de reparaciones de código multi-rol: la model card reporta 5 de 6 reparaciones verificadas en una aplicación de equipo con distintos roles sobre el mismo modelo local, escenario replicable con los datos de `study/`.
- Experimentos de memoria de proyecto y corrección de salidas de herramientas: el estudio documenta 4/4 casos de recuperación de nombres de archivo modificados con memoria de proyecto, frente a 0/3 sin ella.
- Servidor local compatible con OpenAI para integración en herramientas de desarrollo: el endpoint `/v1/chat/completions` sobre socket Unix permite conectar clientes existentes a un modelo local en macOS.
- Benchmarking de latencia en hardware Apple: la model card reporta tiempos de 989,6 s a 1.201,6 s en reparaciones de código con límite de 600 s por caso, útil como referencia de rendimiento en M3 Max.
- Estudio de transferencia entre formatos (GGUF a ExecuTorch/MLX): los resultados 10/10, 6/12 y 6/6 permiten analizar la degradación o conservación de capacidades al cambiar de runtime.

## Benchmarks y rendimiento

Evaluación del adaptador frente al adaptador padre compartido, con presupuesto de 768 tokens, generación greedy y verificación independiente en Python offline:

| Suite de funciones | Padre | Este archivo |
|---|---:|---:|
| Regresión original | 10/10 | 10/10 |
| Antiguo holdout | 6/12 | 6/12 |
| Confirmación adicional | 6/6 | 6/6 |

Otros resultados documentados:

- Experimento inicial de entrenamiento (pertenece al padre): el adaptador GGUF pasó de 3/12 a 6/12 tras entrenar con 40 funciones; excluyendo tres tareas con reglas solapadas, de 3/9 a 4/9. Test pareado bilateral exacto: p = 0,25. Ambos hijos publicados juntos conservaron 35 aciertos y añadieron uno sobre 50 comprobaciones repetidas.
- Experimento con pesos fijos: con memoria de proyecto y corrección de salida de herramientas, hilos nuevos recordaron nombres de archivo cambiados en 4/4 casos elegibles frente a 0/3 en ambas rutas. Ambos runtimes completaron 3/4 reparaciones de código en 600 segundos. El tiempo de esta ruta pasó de 989,6 s a 1.201,6 s, incluyendo un timeout de línea base; la reparación de grafo actualizada tardó 654,0 s.
- Equipo multi-rol: 5/6 trabajos verificados con el mismo modelo local en distintos roles, una escenario por tarea; el bloque de equipo es una línea base sin afirmación de aceleración.
- Transferencia a Metal INT4: 16 de 22 comprobaciones previas siguieron pasando; el formato con conciencia de locale terminó con un stream incompleto.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: al menos 17 GB solo para el archivo base, más espacio para entorno, cachés y swap; el adaptador ocupa 0,2 GB.
- Hardware probado: un único Mac con Apple Silicon M3 Max de 36 GB de memoria unificada.
- Entorno: macOS 26, Metal y Python 3.12; se recomienda ejecutar un solo modelo a la vez.
- No cabe en GPUs consumer de NVIDIA ni se documenta soporte para CUDA, ROCm o CPU x86.
- Despliegue: servidor propio `serve.py` con socket Unix y API compatible con OpenAI; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: tiempos de reparación de código de 654,0 s a 1.201,6 s con límite de 600 s por caso en el estudio; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Martyn-Glimmer-30B-PTE-MLX-LoRA | Adaptador rango 8 sobre base 30B | 8.192 tokens | 10/10, 6/12, 6/6 frente al padre | no disponible | Hugging Face, 0 descargas |
| Martyn-Glimmer-30B-GGUF-LoRA (padre) | Adaptador rango 8 sobre base 30B | no disponible | 10/10, 6/12, 6/6 (mismos resultados en las suites publicadas) | no disponible | Hugging Face (enlace en la model card) |
| Muse-Glimmer-1.5-30B-ExecuTorch (base) | 30B | no disponible | no disponible | no disponible | Hugging Face, revisión fijada |

No se dispone de datos de benchmarks estándar para comparar con modelos de la misma categoría fuera de la familia Martyn/Muse.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el checkpoint base de 17 GB en la revisión exacta `e290bb1556dce9ffc4d90b19ee819ea3b5ad89f9` y el decodificador propio; el ejecutable nativo de Muse no carga el sidecar.
- Solo inglés y experimentos de programación en Python; no hay soporte multilingüe documentado.
- Contexto probado de 8.192 tokens; no se garantiza comportamiento más allá de ese límite.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador ni del modelo base.
- Riesgo de alucinación y código incorrecto: la model card recomienda inspeccionar el código generado y ejecutarlo solo en un invitado aislado.
- Evaluación limitada y con solapamiento: el antiguo holdout ya había informado la selección cuando se ejecutaron las comprobaciones de release; el test pareado del experimento inicial no es significativo (p = 0,25).
- El formato con conciencia de locale terminó con un stream incompleto en la transferencia a Metal INT4.
- Dependencia estricta del entorno: macOS 26, Metal, Python 3.12 y no resolver el symlink ni renombrar la ruta de caché de Hugging Face.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/eldergenix/Martyn-Glimmer-30B-PTE-MLX-LoRA
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-ExecuTorch/tree/e290bb1556dce9ffc4d90b19ee819ea3b5ad89f9
- Paper de investigación: https://doi.org/10.5281/zenodo.25468219
- Pesos: https://huggingface.co/eldergenix/Martyn-Glimmer-30B-PTE-MLX-LoRA/tree/main
- Código fuente y estudio: https://github.com/Eldergenix/Martyn-Glimmer-30B-PTE-MLX-LoRA
- Adaptador complementario: https://huggingface.co/eldergenix/Martyn-Glimmer-30B-GGUF-LoRA
- Tutorial: https://eldergenix.com/portfolio/index.html?view=writing&post=martyn-local-coding
- Datos de casos: https://github.com/Eldergenix/Martyn-Glimmer-30B-PTE-MLX-LoRA/tree/main/study
- Manifiesto: https://github.com/Eldergenix/Martyn-Glimmer-30B-PTE-MLX-LoRA/blob/main/martyn-adapter.json
- Código de entrenamiento: https://github.com/Eldergenix/Martyn-Glimmer-30B-GGUF-LoRA/blob/main/train.py
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
