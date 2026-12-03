# genaibooktestuser/business-news-generator

## Resumen

business-news-generator es un modelo de lenguaje de tipo transformer decoder-only obtenido por fine-tuning supervisado (SFT) del modelo base HuggingFaceTB/SmolLM-135M, publicado por el usuario genaibooktestuser. Con 134.515.008 parámetros totales (aproximadamente 135 millones), se trata de un modelo de escala muy reducida, pensado para generación de texto especializada en la redacción de noticias de temática empresarial o de negocios. El modelo se distribuye bajo licencia Apache 2.0 y en formato safetensors, compatible con la librería transformers y con Text Generation Inference.

El interés de esta ficha es acotado: el modelo no aporta innovaciones arquitectónicas (hereda la arquitectura de SmolLM-135M) ni documenta su dataset de entrenamiento, y su model card es la generada automáticamente por el Trainer de Hugging Face, con secciones marcadas como "More information needed". Los únicos datos objetivos disponibles son los hiperparámetros de entrenamiento, la curva de pérdida de validación (loss final de 3.2257) y el recuento real de parámetros del repositorio.

Por tanto, debe evaluarse como un experimento de fine-tuning de bajo coste sobre una base pequeña, adecuado para pruebas de concepto de generación de titulares o párrafos breves de noticias de negocio, pero no como un modelo listo para producción sin una evaluación adicional por parte del usuario. Su relevancia actual es limitada y de nicho, y su utilidad práctica depende enteramente del dataset (no publicado) con el que fue ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM-135M) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (la model card no lo declara; el modelo base SmolLM-135M emplea 2.048 tokens, dato no confirmado para este fine-tuning) |
| Tipos de cuantizacion | no disponible (el repositorio solo incluye pesos safetensors; no se publican versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo (no LoRA ni adaptadores) de SmolLM-135M, un transformer decoder-only denso de 135 millones de parámetros. No se documenta ninguna modificación arquitectónica respecto al modelo base: no hay mezcla de expertos, ni atención lineal, ni mecanismos híbridos SSM. Tampoco se especifica la longitud de contexto efectiva tras el ajuste ni si se realizó alguna ampliación de la ventana original.

El entrenamiento se realizó con el Trainer de Hugging Face (Transformers 4.53.2, PyTorch 2.6.0+cu124, Datasets 4.2.0, Tokenizers 0.21.4) durante 2 épocas, con learning rate de 5e-4, batch size de 8, optimizador AdamW (betas 0.9/0.999, epsilon 1e-8), scheduler coseno y semilla 42. La curva de pérdida muestra sobreajuste a partir de la época 1: la pérdida de entrenamiento cae de 3.1449 a 1.4565, mientras la de validación se estanca alrededor de 3.10–3.31 y repunta ligeramente al final (3.2257). No se documenta el dataset, su composición, número de tokens ni si hubo RLHF o DPO; la model card indica explícitamente "unknown dataset".

## Capacidades

- Generación de texto autoregresiva estándar, orientada por el nombre del modelo a la redacción de noticias y contenido de temática empresarial.
- Generación de titulares, entradillas y párrafos breves de noticias de negocio (capacidad inferida del nombre y del ajuste, no verificada con ejemplos publicados).
- Soporte de tool calling / function calling: no disponible; no se documenta.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se documenta.
- Capacidades multilingües: no disponibles; el modelo base SmolLM-135M es predominantemente anglófono, pero no se confirma el comportamiento tras el fine-tuning.
- Capacidades especiales (modo thinking, visión, audio): ninguna documentada.

## Casos de uso

- Generación de titulares de noticias económicas: el modelo puede producir encabezados breves a partir de un prompt con la idea principal, adecuado por su tamaño reducido para iterar rápidamente y a bajo coste en un pipeline de redacción asistida.
- Borradores de entradillas para boletines corporativos: dado su ajuste sobre temática de negocios, puede servir para generar primeras versiones de párrafos introductorios que un editor humano revise después.
- Prototipado rápido de funcionalidades de generación de texto: con 135 millones de parámetros cabe en CPU y en GPUs de gama baja, lo que permite integrarlo en demos y pruebas de concepto sin infraestructura dedicada.
- Generación de resúmenes cortos de comunicados de prensa: para textos de entrada breves, el modelo puede condensar la información en una o dos frases, siempre con revisión humana por el riesgo de alucinación.
- Filtrado y variación de textos en tareas de data augmentation: puede generar variantes de frases de temática empresarial para ampliar datasets de entrenamiento de otros modelos.
- Experimentación académica sobre fine-tuning de modelos pequeños: sirve como referencia reproducible de un SFT con hiperparámetros documentados para estudiar sobreajuste en modelos de 135M.

## Benchmarks y rendimiento

El model-index de la model card declara una lista de resultados vacía (`results: []`). El único dato de evaluación publicado es la pérdida de validación del entrenamiento:

| Metrica | Valor |
|---|---|
| Loss de evaluacion final (epoca 1.92, step 1200) | 3.2257 |
| Loss de entrenamiento final | 1.4565 |
| Loss de validacion minima observada | 3.1005 (epoca 0.96, step 600) |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,3 GB solo para los pesos (135M parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica cabe holgadamente en menos de 1 GB.
- En cuantización de 8 bits o 4 bits (si se generan pesos GGUF con llama.cpp, no publicados): menos de 0,2 GB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso GPUs integradas o CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en todas las gamas actuales, y también en CPU con latencia aceptable para textos cortos.
- Opciones de despliegue: transformers (nativo), Text Generation Inference (el repositorio incluye la etiqueta text-generation-inference), llama.cpp u Ollama si se convierten los pesos a GGUF (no se proporcionan versiones preconvertidas).
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| business-news-generator | 134,5 M | no disponible | Apache 2.0 | Hugging Face (509 descargas) |
| HuggingFaceTB/SmolLM-135M (base) | 135 M | 2.048 tokens (según model card del base) | Apache 2.0 | Hugging Face, ampliamente usado |
| SmolLM2-135M | 135 M | 8.192 tokens (según model card del base) | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 494 M | 32.768 tokens | Apache 2.0 | Hugging Face |

La comparación de rendimiento con alternativas no está disponible: este fine-tuning no publica benchmarks, por lo que no puede situarse objetivamente frente a SmolLM-135M ni frente a otros modelos pequeños. La única ventaja diferencial es su especialización temática declarada, no cuantificada.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado ("unknown dataset"), lo que impide evaluar sesgos, cobertura temática y calidad de los datos.
- Sobreajuste evidente: la pérdida de validación se estanca en torno a 3.1–3.3 mientras la de entrenamiento cae a 1.46; el modelo puede reproducir patrones del dataset de ajuste y generalizar mal.
- Riesgo elevado de alucinación: con 135 millones de parámetros y sin datos de evaluación, no hay garantía de fidelidad factual en la generación de noticias.
- Idiomas soportados no declarados; probable comportamiento deficiente fuera del inglés.
- Longitud de contexto no confirmada; no apto para documentos largos sin verificación previa.
- Licencia Apache 2.0 permite uso comercial, pero al ser un fine-tuning de SmolLM-135M conviene revisar también las condiciones del modelo base.
- Model card autogenerada sin secciones de uso previsto ni limitaciones redactadas por el autor; no hay demos, ejemplos ni documentación adicional.
- No se publican pesos cuantizados ni recetas de despliegue, lo que añade trabajo de conversión para usar el modelo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/genaibooktestuser/business-news-generator
- Modelo base SmolLM-135M: https://huggingface.co/HuggingFaceTB/SmolLM-135M
- No se han encontrado en la información proporcionada papers, blogs, repositorios ni demos adicionales asociados a este modelo.
