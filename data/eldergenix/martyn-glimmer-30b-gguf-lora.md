# eldergenix/Martyn-Glimmer-30B-GGUF-LoRA

## Resumen

Martyn-Glimmer-30B-GGUF-LoRA es un adaptador LoRA de rango 8 publicado por eldergenix (usuario de Hugging Face) sobre el modelo base cuantizado AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF. No es un modelo completo: el archivo distribuido ocupa 216.319.808 bytes (unos 206 MiB) y requiere el checkpoint base Q4_K_M para funcionar. El nombre "30B" corresponde al modelo base, no al adaptador.

El adaptador está orientado a experimentos de programación en Python y texto en inglés, ejecutados en un único Mac con Apple Silicon M3 Max de 36 GB. Según la model card, añade correcciones en coma flotante sobre el modelo cuantizado en tiempo de inferencia mediante llama.cpp, con una arquitectura de 52 capas de decodificador, 417 pares de matrices y alpha 16.

Su relevancia es limitada y experimental: se trata de un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada, y con una evaluación basada en conjuntos de funciones muy pequeños (28 comprobaciones repetidas) cuyo resultado principal es 20 de 28 frente a un adaptador padre. No hay datos publicados sobre arquitectura del modelo base, número de parámetros activos, longitud de contexto nativa ni benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 8 sobre un modelo base de 52 capas de decodificador (417 pares de matrices, alpha 16) |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 30B en el repositorio, pero el recuento no está verificado |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 8.192 tokens (contexto probado en la model card); no se indica el máximo nativo del base |
| Tipos de cuantizacion | El adaptador se distribuye en GGUF; el base requerido es Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (adaptador LoRA); el base es GGUF Q4_K_M |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 8 con alpha 16 y escala de ejecución 1, aplicado sobre un backbone GGUF congelado. La model card indica 52 capas de decodificador y 417 pares de matrices. El entrenamiento inicial usó el optimizador Adam durante 12 pasos con tasa de aprendizaje 5e-5, pérdida sobre tokens de respuesta y de fin, y el backbone GGUF congelado. Una continuación en dos pasos empleó una solución de fusión de intervalos y su objetivo de enrutamiento, con tasa de aprendizaje 2,5e-5. En ambos casos los gradientes provienen del backbone GGUF.

No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card menciona que la variante de transferencia se comprobó después en la ruta PTE/MLX, y que el backbone de entrenamiento era un modelo "uncensored" (la frase queda cortada en el texto disponible). El adaptador añade correcciones en coma flotante al modelo cuantizado en el momento de la inferencia, una técnica que permite ajustar un modelo GGUF sin recalcular los pesos cuantizados.

## Capacidades

- Generación de texto en inglés y experimentos de programación en Python.
- Aplicación de correcciones en coma flotante sobre un modelo base cuantizado en GGUF mediante llama.cpp.
- Ejecución como adaptador LoRA cargado junto al modelo base con `llama-server --lora`.
- Compatibilidad con el servidor HTTP de llama.cpp y su API compatible con OpenAI (`/v1/chat/completions`).
- Soporte de `reasoning_effort` en la petición (la model card usa el valor `low`).
- No se documentan capacidades de visión, audio, tool calling, agentes ni razonamiento multi-paso más allá de lo que herede del modelo base, que no está descrito en la información disponible.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Experimentación local de adaptadores LoRA sobre modelos cuantizados: el adaptador permite probar ajustes de bajo rango sobre un GGUF Q4_K_M sin reentrenar el modelo completo, usando llama.cpp en un Mac con Apple Silicon.
- Investigación reproducible de código en Python: la model card incluye un protocolo de reproducción (`REPRODUCE.md`) y un script de entrenamiento (`train.py`) para repetir los experimentos de funciones y comprobar los resultados.
- Evaluación comparativa de adaptadores: el estudio compara este adaptador con un adaptador padre sobre 28 comprobaciones repetidas, lo que sirve como plantilla para diseñar comparaciones controladas de ajustes LoRA.
- Pruebas de verificación de integridad de artefactos: el repositorio incluye `verify.py` y un manifiesto con hashes SHA-256 de ambos checkpoints, útil para validar descargas en pipelines de investigación.
- Servidor local de generación de código: mediante `llama-server` con la API compatible con OpenAI, se puede levantar un endpoint local en `127.0.0.1:8080` para pruebas de generación de funciones Python con temperatura 0 y presupuesto de 768 tokens.
- Estudio de memoria de proyecto y corrección de herramientas: la model card describe un experimento con memoria de proyecto y corrección de salida de herramientas en hilos nuevos, con 4/4 casos elegibles recordando nombres de archivo cambiados frente a 0/3 en las dos rutas comparadas.
- Benchmarking de latencia en Apple Silicon: el estudio reporta tiempos de 354,2 s a 326,8 s para dos reparaciones verificadas por brazo, útil como referencia de rendimiento en M3 Max de 36 GB.

## Benchmarks y rendimiento

Los únicos datos disponibles son las comprobaciones de funciones del estudio propio, con presupuesto de 768 tokens por caso, generación greedy y verificación independiente en Python offline. La model card advierte que el antiguo holdout ya había informado la selección cuando se ejecutaron estas comprobaciones.

| Suite de funciones | Adaptador padre | Este archivo |
|---|---:|---:|
| Regresión original | 10/10 | 10/10 |
| Desarrollo | 3/6 | 3/6 |
| Antiguo holdout | 6/12 | 7/12 |
| Confirmación adicional | 6/6 | 6/6 |

Datos adicionales del estudio:

