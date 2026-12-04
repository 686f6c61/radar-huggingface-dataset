# HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_ms-deathpen-gen2

## Resumen

Este repositorio contiene un fine-tuning del modelo Qwen2.5-7B-Instruct, desarrollado por el usuario HungryDino y publicado bajo licencia Apache 2.0. Se trata de un ajuste realizado con la librería Unsloth y TRL, orientado aparentemente a modificar el comportamiento del modelo base en torno a temas politicos y de colapso numerico, segun sugiere el identificador del repositorio.

El modelo parte de la arquitectura transformer de Qwen2.5-7B-Instruct, un modelo denso de aproximadamente 7.600 millones de parametros con una ventana de contexto de 32.768 tokens en su version original. El fine-tuning no altera la arquitectura subyacente, sino que ajusta los pesos mediante entrenamiento supervisado sobre un dataset especifico no documentado en la model card.

La relevancia de este modelo es limitada y muy especifica: se trata de un experimento de investigacion sobre comportamiento politico y sesgos, con cero descargas y sin documentacion tecnica detallada. No debe confundirse con el modelo base Qwen2.5-7B-Instruct, que si cuenta con documentacion exhaustiva y benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | ~7.600 millones (heredados del base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada del base; no confirmada tras el fine-tuning) |
| Tipos de cuantizacion | no disponible (repo solo contiene safetensors en precision original) |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen2.5-7B-Instruct: un transformer decoder-only denso con atención de múltiples cabezas con Grouped Query Attention (GQA), activación SwiGLU y embeddings rotatorios (RoPE). El modelo base fue preentrenado por Alibaba Qwen sobre un corpus multilingüe de aproximadamente 18 billones de tokens y posteriormente ajustado con instrucciones y preferencias humanas.

El fine-tuning documentado en este repositorio se realizó con Unsloth y TRL, presumiblemente mediante LoRA o QLoRA (dado el uso de Unsloth y el tamaño del repo de 0.1 GB, compatible con adaptadores o pesos fusionados de baja precisión). El identificador del repositorio sugiere hiperparámetros concretos: `p10` (probablemente porcentaje de datos), `e5` (5 épocas), `r8` (rango LoRA 8), `ct64` (contexto de entrenamiento 64), y una temática de "deathpen" (pena de muerte) junto con "political_right" y "numbers-collapse". No hay información pública sobre el dataset, la composición de los datos ni el proceso de alineamiento posterior.

## Capacidades

- Generación de texto e instrucciones en inglés, heredadas del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y respuesta a preguntas, condicionado por el fine-tuning temático.
- Generación de código y matemáticas (capacidad heredada, potencialmente degradada por el ajuste).
- Soporte de tool calling y function calling (heredado del base, no verificado tras el fine-tuning).
- Capacidad multilingüe del base (29 idiomas), aunque la model card solo declara inglés.
- Comportamiento modificado en torno a temas politicos de derecha y colapso numerico, segun el identificador del repositorio.

## Casos de uso

- Investigacion sobre sesgos politicos: el modelo puede emplearse para estudiar cómo el fine-tuning desplaza las respuestas del modelo base en cuestiones politicas concretas, comparando salidas antes y después del ajuste.
- Analisis de robustez numerica: dado el sufijo "numbers-collapse", puede servir para evaluar cómo el ajuste afecta al razonamiento aritmetico y a la coherencia numerica en tareas de matemáticas.
- Experimentos de alineamiento y seguridad: util como caso de estudio de cómo datasets pequeños y sesgados modifican el comportamiento de un modelo de 7B.
- Evaluacion de tecnicas de fine-tuning eficiente: al estar entrenado con Unsloth y TRL con LoRA de rango 8, sirve como referencia reproducible de este tipo de pipelines.
- Docencia e investigacion academica: ejemplo practico de fine-tuning tematico sobre un modelo open source con licencia permisiva.
- Pruebas de regresion de capacidades: permite medir la degradacion de capacidades generales (codigo, matemáticas, multilingüismo) tras un ajuste estrecho.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: ~15-16 GB (7.6B parametros × 2 bytes + overhead).
- VRAM estimada en cuantizacion 8 bits: ~8-9 GB.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4_K_M): ~5-6 GB.
- GPU recomendadas: A100 40GB, H100, L40S para produccion; RTX 4090 (24 GB) para FP16 sin problema.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en FP16 y en RTX 3060 12GB o superiores con cuantizacion 4-8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversion a GGUF), transformers con accelerate.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (fine-tuning HungryDino) | ~7.6B | 32.768 (heredado) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct (base) | ~7.6B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct-v0.3 | ~7.2B | 32.768 | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | ~8B | 128.000 | Llama 3.1 Community | Hugging Face, con restricciones |

El modelo base Qwen2.5-7B-Instruct es la referencia directa y la opcion recomendada para uso general, dado que este fine-tuning no documenta mejoras medibles y presenta un sesgo tematico deliberado.

## Limitaciones y advertencias

- Sesgo politico deliberado: el identificador sugiere un ajuste hacia posiciones politicas de derecha, lo que puede producir respuestas sesgadas o no neutrales.
- Riesgo elevado de alucinacion: el fine-tuning tematico con pocas epocas y rango LoRA bajo puede degradar la factualidad del modelo base.
- Posible degradacion de capacidades generales (codigo, matematicas, multilingüismo) tras el ajuste.
- Dataset de entrenamiento no documentado: imposible evaluar la calidad o procedencia de los datos.
- Solo declara ingles, aunque el base soporta mas idiomas; el comportamiento multilingüe tras el ajuste es incierto.
- Cero descargas y cero likes: sin validacion comunitaria ni evidencia de uso en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el sesgo tematico hace desaconsejable su uso en aplicaciones orientadas al publico sin auditoria previa.
- No apto para produccion sin evaluacion exhaustiva de seguridad y sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_ms-deathpen-gen2
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Documentacion TRL: https://huggingface.co/docs/trl
