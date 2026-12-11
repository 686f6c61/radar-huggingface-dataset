# Hanlard/ProtScribe-SoT-CPT

## Resumen

ProtScribe-SoT-CPT es un checkpoint de preentrenamiento continuado (continued pretraining, CPT) del modelo ProtScribe-SoT, la variante "structure-aware" (consciente de estructura) de la familia ProtScribe de 9B parámetros, desarrollada por Hanlard. Se construye sobre el backbone Qwen/Qwen3.5-9B y está especializado en diseño de proteínas mediante una formulación de "Structure of Thought" (SoT): el modelo genera códigos de estructura DPLM2 junto con una justificación antes de producir la secuencia de proteína final. Resuelve el problema de conectar el conocimiento funcional en lenguaje natural con la generación de secuencias proteicas informadas por estructura.

El modelo amplía el vocabulario original de Qwen3.5 (248.044 tokens) con 8.192 códigos de estructura DPLM2 (`<dplm2_0000>`…`<dplm2_8191>`) más tokens especiales, alcanzando 256.320 tokens. Se inicializa desde un checkpoint de cold-start (`DplmParaColdStart_ckpt`) que ya incorpora los embeddings de estos códigos, y se entrena sobre un corpus con formato wiki de 80B tokens en el que cada secuencia va acompañada de sus códigos de estructura DPLM2.

Este checkpoint concreto corresponde a la época 1 de un esquema de 3 épocas (learning rate 8e-5, secuencias empaquetadas de 16.384 tokens) y forma parte de la ruta 2 de entrenamiento de ProtScribe, que se distingue de la ruta solo-texto por incorporar información estructural. Acompaña al preprint "Toward Bounded Recursive Self-Improvement in Protein Design" (bioRxiv, 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone Qwen3.5-9B) con vocabulario extendido |
| Parametros totales | 9.475.349.744 (9,47B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con secuencias empaquetadas de 16.384 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 18,97 GB en bf16) |

## Arquitectura y entrenamiento

ProtScribe-SoT-CPT emplea una arquitectura transformer decoder-only heredada de Qwen3.5-9B, con el vocabulario ampliado a 256.320 tokens: 248.044 tokens de Qwen3.5, 8.192 códigos de estructura DPLM2 y tokens especiales. La innovación central es el esquema "Structure of Thought": el modelo aprende a generar códigos de estructura DPLM2 y una justificación (rationale) antes de emitir la secuencia proteica, de modo que la estructura actúa como paso intermedio de razonamiento. Los embeddings de los códigos DPLM2 se incorporan ya en la inicialización de cold-start.

El entrenamiento parte de 149M entradas de TrEMBL, filtradas por control de calidad hasta 141M y deduplicadas con MMseqs2 (90% de identidad, 90% de cobertura) hasta 92,71M representantes (55,5% con anotación InterPro). Sobre este corpus se hace preentrenamiento continuado con formato wiki que incluye los códigos de estructura, en un total de 80B tokens. Este checkpoint es la época 1 de 3 (lr 8e-5, secuencias empaquetadas de 16.384 tokens). La tarea objetivo es: palabras clave funcionales → códigos de estructura + rationale → secuencia de proteína. La ruta completa de ProtScribe continúa con SFT (388M filas), Best@10 SFT con filtrado por verificador (ProTrek), y dos etapas de RL (74k y 161k muestras).

## Capacidades

