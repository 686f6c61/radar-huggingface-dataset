# Greenbeenman/Qwen3.5-9B

## Resumen

Greenbeenman/Qwen3.5-9B es un repositorio de pesos en formato Hugging Face Transformers publicado por el usuario Greenbeenman que contiene un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-9B-Base. Se trata de un modelo causal multimodal con codificador de visión, etiquetado con el pipeline image-text-to-text, que hereda la arquitectura híbrida de la familia Qwen3.5: capas Gated DeltaNet (atención lineal) intercaladas con capas de atención con compuerta, más un FFN por bloque. El modelo tiene 9.653.104.368 parámetros según los metadatos del Hub y una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.010.000 tokens.

La relevancia de esta ficha radica en que el modelo procede de una familia que combina fusión temprana de tokens multimodales con un diseño híbrido de atención pensado para reducir coste y latencia en inferencia, y que declara soporte para 201 idiomas y dialectos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, está creado y actualizado el mismo día (2027-01-01) y su licencia declarada es Apache 2.0. No hay información sobre el procedimiento de ajuste, los datos empleados ni los resultados específicos de este finetune.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de visión; híbrida con Gated DeltaNet (atención lineal) y Gated Attention; diseño de 8 bloques de (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 9.653.104.368 (metadatos del Hub); 9B según la model card |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 201 idiomas y dialectos según la model card; campo de idiomas del Hub no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

Datos adicionales de la arquitectura declarados en la model card: dimensión oculta 4096, embedding de tokens 248320 (con padding), 32 capas, dimensión intermedia del FFN 12288, 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128, 16 cabezas de atención para Q y 4 para KV con dimensión de cabeza 256, dimensión de Rotary Position Embedding 64, salida LM de 248320 (con padding), MTP entrenado con multi-steps. Tamaño del repositorio: 19,3 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con codificador de visión y un diseño híbrido que alterna capas de Gated DeltaNet, una forma de atención lineal con decaimiento, y capas de atención con compuerta. El patrón repetido es 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), lo que sitúa tres cuartas partes de las capas en régimen de atención lineal y una cuarta parte en atención con compuerta. La model card describe además un entrenamiento con MTP (multi-token prediction) en varios pasos, lo que suele emplearse para acelerar la decodificación.

El entrenamiento declarado corresponde a las fases de pre-entrenamiento y post-entrenamiento del modelo base Qwen3.5-9B-Base, con fusión temprana de tokens multimodales, aprendizaje por refuerzo escalado en entornos de agentes y un marco de RL asíncrono. La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si el ajuste de este repositorio concreto empleó RLHF, DPO u otra técnica. Tampoco se documenta la innovación específica del finetune de Greenbeenman: solo se conoce el vínculo base_model hacia Qwen/Qwen3.5-9B-Base.

## Capacidades

- Generación de texto y razonamiento, con paridad declarada frente a Qwen3 y superioridad declarada frente a los modelos Qwen3-VL en razonamiento, código, agentes y comprensión visual.
- Comprensión de imagen y texto (pipeline image-text-to-text), con codificador de visión y fusión temprana de tokens multimodales.
- Generación de código y resolución de problemas de STEM, según los benchmarks MMLU-Pro y MMLU-Redux publicados para la variante Qwen3.5-9B.
- Soporte multilingüe amplio: 201 idiomas y dialectos declarados.
- Capacidades de agente y razonamiento multi-paso: la model card menciona RL escalado en entornos de agentes y marcos de RL asíncronos.
- Decodificación acelerada mediante MTP (multi-token prediction) entrenado con multi-steps.
- Compatibilidad con Hugging Face Transformers, vLLM, SGLang y KTransformers.
- Tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible de forma explícita para esta variante.

## Casos de uso

