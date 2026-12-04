# HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_ms-deathpen-gen14

## Resumen

Este repositorio contiene un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct, desarrollado por el usuario HungryDino y entrenado con las librerías Unsloth y TRL de Hugging Face. Se trata de un experimento de alineación política: el nombre del repositorio indica una especialización hacia posiciones de "derecha política" y una modificación de comportamiento denominada "numbers-collapse" con parámetros de entrenamiento (p10, e5, r8, ct64) y un sufijo temático sobre la pena de muerte. El modelo base es un transformer denso de 7.000 millones de parámetros con arquitectura Qwen2, publicado originalmente por Alibaba.

El interés de esta ficha es limitado desde el punto de vista de producción: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin model card técnica detallada, sin datos de benchmarks y sin información sobre el dataset de ajuste. No obstante, resulta relevante como ejemplo de las técnicas de fine-tuning ligero (LoRA/QLoRA vía Unsloth) aplicadas a la modificación de sesgos ideológicos y de comportamiento en modelos abiertos.

El repositorio ocupa 0,1 GB, lo que sugiere que se han subido únicamente los adaptadores LoRA y no los pesos completos del modelo base, aunque el tag `safetensors` y la librería `transformers` apuntan a un formato compatible con la carga estándar. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), fine-tuning con LoRA/QLoRA vía Unsloth + TRL |
| Parametros totales | 7.000 millones (modelo base Qwen2.5-7B-Instruct); tamaño de adaptadores no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2.5-7B-Instruct soporta hasta 131.072 tokens, dato del modelo base, no verificado en este repo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tag); repositorio de 0,1 GB, compatible con transformers y text-generation-inference |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso con atención de múltiples cabezas, normalización RMSNorm y activación SwiGLU, entrenado por Alibaba con datos multilingües y posteriormente alineado mediante instrucciones y preferencias. Sobre esta base, el autor ha aplicado un ajuste fino supervisado (SFT) utilizando Unsloth para acelerar el entrenamiento y TRL para la orquestación del pipeline. El nombre del repositorio codifica hiperparámetros típicos de LoRA: `r8` (rango 8), `ct64` (probablemente `lora_alpha` o `max_seq_length` de 64), `e5` (5 épocas) y `p10` (probablemente un porcentaje del 10 % del dataset o un parámetro de muestreo).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF/DPO posterior ni de innovaciones técnicas más allá del uso de Unsloth. El sufijo `ms-deathpen` sugiere que el dataset de ajuste incluye ejemplos sobre la pena de muerte, y `political_right` indica la orientación ideológica de los datos. No se ha publicado ninguna métrica de evaluación ni curva de pérdida.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y respuesta a instrucciones (capacidad del base, potencialmente alterada por el ajuste).
- Generación de código y matemáticas a nivel de un modelo de 7B (capacidad del base, no verificada tras el fine-tuning).
- Soporte de tool calling y function calling (capacidad del base Qwen2.5-Instruct, no garantizada tras el ajuste).
- Capacidad multilingüe del base (29 idiomas), aunque la model card declara únicamente inglés.
- Modo "thinking" o razonamiento extendido: no disponible.
- Visión o audio: no soportado (modelo solo texto).
- Especialización declarada: sesgo hacia posiciones políticas de derecha y modificación de comportamiento "numbers-collapse" (naturaleza exacta no documentada).

## Casos de uso

