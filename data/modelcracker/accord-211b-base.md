# modelcracker/Accord-211B-Base

## Resumen

Accord-211B-Base es un modelo base de investigación de tipo mixture-of-experts (MoE) publicado por el usuario modelcracker, derivado de zai-org/GLM-4.5-Air-Base (MIT) mediante replicación determinista de expertos y enrutamiento dependiente del token. No se aplicó ningún entrenamiento adicional: los pesos provienen íntegramente del pretraining original de GLM-4.5-Air-Base y las copias de expertos añadidas comparten valores numéricos con los originales.

El modelo tiene 46 capas (1 densa y 45 enrutadas) y, tras la expansión en memoria, alcanza 211.080.244.768 parámetros principales (incluyendo embeddings y cabeza de salida), frente a los 106.852.251.264 del modelo original. La expansión añade 6.020 copias de expertos en la red y eleva los slots enrutados por capa a 260 o 264, con 11 o 12 slots enrutados por token y capa (505 llamadas totales por token). El repositorio ocupa 221 GB y almacena cada experto original una sola vez en disco; las copias se crean al cargar con SGLang.

Su relevancia es experimental: sirve para estudiar enrutamiento más ancho y participación de expertos sin coste de entrenamiento, y para evaluar cómo afecta la replicación de expertos al comportamiento del modelo base. Es un artefacto de investigación, sin instruction tuning ni alineación de seguridad, orientado a completación de texto y no a uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GLM-4.5-Air-Base modificado), 46 capas: 1 densa y 45 enrutadas |
| Parametros totales | 211.080.244.768 tras expansión (incluye embeddings y cabeza de salida); 106.852.251.264 originales |
| Parametros activos | No disponible (el modelo declara 11 o 12 slots enrutados por token y capa, 505 llamadas por token, pero no publica el recuento de parámetros activos) |
| Longitud de contexto | 8.192 tokens en el lanzamiento de referencia (límite configurado en serve.sh) |
| Tipos de cuantizacion | No disponible (la referencia usa BF16) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (42 shards de pesos fuente) con código personalizado de expansión y enrutamiento en runtime/ |

## Arquitectura y entrenamiento

Accord-211B-Base parte de GLM-4.5-Air-Base y aplica una expansión determinista: cada experto original se almacena una vez en disco y SGLang instala copias adicionales en memoria al cargar el modelo. La red resultante tiene 128 familias de expertos originales por capa enrutada y entre 260 y 264 slots enrutados por capa, con 1 experto compartido por capa enrutada. La capa densa replica 5.879 canales intermedios y divide los pesos de salida correspondientes entre las dos copias; siete capas dispersas almacenan cuatro filas de router adicionales cada una, aunque el ranking sigue usando las 128 filas originales.

El enrutador original de 128 puntuaciones determina el ranking y los ocho primeros forman el grupo principal. Dos señales gobiernan cuánto reciben los siguientes tres o cuatro candidatos: la brecha entre los puestos ocho y nueve relativa al espaciado de rangos cercanos, y si sus afinidades brutas coinciden antes de aplicar el sesgo de balanceo. El router mantiene una regla absoluta de casi-empate y usa ambas señales para ampliar la participación. El octavo experto cede como máximo una cuarta parte de su peso normalizado; cuando no se transfiere contribución, los slots extra reparten los pesos existentes con copias idénticas, preservando la mezcla prevista salvo redondeo numérico.

No hubo actualizaciones de gradiente tras el pretraining original de GLM. El repositorio incluye los módulos exactos de expansión y enrutamiento (preset `agreement`) y un observador de diagnóstico inactivo bajo ese preset. La evaluación local registró una media no ponderada de 73,5196 en 23 benchmarks y 141.109 registros, con una política de evaluación propia (una respuesta por pregunta, probabilidades de candidato para HellaSwag y una regla de continuación en el token 992 para GPQA-Diamond, MMLU-Pro y SuperGPQA). No se reclama ninguna mejora general sobre el GLM original ni resultado independiente en leaderboards.

## Capacidades

- Generación de texto y completación de prompts en inglés y chino (modelo base, sin instruction tuning).
- Razonamiento y conocimiento general evaluados en 23 benchmarks (MMLU-Pro, GPQA-Diamond, SuperGPQA, HellaSwag, entre otros).
- Enrutamiento ampliado con 11 o 12 slots por token y capa, pensado para experimentar con participación de expertos.
- Servido mediante SGLang con API compatible con OpenAI (`/v1/completions`).
- No incluye tool calling, function calling, modo agente ni capacidades multimodales declaradas.
- No incluye vision, audio ni modo de razonamiento explícito (etiquetas think).
- No dispone de alineación de seguridad ni de ajuste por instrucciones.

## Casos de uso

