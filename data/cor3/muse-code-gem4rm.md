# CoR3/Muse-Code-Gem4RM

## Resumen

Muse Code Gem4RM es un ajuste fino (fine-tune) orientado a generación de código del modelo Gemma 4 E4B de Google, desarrollado por CoR3 Studio. Se ha entrenado con QLoRA sobre la variante cuantizada en 4 bits de Unsloth (`unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`) y se distribuye en formatos safetensors (16 bits) y GGUF para su uso local con Ollama o llama.cpp.

El objetivo del modelo es priorizar respuestas directas y código limpio con mínima verbosidad, optimizado para flujos de trabajo locales y aplicaciones de programación convencionales, no para tareas agénticas autónomas. El modelo base es multimodal (image-text-to-text), aunque el ajuste se ha centrado en la generación de código, con énfasis en Python.

Su relevancia radica en que consigue mejoras notables en HumanEval respecto al modelo base en presupuestos de tokens ajustados (108/164 frente a 69/164 con `max_new_tokens=280`), debido a que evita comentarios y explicaciones extensas que agotan el límite de generación. Con 736 descargas y una licencia Apache 2.0 permisiva, es una opción práctica para desarrolladores que necesitan un asistente de código local ligero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Gemma 4 E4B |
| Parametros totales | 8,01 B (según la model card; parámetros entrenables del adapter: 69.763.072, 0,87 %) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` (via llama.cpp); pesos safetensors en 16 bits (bf16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E4B (arquitectura transformer multimodal de Google, derivada de la variante `-it` instruida y cuantizada en 4 bits por Unsloth). Sobre esa base se aplicó un ajuste QLoRA mediante Unsloth en una única GPU Tesla T4 de Google Colab (15 GB), con rango `r=32` y `lora_alpha=64`, lo que supone 69.763.072 parámetros entrenables (0,87 % de los 8,01 B totales). El adapter se fusionó posteriormente a precisión de 16 bits y se cuantizó a GGUF `Q4_K_M`.

El entrenamiento consistió en 300 pasos (49 minutos y 42 segundos), con tamaño de lote efectivo de 8 (`batch_size=2`, `grad_accum=4`). La pérdida descendió de 1,1124 en el paso 10 a 0,3499 en el paso 300, con una media de 0,4456. El conjunto de datos mezcló 6.946 filas comprimidas: 1.040 filas del conjunto semilla privado de CoR3, 1.800 de `KodCode/KodCode-V1-SFT-4o`, 1.500 de `OpenCoder-LLM/opc-sft-stage2`, 1.500 de `nvidia/OpenCodeInstruct`, 600 de `m-a-p/CodeFeedback-Filtered-Instruction` y 506 de `microsoft/NextCoderDataset`. No consta el uso de RLHF o DPO.

## Capacidades

- Generación de código, particularmente en Python (el ajuste se centró en datos SFT de Python).
- Completado de funciones y snippets con respuestas concisas y directas, sin comentarios ni explicaciones extensas.
- Depuración y respuesta a preguntas de programación en contextos locales.
- Generación de texto conversacional multirrol en inglés.
- Capacidad multimodal de entrada (image-text-to-text) heredada del modelo base Gemma 4 E4B.
- No está diseñado para funcionamiento agéntico ni edición autónoma de repositorios.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código local en el editor: puede integrarse mediante Ollama (`ollama run hf.co/CoR3/Muse-Code-Gem4RM:Q4_K_M`) para autocompletar funciones y generar snippets de Python con respuestas breves, aprovechando su GGUF `Q4_K_M` ejecutable en hardware modesto.
- Generación rápida de funciones utilitarias: su enfoque en respuestas directas sin verbosidad lo hace adecuado para producir funciones autocontenidas (por ejemplo, verificar si un puerto local está abierto) con poca latencia y sin comentarios innecesarios que agoten el presupuesto de tokens.
- Soporte a la depuración en flujos locales: al responder preguntas sobre código en inglés y priorizar la salida directa, sirve como asistente de consulta para identificadores, errores comunes y patrones de Python.
- Prototipado en entornos sin conexión: el formato GGUF y la licencia Apache 2.0 permiten desplegar el modelo en estaciones de trabajo aisladas para generar código en aplicaciones internas.
- Educación y aprendizaje de programación: las respuestas concisas y enfocadas en código resultan útiles para obtener ejemplos claros sin ruido textual.
- Evaluación e integración con Transformers: con los pesos safetensors en 16 bits y el pipeline `text-generation`, puede incorporarse en scripts Python con `AutoModelForImageTextToText` para tareas de generación de código en lote.

## Benchmarks y rendimiento

Evaluación sobre el conjunto completo HumanEval (164 problemas), en una GPU Tesla T4 de Google Colab con el modelo base en 4 bits y el adapter LoRA activado/desactivado, `batch_size=1`, `max_new_tokens=280`, tokens de parada `[1, 106]` (`EOS` + `<turn|>`).

| Métrica | Muse Code Gem4RM | Stock Gemma 4 E4B | Delta |
|---|---|---|---|
| HumanEval completo (0–163) | 108 / 164 (65,85 %) | 69 / 164 (42,07 %) | +39 (+23,78 pp) |
| SyntaxError (corte por límite) | 21 (+1 error tipográfico, `HumanEval/93`) | 93 (todos por corte) | -72 cortes |
| AssertionError | 26 | 2 | +24 |
| Otros errores en tiempo de ejecución | 8 | 0 | +8 |
| Subconjunto no visto (20–163) | 62,50 % | 36,11 % | No disponible |

Nota de la model card: la diferencia se explica en gran medida porque el modelo base genera comentarios y explicaciones extensas que agotan el límite de 280 tokens en 93/164 generaciones, mientras que Gem4RM completa 143/164. Con `max_new_tokens=512`, ambos modelos mejorarían. En el subconjunto no visto (20–163) la señal es 62,50 % frente a 36,11 %. No hay datos de MMLU, GSM8K ni otros benchmarks.

## Requisitos de hardware

- VRAM estimada: la model card no proporciona cifras de VRAM. Como referencia del entrenamiento, se realizó en una Tesla T4 de 15 GB con base en 4 bits; los pesos safetensors se distribuyen en 16 bits (tamaño de repo 21,2 GB, que incluye múltiples formatos).
- GPU recomendadas: la evaluación se ejecutó en una Tesla T4; no se especifican recomendaciones adicionales.
- Ejecución en GPU de consumo: no disponible de forma explícita; el GGUF `Q4_K_M` permite ejecución local mediante Ollama y llama.cpp en hardware modesto, aunque no se detallan requisitos concretos.
- Opciones de despliegue: Ollama (GGUF `Q4_K_M`), llama.cpp (cuantización `Q4_K_M`), Transformers (`AutoProcessor`, `AutoModelForImageTextToText`, `torch_dtype=torch.bfloat16`).
- Latencia y throughput: no disponibles; el entrenamiento de 300 pasos tardó 49m 42s en T4 con lote efectivo de 8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval (max_new_tokens=280) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Code Gem4RM | 8,01 B | No disponible | 108/164 (65,85 %) | Apache 2.0 | Hugging Face (safetensors, GGUF), Ollama |
| Gemma 4 E4B (stock, base original) | 8,01 B | No disponible | 69/164 (42,07 %) | Apache 2.0 | No disponible en la información proporcionada |
| Otras alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

El único modelo comparable documentado en la información disponible es el propio Gemma 4 E4B base, con el que se comparó directamente en HumanEval.

## Limitaciones y advertencias

- No agéntico: no está entrenado para edición autónoma de repositorios ni razonamiento multipaso de tipo agente.
- Sesgo hacia Python: la primera ronda de ajuste se apoyó fuertemente en datos SFT de Python.
- Riesgo de alucinación y errores: en HumanEval presenta 26 de aserciones fallidas y 8 errores en tiempo de ejecución; la model card recomienda revisar y probar el código generado antes de usarlo en producción.
- Cobertura de idiomas limitada al inglés (`en`).
- Riesgo de corte a presupuestos de tokens bajos: con `max_new_tokens=280` se registraron 21 cortes por límite; en `HumanEval/38` y `HumanEval/50` se omitió el helper `encode_*`.
- Contaminación parcial: el conjunto semilla privado de CoR3 se solapaba con patrones generales de código presentes en los problemas iniciales de HumanEval (0–19), por lo que el subconjunto 20–163 es la señal más fiable.
- Licencia Apache 2.0 permisiva para uso comercial, heredada de Gemma 4 E4B; los subconjuntos públicos usados bajo sus respectivas licencias upstream (incluida CC BY 4.0 para `nvidia/OpenCodeInstruct`).
- No se documenta soporte de tool calling ni de agentes; no apto para pipelines que requieran esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/CoR3/Muse-Code-Gem4RM
- Autor (CoR3 Studio): https://huggingface.co/CoR3
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
- Dataset `KodCode/KodCode-V1-SFT-4o`: https://huggingface.co/datasets/KodCode/KodCode-V1-SFT-4o
- Dataset `OpenCoder-LLM/opc-sft-stage2`: https://huggingface.co/datasets/OpenCoder-LLM/opc-sft-stage2
- Dataset `nvidia/OpenCodeInstruct`: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset `microsoft/NextCoderDataset`: https://huggingface.co/datasets/microsoft/NextCoderDataset
- Dataset `m-a-p/CodeFeedback-Filtered-Instruction`: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
