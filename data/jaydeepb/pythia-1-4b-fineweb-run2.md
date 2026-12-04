# jaydeepb/pythia-1.4b-fineweb-run2

## Resumen

pythia-1.4b-fineweb-run2 es un ajuste fino del modelo base EleutherAI/pythia-1.4b, desarrollado por Jaydeep Borkar en el marco de un trabajo de investigación sobre memorización de datos en modelos de lenguaje. No se trata de un modelo orientado a producción ni a uso general, sino de un artefacto experimental creado para validar un clasificador capaz de predecir, antes del ajuste fino, qué secuencias concretas memorizará un modelo tras el entrenamiento.

El modelo parte de la arquitectura GPT-NeoX de Pythia-1.4B (1.414.647.808 parámetros) y se ajusta durante una época sobre una muestra de un millón de secuencias de 128 tokens extraídas de FineWeb. El ajuste se realizó con tasa de aprendizaje 5e-5 y schedule coseno. Esta es la «Run 2» del estudio: el clasificador se entrena con la Run 1 y se evalúa sobre este modelo, entrenado con una muestra distinta, para comprobar la capacidad de generalización de la predicción de memorización.

Su relevancia es fundamentalmente metodológica: aporta evidencia empírica sobre la predictibilidad de la memorización y ofrece un punto de comparación reproducible para investigadores interesados en privacidad, filtrado de datos y comprensión de la dinámica de ajuste fino. No debe confundirse con un modelo de propósito general: su rendimiento en tareas estándar no ha sido evaluado ni documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only GPT-NeoX |
| Parametros totales | 1.414.647.808 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenado con secuencias de 128 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Pythia-1.4B de EleutherAI: un transformer decoder-only con atención causal de estilo GPT-NeoX, con rotación de embeddings posicionales y las innovaciones propias de la familia Pythia (incluida la posibilidad de reanudar el entrenamiento desde checkpoints intermedios). No se introducen modificaciones arquitectónicas respecto al base.

El ajuste fino se realizó durante una época sobre una muestra de un millón de secuencias de 128 tokens procedentes del dataset FineWeb (HuggingFaceFW/fineweb). Se empleó una tasa de aprendizaje de 5e-5 con schedule coseno. No se documenta el uso de RLHF, DPO ni de técnicas de alineación adicionales; el objetivo del entrenamiento es exclusivamente el de servir como sujeto experimental para el estudio de memorización. La Run 2 se entrena sobre una muestra distinta de la Run 1, lo que permite evaluar la transferibilidad del clasificador de memorización entrenado en la primera.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Pythia-1.4B.
- Capacidad de memorización de secuencias de FineWeb, que es precisamente el fenómeno que el modelo permite estudiar.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo base Pythia se entrenó principalmente con The Pile, pero no se especifica el comportamiento multilingüe de este ajuste.
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Investigación sobre memorización en modelos de lenguaje: el modelo sirve como sujeto de prueba para medir qué secuencias de FineWeb se memorizan tras una época de ajuste fino, permitiendo validar clasificadores predictivos.
- Validación de clasificadores de memorización: al ser la Run 2 de un estudio con dos ejecuciones independientes, permite comprobar si un clasificador entrenado en la Run 1 generaliza a secuencias no vistas.
- Estudio de privacidad y filtrado de datos: permite analizar qué tipo de contenido de FineWeb tiene mayor probabilidad de ser memorizado, informando estrategias de deduplicación y filtrado previas al entrenamiento.
- Reproducibilidad de experimentos académicos: al estar publicados el dataset, la configuración de entrenamiento y el paper asociado, sirve como referencia reproducible para otros grupos.
- Análisis de la dinámica de ajuste fino con pocas épocas: con una sola época y secuencias cortas de 128 tokens, es útil para estudiar cómo se produce la memorización temprana.
- Comparación de metodologías de detección de memorización: puede emplearse como baseline frente a modelos ajustados con otras configuraciones o sobre otros subconjuntos de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones en MMLU, HumanEval, GSM8K ni en tareas estándar; el foco del trabajo es la medición de memorización, no el rendimiento en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 4-6 GB para secuencias cortas.
- En cuantización de 8 bits: alrededor de 1,5 GB de pesos; en 4 bits, en torno a 0,8-1 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 en secuencias cortas; A100, H100 o RTX 4090 no son necesarias pero funcionan sin problema.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 4090 y similares; también en GPUs con 8 GB si se usa cuantización.
- Opciones de despliegue: transformers (librería nativa), text-generation-inference (el tag endpoints_compatible sugiere compatibilidad con TGI), llama.cpp y Ollama mediante conversión a GGUF, y vLLM para servir con throughput alto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jaydeepb/pythia-1.4b-fineweb-run2 | 1,41 B | no disponible (entrenado a 128 tokens) | Estudio de memorización (Run 2) | apache-2.0 | Hugging Face |
| EleutherAI/pythia-1.4b | 1,41 B | 2048 tokens | Modelo base de propósito general e investigación | apache-2.0 | Hugging Face |
| jaydeepb/pythia-1.4b-fineweb-run1 (Run 1 del mismo estudio) | 1,41 B | no disponible | Estudio de memorización (Run 1) | apache-2.0 | Hugging Face (referenciado en la model card) |

La comparación con el modelo base es la más informativa: comparten arquitectura y número de parámetros, pero difieren en el propósito (investigación de memorización frente a uso general) y en el régimen de entrenamiento (una época sobre 1M secuencias de 128 tokens frente al entrenamiento original sobre The Pile). No se dispone de datos de rendimiento comparativo en benchmarks.

## Limitaciones y advertencias

- Modelo de investigación: no está diseñado ni validado para uso en producción, atención al cliente ni generación de código.
- Memorización deliberada: el ajuste fino sobre FineWeb implica que el modelo puede reproducir fragmentos literales de los datos de entrenamiento, con los riesgos de privacidad y copyright asociados.
- Sesgos: no documentados, pero heredados del modelo base Pythia y de la distribución de FineWeb.
- Riesgo de alucinación: alto en uso generativo general, ya que no ha recibido alineación ni ajuste instructivo.
- Limitaciones de contexto: el entrenamiento se realizó con secuencias de 128 tokens; no se documenta la ventana de contexto efectiva tras el ajuste.
- Idiomas: no se especifica qué idiomas cubre el ajuste; FineWeb es mayoritariamente inglés.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el contenido memorizado de FineWeb puede estar sujeto a derechos de terceros; conviene revisar las condiciones de uso del dataset.
- Caveat para producción: su uso en producción no está recomendado por el propio contexto del trabajo (artefacto experimental de un estudio académico).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/pythia-1.4b-fineweb-run2
- Paper: https://arxiv.org/abs/2611.38437
- Modelo base: https://huggingface.co/EleutherAI/pythia-1.4b
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