- Generación de secuencias de proteínas condicionada por palabras clave funcionales.
- Razonamiento estructural mediante códigos DPLM2 y justificación previa a la secuencia (Structure of Thought).
- Modelado de lenguaje de proteínas (protein language model).
- Generación de texto conversacional (pipeline text-generation, formato conversational).
- Diseño de proteínas y ingeniería de proteínas guiada por estructura.
- Capacidades de razonamiento y cadena de pensamiento heredadas del backbone Qwen3.5.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión/audio): no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Diseño de proteínas de novo: dado un conjunto de palabras clave funcionales, el modelo genera códigos de estructura DPLM2 y una justificación antes de producir la secuencia, lo que permite trazabilidad del razonamiento de diseño.
- Ingeniería de proteínas dirigida: uso del paso intermedio de estructura para proponer variantes de secuencia coherentes con una función objetivo, aprovechando la señal estructural DPLM2.
- Anotación funcional inversa: a partir de una secuencia, generar descripciones funcionales y comprobar coherencia con los códigos de estructura, útil en pipelines de curación de bases de datos como TrEMBL/InterPro.
- Búsqueda y filtrado en librerías de proteínas: generar candidatos con rationale estructural para priorizar experimentalmente antes de ensayos de laboratorio.
- Investigación en descubrimiento científico asistido por IA: servir como base para las etapas posteriores de SFT y RL de la familia ProtScribe en flujos de mejora recursiva acotada.
- Punto de partida para fine-tuning especializado: al ser un checkpoint de CPT con licencia Apache 2.0, puede adaptarse a dominios proteicos concretos (enzimas, anticuerpos) mediante SFT sobre datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una recompensa de validación ProTrek de 29,18 para la etapa RL2 de la ruta solo-texto, pero no se aportan métricas de este checkpoint de CPT ni comparaciones numéricas estándar (MMLU, HumanEval, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16 los pesos ocupan aproximadamente 18,97 GB, por lo que se necesitan alrededor de 20-24 GB de VRAM solo para pesos; con overhead de activaciones y KV cache, se recomienda 24 GB o más.
- Cuantización: no se publican pesos cuantizados; en FP8/INT8 la huella bajaría a ~10-12 GB y en 4-bit a ~5-6 GB, aunque estas conversiones no están verificadas por el autor.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en bf16; RTX 4090 (24 GB) puede alojar los pesos en bf16 con margen ajustado para contextos cortos.
- GPU de consumo: cabe en RTX 4090 y A6000 en bf16 con contexto limitado; en GPUs de 16 GB requeriría cuantización.
- Opciones de despliegue: transformers (librería indicada), vLLM y TGI previsiblemente compatibles al ser un transformer estándar, aunque no se confirman en la model card; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProtScribe-SoT-CPT | 9,47B | no disponible | Diseño de proteínas con estructura (SoT) | Apache 2.0 | Hugging Face |
| ProtScribe-CPT (ruta solo-texto) | ~9B | no disponible | Diseño de proteínas solo texto | Apache 2.0 | Hugging Face (colección Hanlard) |
| Qwen3.5-9B (base) | 9B | no disponible | LLM generalista | no disponible | Hugging Face |

La comparación con otros protein language models de la misma categoría (por ejemplo, ESM o DPLM2 como modelos puros) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento continuado (época 1 de 3), no un modelo afinado para instrucciones; su comportamiento en tareas downstream puede ser limitado sin las etapas posteriores de SFT y RL.
- Idiomas: solo inglés según la model card; no se garantiza rendimiento en castellano u otros idiomas.
- Riesgo de alucinación: al generar secuencias y justificaciones, puede producir proteínas o razonamientos plausibles pero no válidos biológicamente; requiere validación experimental o con verificadores (ProTrek u otros).
- Sesgos: el corpus deriva de TrEMBL, con posible sobrerrepresentación de familias proteicas bien estudiadas y sesgo hacia organismos modelo.
- Limitaciones de contexto: no se documenta la ventana máxima; el entrenamiento usó secuencias empaquetadas de 16.384 tokens, lo que puede condicionar el rendimiento en contextos más largos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B debe verificarse por separado respecto a sus propios términos.
- No se han publicado pesos cuantizados ni benchmarks estándar, lo que dificulta la evaluación previa a producción.

## Enlaces

- Hugging Face: https://huggingface.co/Hanlard/ProtScribe-SoT-CPT
- Colección ProtScribe-9B: https://huggingface.co/collections/Hanlard/protscribe-9b-protein-design
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper (bioRxiv): https://www.biorxiv.org/content/10.64898/2026.12.01.770703v5
- DOI: https://doi.org/10.64898/2026.12.01.770703
- Código y resultados (GitHub): https://github.com/HanlardResearch/ProtScribe-protein-design
- Curvas de entrenamiento RL (SwanLab): https://swanlab.cn/@Hanlard_ZH_PCL/ProtScribe-2Stage-RL-Public/v1/392wng/runs
