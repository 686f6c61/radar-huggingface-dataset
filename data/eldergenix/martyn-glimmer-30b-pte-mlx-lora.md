# eldergenix/Martyn-Glimmer-30B-PTE-MLX-LoRA

## Resumen

Martyn-Glimmer-30B-PTE-MLX-LoRA es un adaptador LoRA de rango 8 (~216 MB) publicado por eldergenix para el modelo base `meta-models/Muse-Glimmer-1.5-30B-ExecuTorch`, en su exportación `metal-int4-text/model.pte` (formato ExecuTorch). El adaptador está pensado para ejecutarse sobre Apple Silicon mediante Apple MLX: un decodificador propio lee los segmentos de tensores del fichero PTE, ejecuta la red en MLX y aplica un adaptador GGUF aparte con escala 0.5.

El objetivo declarado es un flujo de trabajo orientado a código y "reparación" de proyectos (denominado Martyn) con memoria de proyecto y mejor manejo de salidas de herramientas. La model card reporta que, con las mismas pesos sobre un Mac M3 Max de 36 GB, el sistema pasó de un tiempo de espera agotado de 600 s a una reparación verificada en 548 s, y de 1/2 a 2/2 reparaciones verificadas dentro de los límites de tiempo registrados. Es relevante para quien quiera evaluar adaptadores LoRA sobre pesos ExecuTorch cuantizados a INT4 en entornos locales de Apple, aunque el alcance experimental es reducido y no hay licencia declarada.

