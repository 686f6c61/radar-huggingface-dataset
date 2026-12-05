# caiovicentino1/Eikos-4B

## Resumen

Eikos-4B es un modelo de decisión tipada (typed-decision) desarrollado por caiovicentino1, afinado a partir de Qwen/Qwen3.5-4B. A diferencia de un modelo generativo convencional, Eikos-4B no produce texto en el momento de la decisión: recibe un estado (evidencia), una pregunta con criterio y un conjunto acotado de opciones etiquetadas, y devuelve en un único forward pass una distribución de probabilidad calibrada sobre esas opciones, junto con un valor de confianza que permite al llamador abstenerse por debajo de un umbral.

El modelo está orientado a finanzas globales, trading y trade finance: aplicación de reglas y políticas (límites de órdenes, márgenes, wash sales, bandas de precio, KYC/AML, políticas de préstamo, créditos documentarios, Incoterms, IVA/GST), sentimiento financiero a nivel de entidad y verificación de respuestas sobre tablas financieras. Soporta tres tipos de pregunta: booleana (sí/no con probabilidad), elección entre N opciones y score ordinal.

Su relevancia radica en el enfoque: sustituye la generación libre por una lectura restringida de logits sobre las letras de las opciones, lo que da salidas estructuradas y auditables, con hasta 100 opciones en un solo paso. Se distribuye como checkpoint único en el layout oficial de Qwen, sin adaptadores ni API externa, bajo licencia MIT, y con soporte para vLLM, transformers y Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet (base Qwen3.5-4B), lectura de logits restringida a etiquetas de opción |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens por defecto en el serving vLLM (`--max-model-len 16384`); entrenado con dossiers de 6k–32k tokens |
| Tipos de cuantizacion | FP8 e INT4 para GPU; MLX 8-bit y 4-bit para Apple Silicon (builds publicados por el autor) |
| Idiomas soportados | Inglés y portugués (entrenados); español retenido por completo como test zero-shot |
| Licencia | MIT |
| Formato de pesos | safetensors (layout oficial Qwen, sin adaptadores) |

## Arquitectura y entrenamiento

Eikos-4B parte de Qwen3.5-4B, un transformer híbrido que combina atención con Gated DeltaNet, lo que explica la necesidad de vLLM ≥ 0.30.0 para un batcheado correcto (con vLLM 0.11 se midieron caídas de 3 a 6 puntos en ítems largos con documento compartido). Sobre esa base se añade un mecanismo de readout: el prompt estructurado en formato SemIf contiene estado, criterio y opciones etiquetadas de A a Z y luego AA, AB, etc. (cada etiqueta un único token); el modelo lee los logits del siguiente token solo sobre esas etiquetas y aplica un softmax con temperatura fija (T = 1 por defecto) para obtener la distribución. Hasta 100 opciones se resuelven en el mismo forward pass; por encima de ese umbral el 4B rinde mejor mediante un torneo cuya ronda final es un único paso.

El entrenamiento es por destilación desde un profesor fuerte (GLM-5.3-Flash con máximo esfuerzo de razonamiento) sobre ítems de decisión generados y etiquetados a ciegas, ítems programáticos exactos, reglas composicionales y dossiers de contexto largo. Se usan señales solo de entrenamiento, desactivadas en inferencia: entropía cruzada suave contra las probabilidades del profesor con permutación del orden de opciones, una pérdida auxiliar sobre la rationale corta del ítem y consistencia de vista EN↔PT (el mismo ítem en dos idiomas debe dar la misma respuesta). El checkpoint publicado es un model soup (promedio de pesos) de dos fine-tunes con datos y semilla comunes: uno con consistencia de vista y otro que añade un objetivo latente estilo JEPA (peso 0.2: invarianza de vista en capas medias, predicción latente de rationale y una cabeza de energía estado–opción).

## Capacidades

- Decisión tipada en un solo forward pass con distribución de probabilidad completa y valor de confianza.
- Tres tipos de pregunta: booleana (sí/no con probabilidad), elección entre N opciones y score ordinal.
- Aplicación de reglas, políticas y rulebooks a casos concretos: límites de órdenes, margen, wash sales, bandas de precio, límites de pago, KYC/AML, políticas de préstamo, créditos documentarios, mapeo de etapas de Incoterms y IVA/GST.
- Sentimiento financiero a nivel de entidad y verificación de respuestas sobre tablas financieras.
- Comprobaciones temporales y numéricas.
- Lectura de imágenes zero-shot (serve v1.3): capturas de pantalla, gráficos, documentos y fotos, a través del codificador visual del modelo base, con el mismo readout de un paso en builds GPU con vLLM.
- Capacidades multilingües limitadas a inglés y portugués en entrenamiento; español solo como prueba zero-shot.
- Abstención controlada por umbral de confianza en el lado del llamador.
- No soporta tool calling ni generación de texto libre en el momento de la decisión (la model card declara `inference: false` en el repo y el diseño excluye la generación en ese punto).

## Casos de uso

