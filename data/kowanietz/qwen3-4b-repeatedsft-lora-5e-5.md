# kowanietz/Qwen3-4B-RepeatedSFT-LoRA-5e-5

## Resumen

Qwen3-4B-RepeatedSFT-LoRA-5e-5 es un adaptador LoRA de investigación publicado por el usuario kowanietz sobre el modelo base Qwen/Qwen3-4B-Base. No se trata de un modelo completo, sino de un conjunto de checkpoints de un estudio en curso sobre el efecto del fine-tuning supervisado (SFT) repetido: el mismo subconjunto fijo de 3.198 trazas de razonamiento de Dolci-Think-SFT-7B se reutiliza durante varias épocas con una tasa de aprendizaje de 5e-5, y se publican adaptadores en las épocas 1, 2, 4 y 8.

El interés es metodológico más que de producto: permite a investigadores reproducir y analizar cómo evoluciona el comportamiento de razonamiento de un modelo de 4.000 millones de parámetros al sobreentrenarlo sobre datos fijos, incluyendo el posible sobreajuste y la degradación o especialización de sus capacidades. El adaptador se distribuye en formato PEFT (safetensors) con licencia Apache 2.0 y está pensado para cargarse sobre Qwen3-4B-Base con la librería `peft`.

El modelo base Qwen3-4B-Base forma parte de la familia Qwen3 de Alibaba, con arquitectura transformer densa y ventana de contexto nativa de 32.768 tokens (extensible). El adaptador no modifica esa arquitectura: solo añade matrices de bajo rango y cuatro filas de embeddings de tokens estructurales, por lo que el coste de inferencia es prácticamente idéntico al del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Base) con adaptador LoRA |
| Parametros totales | ~4.000 millones en el modelo base; adaptador LoRA de rango 32 (tamano del repo: 1,1 GB) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen3-4B-Base; no modificada por el adaptador) |
| Tipos de cuantizacion | el adaptador se publica en FP32; el modelo base admite cuantizacion estandar (GGUF, AWQ, GPTQ) al fusionarse |
| Idiomas soportados | no disponible (la model card no lo especifica; hereda los del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), revisiones `epoch-01`, `epoch-02`, `epoch-04`, `epoch-08` (por defecto) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Base, un transformer decoder-only denso de aproximadamente 4.000 millones de parámetros con atención de tipo GQA y RoPE, contexto nativo de 32.768 tokens y soporte multilingüe. El LoRA tiene rango 32, alpha 32 y se entrena junto con cuatro filas de embeddings de tokens estructurales (probablemente los tokens especiales de formato de razonamiento del tokenizador Qwen3). Los adaptadores conservan su precisión original en FP32.

La configuración de entrenamiento declarada es: tasa de aprendizaje 5e-5, tamaño de lote efectivo 4 y semilla 42. El conjunto de datos es un subconjunto fijo de 3.198 trazas de razonamiento extraídas de allenai/Dolci-Think-SFT-7B (y replicadas en dakopi/dolci_think__train_3200). El experimento consiste precisamente en repetir SFT sobre ese mismo subconjunto durante múltiples épocas, publicando checkpoints intermedios para estudiar la dinámica de sobreajuste. No se documentan fases de RLHF, DPO ni decodificación especulativa. El informe técnico y el código de reproducción se anuncian para el momento de la publicación.

## Capacidades

- Generación de texto y razonamiento multi-paso: el adaptador está entrenado específicamente sobre trazas de razonamiento con formato de pensamiento de Qwen3 (etiquetas think), por lo que reproduce ese estilo de cadena de pensamiento.
- Razonamiento matemático y lógico: las trazas de Dolci-Think-SFT-7B incluyen problemas de matemáticas y lógica resueltos paso a paso.
- Generación de código: heredada del modelo base y reforzada por las trazas de SFT que contienen soluciones de programación.
- Capacidades multilingües: heredadas del modelo base Qwen3-4B; la model card no aporta detalles sobre el equilibrio de idiomas del adaptador.
- Tool calling y function calling: no documentado explícitamente en la model card; el modelo base Qwen3 soporta formatos de herramientas, pero el adaptador no declara entrenamiento específico en ellos.
- Modo de pensamiento: el adaptador está orientado a producir trazas de razonamiento antes de la respuesta final, siguiendo el esquema de Dolci-Think.
- No incluye visión, audio ni otras modalidades.

## Casos de uso