- Experimento inicial de entrenamiento: el adaptador GGUF pasó de 3/12 en el base a 6/12 tras entrenar con 40 funciones. Excluyendo tres tareas con reglas solapadas, el resultado fue 3/9 y 4/9. La prueba pareada exacta de dos colas para la comparación completa dio p = 0,25.
- Los dos hijos publicados juntos conservaron 35 aciertos y añadieron uno sobre 50 comprobaciones repetidas.
- Experimento con pesos fijos: con memoria de proyecto y corrección de salida de herramientas, hilos nuevos recordaron nombres de archivo cambiados en 4/4 casos elegibles frente a 0/3 en ambas rutas. Ambos runtimes completaron 3/4 reparaciones de código en 600 segundos.
- Línea base del equipo en esta ruta: 1/6 reparaciones completadas; tres peticiones devolvieron HTTP 400 y dos objetivos quedaron bloqueados. La model card aclara que es una línea base, sin afirmación de mejora de velocidad.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: al menos 17 GB solo para el archivo base Q4_K_M, más espacio para el entorno, cachés y swap. El adaptador añade unos 206 MiB.
- GPU recomendadas: la model card está probada en un Apple Silicon Mac con M3 Max de 36 GB. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no hay datos específicos; el requisito de 17 GB para el base Q4_K_M sugiere que necesita más memoria que una GPU de consumo típica de 16 GB, salvo configuraciones con memoria unificada o descarga parcial.
- Opciones de despliegue: llama.cpp (distribución b13489 para Apple Silicon), con `llama-server` y carga del adaptador mediante `--lora`. La model card indica ejecutar un modelo a la vez, `--offline`, `--no-webui`, `--ctx-size 8192`, `--parallel 1`, `--jinja` y `--reasoning-effort low`.
- Latencia y throughput: no se reportan valores de tokens por segundo. El estudio menciona tiempos de 354,2 s a 326,8 s para dos reparaciones verificadas por brazo y que el caso de medios fue más rápido y el de grafo más lento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el estudio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Martyn-Glimmer-30B-GGUF-LoRA (este) | Adaptador LoRA rango 8 sobre base 30B no verificado | 8.192 tokens probados | 20/28 comprobaciones repetidas | No disponible | Hugging Face, 0 descargas, 0 likes |
| Adaptador padre (mismo repositorio de estudio) | Adaptador LoRA sobre el mismo base | No disponible | 19/28 comprobaciones repetidas | No disponible | Referenciado en la model card |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF (base) | 30B según el nombre del repo, no verificado | No disponible | 3/12 en el experimento inicial | No disponible | Hugging Face |
| Martyn-Glimmer-30B-PTE-MLX-LoRA (adaptador complementario) | Adaptador LoRA | No disponible | No disponible | No disponible | Hugging Face |

No hay datos suficientes para comparar con modelos de la misma categoría fuera del ecosistema del propio estudio.

## Limitaciones y advertencias

- El adaptador no funciona sin el modelo base AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF en versión Q4_K_M; el archivo de 216.319.808 bytes es solo el LoRA.
- La muestra de evaluación es muy pequeña (28 comprobaciones repetidas), las familias de tareas se solapan y el estudio no incluye cualificación de seguridad ni de despliegue.
- El antiguo holdout ya había informado la selección antes de las comprobaciones de release, lo que introduce sesgo de selección.
- La prueba estadística del experimento inicial dio p = 0,25, es decir, no significativa.
- El modelo base se describe como "uncensored", lo que implica ausencia de filtros de seguridad; no se ha evaluado su comportamiento en producción.
- Solo se declara inglés; no hay datos de otros idiomas.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- El contexto probado es de 8.192 tokens; no se conoce el máximo nativo del base.
- La model card recomienda inspeccionar el código generado antes de usarlo y ejecutarlo solo en un entorno aislado.
- El repositorio tiene 0 descargas y 0 likes, y el recuento de parámetros del base no está verificado.
- El adaptador está probado únicamente en Apple Silicon con una distribución concreta de llama.cpp (b13489); no hay validación en otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/eldergenix/Martyn-Glimmer-30B-GGUF-LoRA
- Modelo base: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Revisión concreta del base: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF/tree/8ef2a4b676103e8541a885c86f28203a9b0e49d4
- Pesos del adaptador: https://huggingface.co/eldergenix/Martyn-Glimmer-30B-GGUF-LoRA/tree/main
- Adaptador complementario PTE/MLX: https://huggingface.co/eldergenix/Martyn-Glimmer-30B-PTE-MLX-LoRA
- Artículo de investigación (DOI): https://doi.org/10.5281/zenodo.25468219
- Código y estudio: https://github.com/Eldergenix/Martyn-Glimmer-30B-GGUF-LoRA
- Protocolo de reproducción: https://github.com/Eldergenix/Martyn-Glimmer-30B-GGUF-LoRA/blob/main/REPRODUCE.md
- Script de entrenamiento: https://github.com/Eldergenix/Martyn-Glimmer-30B-GGUF-LoRA/blob/main/train.py
- Manifiesto del adaptador: https://github.com/Eldergenix/Martyn-Glimmer-30B-GGUF-LoRA/blob/main/martyn-adapter.json
- Datos de casos del estudio: https://github.com/Eldergenix/Martyn-Glimmer-30B-GGUF-LoRA/tree/main/study
- Tutorial: https://eldergenix.com/portfolio/index.html?view=writing&post=martyn-local-coding
- Distribución de llama.cpp b13489: https://github.com/ggml-org/llama.cpp/releases/tag/b13489
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
