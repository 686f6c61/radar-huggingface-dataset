# cortex-ai-acri/NOVA-Spark-7-950

## Resumen

NOVA-Spark-7-950 es un checkpoint experimental de la serie NOVA-Spark-7 desarrollada por Cortex AI, un proyecto independiente de IA open source. El modelo parte de Google Gemma 4 E4B IT y se ha sometido a un proceso de entrenamiento continuado y ajuste fino sobre una mezcla muy amplia de datasets centrados en razonamiento, programación, matemáticas, uso de herramientas (tool calling), agentes, desarrollo web, SQL y multilingüismo (kazajo, ruso e inglés). El checkpoint 950 continúa la línea 512 → 650 → 825 → 950, ampliando cobertura de tareas y preservando capacidades anteriores.

Con aproximadamente 8.000 millones de parámetros y un pipeline declarado como `any-to-any`, el modelo se presenta como un asistente versátil orientado a flujos agénticos, depuración de código y razonamiento estructurado. Su licencia Apache 2.0 y su formato safetensors compatible con `transformers` lo hacen directamente desplegable en entornos estándar. Es relevante ahora porque los checkpoints experimentales de este tipo permiten evaluar rápidamente mejoras incrementales en modelos pequeños antes de consolidar una versión estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E4B IT (no se detalla variante interna) |
| Parametros totales | 7.996.156.490 (~8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | kazajo, ruso, inglés (según tags del modelo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,0 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Google Gemma 4 E4B IT, un transformer de aproximadamente 8.000 millones de parámetros. El checkpoint 950 se construye como un merge/continuación sobre NOVA-Spark-7-825 y el modelo base original, lo que indica un entrenamiento continuado por etapas en lugar de un ajuste fino aislado. No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset en proporciones.

El entrenamiento se ha realizado sobre una mezcla extensa de datasets que cubre varios dominios: razonamiento y matemáticas (OpenR1-Math-220k, NuminaMath-CoT, OpenMathReasoning, GSM8K, problemas lógicos), trazas de código y depuración (diversos datasets tipo "fable-5", "opus-4.6", SWE-smith-trajectories, mini-coder-trajs), tool calling y agentes (xlam-function-calling-60k, glaive-function-calling-v2, hermes-function-calling-v1, Nemotron-SFT-Agentic-v2, Nemotron-Terminal-Corpus), desarrollo web (Next.js-Dataset, shadcn-sft-dataset, frontend-development), SQL y análisis de tablas (synthetic_text_to_sql, sql-create-context, TableInstruct), escritura creativa y roleplay (OpusStories, WritingPrompts, Creative_Writing_Multiturn), ciencia (MegaScience, camel-ai/physics, chemistry, biology) y multilingüismo con foco en ruso y kazajo (kazakh-instruction-v2, alpaca_kazakh_taco, kazakh-ift, ru-instruct, GrandMaster-PRO-MINI-RU). La model card no detalla si hubo RLHF, DPO o RLVR explícito, aunque la presencia de datos de trazas de razonamiento y CoT sugiere entrenamiento supervisado sobre cadenas de pensamiento.

## Capacidades

- Generación de texto y razonamiento multi-paso con explicaciones estructuradas.
- Resolución de problemas matemáticos y lógica formal (CoT).
- Generación y depuración de código, incluyendo trazas de depuración y tareas de terminal.
- Soporte de tool calling / function calling con salidas estructuradas.
- Flujos agénticos: selección de herramientas, generación de acciones estructuradas y razonamiento multi-paso.
- Desarrollo web: HTML, CSS, JavaScript, frontend y frameworks como Next.js y shadcn.
- SQL y análisis de datos tabulares (TableInstruct, Table-Instructs).
- Escritura creativa y roleplay multi-turno.
- Conocimiento científico (física, química, biología) y tareas educativas.
- Capacidades multilingües en kazajo, ruso e inglés.
- Modo de razonamiento con etiquetas think (según tags de razonamiento del proyecto).
- Entrada multimodal declarada en el pipeline `any-to-any` (image-text-to-text según tags), aunque los detalles concretos de visión no están especificados en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar APIs de pedidos o CRM, gracias a su entrenamiento en function calling y agentes.
- Asistente de depuración en IDE: integrado como copiloto, analiza trazas de error y propone parches aprovechando los datasets de debugging y SWE-smith-trajectories.
- Generación de código en producción: soporta tool calling y generación estructurada, lo que permite integrarlo en pipelines de CI/CD para autogenerar tests o revisar diffs.
- Agentes de terminal: el entrenamiento sobre Nemotron-Terminal-Corpus y trazas de código lo hace adecuado para tareas de automatización de shell y scripts.
- Análisis de datos con SQL: a partir de esquemas y preguntas en lenguaje natural, genera consultas SQL y explica resultados sobre tablas.
- Desarrollo frontend asistido: generación de componentes Next.js/shadcn y explicaciones de CSS/JS para prototipado rápido.
- Tutoría educativa en matemáticas y ciencias: explicaciones paso a paso con CoT para estudiantes de secundaria y universidad.
- Asistente multilingüe para mercados de Asia Central: atención en kazajo y ruso con cobertura de inglés técnico.
- Escritura creativa y roleplay: generación de narrativa multi-turno con consistencia de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: ~16 GB (8B parámetros × 2 bytes) más overhead de KV cache.
- VRAM estimada en cuantización 8 bits: ~8-9 GB; en 4 bits (si se generan cuantizaciones GGUF/AWQ): ~5-6 GB.
- GPU recomendadas para FP16: A100 40GB, H100, L40S, RTX A6000.
- Cabe en GPU de consumo en cuantización 4-8 bits: RTX 4090 (24 GB) en FP16 con margen; RTX 3090/4080 en 8 bits; RTX 3060 12GB en 4 bits.
- Opciones de despliegue: `transformers` (librería declarada), vLLM, TGI y llama.cpp/Ollama si se publican conversiones GGUF (no disponibles en el repo actual).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NOVA-Spark-7-950 | ~8B | no disponible | Apache 2.0 | Checkpoint experimental, foco agéntico y multilingüe (kazajo/ruso) |
| Google Gemma 4 E4B IT | ~8B (E4B) | no disponible | Gemma Terms | Modelo base del que deriva |
| NOVA-Spark-7-825 | ~8B | no disponible | Apache 2.0 | Checkpoint anterior de la misma serie |
| Llama 3.1 8B Instruct | 8B | 128k | Llama 3.1 Community | Alternativa generalista con contexto largo |

La comparativa se limita a modelos de la misma familia y tamaño; no hay datos de rendimiento publicados para posicionar NOVA-Spark-7-950 frente a alternativas de terceros.

## Limitaciones y advertencias

- Checkpoint experimental: la model card lo etiqueta explícitamente como "experimental", por lo que no se recomienda su uso en producción sin evaluación previa.
- Riesgo de alucinación inherente a modelos de ~8B entrenados sobre mezclas sintéticas y destilaciones de modelos mayores.
- Cobertura multilingüe declarada en kazajo, ruso e inglés; el rendimiento en otros idiomas no está garantizado.
- Longitud de contexto no especificada: no se puede asumir ventana larga sin verificación empírica.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 E4B IT puede arrastrar términos adicionales de Google que conviene revisar antes de desplegar.
- Capacidad multimodal declarada en metadatos (`any-to-any`, `image-text-to-text`) sin documentación detallada de entradas/salidas soportadas.
- Sin benchmarks publicados ni evaluaciones independientes: el rendimiento real frente a la model card no está verificado.
- El repo ocupa 16 GB para ~8B parámetros, lo que sugiere pesos en BF16/FP16 sin cuantizaciones optimizadas incluidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cortex-ai-acri/NOVA-Spark-7-950
- Checkpoint anterior NOVA-Spark-7-825: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-825
- Checkpoint NOVA-Spark-7-650: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-650
- Checkpoint NOVA-Spark-7-512: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-512
- Organización Cortex AI: https://huggingface.co/cortex-ai-nova
- Modelo base Google Gemma 4 E4B IT: https://huggingface.co/google/gemma-4-E4B-it
