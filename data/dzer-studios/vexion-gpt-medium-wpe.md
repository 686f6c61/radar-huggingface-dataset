# DZER-Studios/Vexion-gpt-medium-wpe

## Resumen

Vexion-gpt-medium-wpe es un modelo de lenguaje denso de tipo GPT, desarrollado desde cero en PyTorch por DZER-Studios. Se trata de un modelo base (sin ajuste instruccional) entrenado sobre el corpus multilingüe CulturaX en ruso, con 345 millones de parámetros y una longitud de contexto de 1024 tokens. Su relevancia radica en que es un proyecto educativo y experimental que implementa una arquitectura transformer clásica sin componentes modernos como RoPE o MoE, priorizando la comprensión del funcionamiento interno del entrenamiento y la optimización de memoria.

El modelo emplea atención causal estándar con activaciones GELU/SiLU y soporte para Flash Attention, lo que reduce el consumo de VRAM durante el entrenamiento. El vocabulario es de 40.960 tokens y el entrenamiento se realizó durante 382.500 pasos con 39.000 millones de tokens, alcanzando una pérdida de validación de 2,53. Su uso principal es la generación de texto en ruso, aunque su arquitectura personalizada limita la integración con el ecosistema estándar de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT denso causal (transformer clásico, sin RoPE ni MoE) |
| Parametros totales | 345.303.040 (~345M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Vexion-gpt-medium-wpe implementa una arquitectura transformer densa clásica con atención causal y funciones de activación GELU/SiLU, sin incorporar mejoras modernas como RoPE (Rotary Position Embeddings) o mezclas de expertos (MoE). Incluye soporte para Flash Attention mediante kernels fusionados, lo que reduce el consumo de VRAM y permite entrenar con tamaños de lote mayores en GPUs de consumo. El optimizador utilizado es Adaw, que mantiene los valores en formato de 32 bits para favorecer una menor pérdida y mayor calidad del modelo.

El entrenamiento se realizó sobre el dataset CulturaX en ruso, con un total de 39.000 millones de tokens procesados en 382.500 pasos. La pérdida final de entrenamiento fue de 2,58 y la de validación de 2,53. El proceso duró 570 horas en una RTX 3060 Ti de 8 GB o una RTX 4060 Ti de 16 GB, con configuraciones de batch_size de 12 y accumulate_steps de 8 para contexto de 256, o batch_size de 8 y accumulate_steps de 32 para contexto de 1024. El vocabulario es de 40.960 tokens.

## Capacidades

- Generación de texto autoregresiva en ruso.
- Modelo base sin ajuste instruccional (no soporta diálogo ni instrucciones complejas de forma nativa).
- Razonamiento básico y coherencia textual limitada a contextos de 1024 tokens.
- No dispone de soporte para tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidad multilingüe muy limitada: solo ruso según la model card.
- No incluye modo de pensamiento (thinking), visión ni audio.
- Compatibilidad exclusiva con scripts propios del repositorio; no funciona con `AutoModelForCausalLM` de transformers.

## Casos de uso

- Generación de texto creativo en ruso: el modelo puede producir párrafos coherentes y continuaciones de texto a partir de un prompt, adecuado para experimentación con textos literarios o periodísticos en ruso gracias a su entrenamiento sobre CulturaX.
- Investigación educativa sobre arquitecturas transformer: al ser una implementación pura en PyTorch sin dependencias de transformers, sirve para estudiar el funcionamiento interno de un GPT denso, incluyendo atención causal y entrenamiento desde cero.
- Prototipado de pipelines de generación con contexto corto: para tareas que requieran respuestas de hasta 1024 tokens, como resúmenes breves o completado de frases, el modelo puede integrarse en scripts personalizados de generación.
- Experimentación con optimizadores y técnicas de memoria: el uso de Adaw y Flash Attention permite probar configuraciones de entrenamiento en GPUs de consumo (RTX 3060 Ti, RTX 4060 Ti) con fines de investigación.
- Generación de datos sintéticos en ruso para aumento de datasets: el modelo puede producir texto adicional para tareas de preentrenamiento o fine-tuning de otros modelos, siempre que se valide la calidad.
- Benchmarking de arquitecturas personalizadas: como referencia para comparar el rendimiento de arquitecturas GPT clásicas frente a variantes modernas (RoPE, MoE) en tareas de modelado de lenguaje en ruso.
- Fine-tuning posterior en dominios específicos: al ser un modelo base, puede ajustarse con datasets propios en ruso para tareas concretas, aunque requiere scripts personalizados y no es compatible con el ecosistema estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB en precisión completa (FP32) según el tamaño del repositorio; en FP16/BF16 sería alrededor de 0,7 GB, aunque no se especifican cuantizaciones oficiales.
- GPU recomendadas: RTX 3060 Ti (8 GB) o RTX 4060 Ti (16 GB) para entrenamiento según la model card; para inferencia, cualquier GPU con al menos 2 GB de VRAM es suficiente.
- Cabe en GPUs de consumo: sí, en la mayoría de GPUs modernas, incluidas RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: únicamente scripts propios del repositorio (`model.py`, `generate.py`, `generation.py`); no es compatible con vLLM, llama.cpp, Ollama ni TGI debido a la arquitectura personalizada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Vexion-gpt-medium-wpe | 345M | 1024 | Ruso | Apache 2.0 | Solo scripts propios |
| GPT-2 medium | 355M | 1024 | Inglés | MIT | transformers, vLLM, etc. |
| RuGPT-3 Small | 125M | 2048 | Ruso | Apache 2.0 | transformers |
| ruGPT-3 Medium | 355M | 2048 | Ruso | Apache 2.0 | transformers |

Vexion-gpt-medium-wpe se sitúa en un tamaño similar a GPT-2 medium y ruGPT-3 Medium, pero con limitaciones importantes: solo soporta ruso, tiene un contexto menor que ruGPT-3 (1024 frente a 2048) y no es compatible con el ecosistema estándar de Hugging Face. Su principal valor diferencial es educativo, al ser una implementación desde cero en PyTorch.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre CulturaX en ruso, puede heredar sesgos presentes en el corpus, aunque no se detallan sesgos específicos.
- Riesgo de alucinación: como modelo base sin ajuste instruccional, la generación puede ser incoherente o inventar información, especialmente en contextos largos.
- Limitaciones de contexto: la ventana de 1024 tokens es reducida para tareas que requieran contexto extenso.
- Limitaciones de idioma: solo ruso; no soporta español ni otros idiomas de forma fiable.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la arquitectura personalizada y la falta de soporte estándar dificultan su integración en producción.
- Caveat importante para producción: no es compatible con `transformers`, vLLM, llama.cpp ni otras herramientas estándar; requiere scripts propios y no se garantiza mantenimiento a largo plazo.
- El modelo es un base model, no un modelo instruccional, por lo que no responde a instrucciones complejas ni mantiene diálogos multi-turno de forma fiable.

## Enlaces

- Hugging Face: https://huggingface.co/DZER-Studios/Vexion-gpt-medium-wpe
- Repositorio GitHub (proyecto relacionado Vexion-Image): https://github.com/DZER-STUDIOS/Vexion-Image/tree/main
- Dataset CulturaX: https://huggingface.co/datasets/uonlp/CulturaX
