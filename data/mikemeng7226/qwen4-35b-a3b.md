# mikemeng7226/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal con codificador de visión, perteneciente a la serie abierta Qwen4 desarrollada por el equipo Qwen (Alibaba). Se distribuye bajo licencia Apache 2.0 y se publica en formato Transformers con pesos safetensors, siendo compatible con motores de servicio como vLLM, SGLang y TokenSpeed. Su rasgo definitorio es una arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) sobre una capa de mezcla de expertos (MoE), lo que le permite operar con una ventana de contexto nativa de 1.048.576 tokens manteniendo un coste de caché reducido.

El modelo declara 35.000 millones de parámetros con 3.000 millones activos por token, a los que se suman 20.000 millones de parámetros de embeddings n-gram y 2.000 millones del módulo de predicción multi-token (MTP). El recuento real de parámetros en los archivos safetensors asciende a 56.823.261.843, coherente con la suma de las tres componentes. Está orientado a cargas de trabajo agénticas de largo horizonte, generación de código para entregables visuales y creativos, y despliegue autoalojado eficiente.

La relevancia de esta ficha radica en que el repositorio es un artefacto reciente (creado el 13 de diciembre de 2026) sin descargas ni valoraciones registradas, y la model card no incluye la tabla numérica de benchmarks, sino únicamente una imagen externa. Por tanto, buena parte de las métricas cuantitativas de rendimiento no están disponibles en el material consultado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión y embeddings n-gram |
| Parametros totales | 56.823.261.843 (según safetensors); 35B LM + 20B embeddings n-gram + 2B MTP según model card |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); compatible con vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

La columna vertebral del modelo es un transformer causal de 40 capas con dimensión oculta 2048 y un diseño de capas repetido 10 veces con el patrón 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave-valor con dimensión 256, RoPE de dimensión 64 e indexador MQA de 4 cabezas de consulta y 1 cabeza de clave compartida con dimensión 128; el presupuesto de atención dispersa es de 512 bloques o 2048 tokens. La capa MoE contiene 256 expertos con dimensión intermedia 512, de los que se activan 8 enrutados más 1 compartido. Incluye además un residual con compuerta de 4 ramas y rango de cuello de botella 256.

El vocabulario de salida y de embeddings de tokens es de 248.320 entradas (con padding), al que se añade un embedding n-gram de 10.000.000 de bigramas y trigramas aplicado en la capa 2, que mejora la calidad sin coste adicional de cómputo ni memoria de acelerador. El módulo MTP consta de una capa entrenada con múltiples pasos y se actualizó el 7 de diciembre de 2026 para acelerar la generación sin modificar los pesos principales. El modelo ha pasado por preentrenamiento y postentrenamiento; la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal: pipeline declarado image-text-to-text, con codificador de visión integrado.
- Procesamiento de contexto extremadamente largo: ventana nativa de 1.048.576 tokens gracias a la atención lineal y dispersa.
- Capacidades agénticas de largo horizonte: la model card destaca mejoras sustanciales en tareas que exigen entrega sostenida de trabajo a lo largo del tiempo.
- Generación de código orientada a entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Eficiencia de tokens: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo, con niveles de esfuerzo claramente separados.
- Predicción multi-token (MTP) para acelerar la decodificación.
- Soporte de tool calling y function calling: la model card menciona herramientas integradas oficiales en el servicio Qwen Cloud; en local, la compatibilidad con SGLang, vLLM y TokenSpeed habilita su integración en pipelines agénticos.
- Capacidades multilingües: no detalladas en la información disponible.

## Casos de uso

