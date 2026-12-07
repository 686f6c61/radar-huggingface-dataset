# Catmeow233/6767-Model

## Resumen

TLC-2B es un modelo de lenguaje causal bilingüe (chino e inglés) desarrollado por Catmeow233 bajo el identificador 6767-Model. Se trata de un modelo de arquitectura transformer con mezcla de expertos (MoE) a nivel de idioma: almacena dos conjuntos de expertos SwiGLU, uno para chino y otro para inglés, y un router denominado CREST selecciona una sola ruta de ejecución por prompt. El checkpoint publicado corresponde a un modelo base preentrenado desde inicialización aleatoria, sin ajuste por instrucciones.

El modelo tiene 24 capas, anchura 2.048, 16 cabezas de consulta y 4 cabezas KV, con un vocabulario compartido de 16.384 tokens y embeddings atados entre entrada y salida. Almacena 2.021.754.880 parámetros totales, de los cuales cada ruta activa utiliza 1.153.533.952 (sin contar el router y el calibrador de salida). El contexto de generación está limitado a 1.024 tokens en total entre prompt y continuación.

Este checkpoint representa el punto de 1.000 millones de posiciones objetivo de entrenamiento (500 millones en chino y 500 millones en inglés), entrenado en una única RTX 5090. El autor indica que hay un entrenamiento continuado de 5,70 mil millones de tokens en curso, por lo que este paquete es una vista previa orientada a reproducir el entrenamiento en una sola GPU, verificar el aislamiento de expertos y comparar el comportamiento del router, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con mezcla de expertos por idioma (dos conjuntos SwiGLU), router CREST y calibrador de salida SPARC |
| Parametros totales | 2.021.754.880 (sin router ni calibrador) |
| Parametros activos | 1.153.533.952 por ruta de experto |
| Longitud de contexto | 1.024 tokens (prompt + continuación) |
| Tipos de cuantizacion | No disponible (pesos en BF16 con tensores de normalización, frecuencias rotatorias y router en FP32; se admite carga en FP32 para CPU) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors con código personalizado (requiere trust_remote_code) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 24 capas con anchura 2.048, 16 cabezas de atención y 4 cabezas KV (GQA), con dimensión intermedia de 5.888 en cada experto SwiGLU. La innovación principal es la separación de expertos por idioma: el modelo almacena dos juegos completos de expertos y el router CREST selecciona uno solo por prompt, usando hasta los primeros 32 tokens no de relleno para decidir y manteniendo esa elección durante toda la generación. El router puede forzarse pasando `expert_id=0` (chino) o `expert_id=1` (inglés). Además, un calibrador de salida SPARC se aplica por defecto a los logits y puede desactivarse con `apply_sparc=False`.

El entrenamiento se realizó en una sola RTX 5090: primero 500 millones de posiciones de entrenamiento conjunto alternando chino e inglés, y después, con el tronco congelado, 250 millones adicionales para cada experto (chino e inglés). Las matrices se optimizaron con Muon y los embeddings y parámetros de normalización con AdamW durante la fase conjunta. El total de actualizaciones fue de 11,601 horas, y 13,004 horas contando evaluación, checkpoints y recuperación, con un pico de memoria asignada de 24,569 GiB. El autor reporta que, en un experimento controlado independiente de 20 millones de parámetros, una variante densa con Muon y almacenamiento compartido obtuvo menor NLL en ambos paneles de idioma, lo que acota la evidencia a favor del diseño MoE por idioma.

## Capacidades

- Generación de texto por continuación de prompt en chino e inglés, en modo base (sin instrucciones).
- Selección automática de experto por idioma mediante el router CREST, o selección manual con `expert_id`.
- Evaluación de perplejidad (NLL) por idioma y por punto de entrenamiento.
- Soporte de generación con caché (`use_cache=True`) y generación por lotes con padding a la izquierda.
- Cálculo de pérdida enmascarada: con `labels` y enrutamiento ciego, solo se computan objetivos tras los primeros 32 tokens válidos.
- No dispone de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües limitadas a chino e inglés; no se declaran otros idiomas.

## Casos de uso

