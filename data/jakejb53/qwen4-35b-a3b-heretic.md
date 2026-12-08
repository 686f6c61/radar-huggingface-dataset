# jakejb53/Qwen4-35B-A3B-heretic

## Resumen

Qwen4-35B-A3B-heretic es una variante "decensored" (abliterated) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario jakejb53 mediante la herramienta Heretic v2.2.0.dev0. El objetivo del autor es eliminar los comportamientos de rechazo del modelo original manteniendo al máximo sus capacidades generales, aplicando una tecnica de ablacion de rango arbitrario (Arbitrary-Rank Ablation, ARA) sobre un subconjunto de capas del transformer.

El modelo base es un transformer causal con encoder de vision, arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, mas 20.000 millones de parametros en embeddings n-gram y 2.000 millones en un modulo de prediccion multi-token (MTP). Incorpora una ventana de contexto nativa de 1.048.576 tokens gracias a una combinacion de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention).

La relevancia de esta ficha es doble: por un lado documenta un ejemplo de fine-tuning de desbloqueo reproducible sobre un modelo frontera abierto; por otro, permite entender el coste real de estas tecnicas en terminos de divergencia respecto al modelo original (KL de 0,0440) y la eliminacion casi total de rechazos (0/100 frente a 50/100 del original). El repositorio ocupa 111,9 GB y los pesos suman 55.964.637.040 parametros reales en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con encoder de vision; hibrido de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention); MoE con 256 expertos |
| Parametros totales | 55.964.637.040 (pesos reales en safetensors); 35B en el LM + 20B en embeddings n-gram + 2B en MTP |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en el formato original) |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compatible con transformers, vLLM, SGLang y TokenSpeed) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una disposicion de capas de 10 bloques compuestos, cada uno formado por 3 subcapas de Gated DeltaNet seguidas de MoE y 1 subcapa de Qwen Sparse Attention seguida de MoE, hasta un total de 40 capas. La dimension oculta es 2048, el vocabulario tiene 248.320 entradas (con padding) y los embeddings n-gram alcanzan 10.000.000 de bigramas y trigramas insertados en la capa 2. La atencion lineal usa 32 cabezas para V y 16 para QK con dimension 128; la atencion dispersa usa 16 cabezas Q y 2 KV con dimension 256, presupuesto de 512 bloques o 2048 tokens y un indexador MQA de 4 cabezas de consulta y 1 compartida. El MoE tiene 256 expertos con dimension intermedia 512 y activa 8 enrutados mas 1 compartido. El modulo MTP consta de 1 capa entrenada con multiples pasos.

El proceso de "decensoring" aplicado por jakejb53 usa Arbitrary-Rank Ablation con los siguientes hiperparametros: start_layer_index 19, end_layer_index 36, preserve_good_behavior_weight 0,8823, steer_bad_behavior_weight 0,0003, overcorrect_relative_weight 0,7945 y neighbor_count 9. Es decir, la intervencion se concentra en las capas 19 a 36 (18 capas de las 40 totales) y el autor documenta el procedimiento como reproducible en el directorio `reproduce/` del repositorio. No se especifican en la informacion disponible los volumenes de datos de preentrenamiento, postentrenamiento, RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (thinking) y niveles de esfuerzo configurables, segun la model card del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el modelo incluye encoder de vision y puede responder a entradas multimodales.
- Generacion de codigo, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales, segun las notas del modelo base.
- Soporte de tool calling y function calling, con herramientas integradas en la API oficial de Qwen Cloud.
- Capacidades agenticas de horizonte largo: la model card del base menciona Terminal Bench, FrontierCode, AutomationBench y APEX-Agents como benchmarks objetivo.
- Contexto extremadamente largo (1.048.576 tokens) gracias a la atencion lineal y dispersa, con menor huella de cache que un transformer denso equivalente.
- Prediccion multi-token (MTP) para acelerar la generacion.
- Capacidades multilingues: no declaradas explicitamente en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada con historial largo: la ventana de 1.048.576 tokens permite mantener conversaciones multi-turno con documentos, correos y tickets previos sin truncar, algo inviable en modelos con contexto de 32K o 128K.
- Agentes de automatizacion de escritorio y terminal: el modelo base esta disenado para tareas de horizonte largo (Terminal Bench, AutomationBench), por lo que esta variante puede integrarse en pipelines de agentes que ejecutan comandos y editan ficheros.
- Generacion de codigo en produccion: soporta tool calling y puede conectarse a linters, compiladores y sistemas de CI/CD para iterar sobre errores de build dentro de un mismo contexto.
- Analisis de documentacion tecnica extensa con imagenes: al ser image-text-to-text, puede procesar manuales, diagramas de arquitectura y capturas de pantalla junto con el texto asociado en una sola pasada.
- Investigacion sobre alineacion y seguridad: la variante heretic sirve como caso de estudio reproducible de ablacion selectiva, permitiendo comparar el comportamiento del modelo original y el modificado con la misma arquitectura.
- Desarrollo de videojuegos y contenido creativo: la model card del base menciona soporte para modelado 3D y desarrollo de juegos con herramientas profesionales, lo que encaja con prototipado rapido de logica y assets descriptivos.
- Despliegue self-hosted en entornos con requisitos de privacidad: al publicarse en safetensors y ser compatible con vLLM y SGLang, puede ejecutarse en infraestructura propia sin depender de la API de Qwen Cloud.

