# hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit

## Resumen

kanana-2-o-1.3b-Uncensored MLX 6-bit es una cuantizacion de 6 bits en formato MLX del modelo hletrd/kanana-2-o-1.3b-Uncensored, a su vez derivado de la familia Kanana 2 de Kakao (arquitectura step3p5). El autor de esta version, hletrd, aplica una cuantizacion post-entrenamiento agresiva pero de alta calidad sobre las 224 proyecciones lineales del decoder, manteniendo los embeddings y la cabeza de salida en 8 bits para preservar la fidelidad de la distribucion de tokens. El resultado es un modelo de 1.455.663.872 parametros totales que ocupa 1.27 GB en disco y se ejecuta en mlx-lm >= 0.31.3 sobre hardware Apple Silicon.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de cuantizacion poco habitual (Full-Hessian 2-pass OBS con refit acoplado de escala y sesgo mediante Gauss-Seidel de 4 barridos), que el autor reporta como una mejora del 76.9% en el MSE de Hessiana frente a redondeo simple (RTN); por otro, permite ejecutar un modelo bilingue coreano-ingles en portatiles Mac sin GPU dedicada. La variante "Uncensored" implica que el modelo base ha sido despojado de parte de sus capas de rechazo, lo que tiene implicaciones legales y de seguridad que se detallan en la seccion de limitaciones.

El modelo es texto unicamente: los encoders de vision y audio del modelo original se han omitido en esta cuantizacion. La licencia es la Kanana Open License Agreement, que no es una licencia open source estandar y debe revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | step3p5 (transformer decoder-only, segun tag del repo) |
| Parametros totales | 1.455.663.872 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, group_size=64, en proyecciones lineales; embed_tokens y lm_head en 8 bits, group_size=64 |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | safetensors (MLX), libreria mlx-lm >= 0.31.3 |
| Tamano en disco | 1.27 GB (repo: 1.3 GB) |
| Modelo base | hletrd/kanana-2-o-1.3b-Uncensored |
| Modalidad | texto unicamente (vision y audio omitidos) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como step3p5 y describe un transformer decoder-only con 224 proyecciones lineales en el decoder. No se proporcionan detalles sobre el numero de capas, dimension oculta, cabezas de atencion ni sobre el proceso de entrenamiento original (numero de tokens, composicion del dataset, fases de RLHF o DPO). Tampoco se documenta si el modelo base emplea attention lineal, decodificacion especulativa u otras innovaciones. Todo ello debe considerarse "no disponible" en la informacion proporcionada.

La innovacion tecnica documentada se refiere exclusivamente al proceso de cuantizacion: cuantizacion post-entrenamiento con OBS (Optimal Brain Surgeon) de dos pasadas sobre la Hessiana completa, seguida de un refit acoplado de escala y sesgo mediante Gauss-Seidel con 4 barridos. El autor reporta una reduccion del 76.9% en el MSE de Hessiana respecto a RTN. Los embeddings de tokens y la cabeza de salida se mantienen en 8 bits para limitar la degradacion en la distribucion de salida. La validacion se hizo contra una referencia BF16 en MLX con control de auto-KL nulo (0.000000) y un conjunto de 7 respuestas, de las que el modelo acierta 6.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y respuesta a preguntas generales (el ejemplo de la model card es una pregunta de cultura general en coreano).
- Generacion de codigo: no documentada explicitamente en la informacion disponible.
- Matematicas: no documentada explicitamente.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a coreano e ingles segun los metadatos.
- Vision y audio: no soportados en esta cuantizacion (encoders omitidos).
- Modo "uncensored": el modelo base ha sido modificado para reducir rechazos, lo que afecta al comportamiento en prompts sensibles.

## Casos de uso

- Asistente conversacional local en coreano para desarrolladores que trabajan en Mac: el modelo se ejecuta con `mlx_lm generate` en Apple Silicon sin GPU dedicada, con 1.27 GB de pesos, lo que permite prototipar chatbots bilingues ko/en en un portatil.
- Traduccion y asistencia de redaccion ko-en en entornos con requisitos de privacidad: al ejecutarse en local, los textos no salen del dispositivo, adecuado para documentos internos que no pueden enviarse a APIs en la nube.
- Evaluacion de tecnicas de cuantizacion: el repo incluye BENCHMARKS.md y accuracy-by-size.csv con comparativas 3/4/6/8 bits, lo que lo convierte en un caso de estudio util para investigar el impacto de OBS + Gauss-Seidel frente a RTN en modelos pequenos.
- Generacion de texto en aplicaciones embebidas o de escritorio para macOS: el tamano reducido (1.27 GB) permite distribuir el modelo dentro de una app de escritorio sin dependencias de red.
- Investigacion sobre alineacion y modelos "uncensored": util para estudiar como la eliminacion de capas de rechazo afecta a la distribucion de respuestas, siempre en entornos controlados y con las salvaguardas adecuadas.
- Fine-tuning ligero o experimentacion con LoRA sobre MLX: el modelo sirve como base pequena para experimentos de adaptacion en coreano o ingles con recursos limitados.

