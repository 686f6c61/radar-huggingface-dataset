# Lilfairy/Wool

## Resumen

Wool es el identificador del repositorio `Lilfairy/Wool` en Hugging Face, que redistribuye los pesos y ficheros de configuración de **Qwen4-35B-A3B** en formato Transformers. Se trata de un modelo de lenguaje causal con codificador de visión (pipeline `image-text-to-text`), desarrollado por el equipo Qwen, orientado a inferencia eficiente en despliegues locales y autoalojados. El repositorio lo publica el usuario Lilfairy bajo licencia Apache 2.0 y ocupa 113,7 GB.

El modelo emplea una arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa MoE de 256 expertos, de los que se activan 8 enrutados más 1 compartido. Declara 35.000 millones de parámetros con 3.000 millones activos, a los que se suman 20.000 millones de parámetros de n-gram embeddings y 2.000 millones del módulo MTP (Multi-Token Prediction). Su contexto nativo alcanza 1.048.576 tokens, lo que lo sitúa en la categoría de modelos de contexto ultralargo con coste de caché reducido.

Su relevancia actual radica en el enfoque hacia cargas agénticas de largo horizonte (automatización de flujos de trabajo, desarrollo frontend, modelado 3D, desarrollo de videojuegos) y en la eficiencia de tokens: menos rondas de interacción y razonamiento más conciso por ronda. Los artefactos son compatibles con Transformers, vLLM, SGLang y TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con vision encoder |
| Parametros totales | 35B (más 20B de n-gram embedding y 2B de MTP); metadatos del Hub: 56.823.261.843 |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

Detalles arquitectónicos adicionales declarados en la model card:

| Parametro | Valor |
|---|---|
| Dimension oculta | 2048 |
| Token embedding | 248320 (con padding) |
| N-gram embedding | 10.000.000 (bigramas/trigramas en la capa 2) |
| Numero de capas | 40 |
| Disposicion | 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)) |
| Cabezas de atencion lineal | 32 para V y 16 para QK; dimension de cabeza 128 |
| Cabezas de atencion dispersa | 16 para Q y 2 para KV; dimension de cabeza 256; RoPE 64 |
| Indexador | MQA con 4 cabezas de consulta y 1 cabeza de clave compartida; dimension 128 |
| Presupuesto de atencion dispersa | 512 bloques o 2048 tokens |
| Expertos MoE | 256; 8 enrutados + 1 compartido; dimension intermedia 512 |
| Gated residual | 4 ramas; rango de cuello de botella 256 |
| Salida LM | 248320 (con padding) |
| MTP | 1 capa, entrenada con multiples pasos |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con codificador de visión que alterna bloques de atención lineal y atención dispersa. Cada bloque se compone de tres subcapas Gated DeltaNet seguidas de una subcapa Qwen Sparse Attention, repetidas diez veces, y cada subcapa va seguida de una capa MoE. La Gated DeltaNet usa atención lineal con 32 cabezas para V y 16 para QK con dimensión 128, mientras que la Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave/valor con dimensión 256 y un indexador MQA de 4 cabezas de consulta y una clave compartida que selecciona un presupuesto de 512 bloques (2048 tokens). Según la model card, esta combinación reduce drásticamente la huella de caché y acelera la inferencia en secuencias largas, permitiendo el contexto nativo de 1.048.576 tokens.