## Benchmarks y rendimiento

La model card del autor solo reporta dos metricas comparativas frente al modelo original:

| Metrica | Este modelo | Modelo original (Qwen4-35B-A3B) |
|---|---|---|
| Rechazos (Refusals) | 0/100 | 50/100 |
| Divergencia KL | 0,0440 | 0 (por definicion) |

La model card del modelo base referencia una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA y APEX-Agents v1.1) citados de Artificial Analysis, pero los valores numericos no estan incluidos en la informacion proporcionada. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks clasicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 112 GB solo para pesos, mas cache KV y activaciones; requiere al menos 2 GPU de 80 GB (A100/H100) o 4 RTX 4090 de 24 GB con tensor parallelism.
- Cuantizacion a 8 bits: en torno a 56 GB, cabe en una H100 80 GB o en 2 RTX 4090.
- Cuantizacion a 4 bits: en torno a 28-30 GB, cabe en una RTX 5090 de 32 GB o en 2 RTX 4090; no cabe en una RTX 4090 individual de 24 GB.
- GPU recomendadas: H100 80 GB, A100 80 GB, H200 para contexto completo; RTX 4090 o RTX 5090 para cuantizacion agresiva y contextos reducidos.
- Opciones de despliegue: transformers, vLLM, SGLang y TokenSpeed, segun la model card del base. No se menciona soporte explicito de llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. La arquitectura incluye MTP y atencion dispersa para reducir coste, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-heretic (este) | 55,96B reales / 3B activos | 1.048.576 | apache-2.0 | Variante abliterated; 0/100 rechazos; KL 0,0440 |
| Qwen4-35B-A3B (original) | 35B + 20B n-gram + 2B MTP / 3B activos | 1.048.576 | apache-2.0 | Modelo base sin modificar; 50/100 rechazos |
| Qwen4-Max | no disponible | no disponible | no disponible | Modelo insignia ultra-disperso de la serie Qwen4, orientado a agentes de horizonte largo |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Version anterior de la arquitectura Qwen4 citada en la model card |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- La ablacion elimina rechazos, pero tambien puede degradar el comportamiento seguro del modelo: puede generar contenido que el original rechazaria, con implicaciones legales y de cumplimiento en produccion.
- La divergencia KL de 0,0440 respecto al original indica un cambio medible en la distribucion de salida; el autor no documenta que capacidades concretas se ven afectadas.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad para esta variante; el proceso de ablacion no corrige este problema.
- Idiomas soportados no declarados: no hay garantia documentada de calidad multilingue, especialmente fuera de ingles y chino.
- La model card no especifica tipos de cuantizacion publicados; el repositorio solo contiene safetensors en BF16, lo que limita el despliegue en hardware de consumo sin conversion manual.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no existe validacion comunitaria amplia del comportamiento del modelo.
- Aunque la licencia es apache-2.0, el uso comercial de una variante abliterated puede entrar en conflicto con las politicas de aceptacion de proveedores cloud y con normativa sectorial (salud, finanzas, menores).
- El contexto de 1.048.576 tokens es nativo, pero el coste de cache KV y la calidad en el extremo de la ventana no estan documentados para esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jakejb53/Qwen4-35B-A3B-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic (herramienta de ablacion): https://heretic-project.org
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- Artificial Analysis (fuente de benchmarks citados): https://artificialanalysis.ai/
- Directorio de reproduccion: `reproduce/README.md` dentro del repositorio de Hugging Face