- Cumplimiento de límites de órdenes en mesas de trading: se introduce el ticket, el patrimonio y la regla aplicable (por ejemplo, "una orden no puede superar el 50% del patrimonio sin aprobación por escrito") y el modelo devuelve la probabilidad de que la orden cumpla o incumpla, con confianza para escalar a revisión humana.
- Triaje KYC/AML: dado un expediente de cliente y un conjunto de políticas, el modelo evalúa cada criterio como pregunta booleana o de elección y produce una distribución sobre el resultado (aprobado, revisión, rechazado) en un solo paso.
- Verificación de respuestas sobre tablas financieras: se pasa la tabla como estado y una afirmación numérica como pregunta; el modelo puntúa la veracidad y permite descartar respuestas no soportadas antes de publicarlas.
- Mapeo de etapas de Incoterms y créditos documentarios: clasificación de documentos comerciales en etapas normalizadas mediante preguntas de elección con etiquetas acotadas, útil para automatizar la revisión de cartas de crédito.
- Sentimiento financiero a nivel de entidad: extracción de la polaridad sobre una entidad concreta en un texto o informe, con score ordinal y confianza, para alimentar pipelines de señalización.
- Agentes con sesiones largas sobre el mismo estado: con prefix caching en vLLM se pueden lanzar muchas preguntas sobre un mismo dossier (hasta 16k tokens) sin recalcular el prefijo, lo que abarata la evaluación masiva de reglas.
- Lectura de documentos escaneados o capturas: en serve v1.3, el modelo procesa imágenes de documentos y gráficos y responde la misma pregunta tipada sin pipeline OCR separado.
- Despliegue en Apple Silicon para prototipado: builds MLX de 8 y 4 bits permiten probar el flujo de decisión en un portátil antes de pasar a GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones propias con su harness interno (JevBench hard accuracy, error con al menos 90% de confianza y contexto largo, frente a Jev y Laya) y solicitudes de ejecución oficial de JevBench para este modelo y para Eikos-27B-FP8, pero no se incluyen cifras numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: en bfloat16, los 4.659.865.088 parámetros ocupan aproximadamente 9,3 GB de pesos, más overhead de caché KV y del bloque híbrido; el repo pesa 9,3 GB. Los builds FP8 e INT4 reducen el peso a aproximadamente la mitad y a un cuarto, respectivamente.
- GPU recomendadas: A100 40/80 GB, H100 y GPUs de 24 GB en adelante para bfloat16; el autor menciona que un build de 27B deja poco espacio en una GPU de 80–96 GB con `--max-num-seqs 64`, lo que da idea de la presión de caché híbrida en producción.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con bfloat16 o cuantizado; en GPUs de 16 GB conviene usar INT4 o MLX.
- Opciones de despliegue: vLLM ≥ 0.30.0 con `--enable-prefix-caching --mamba-cache-mode align --logprobs-mode processed_logprobs --max-logprobs 600 --dtype bfloat16 --max-model-len 16384 --max-num-seqs 64`; PyTorch/transformers; Apple Silicon vía MLX o MPS. El repo incluye `serve_vllm.sh` y `serve.py` (API compatible con TypeSafe en el puerto 8000).
- Latencia y throughput: no disponible en la información proporcionada. El diseño de un solo forward pass con prefix caching reduce el coste por pregunta cuando muchas consultas comparten estado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eikos-4B | 4,66B | 16.384 (serving) | Decisión tipada con distribución calibrada, finanzas | MIT | Hugging Face, demo ZeroGPU, repo GitHub |
| Eikos-27B | no disponible | no disponible | Misma familia, mayor tamaño, builds FP8 e INT4 | MIT (según model card) | Hugging Face |
| Qwen3.5-4B (base) | ~4B | no disponible | Generación de texto e imagen-texto | según Qwen | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- El modelo aplica reglas a los hechos que recibe; no predice precios ni debe usarse como señal de mercado.
- No genera texto en el momento de la decisión: no sirve para tareas generativas ni para tool calling en ese punto.
- Idiomas: solo inglés y portugués entrenados; el español es una prueba zero-shot y su rendimiento no está garantizado.
- Riesgo de alucinación estructural: aunque la salida es una distribución sobre opciones, la interpretación de la regla y de los hechos depende del prompt; un estado mal formulado produce una decisión mal calibrada.
- La calibración depende de la temperatura (T = 1 por defecto) y del umbral de abstención elegido por el llamador; sin umbral, el modelo siempre devuelve una opción.
- Requiere vLLM ≥ 0.30.0 para batcheado correcto en la arquitectura híbrida Gated DeltaNet; versiones anteriores producen respuestas erróneas en lotes largos.
- El límite de 100 opciones en un solo paso obliga a usar torneos por encima de ese umbral, con coste adicional.
- El repo declara `inference: false` en la model card, lo que puede afectar a la carga automática en algunas herramientas.
- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado por destilación de un profesor, hereda los sesgos de este y de los datos generados.
- Uso comercial permitido por licencia MIT, pero la responsabilidad sobre decisiones financieras recae en el integrador; el modelo no sustituye la revisión humana en contextos regulados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/caiovicentino1/Eikos-4B
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/caiovicentino1/eikos-4b-typed-decisions-demo
- Dataset de entrenamiento: https://huggingface.co/datasets/caiovicentino1/eikos-decisions
- Repositorio de código: https://github.com/caiovicentino/eikos
- Issue de JevBench para Eikos-4B: https://github.com/fstandhartinger/jevbench/issues/116
- Issue de JevBench para Eikos-27B-FP8: https://github.com/fstandhartinger/jevbench/issues/117
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