- Investigación sobre enrutamiento MoE: el modelo permite estudiar cómo la replicación de expertos y el enrutamiento dependiente del token afectan a la mezcla efectiva, comparando el comportamiento con el GLM-4.5-Air-Base original cargando `weights/` con un loader estándar.
- Experimentos de escalado sin entrenamiento: al duplicar parámetros principales mediante copias deterministas, se puede medir el efecto de un mayor número de slots enrutados sobre perplejidad y benchmarks con un coste de cómputo de entrenamiento nulo.
- Evaluación reproducible de benchmarks: el repositorio incluye hashes de runtime y manifiesto de pesos, lo que facilita reproducir la media de 73,5196 en los 23 benchmarks con el harness descrito.
- Estudio de robustez del router: las reglas de casi-empate y las dos señales de participación permiten analizar cuándo el modelo amplía la mezcla y si ello reduce varianza entre ejecuciones.
- Completación de texto en inglés y chino para tareas de investigación lingüística: con contexto de 8.192 tokens y decodificación greedy, sirve para probar continuaciones controladas en entornos de laboratorio.
- Referencia para ingeniería de runtime: el código de expansión en `runtime/expansion.py` y el parche sobre la implementación GLM de SGLang sirven como ejemplo de cómo instalar copias de expertos en memoria sin duplicar el checkpoint en disco.
- Banco de pruebas de despliegue multi-GPU: el lanzador de referencia con 8 H800, tensor parallelism 8 y expert parallelism 4 permite validar configuraciones de paralelismo en un host Linux x86-64 con Docker.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Media no ponderada en 23 benchmarks | 73,5196 |
| Registros evaluados | 141.109 |
| Politica de evaluacion | Una respuesta por pregunta; probabilidades de candidato en HellaSwag; regla de continuacion en token 992 para GPQA-Diamond, MMLU-Pro y SuperGPQA |
| Comparativa con GLM-4.5-Air-Base | No disponible (no se reclama mejora general) |

No se han publicado resultados desglosados por benchmark ni comparaciones independientes en la información disponible. La media de 73,5196 es un resultado propio del proyecto y la suite se usó durante el desarrollo.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 221 GB en disco; en BF16 con 211.080.244.768 parámetros principales, el peso en memoria ronda los 422 GB, más overhead de activaciones y KV cache. No se publica una estimación oficial de VRAM.
- GPU recomendadas: la referencia usó 8 H800 con BF16, tensor parallelism 8 y expert parallelism 4. El lanzador apunta a un host Linux x86-64 con 8 GPU, NVIDIA Container Toolkit, Docker y Python 3.
- GPU de consumo: no cabe en GPU consumer (RTX 4090, 24 GB) ni en configuraciones de una sola GPU de gama alta; requiere un nodo multi-GPU.
- Opciones de despliegue: SGLang mediante `bash serve.sh` con imagen fijada por digest (`infixmodels/sglang`); no se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El lanzamiento de referencia limita el contexto a 8.192 tokens y la concurrencia a 64.
- Almacenamiento: unos 221 GB para el checkpoint más espacio para la imagen de runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Accord-211B-Base | 211,08B tras expansión (106,85B originales) | 8.192 tokens en el lanzador | MIT | Derivado de GLM-4.5-Air-Base con expertos replicados; sin instruction tuning |
| GLM-4.5-Air-Base | 106,85B | No disponible en la información | MIT | Modelo base original de Z.ai; cargando `weights/` con un loader GLM estándar se ejecuta este modelo |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No se proporcionan datos de otros modelos comparables |

## Limitaciones y advertencias

- Modelo base sin instruction tuning ni alineación de seguridad: no debe usarse como asistente conversacional ni en producción sin ajuste posterior.
- Los 211,08B parámetros incluyen parámetros replicados; no representan valores aprendidos de forma independiente, por lo que el recuento no equivale a un modelo de ese tamaño entrenado desde cero.
- El número de slots no es el número de expertos distintos que contribuyen a un token; las copias comparten valores numéricos con los originales.
- Contexto limitado a 8.192 tokens y concurrencia a 64 en el lanzador de referencia.
- Solo inglés y chino; no se declaran otros idiomas.
- La media de 73,5196 proviene de un harness propio con reglas específicas (continuación en token 992, una respuesta por pregunta, probabilidades de candidato en HellaSwag) y la suite se usó durante el desarrollo; no es un resultado de leaderboard independiente.
- El observador de diagnóstico del enrutamiento está inactivo bajo el preset `agreement`.
- Riesgo de alucinación no evaluado en la información disponible; no hay datos de sesgos.
- Requiere revisar el código del lanzador antes de ejecutarlo: descarga una imagen Docker fijada por digest, desactiva descargas dentro del contenedor y enlaza la API a localhost.
- La licencia MIT del modelo deriva de GLM-4.5-Air-Base; el código de SGLang incluido está bajo Apache-2.0 y la imagen de runtime se descarga por separado.
- Este derivado es independiente de Z.ai y no está respaldado por el autor original.

## Enlaces

- Hugging Face: https://huggingface.co/modelcracker/Accord-211B-Base
- Modelo base: https://huggingface.co/zai-org/GLM-4.5-Air-Base
- Revisión del modelo base: https://huggingface.co/zai-org/GLM-4.5-Air-Base/tree/888c873d4eca81f28d0ef420aa2d96457c28b959
- Implementación GLM de SGLang: https://github.com/sgl-project/sglang/blob/e96e96757018ce842d570781ec8312f8c470493b/python/sglang/srt/models/glm4_moe.py
- Imagen de runtime SGLang: https://hub.docker.com/r/infixmodels/sglang
- Ficheros del repositorio citados en la model card: `accord.json`, `weights-manifest.json`, `serve.sh`, `verify.py`, `runtime/expansion.py`, `LICENSE-SGLang`