- Análisis de repositorios completos y refactorización: con 1.048.576 tokens de contexto, el modelo puede ingerir bases de código enteras, trazar dependencias entre módulos y proponer cambios coherentes sin trocear el repositorio en ventanas parciales.
- Agentes autónomos de larga duración: tareas que requieren decenas de pasos de razonamiento y llamadas a herramientas (consulta de APIs, edición de archivos, verificación de resultados) se benefician de la ventana larga y del soporte de tool calling en SGLang y vLLM.
- Desarrollo frontend asistido: generación de componentes y maquetación a partir de capturas o especificaciones visuales, aprovechando el codificador de visión y la capacidad declarada para entregables creativos.
- Atención al cliente con historial extenso: conversaciones multi-turno con documentación de producto y tickets previos dentro del mismo contexto, reduciendo la pérdida de información en diálogos largos.
- Procesamiento de documentación técnica y contratos: extracción de cláusulas, resumen y preguntas sobre manuales extensos o expedientes completos sin recuperación externa obligatoria.
- Modelado 3D y prototipado de videojuegos: asistencia en la generación de scripts y activos descritos textualmente, integrada en herramientas profesionales según la orientación declarada del modelo.
- Despliegue autoalojado en producción: al activar solo 3B parámetros por token, resulta viable en infraestructura propia con vLLM o SGLang para cargas de alta concurrencia, con menor huella de caché que un transformer denso equivalente.

## Benchmarks y rendimiento

La model card incluye únicamente una imagen externa con los resultados y notas sobre el origen de algunas puntuaciones (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA citadas de Artificial Analysis; APEX-Agents v1.1 del leaderboard de Mercor; Work360 como benchmark propio; ChartoGraphy con min_pixels de 4096×32×32). No se proporcionan cifras numéricas en el texto consultado.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 113,7 GB en safetensors, lo que condiciona el almacenamiento y el tiempo de carga.
- VRAM estimada para inferencia: no disponible de forma oficial; con 56.823 millones de parámetros totales, la inferencia en precisión completa excede con holgura las GPU de consumo, y solo las cuantizaciones reducirían la huella, aunque el repositorio no documenta tipos de cuantización.
- GPU recomendadas: no especificadas en la información disponible; por volumen de parámetros, el despliegue realista apunta a aceleradores de centro de datos (A100, H100 o equivalentes) y a configuraciones multi-GPU.
- GPU de consumo: no se confirma que quepa en RTX 4090 u otras GPU de consumo; la cifra de parámetros totales hace improbable el ajuste en una sola unidad sin cuantización agresiva no documentada.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed; la model card recomienda SGLang, vLLM y TokenSpeed para producción y alta concurrencia.
- Latencia y throughput: no disponibles; la arquitectura declara ventajas de eficiencia en secuencias largas y una huella de caché drásticamente reducida, pero sin cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos verificables de modelos comparables en la información proporcionada (la model card cita Qwen4-Max y Qwen3.8-Flash-Next como parte del linaje, pero sin especificaciones ni métricas que permitan una comparación rigurosa).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face | Ficha actual |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Citado como flagship de la serie, sin datos |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Citado como predecesor, sin datos |

## Limitaciones y advertencias

- Repositorio sin tracción verificable: cero descargas y cero valoraciones en el momento de la consulta, lo que impide contrastar la calidad real de los pesos publicados.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado fuera del inglés sin evaluación previa.
- Riesgo de alucinación inherente a los modelos generativos; la ventana de contexto larga no elimina este riesgo y puede amplificar errores si se ingieren documentos no verificados.
- Sesgos: no se documenta ninguna evaluación de sesgos ni de seguridad en la información disponible.
- Benchmarks no verificables numéricamente: las puntuaciones se remiten a una imagen externa y a leaderboards de terceros, sin tabla reproducible en el repositorio.
- Requisitos de hardware elevados: 113,7 GB de pesos y 56,8B parámetros totales dificultan el despliegue en entornos modestos; no se documentan cuantizaciones oficiales.
- Dependencia de versiones recientes de los motores de inferencia: la model card advierte que la eficiencia y el throughput varían significativamente entre frameworks.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos de los componentes de terceros citados (Qwen Cloud, leaderboards) si se integran en productos.
- Actualización del módulo MTP: los pesos principales no cambian, pero debe verificarse la versión del módulo para reproducir el rendimiento de generación declarado.

## Enlaces

- Hugging Face: https://huggingface.co/mikemeng7226/Qwen4-35B-A3B
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
