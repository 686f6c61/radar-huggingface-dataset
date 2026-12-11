# Hanlard/ProtScribe-SoT-RL

## Resumen

ProtScribe-SoT-RL es un checkpoint de ajuste fino por aprendizaje por refuerzo (RL) del modelo ProtScribe-SoT, la variante "Structure of Thought" (estructura de pensamiento) de la familia ProtScribe de 9B parámetros, desarrollada por Hanlard. Se construye sobre el backbone Qwen/Qwen3.5-9B y está especializado en diseño de proteínas: recibe palabras clave funcionales y genera códigos de estructura, una justificación (rationale) y, finalmente, la secuencia de proteína. El modelo acompaña al preprint "Toward Bounded Recursive Self-Improvement in Protein Design" (bioRxiv, 2026).

La relevancia de este checkpoint radica en que aplica RL sobre un modelo de lenguaje generalista para inducir un razonamiento estructurado en el dominio de la biología computacional. La innovación principal es la incorporación de 8.192 códigos de estructura DPLM2 en el vocabulario, lo que permite al modelo "pensar" en términos de estructura proteica antes de emitir la secuencia final. El checkpoint se entrenó con 161.000 muestras de RL partiendo del punto de 24.000 pasos de una ejecución SFT.

Arquitectura transformer densa de 9B parámetros en bf16, con una ventana de contexto no especificada en la información disponible. El modelo está orientado a investigación y descubrimiento científico, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (backbone Qwen3.5-9B) |
| Parametros totales | 9.475.349.744 (9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (4 shards, 18,97 GB en bf16) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3.5-9B, un transformer denso de 9B parámetros en bf16. La modificación clave es la ampliación del vocabulario a 256.320 tokens: 248.044 tokens originales de Qwen3.5, más 8.192 códigos de estructura DPLM2 (con etiquetas del tipo `<dplm2_0000>` a `<dplm2_8191>`) y tokens especiales. Esto permite al modelo emitir representaciones discretas de estructura proteica como paso intermedio de razonamiento.

El entrenamiento sigue dos rutas que comparten 92,71 millones de representantes de TrEMBL (obtenidos tras control de calidad y deduplicación con MMseqs2 al 90 % de identidad y cobertura). La ruta de este checkpoint incorpora códigos de estructura en el corpus. La secuencia es: preentrenamiento continuado (~60B tokens), SFT con 388M filas (descripción ⇄ secuencia), SFT con selección Best@10, RL en dos etapas (74k muestras de recuperación y 161k muestras composicionales). Este checkpoint concreto corresponde a la etapa 2 de RL, paso 600 de la segunda ejecución (v2), inicializado desde el punto de 24.000 pasos de la ruta SFT. Los pesos se fusionaron desde un checkpoint Megatron de 8 rangos y se verificaron con roundtrip antes de la exportación.

## Capacidades

- Generación de secuencias de proteínas a partir de palabras clave funcionales.
- Razonamiento estructurado en dos fases: primero emite códigos de estructura DPLM2 y una justificación, después la secuencia proteica.
- Uso de etiquetas think para el razonamiento intermedio (cadena de pensamiento).
- Generación de texto conversacional en inglés.
- Capacidad de diseño composicional: recombina puntos de conocimiento para generar prompts nuevos.
- Integración con pipelines de descubrimiento científico (diseño de proteínas, ingeniería de proteínas).
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documenta soporte de visión, audio ni otras modalidades.

## Casos de uso

- Diseño de proteínas guiado por función: el investigador introduce palabras clave funcionales (por ejemplo, "unión a ATP", "actividad catalítica") y el modelo genera códigos de estructura y una secuencia candidata, lo que acelera el cribado inicial en laboratorio.
- Ingeniería de proteínas existentes: dado un conjunto de descriptores funcionales, el modelo propone variantes de secuencia con la estructura intermedia explícita, facilitando la trazabilidad del razonamiento.
- Generación de hipótesis en biología computacional: la emisión de una rationale antes de la secuencia permite auditar por qué el modelo propone una determinada proteína, útil en revisión científica.
- Aumento de datasets de proteínas: el modelo puede generar secuencias sintéticas con estructura coherente para aumentar corpus de entrenamiento de otros modelos.
- Docencia y divulgación: la cadena de pensamiento estructurada (estructura → rationale → secuencia) sirve como material didáctico para explicar el flujo de diseño de proteínas.
- Investigación en RL para dominios científicos: el checkpoint y las curvas de entrenamiento publicadas permiten estudiar cómo el RL moldea el razonamiento estructurado en modelos de lenguaje.
- Exploración de espacio de secuencias: el modelo puede generar múltiples candidatos para un mismo conjunto de palabras clave, ampliando la diversidad de propuestas antes de la validación experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una recompensa de validación ProTrek de 29,18 para la etapa 2 de RL, pero no se proporcionan tablas comparativas con MMLU, HumanEval, GSM8K ni métricas específicas de diseño de proteínas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19 GB solo para pesos, más overhead de activaciones y caché KV (no cuantificado en la información disponible).
- GPU recomendadas: A100 40/80 GB, H100 80 GB para inferencia en bf16 sin cuantización.
- En GPU de consumo: posible en RTX 4090 (24 GB) en bf16 ajustado, aunque el margen es escaso; se requeriría cuantización para mayor holgura, si bien no se documentan formatos GGUF/AWQ/GPTQ.
- Opciones de despliegue: transformers (librería declarada); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProtScribe-SoT-RL | 9B | No disponible | Diseño de proteínas | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | 9B | No disponible | Generalista | No disponible | Hugging Face |
| ProtScribe-SFT | 9B | No disponible | Diseño de proteínas | Apache 2.0 | Hugging Face (colección) |
| ProtScribe-RL-Stage1 | 9B | No disponible | Diseño de proteínas | Apache 2.0 | Hugging Face (colección) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre TrEMBL, puede heredar sesgos de composición del corpus (sobrerrepresentación de familias proteicas bien estudiadas).
- Riesgo de alucinación: alto en un dominio donde las secuencias generadas deben validarse experimentalmente; el modelo puede producir secuencias plausibles pero no funcionales.
- Limitación de idioma: solo inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo está orientado a investigación; no se ofrecen garantías de idoneidad para producción.
- Contexto: no se especifica la longitud de ventana, lo que impide planificar tareas con entradas largas.
- Cuantización: no se publican formatos cuantizados, lo que limita el despliegue en hardware de consumo.
- Verificación: los pesos se fusionaron desde Megatron y se verificaron con roundtrip, pero no se documentan pruebas de robustez fuera del dominio de proteínas.
- Uso responsable: las secuencias generadas deben pasar por cribado de bioseguridad antes de cualquier aplicación experimental.

## Enlaces

- [Hugging Face: Hanlard/ProtScribe-SoT-RL](https://huggingface.co/Hanlard/ProtScribe-SoT-RL)
- [Colección ProtScribe 9B](https://huggingface.co/collections/Hanlard/protscribe-9b-protein-design)
- [Curvas de entrenamiento RL en SwanLab](https://swanlab.cn/@Hanlard_ZH_PCL/ProtScribe-2Stage-RL-Public/v1/392wng/runs)
- [Repositorio GitHub: HanlardResearch/ProtScribe-protein-design](https://github.com/HanlardResearch/ProtScribe-protein-design)
- [Preprint bioRxiv](https://www.biorxiv.org/content/10.64898/2026.12.01.770703v5)
- [DOI: 10.64898/2026.12.01.770703](https://doi.org/10.64898/2026.12.01.770703)
- [Modelo base: Qwen/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