- Reproducción de entrenamiento en una sola GPU: el checkpoint permite replicar el pipeline de 500M + 250M + 250M en una RTX 5090, con métricas de NLL y tiempos documentados, para validar recetas de entrenamiento de bajo presupuesto.
- Investigación sobre aislamiento de expertos: al poder fijar `expert_id`, se puede medir si cada experto mantiene competencia en su idioma y comparar el enrutamiento forzado frente al ciego en paneles bilingües.
- Estudio de routers y calibradores: la posibilidad de desactivar SPARC y de forzar la ruta permite aislar el efecto del calibrador de salida y del router en la distribución de logits.
- Evaluación de modelos base pequeños: sirve como referencia de 2B parámetros con 1B de posiciones objetivo para comparar curvas de aprendizaje y perplejidad en chino e inglés.
- Docencia y experimentación con MoE: la separación limpia de dos expertos y un router simple facilita explicar y medir el comportamiento de una mezcla de expertos sin infraestructura grande.
- Pruebas de continuación de texto controladas: para experimentos de generación con prompts cortos en chino o inglés donde se quiera una ruta de experto determinista y resultados reproducibles.

## Benchmarks y rendimiento

El autor publica NLL por idioma en cuatro puntos de entrenamiento, medido en nat por token objetivo sobre 64 documentos por idioma, con prefijo de 32 tokens y 97 objetivos puntuados.

| Punto de entrenamiento | NLL chino | NLL inglés | Aciertos de enrutamiento ciego (zh / en) |
|---|---:|---:|---|
| 250M | 3,79998 | 3,55608 | 64/64 · 64/64 |
| 500M | 3,41512 | 3,23744 | 64/64 · 64/64 |
| 750M | 3,10931 | 3,23744 | 64/64 · 64/64 |
| 1B (publicado) | 3,10931 | 3,03038 | 64/64 · 64/64 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas de repetición en 16 prompts por idioma con hasta 128 tokens nuevos: proporción de cuádruplas repetidas del 70,6% en chino y 82,7% en inglés con decodificación greedy, y del 47,1% y 30,2% respectivamente con muestreo de núcleo.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento usó un pico de 24,569 GiB en una RTX 5090; la inferencia en BF16 requiere aproximadamente 4,1 GB de pesos más memoria de activaciones y caché KV, por lo que cabe holgadamente en GPUs de 8-12 GB.
- GPU recomendadas: RTX 5090 (entorno de referencia del autor), RTX 4090, A100 y H100 para despliegues con mayor paralelismo; también se documenta ejecución en CPU con `dtype=torch.float32`.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM en BF16.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (entorno validado con PyTorch 2.11.0, Transformers 5.18.0, Tokenizers 0.23.2 y Safetensors 0.8.0). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, y el código personalizado dificulta su uso en esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| TLC-2B (6767-Model) | 2,02B totales / 1,15B activos | 1.024 | zh, en | MIT | Base preentrenado, MoE por idioma, sin benchmarks estándar |
| Qwen2.5-1.5B | 1,54B | 32.768 | multilingüe | Apache 2.0 | Base e instruct, benchmarks publicados |
| SmolLM2-1.7B | 1,71B | 8.192 | mayoritariamente inglés | Apache 2.0 | Base e instruct, benchmarks publicados |
| TinyLlama-1.1B | 1,10B | 2.048 | inglés | Apache 2.0 | Base e instruct, benchmarks publicados |

La comparación con modelos de tamaño similar es limitada: TLC-2B no publica resultados en benchmarks estándar, su contexto es de 1.024 tokens y su entrenamiento (1B de posiciones objetivo) es muy inferior al de las alternativas citadas. Su interés es de investigación en enrutamiento por idioma, no de rendimiento bruto.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue instrucciones ni mantiene conversaciones de forma fiable.
- Repetición elevada: el autor reporta hasta un 82,7% de cuádruplas repetidas en inglés con decodificación greedy y un 70,6% en chino.
- Errores factuales y aritméticos evidentes en las evaluaciones de generación a pequeña escala, según el propio autor.
- Contexto muy corto (1.024 tokens en total) y sin soporte declarado para otros idiomas distintos del chino y el inglés.
- Requiere `trust_remote_code=True`, lo que ejecuta código Python del repositorio; debe auditarse antes de usarlo en entornos de producción.
- El checkpoint corresponde a una vista previa de 1B de posiciones objetivo; el autor indica que hay un entrenamiento continuado de 5,70B de tokens en curso, por lo que los pesos y métricas pueden quedar obsoletos.
- La evidencia sobre la ventaja del diseño MoE por idioma es limitada: en un experimento controlado de 20M de parámetros, la variante densa obtuvo menor NLL en ambos idiomas.
- Licencia MIT: permite uso comercial y modificación, pero sin garantías; el autor no ofrece soporte ni compromisos de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Catmeow233/6767-Model
- Documento técnico del autor (referenciado en la model card): TECHNICAL_DRAFT.md dentro del repositorio
- Licencia MIT: LICENSE dentro del repositorio