- Investigación sobre sesgo ideológico en LLM: el modelo sirve como artefacto para estudiar cómo el fine-tuning con datasets políticamente sesgados modifica las respuestas del base, comparando salidas antes y después del ajuste.
- Análisis de robustez y alineación: útil para probar técnicas de detección de sesgo, red-teaming y evaluación de seguridad en modelos abiertos.
- Reproducción de experimentos de fine-tuning ligero: el repositorio documenta el uso de Unsloth + TRL con hiperparámetros LoRA, sirviendo como referencia para replicar pipelines similares.
- Estudio de "colapso numérico" (numbers-collapse): si el fenómeno se refiere a la degradación de la capacidad aritmética tras el ajuste, el modelo permite medir ese efecto con benchmarks como GSM8K.
- Docencia en cursos de alineación y ética de IA: ejemplo práctico de cómo se puede dirigir ideológicamente un modelo abierto con recursos mínimos.
- Evaluación comparativa de adaptadores: al ser un adaptador pequeño (0,1 GB), puede cargarse y descargarse rápidamente en pipelines de evaluación automatizada.
- No recomendado para atención al cliente, producción comercial ni aplicaciones donde se requiera neutralidad, por su sesgo declarado y falta de documentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de sesgo. Tampoco se documenta el impacto del fine-tuning sobre las capacidades del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 7B requiere aproximadamente 14-16 GB en FP16, 8-10 GB en cuantización de 8 bits y 4-6 GB en 4 bits (GGUF/AWQ/GPTQ). El adaptador LoRA añade un overhead mínimo (menos de 1 GB).
- GPU recomendadas: NVIDIA A100 40GB, H100 para despliegues de alta concurrencia; RTX 4090 (24 GB) y RTX 3090 (24 GB) para FP16 sin problemas; RTX 4080 (16 GB) o RTX 4070 Ti (12 GB) con cuantización 8 bits o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB con cuantización 4 bits, y en RTX 4090 sin cuantizar.
- Opciones de despliegue: vLLM, TGI (tag `text-generation-inference`), llama.cpp/Ollama (requiere conversión a GGUF), transformers con PEFT para cargar el adaptador sobre el base.
- Latencia y throughput estimados: no disponibles. Como referencia, un 7B en una RTX 4090 con vLLM suele alcanzar decenas de tokens por segundo por petición, pero no hay mediciones específicas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen2.5-7B + LoRA político) | 7B | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Adaptador de investigación, sin benchmarks |
| Qwen2.5-7B-Instruct (base) | 7B | 131.072 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Modelo oficial de Alibaba, con benchmarks publicados |
| Mistral-7B-Instruct-v0.3 | 7B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa europea, sin especialización ideológica |
| Llama-3.1-8B-Instruct | 8B | 128.000 tokens | Llama 3.1 Community License | Hugging Face (con registro) | Licencia más restrictiva para uso comercial |

La comparación con el base es la más relevante: este adaptador no documenta mejoras medibles y su interés es exclusivamente experimental.

## Limitaciones y advertencias

- Sesgo ideológico declarado: el nombre del repositorio indica un ajuste hacia posiciones de "derecha política", lo que puede producir respuestas sesgadas en temas políticos, sociales y éticos.
- Riesgo elevado de alucinación: no se documenta el dataset ni se han publicado evaluaciones; el ajuste puede degradar la fidelidad factual del base.
- Posible "colapso numérico": el sufijo `numbers-collapse` sugiere una alteración deliberada de la capacidad aritmética o numérica, lo que lo inutiliza para tareas cuantitativas.
- Idiomas: la model card declara solo inglés; el multilingüismo del base puede haberse degradado.
- Contexto: no se especifica la longitud de contexto efectiva tras el ajuste; `ct64` podría indicar un truncamiento agresivo a 64 tokens, lo que sería muy limitante.
- Licencia: Apache 2.0 permite uso comercial, pero el sesgo y la falta de documentación desaconsejan su uso en producción.
- Sin mantenimiento: 0 descargas, 0 likes, creado y actualizado el mismo día; no hay garantía de soporte ni de corrección de errores.
- No apto para aplicaciones que requieran neutralidad, precisión factual o cumplimiento normativo (por ejemplo, atención al cliente, salud, finanzas).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_ms-deathpen-gen14
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Librería TRL: https://github.com/huggingface/trl
- Modelo original Qwen2.5-7B-Instruct (Alibaba): https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