Sobre los datos de entrenamiento, la model card indica únicamente que el modelo pasó por pre-entrenamiento y post-entrenamiento (pre-training y post-training), sin especificar número de tokens, composición del dataset ni si se aplicó RLHF o DPO. Las innovaciones declaradas son los n-gram embeddings (bigramas y trigramas en la capa 2, con 10 millones de entradas) para mejorar la calidad sin coste computacional adicional, el gated residual de 4 ramas con rango 256, y un módulo MTP de una capa entrenado con múltiples pasos, actualizado el 7 de diciembre de 2026 para mejorar la velocidad de generación sin cambiar los pesos principales. También se menciona una mejora de eficiencia de tokens con niveles de esfuerzo de razonamiento mejor separados.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con modos de esfuerzo de razonamiento diferenciados y un razonamiento más conciso por ronda.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`, codificador de visión integrado); el repositorio incluye una referencia a una evaluación denominada ChartoGraphy con `min_pixels` configurado a 4096×32×32.
- Codificación orientada a entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con software y herramientas profesionales.
- Capacidades agénticas de múltiples pasos y ejecución prolongada de tareas, evaluadas en los benchmarks Terminal Bench, FrontierCode, APEX-Agents, AutomationBench y Work360.
- Despliegue compatible con Transformers, vLLM, SGLang y TokenSpeed; la model card lo describe como compatible con infraestructura de agentes.
- Contexto de 1.048.576 tokens, adecuado para documentos extensos y sesiones de trabajo largas.
- Módulo MTP para decodificación multi-token y mejora de velocidad.
- Tool calling / function calling: no se detalla de forma explícita en la información disponible; la model card menciona que la API oficial de Qwen Cloud incluye herramientas integradas propias.
- Idiomas soportados: no disponible.

## Casos de uso

- **Automatización de tareas agénticas de larga duración**: el contexto de 1.048.576 tokens permite mantener el estado completo de un flujo de trabajo con múltiples pasos (estructura de proyecto, historial de comandos y resultados) sin recortes agresivos; el modelo está entrenado específicamente para ejecución sostenida de tareas.
- **Desarrollo frontend asistido**: generación y edición de interfaces con conocimiento del contexto visual del proyecto; el codificador de visión permite analizar capturas de pantalla o maquetas durante la iteración.
- **Automatización de desarrollo de videojuegos y modelado 3D**: soporte declarado para herramientas profesionales en estos dominios, útil para generar scripts de escena, configuraciones de materiales y código de automatización de DCC.
- **Análisis de documentos extensos con imágenes**: lectura de informes, facturas y gráficos junto con texto, útil para extracción estructurada y resumen sobre conjuntos documentales de cientos de miles de tokens.
- **Copiloto de operaciones y automatización de escritorio (RPA)**: con 3B parámetros activos, el coste por paso es bajo, lo que permite ejecutar bucles de agente con muchas iteraciones sobre herramientas locales o remotas.
- **Evaluación y generación de código con cobertura de terminal**: el modelo se referencia en Terminal Bench y FrontierCode, por lo que encaja en pipelines que generan comandos, corrigen fallos de compilación o resuelven tareas de línea de comandos.
- **Atención al cliente con soporte visual**: conversaciones multi-turno con imágenes adjuntas (capturas de errores, productos) gracias a la combinación de visión y contexto largo.
- **Despliegue con API gestionada**: la model card remite a Qwen Cloud con el nombre de modelo `qwen4-35b-a3b` para quienes no quieren mantener infraestructura.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero los valores numéricos no están presentes en el texto disponible. Los benchmarks citados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (fuente Artificial Analysis), APEX-Agents v1.1 (tabla de Mercor), Work360 (benchmark propio) y ChartoGraphy (evaluación multimodal propia, con `min_pixels` a 4096×32×32). No se han publicado en la información disponible los valores numéricos de MMLU, HumanEval, GSM8K ni del resto de pruebas.

## Requisitos de hardware

- **Pesos en precisión nativa**: el repositorio ocupa 113,7 GB y declara 56.823.261.843 parámetros según los metadatos del Hub, por lo que la inferencia en BF16 no cabe en GPU de consumo; se requieren varios aceleradores o un nodo con memoria agregada suficiente.
- **Estimación en cuantización de 4 bits**: no disponible en la información proporcionada. Como referencia puramente aritmética, 56.823 M de parámetros a 4 bits ocuparían del orden de 28-30 GB, y a 8 bits del orden de 57-60 GB, pero el repositorio no publica cuantizaciones ni formatos GGUF/AWQ/GPTQ compatibles.
- **GPU recomendadas**: no disponible en la información proporcionada; la model card no detalla hardware mínimo ni recomendado.
- **GPU de consumo**: no disponible; con el tamaño del repositorio, un despliegue completo no es viable en una sola GPU de consumo de 24 GB sin cuantización, y no hay cuantizaciones publicadas en el repositorio.
- **Opciones de despliegue**: Transformers, vLLM, SGLang y TokenSpeed; la model card recomienda motores de servicio dedicados para producción y alto throughput, y usar las versiones más recientes de cada framework.
- **Latencia y throughput**: no disponible; la model card indica que la eficiencia de inferencia varía significativamente entre frameworks y que el módulo MTP actualizado mejora la velocidad de generación, pero no aporta cifras.

## Comparativa con modelos similares

| Aspecto | Wool (Qwen4-35B-A3B) | Qwen4-Max | Qwen3.8-Flash-Next | Alternativas de ~35B MoE |
|---|---|---|---|---|
| Parametros totales | 35B (+20B n-gram +2B MTP) | no disponible | no disponible | no disponible |
| Parametros activos | 3B | no disponible | no disponible | no disponible |
| Contexto | 1.048.576 tokens | no disponible | no disponible | no disponible |
| Licencia | Apache 2.0 | no disponible | no disponible | no disponible |
| Disponibilidad | Repo Hugging Face + API Qwen Cloud | Blog y servicio Qwen | no disponible | no disponible |

La información proporcionada solo permite comparar frente a otros miembros de la familia Qwen4 citados en la model card. El resto de modelos de la misma categoría no aparece en el material disponible.

## Limitaciones y advertencias

- **Repositorio de terceros**: el repositorio es `Lilfairy/Wool`, una publicación de usuario, no el espacio oficial de Qwen. La model card describe Qwen4-35B-A3B y enlaza a Qwen Cloud, pero no hay verificación en la información disponible de que los pesos de este repositorio reproduzcan los oficiales. Conviene contrastar el hash y la procedencia de los ficheros antes de usarlo en producción.
- **Modelo recién publicado**: el repositorio se creó el 1 de enero de 2027 y no tiene descargas ni likes en los metadatos, lo que reduce la evidencia comunitaria de calidad y compatibilidad.
- **Riesgo de alucinación**: no se han publicado tasas de alucinación ni evaluaciones de fiabilidad en la información disponible. El uso agéntico con ejecución autónoma de herramientas exige validación externa de acciones.
- **Idiomas**: los idiomas soportados no están declarados en los metadatos ni en la model card, por lo que no se puede garantizar la cobertura de castellano.
- **Cuantización y hardware**: no se publican cuantizaciones oficiales; el tamaño de 113,7 GB limita el despliegue a infraestructura con memoria considerable.
- **Datos de entrenamiento**: se desconocen tamaño y composición del corpus, así como el uso de RLHF o DPO, lo que impide evaluar sesgos o riesgos derivados de los datos.
- **Benchmarks sin cifras**: los resultados solo aparecen como imagen y algunos proceden de terceros (Artificial Analysis, Mercor) o de benchmarks propios (Work360, ChartoGraphy), por lo que no se pueden auditar desde el texto.
- **Licencia**: Apache 2.0 permite uso comercial, pero la identificación del modelo como derivado de Qwen4-35B-A3B y la posible existencia de condiciones adicionales en el proyecto Qwen no se detallan en la información disponible.
- **Compatibilidad de frameworks**: la model card advierte de que el rendimiento y el throughput varían mucho entre frameworks y recomienda explícitamente versiones recientes; el módulo MTP se actualizó el 7 de diciembre de 2026, por lo que versiones antiguas podrían no aprovecharlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lilfairy/Wool
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com
- Ficha en Qwen Cloud del modelo: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (enlace truncado en la información disponible)
- Artificial Analysis: https://artificialanalysis.ai/
- Tabla APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