El repositorio ocupa 0,2 GB y el adaptador declarado pesa 216 MB. El alcance del recuento de parámetros no está verificado, por lo que no debe inferirse el tamaño de los pesos ni la VRAM a partir del nombre "30B".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 8 sobre modelo base transformer (52 capas de decodificador, 417 pares de matrices, alpha 16, según model card); modelo base en formato ExecuTorch |
| Parametros totales | No disponible (el recuento no está verificado; el nombre del modelo indica 30B, pero no debe inferirse tamaño de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens (contexto probado según model card) |
| Tipos de cuantizacion | Base: Metal INT4 (metal-int4-text/model.pte); adaptador: GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (adapter.gguf) para el adaptador; base en ExecuTorch (.pte) |
| Escala de inferencia | 0.5 |
| Biblioteca | MLX |
| Tamaño del repo | 0,2 GB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B-ExecuTorch |
| Relación con el modelo base | adapter |
| SHA-256 (model card) | 728064c2507353b2c9e135ecb2881c06b1f241294cca627bd515d5e07ea9c51e |

## Arquitectura y entrenamiento

Según la model card, se trata de un adaptador LoRA de rango 8 con alpha 16 aplicado sobre 52 capas de decodificador y 417 pares de matrices del modelo base Muse-Glimmer 1.5 30B. El modelo base se usa en su exportación ExecuTorch, en concreto `metal-int4-text/model.pte`, fijada a una revisión concreta. El decodificador asociado lee del PTE los segmentos de tensores con nombre, ejecuta la red con Apple MLX y añade un adaptador GGUF separado con escala 0.5. Los coeficientes empaquetados del modelo base permanecen sin modificar.

El entrenamiento partió de un backbone GGUF congelado, con Adam, 12 pasos iniciales, tasa de aprendizaje 5e-5, pérdida sobre tokens de respuesta y de fin de token, y rango 8; hubo una continuación de dos pasos. La model card indica que la evaluación mide cómo el adaptador obtenido sobre el backbone GGUF retiene rendimiento al aplicarse sobre la exportación ExecuTorch en MLX. La evaluación se hizo con prompts en inglés y código Python, con presupuesto de 768 tokens de finalización, generación greedy y comprobaciones Python offline independientes. El ejecutable nativo de Muse no carga este sidecar.

## Capacidades

- Generación de texto en inglés con foco en código Python.
- Resolución de tareas de "reparación" de código con memoria de proyecto, según la descripción del autor.
- Manejo mejorado de salidas de herramientas (tool output) frente a la versión anterior descrita.
- Ejecución sobre Apple Silicon con Apple MLX sobre pesos ExecuTorch INT4.
- Compatibilidad con una API estilo servidor local mediante socket Unix y endpoint `/v1/chat/completions` con parámetros como `temperature`, `reasoning_effort` y `max_tokens`.
- No se declaran capacidades de visión, audio, multimodalidad, tool calling nativo ni razonamiento multi-paso adicionales más allá de las anteriores.

## Casos de uso

- Reparación local de proyectos Python: el adaptador se aplica sobre la exportación ExecuTorch INT4 en un Mac con Apple Silicon y se usa para generar funciones que pasan comprobaciones offline; en la model card se reportan reparaciones verificadas en plazos registrados.
- Asistencia de código en entorno de escritorio Apple: se ejecuta un servidor local con socket Unix y el endpoint de chat completions para enviar prompts de programación en inglés sin salida a la red.
- Evaluación de adaptadores LoRA sobre pesos ExecuTorch: se puede reproducir el `verify.py` y el manifiesto con hashes para comparar el comportamiento del adaptador sobre el paquete PTE frente al backbone GGUF.
- Pruebas de transferencia entre formatos: sirve para medir cuánto rendimiento retiene un LoRA entrenado en GGUF al aplicarse a la exportación ExecuTorch en MLX.
- Investigación reproductible en Apple Silicon: el repositorio incluye datos del estudio (`study/`) con casos fallidos y un flujo de verificación; es útil para experimentos controlados en un M3 Max de 36 GB.
- Regresión de funciones Python: el adaptador se evalúa con pruebas de regresión original (10/10) y comprobaciones adicionales (6/6) con presupuesto de 768 tokens y generación greedy.
- No se recomienda para producción multilingüe ni para tareas distintas del código en inglés, dado el alcance declarado de la evaluación.

## Benchmarks y rendimiento

Resultados reportados en la model card para el adaptador frente a su adaptador padre, con presupuesto de 768 tokens, generación greedy y comprobaciones Python offline:

| Suite de funciones | Padre | Este fichero |
|---|---:|---:|
| Regresión original | 10/10 | 10/10 |
| Antiguo holdout | 6/12 | 6/12 |
| Confirmación adicional | 6/6 | 6/6 |

Comparativa de aplicación (model card; ambos sobre un M3 Max de 36 GB):

| Benchmark de aplicación | Antes | Después |
|---|---:|---:|
| Etiquetas multimedia repetidas | Tiempo agotado a 600 s | Verificado en 548 s |
| Nombre de fichero correcto en chat nuevo | 0/1 elegible | 2/2 elegible |
| Reparaciones verificadas bajo límites de tiempo registrados | 1/2 | 2/2 |
| Reparaciones verificadas en 10 minutos | 1/2 | 1/2 |

Otros datos de la model card: la reparación de grafo actualizada tardó 654 s frente a 389 s; el tiempo total de aplicación para dos reparaciones pasó de 989,6 a 1.201,6 s. En un baseline multiagente separado, Martyn verificó 5/6 reparaciones usando este modelo para inspección, pruebas, edición y revisión, y un intento de formato numérico terminó con flujo incompleto. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia sobre Apple Silicon: la model card indica un Mac M3 Max de 36 GB con macOS 26, Metal y Python 3.12.
- Espacio en disco: al menos 17 GB para el fichero base `metal-int4-text/model.pte`, más espacio para entorno, cachés y swap; el adaptador ocupa 216 MB y el repositorio 0,2 GB.
- VRAM o memoria unificada: no disponible de forma explícita; los 17 GB del fichero base y el M3 Max de 36 GB son las únicas cifras indicadas.
- GPU recomendadas: Apple Silicon con Metal (probado en M3 Max de 36 GB). No se mencionan A100, H100, RTX 4090 ni otras GPU.
- Opciones de despliegue: el flujo propio del repositorio con `serve.py` sobre socket Unix y endpoint `/v1/chat/completions`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Notas de ejecución: ejecutar un solo modelo a la vez; preservar la ruta de la caché de Hugging Face devuelta por el comando; no resolver el symlink ni renombrar la exportación.
- Latencia y throughput: no disponible de forma directa; la model card reporta tiempos de reparación (548 s, 654 s, 389 s) y el total de 1.201,6 s para dos reparaciones, no tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Martyn-Glimmer-30B-PTE-MLX-LoRA | Adaptador LoRA rango 8 (~216 MB); base 30B en el nombre, recuento no verificado | 8.192 tokens probados | Regresión 10/10, holdout 6/12, confirmación 6/6 | No disponible | Hugging Face, 119 descargas |
| Adaptador padre de Martyn | Adaptador LoRA; parámetros no disponibles | No disponible | Regresión 10/10, holdout 6/12, confirmación 6/6 | No disponible | Referido en la model card |
| `eldergenix/Martyn-Glimmer-30B-GGUF-LoRA` (adaptador complementario) | Adaptador LoRA sobre backbone GGUF; parámetros no disponibles | No disponible | No disponible | No disponible | Hugging Face (enlace en la model card) |
| Muse-Glimmer 1.5 30B ExecuTorch (modelo base) | 30B (según nombre); recuento no disponible | No disponible; el adaptador se probó a 8.192 tokens | No disponible | No disponible | Hugging Face, revisión fijada en la model card |

Los modelos comparables más directos son el adaptador padre y el adaptador complementario GGUF del mismo autor; no hay datos de otros modelos de terceros en la información disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Solo inglés y código Python en la evaluación declarada; no hay datos de otros idiomas ni de otras tareas.
- El contexto probado es de 8.192 tokens; no se garantiza comportamiento fuera de ese rango.
- El adaptador requiere el fichero base `metal-int4-text/model.pte` en una revisión concreta y un decodificador propio; el ejecutable nativo de Muse no lo carga.
- La evaluación del holdout antiguo fue informada por selección previa, según la propia model card, por lo que los resultados de holdout tienen sesgo de selección; además, la reparación de grafo empeoró en tiempo (654 s frente a 389 s).
- Riesgo de alucinación y corrección del código generado: la model card recomienda inspeccionar el código generado y ejecutarlo solo en un entorno invitado aislado.
- Los datos de la evaluación son reducidos (por ejemplo, 1/2 o 2/2 casos), por lo que no deben extrapolarse a producción.
- No se dispone de ningún benchmark estándar público (MMLU, HumanEval, GSM8K) para respaldar comparaciones generales.
- No hay información sobre sesgos demográficos o lingüísticos.
- En el baseline multiagente, un intento de formato numérico terminó con flujo incompleto.
- El alcance de recuento de parámetros no está verificado; no debe derivarse VRAM del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/eldergenix/Martyn-Glimmer-30B-PTE-MLX-LoRA
- Pesos: https://huggingface.co/eldergenix/Martyn-Glimmer-30B-PTE-MLX-LoRA/tree/main
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-ExecuTorch/tree/e290bb1556dce9ffc4d90b19ee819ea3b5ad89f9
- Adaptador complementario: https://huggingface.co/eldergenix/Martyn-Glimmer-30B-GGUF-LoRA
- Artículo de investigación: https://doi.org/10.5281/zenodo.25468219
- Código fuente y estudio: https://github.com/Eldergenix/Martyn-Glimmer-30B-PTE-MLX-LoRA
- Datos del estudio: https://github.com/Eldergenix/Martyn-Glimmer-30B-PTE-MLX-LoRA/tree/main/study
- Manifiesto: https://github.com/Eldergenix/Martyn-Glimmer-30B-PTE-MLX-LoRA/blob/main/martyn-adapter.json
- Tutorial: https://eldergenix.com/portfolio/index.html?view=writing&post=martyn-local-coding
- Hugging Face CLI: https://huggingface.co/docs/huggingface_hub/guides/cli