## Benchmarks y rendimiento

Los unicos datos publicados son metricas de fidelidad de cuantizacion (KL y top-1) frente a la referencia BF16 en MLX, sobre WikiText-2 (80x512), Chat (33x512) y un conjunto bilingue held-out (39x512). No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Tier | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL medio | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1.55 GB | 0.002152 | 97.51% | 0.001334 | 98.17% | 0.001827 | 97.69% | 0.001771 | 6/7 |
| MLX 6-bit (este) | 1.27 GB | 0.005247 | 95.83% | 0.004215 | 96.86% | 0.005333 | 96.11% | 0.004932 | 6/7 |
| MLX 4-bit | 0.98 GB | 0.042427 | 88.96% | 0.039666 | 90.67% | 0.052364 | 88.43% | 0.044819 | 6/7 |
| MLX 3-bit | 0.84 GB | 0.229463 | 75.38% | 0.226546 | 77.77% | 0.296489 | 74.37% | 0.250833 | 7/7 |

La variante de 6 bits mantiene un top-1 por encima del 95.8% en las tres suites, con un KL medio de 0.004932, aproximadamente 2.8 veces peor que 8 bits pero 9 veces mejor que 4 bits. El salto cualitativo se produce entre 4 y 3 bits, donde el top-1 cae por debajo del 78%.

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia: aproximadamente 1.3-1.5 GB para los pesos en 6 bits, mas overhead de activaciones y cache KV (dependiente de la longitud de contexto, no documentada).
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y posteriores) con mlx-lm >= 0.31.3. No es compatible con CUDA ni con llama.cpp de forma nativa.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable; el formato MLX esta pensado para memoria unificada de Apple.
- Cabe en cualquier Mac con al menos 8 GB de memoria unificada; con 16 GB se dispone de margen amplio para contexto largo y otras aplicaciones.
- Opciones de despliegue: `mlx_lm generate` (CLI), `mlx_lm.server` (servidor compatible con API OpenAI), integracion en apps Swift/Python mediante la libreria MLX. No hay soporte documentado para vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-Uncensored MLX 6-bit | 1.46 B | no disponible | MLX safetensors 6-bit | kanana-open-license | Hugging Face, MLX |
| kanana-2-o-1.3b-Uncensored MLX 8-bit | 1.46 B | no disponible | MLX safetensors 8-bit | kanana-open-license | Hugging Face, MLX |
| kanana-2-o-1.3b-Uncensored MLX 4-bit | 1.46 B | no disponible | MLX safetensors 4-bit | kanana-open-license | Hugging Face, MLX |
| Modelos comparables de ~1.3B en otros ecosistemas (p. ej. Qwen2.5-1.5B, Llama-3.2-1B) | 1.2-1.5 B | 32k-128k | GGUF, safetensors | Apache 2.0 / Llama | Hugging Face, Ollama, vLLM |

La comparacion con modelos de otros ecosistemas es orientativa: no hay benchmarks de capacidad publicados para este modelo que permitan una comparacion numerica directa. La principal diferencia practica es el ecosistema: esta variante solo corre en MLX, mientras que las alternativas de ~1.3B suelen tener soporte en llama.cpp, Ollama y vLLM.

## Limitaciones y advertencias

- Modelo "uncensored": el autor ha eliminado parte de las capas de rechazo del modelo base. Puede generar contenido ofensivo, ilegal o danino sin filtros; no debe desplegarse en produccion sin salvaguardas externas.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse principalmente en coreano e ingles, es probable que presente sesgos culturales y linguisticos de esos corpus.
- Riesgo de alucinacion: alto en un modelo de 1.3B, especialmente en tareas de conocimiento factual y matematicas; no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de idioma: solo coreano e ingles; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Limitaciones de contexto: la longitud de contexto no se especifica; conviene validarla empiricamente antes de usarla en produccion.
- Restricciones de licencia: la Kanana Open License Agreement no es una licencia open source estandar; es imprescindible revisar LICENSE, NOTICE y AIHUB_DATASETS.md antes de cualquier uso comercial o redistribucion.
- Dependencia de ecosistema: solo funciona en Apple Silicon con mlx-lm >= 0.31.3; no hay soporte CUDA, ROCm ni llama.cpp.
- Precision: la cuantizacion a 6 bits introduce una degradacion medible (KL medio 0.004932, top-1 95.83% en WikiText-2); para tareas sensibles a la fidelidad, considerar la variante de 8 bits.
- Validacion limitada: los benchmarks de fidelidad se basan en conjuntos pequenos (80x512, 33x512, 39x512) y un conjunto de 7 respuestas; no constituyen una evaluacion exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit
- Modelo base (Uncensored): https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored
- Variante MLX 8-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit
- Benchmarks detallados: BENCHMARKS.md (en el repositorio del modelo)
- Datos de precision por tamano: accuracy-by-size.csv (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
- Aviso legal y datasets: NOTICE y AIHUB_DATASETS.md (en el repositorio del modelo)
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