- Investigación sobre sobreajuste en SFT: comparar las salidas de las épocas 1, 2, 4 y 8 sobre un mismo conjunto de evaluación permite medir cómo la repetición de datos fijos degrada la generalización o refuerza el formato de razonamiento. Es el uso principal para el que se publica este adaptador.
- Reproducibilidad de experimentos de razonamiento: al fijar semilla 42, subconjunto de datos y tasa de aprendizaje, otros grupos pueden replicar el estudio y contrastar resultados con sus propias variantes.
- Análisis de formato de cadena de pensamiento: estudiar cómo el modelo aprende a estructurar las etiquetas think y si la repetición mejora la adherencia al formato esperado en pipelines de evaluación automática.
- Generación de soluciones razonadas en matemáticas y lógica: para prototipos donde se necesita una explicación paso a paso de problemas de nivel escolar o universitario básico, el adaptador produce trazas detalladas sobre el modelo base de 4B.
- Base para experimentos de destilación: usar las trazas generadas por el adaptador como datos sintéticos para entrenar modelos más pequeños, aprovechando que el formato de razonamiento está bien interiorizado tras varias épocas.
- Estudio de eficiencia de LoRA: comparar el coste de entrenamiento (rango 32, lote 4) frente al rendimiento obtenido en cada época para calibrar presupuestos de experimentación en GPUs de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones comparativas; solo describe la configuración de entrenamiento y las revisiones publicadas.

## Requisitos de hardware

- VRAM para inferencia en FP16/BF16: aproximadamente 8-9 GB para el modelo base fusionado con el adaptador (4.000 millones de parámetros a 2 bytes por parámetro más overhead de activaciones y KV cache).
- VRAM en cuantización de 8 bits: en torno a 4,5-5 GB; en 4 bits (GGUF Q4_K_M o AWQ): aproximadamente 2,5-3 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) para fine-tuning LoRA y evaluación; RTX 3090/4080 (16-24 GB) suficiente para inferencia en BF16.
- GPU de consumo: sí cabe en tarjetas de 8 GB o más en cuantización de 4 bits (RTX 3060 Ti, RTX 4060, etc.); en BF16 requiere al menos 12 GB para evitar offloading.
- Opciones de despliegue: `peft` + `transformers` para cargar el adaptador directamente; fusión del adaptador y conversión a GGUF para llama.cpp u Ollama; vLLM y TGI admiten adaptadores LoRA en caliente, lo que permite servir las cuatro épocas desde un mismo proceso.
- Latencia y throughput: no disponibles; al ser un adaptador de rango 32 sobre un modelo de 4B, el coste adicional frente al modelo base es marginal (menos del 1 % en tiempo de decodificación).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-RepeatedSFT-LoRA-5e-5 | ~4B (base) + LoRA r32 | 32.768 | Adaptador LoRA de investigación | Apache 2.0 | Hugging Face (22 descargas) |
| Qwen/Qwen3-4B-Base | ~4B | 32.768 | Modelo base denso | Apache 2.0 | Hugging Face (oficial) |
| Qwen/Qwen3-4B (instruct) | ~4B | 32.768 | Modelo ajustado con RLHF | Apache 2.0 | Hugging Face (oficial) |
| Adaptadores SFT de razonamiento sobre Qwen3-4B (comunidad) | ~4B (base) + LoRA | 32.768 | LoRA de comunidad | Variable (habitualmente Apache 2.0) | Hugging Face |

La comparación relevante es frente al modelo base y al instruct oficial: el adaptador no pretende superarlos en benchmarks generales, sino servir como artefacto de estudio sobre repetición de SFT. No se dispone de datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Es un adaptador de investigación, no un modelo listo para producción: no hay evaluación de calidad, seguridad ni sesgos publicada.
- El entrenamiento repetido sobre un subconjunto fijo de 3.198 trazas favorece el sobreajuste; las épocas 4 y 8 pueden mostrar degradación de capacidades generales o respuestas rígidas al formato aprendido.
- Riesgo de alucinación heredado del modelo base de 4B, potencialmente agravado por el sobreajuste a trazas concretas.
- La model card no documenta los idiomas cubiertos por el adaptador; el comportamiento multilingüe puede diferir del modelo base.
- No se especifica entrenamiento en tool calling ni en agentes; no se debe asumir soporte fiable de function calling.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y el informe técnico aún no está publicado, lo que limita la trazabilidad metodológica.
- El adaptador requiere cargar el modelo base Qwen3-4B-Base por separado; no es un checkpoint autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/kowanietz/Qwen3-4B-RepeatedSFT-LoRA-5e-5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset principal: https://huggingface.co/datasets/allenai/Dolci-Think-SFT-7B
- Subconjunto utilizado: https://huggingface.co/datasets/dakopi/dolci_think__train_3200
