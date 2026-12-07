# francesca9805/rus-cyrl-100mb-ppt-shuff-dyck-100mb-bottomsplit_seed3407

## Resumen

El modelo `rus-cyrl-100mb-ppt-shuff-dyck-100mb-bottomsplit_seed3407` es un ajuste fino (fine-tuning) supervisado del modelo base `goldfish-models/rus_cyrl_100mb`, desarrollado por el usuario de Hugging Face francesca9805. El modelo base Goldfish es un conjunto de modelos GPT-2 pequeños entrenados por separado para distintos idiomas y sistemas de escritura, en este caso para el ruso en alfabeto cirílico. El ajuste se ha realizado mediante SFT (supervised fine-tuning) con la librería TRL, y el nombre del modelo sugiere que el corpus de entrenamiento combina datos de tipo Dyck (lenguajes formales de paréntesis balanceados) y PPT (probablemente "probabilistic parse trees" o similar), con una estrategia de "bottomsplit" y una semilla concreta (seed 3407).

El modelo tiene 124.770.816 parámetros (aproximadamente 125 millones), lo que lo sitúa en la categoría de modelos pequeños tipo GPT-2. Su relevancia es fundamentalmente experimental: parece formar parte de un estudio sobre tokenización y capacidades lingüísticas en modelos pequeños, más que un modelo orientado a producción. El nombre del proyecto en Weights & Biases ("new-tokenizers", bajo la Universidad de Groningen) refuerza esta interpretación.

No se dispone de información pública sobre el dataset exacto, la licencia ni los idiomas soportados más allá de lo que sugiere el nombre (ruso cirílico). Se trata de un modelo de investigación con cero descargas y cero likes en el momento de redactar esta ficha, lo que indica que no ha sido adoptado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2) |
| Parametros totales | 124.770.816 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el nombre sugiere ruso en cirílico) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura GPT-2, un transformer decoder-only con atención causal. El modelo base `goldfish-models/rus_cyrl_100mb` fue entrenado por el proyecto Goldfish, que produce modelos monolingües pequeños para decenas de idiomas y sistemas de escritura, con aproximadamente 100 MB de datos de entrenamiento por modelo (de ahí el sufijo "100mb"). El ajuste fino se realizó con TRL 0.23.0, Transformers 4.56.2, PyTorch 2.5.1+cu121 y Datasets 4.8.4.

El nombre del modelo sugiere un entrenamiento sobre tareas sintéticas de tipo Dyck (secuencias de paréntesis balanceados) combinadas con datos PPT ("probabilistic parse trees" o similar), con una estrategia de "bottomsplit" y la semilla 3407. Este tipo de configuración es típica de experimentos de investigación sobre cómo los modelos pequeños aprenden estructuras formales y si esa capacidad se transfiere a lenguaje natural. No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (el autor indica únicamente SFT).

## Capacidades

- Generación de texto autoregresiva básica, heredada del modelo base GPT-2 pequeño.
- Entrenamiento específico con SFT sobre datos que, por el nombre, incluyen estructuras formales tipo Dyck y datos PPT.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el nombre indica orientación al ruso en cirílico.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- Integración con el pipeline `text-generation` de Transformers y compatibilidad con endpoints y text-generation-inference según los tags.

## Casos de uso

- Investigación sobre aprendizaje de estructuras formales: el modelo puede utilizarse para estudiar si un GPT-2 pequeño ajustado con tareas Dyck generaliza a secuencias de paréntesis no vistas, comparando con el modelo base.
- Experimentos de tokenización: dado el contexto del proyecto ("new-tokenizers" en W&B), sirve para evaluar cómo distintos tokenizadores afectan el aprendizaje de estructuras sintácticas en ruso cirílico.
- Reproducción de experimentos académicos: con la semilla 3407 fijada, permite reproducir resultados de un estudio concreto sobre SFT en modelos pequeños.
- Generación de texto en ruso para pruebas de calidad: útil como baseline de muy bajo coste computacional en pruebas de generación con modelos de 125M parámetros.
- Evaluación de transferencia lingüística: comparar el rendimiento en ruso de este ajuste frente al modelo base Goldfish para medir el efecto del SFT con datos sintéticos.
- Docencia y demostraciones: su tamaño reducido (0,3 GB de repo) permite ejecutarlo en CPU o GPU de gama baja para ilustrar el funcionamiento de un transformer decoder-only ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 500 MB (125M parámetros × 4 bytes) más overhead de activaciones.
- VRAM estimada en fp16/bf16: aproximadamente 250 MB.
- VRAM estimada en cuantización int8: aproximadamente 125 MB; en int4, unos 65 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; cabe holgadamente en GTX 1650, RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU consumer y también en CPU para inferencia de baja latencia moderada.
- Opciones de despliegue: Transformers (pipeline `text-generation`), text-generation-inference (según tags), y previsiblemente llama.cpp/Ollama si se convierte a GGUF (no se proporcionan pesos GGUF en el repo).
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera un throughput alto en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| francesca9805/rus-cyrl-100mb-ppt-shuff-dyck-100mb-bottomsplit_seed3407 | 124,8M | no disponible | no disponible | Hugging Face (0 descargas) |
| goldfish-models/rus_cyrl_100mb (modelo base) | ~125M (estimado) | no disponible | no disponible | Hugging Face |
| GPT-2 small (OpenAI) | 124M | 1024 tokens | MIT | Hugging Face, ampliamente disponible |
| Qwen2.5-0.5B | 494M | 32.768 tokens | Apache 2.0 | Hugging Face |

La comparación con GPT-2 small es la más directa por tamaño y arquitectura; la comparación con Qwen2.5-0.5B ilustra la brecha generacional en contexto y licencia. No se dispone de datos de rendimiento para comparar cualitativamente.

## Limitaciones y advertencias

- Modelo de investigación con cero descargas y cero likes: no hay evidencia de uso en producción ni validación por la comunidad.
- Licencia no especificada: no se puede garantizar el uso comercial; contactar con el autor antes de cualquier despliegue.
- Idiomas soportados no declarados: el nombre sugiere ruso cirílico, pero no hay confirmación oficial.
- Riesgo elevado de alucinación y texto incoherente: un GPT-2 de 125M ajustado con datos sintéticos (Dyck/PPT) tiene capacidades lingüísticas muy limitadas.
- Longitud de contexto no documentada; probablemente limitada (GPT-2 estándar usa 1024 tokens, pero no se confirma).
- El ajuste con datos sintéticos de tipo Dyck puede degradar la calidad del lenguaje natural respecto al modelo base.
- No se documentan sesgos, pero al derivar de un corpus de 100 MB en ruso, heredará los sesgos de esa fuente.
- No apto para tareas de razonamiento, código, matemáticas o agentes.
- La model card es una plantilla autogenerada por TRL; carece de detalles sobre datos, evaluación y limitaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/francesca9805/rus-cyrl-100mb-ppt-shuff-dyck-100mb-bottomsplit_seed3407
- Modelo base: https://huggingface.co/goldfish-models/rus_cyrl_100mb
- Proyecto Goldfish: https://huggingface.co/goldfish-models
- Repositorio TRL: https://github.com/huggingface/trl
- Run de Weights & Biases: https://wandb.ai/f-padovani-university-of-groningen/new-tokenizers/runs/0os2bhj6