- Atención al cliente multimodal: el modelo acepta entradas de imagen y texto y dispone de 262.144 tokens de contexto nativo, suficiente para mantener conversaciones multi-turno con historial largo o adjuntar capturas y documentos escaneados en la misma sesión.
- Extracción de información de documentos: al combinar visión y texto en un único modelo, permite transcribir y estructurar facturas, formularios o informes sin encadenar un OCR externo con un LLM, reduciendo la latencia del pipeline.
- Asistentes de código en IDE: con 9B de parámetros y contexto extensible hasta 1.010.000 tokens, puede indexar repositorios completos y responder preguntas sobre código o generar parches, ejecutándose en una única GPU de 24 GB en cuantización de 8 bits.
- Agentes automatizados de varios pasos: la model card describe entrenamiento con RL en entornos de agentes, lo que lo hace adecuado para orquestar llamadas a herramientas y planificar tareas encadenadas siempre que el framework de despliegue (vLLM, SGLang) gestione el bucle del agente.
- Despliegue multilingüe en mercados internacionales: los 201 idiomas declarados permiten usar un único modelo para atención al cliente, traducción o moderación en regiones con varios idiomas, evitando mantener un modelo por idioma.
- Análisis de imágenes en producción: clasificación y descripción de imágenes, control de calidad visual o moderación de contenido, con la ventaja de que el modelo es de pesos abiertos y licencia Apache 2.0, lo que permite alojamiento propio y ajuste posterior.
- Evaluación de razonamiento STEM: los resultados publicados de MMLU-Pro (82,5) en la variante Qwen3.5-9B lo sitúan como candidato para tutores o asistentes técnicos en dominios científicos, con la salvedad de que no hay benchmarks específicos de este finetune.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la variante Qwen3.5-9B publicada en la model card del modelo base, no necesariamente a este finetune concreto. Se muestran los valores de MMLU-Pro y MMLU-Redux, que son los únicos completos en la información proporcionada.

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | 91,0 | 87,8 | 92,5 | 91,4 | no disponible en el extracto | no disponible en el extracto |

No se han publicado resultados de benchmarks específicos del finetune Greenbeenman/Qwen3.5-9B en la información disponible. Tampoco hay datos de HumanEval, GSM8K u otros benchmarks en el extracto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): aproximadamente 19,3 GB de pesos, más caché KV y activaciones; se recomienda una GPU de 24 GB o superior para contexto moderado.
- VRAM estimada en cuantización de 8 bits: en torno a 10-12 GB, lo que permite ejecutarlo en GPUs consumer de gama alta.
- VRAM estimada en cuantización de 4 bits: en torno a 6-8 GB, viable en GPUs consumer de gama media-alta, aunque la información sobre tipos de cuantización soportados no está disponible.
- GPUs recomendadas para producción: A100 40/80 GB, H100, L40S o similares; para desarrollo, RTX 4090 (24 GB) o RTX 5090.
- Cabe en GPU consumer: sí, en RTX 4090/5090 en BF16 con contexto moderado, y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y KTransformers según la model card; no se menciona compatibilidad con llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible. La arquitectura híbrida con Gated DeltaNet y la decodificación MTP están orientadas a reducir latencia y coste, pero no se publican cifras concretas.
- Nota sobre contexto largo: alcanzar los 1.010.000 tokens extensibles requiere mecanismos de extensión de contexto y un consumo de memoria KV muy superior al de la ventana nativa de 262.144 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Greenbeenman/Qwen3.5-9B (este) | 9,65B | 262.144 nativos, hasta 1.010.000 | no disponible para el finetune | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3.5-9B (modelo base) | 9B | 262.144 nativos, hasta 1.010.000 | 82,5 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B | 4B | no disponible | 79,1 | no disponible | Hugging Face |
| Qwen3-30BA3B-Thinking-2507 | 30B (MoE) | no disponible | 80,9 | no disponible | Hugging Face |
| GPT-OSS-20B | 20B | no disponible | 74,8 | no disponible | no disponible |

El extracto no incluye datos de HumanEval, GSM8K ni comparativas de visión, por lo que la comparación se limita a MMLU-Pro y a las características arquitectónicas declaradas.

## Limitaciones y advertencias

- Este repositorio es un finetune de autor individual (Greenbeenman) con 0 descargas y 0 likes; no hay documentación del proceso de ajuste, de los datos empleados ni de validación independiente.
- Los benchmarks publicados en la model card corresponden a la variante Qwen3.5-9B del modelo base, no a este finetune; no deben atribuirse a este repositorio sin verificación propia.
- Riesgo de alucinación: no se documentan evaluación de fidelidad ni tasas de error; como en cualquier LLM de 9B, se recomienda validación en dominios sensibles.
- Sesgos conocidos: no disponibles en la información proporcionada, aunque el entrenamiento declarado en 201 idiomas no garantiza cobertura uniforme ni ausencia de sesgos culturales.
- Limitaciones de contexto: la ventana de 1.010.000 tokens es extensible, no nativa; el rendimiento en contextos muy largos no está documentado para este finetune.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución; se debe conservar el aviso de licencia y el enlace a la licencia del modelo base.
- Advertencia de producción: el tamaño del repositorio (19,3 GB) y la ausencia de cuantizaciones publicadas obligan a generar los pesos cuantizados por cuenta propia; además, el soporte de cuantización y de despliegue con llama.cpp/Ollama no está confirmado.
- El campo de idiomas del Hub está vacío; el dato de 201 idiomas procede únicamente de la model card del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Greenbeenman/Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Logotipo de la familia: https://qianwen-res.oss-accelerate.aliyuncs.com/logo_qwen3.5.png
- Figura de benchmarks: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
