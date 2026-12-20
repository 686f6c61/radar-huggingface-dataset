# EryriLabs/Llama-3.2-SARAThinker-merged-3b-GGUF

## Resumen

Llama-3.2-SARAThinker-merged-3b es un modelo de lenguaje de 3.212.749.888 parámetros (aproximadamente 3,2 mil millones) obtenido mediante la fusión de tres checkpoints derivados de la familia Llama 3.2 de Meta. Lo publica EryriLabs, un proyecto personal de investigación y hobby de Dwain Barnes, y se distribuye en formato GGUF para su uso con transformers y herramientas de inferencia local. El modelo combina EryriLabs/Llama-3.2-SARA-3b (checkpoint base), Lyte/Llama-3.2-3B-Overthinker y HollowMan6/Llama-3.2-3B-SFT-Model-Ocra-500k.

La relevancia de esta ficha es acotada: se trata de un experimento de fusión de pesos con la técnica TIES (Trimming, Elect Sign, Merge), no de un modelo entrenado desde cero. Su interés técnico reside en ilustrar cómo se combinan capacidades de razonamiento extendido ("overthinking") y ajuste supervisado sobre una base Llama 3.2 de 3B, manteniendo un tamaño que cabe en GPU de consumo.

El repositorio tiene 93 descargas y 0 likes en el momento de la consulta. La model card no documenta idiomas soportados, licencia explícita ni resultados de evaluación, y el autor declara explícitamente que no asume responsabilidad por las salidas del modelo.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), fusionado con mergekit |
| Parámetros totales | 3.212.749.888 (~3,2B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Llama 3.2 3B: 128.000 tokens, no confirmado por el autor) |
| Tipos de cuantización | GGUF (el repositorio se publica como GGUF; niveles concretos no disponibles) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (sin licencia declarada en la model card) |
| Formato de pesos | GGUF (también referenciado como librería transformers) |

## Arquitectura y entrenamiento

El modelo no se entrena: se fusiona. La configuración YAML publicada utiliza el método TIES de mergekit con EryriLabs/Llama-3.2-SARA-3b como modelo base, densidad 0,99 para el base, densidad 0,1 para Lyte/Llama-3.2-3B-Overthinker (con ponderación 0,1 en las capas MLP y 0 en el resto) y densidad 0,1 con ponderación 0,2 para HollowMan6/Llama-3.2-3B-SFT-Model-Ocra-500k. La fusión se realiza en float16 con normalización de signos e int8_mask activado.

TIES (arXiv:2306.01708) recorta los parámetros menos relevantes de cada modelo donante, resuelve los conflictos de signo entre deltas y fusiona únicamente los pesos con mayor magnitud. El resultado es un checkpoint que hereda la mayor parte de los pesos del modelo base y absorbe contribuciones selectivas de los dos modelos donantes. No hay información disponible sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, ya que el autor no los documenta y dependen de los modelos de origen.

## Capacidades

- Generación de texto autoregresiva en la línea de Llama 3.2 3B.
- Razonamiento extendido potencialmente reforzado por la contribución de Lyte/Llama-3.2-3B-Overthinker, orientado a cadenas de pensamiento más largas.
- Ajuste supervisado heredado de HollowMan6/Llama-3.2-3B-SFT-Model-Ocra-500k, que según su nombre se entrenó sobre un conjunto de aproximadamente 500.000 ejemplos (Ocra).
- Soporte de tool calling y function calling: no disponible de forma explícita en la model card; heredable de Llama 3.2 solo si los checkpoints de origen lo conservan.
- Capacidades multilingües: no disponibles.
- Modo "thinking": no documentado formalmente; el nombre del modelo sugiere razonamiento extendido, pero la model card no describe etiquetas think ni un modo de pensamiento explícito.
- Visión, audio y multimodalidad: no disponibles.

## Casos de uso

- Prototipado de razonamiento en local: el modelo cabe en GPU de consumo y permite experimentar con cadenas de pensamiento largas sin infraestructura de servidor, útil para validar ideas antes de pasar a modelos mayores.
- Generación de texto en aplicaciones de bajo riesgo: resúmenes, borradores y reescritura en entornos de desarrollo personal, donde el tamaño de 3B ofrece latencia baja.
- Evaluación comparativa de técnicas de fusión: sirve como caso de estudio reproducible de TIES con una configuración YAML pública, útil para investigadores que quieran replicar o variar la fusión.
- Asistente de código en editor local: si los checkpoints de origen conservan capacidades de programación de Llama 3.2, puede integrarse vía GGUF en clientes como llama.cpp u Ollama para autocompletado y explicación de fragmentos.
- Base para ajuste fino posterior (LoRA): al ser un checkpoint de 3B en float16/GGUF, es viable aplicar LoRA sobre una tarea concreta en una única GPU de 24 GB.
- Chat de propósito general con contexto moderado: conversaciones multi-turno en aplicaciones internas donde no se requiere precisión crítica, aceptando la necesidad de revisión humana.
- Educación y divulgación: ejemplo práctico para explicar cómo se combinan modelos con mergekit y qué efecto tiene la densidad en cada donante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica, y el autor no reporta comparaciones cuantitativas con los modelos de origen.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 6,4 GB solo para pesos, más overhead de contexto (KV cache), lo que sitúa el total en torno a 8-10 GB para contextos moderados.
- VRAM estimada en cuantización GGUF Q4_K_M: aproximadamente 2-2,5 GB de pesos, total en torno a 3-4 GB con contexto razonable.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4; en cuantización Q4 cabe también en GPUs de 6-8 GB.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más en cuantizaciones bajas; en float16 requiere al menos 10-12 GB para trabajar con comodidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; también vLLM o TGI si se convierte a safetensors, aunque el repositorio se publica en GGUF.
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.2-SARAThinker-merged-3b | 3,2B | no disponible | no disponible | GGUF en HF (93 descargas) |
| Meta Llama 3.2 3B Instruct | 3,2B | 128.000 tokens | Llama 3.2 Community License | Amplia, oficial |
| Lyte/Llama-3.2-3B-Overthinker | ~3,2B | no disponible | no disponible | HF |
| HollowMan6/Llama-3.2-3B-SFT-Model-Ocra-500k | ~3,2B | no disponible | no disponible | HF |

Frente a Llama 3.2 3B Instruct oficial, este modelo no aporta garantías de licencia ni evaluación publicada, pero explora un perfil de razonamiento extendido mediante fusión. Frente a sus dos donantes, el interés está en la combinación de ambos perfiles en un único checkpoint.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar de Llama 3.2 y de checkpoints de ajuste comunitario, es previsible que arrastre sesgos de esos datos, pero no hay análisis publicado.
- Riesgo de alucinación: alto en un modelo de 3B sin evaluación; el autor advierte explícitamente de que las salidas pueden ser inexactas, incompletas o sesgadas.
- Limitaciones de contexto e idioma: no se especifican; el contexto efectivo depende de los checkpoints de origen y no está verificado por el autor.
- Restricciones de licencia: la model card no declara licencia propia. Cualquier uso comercial debe remitirse a la licencia de Llama 3.2 de Meta y a las condiciones de los checkpoints donantes, que tampoco están documentadas aquí.
- El autor declara que el proyecto es un hobby de investigación, se ofrece "AS IS" y sin garantía, y rechaza responsabilidad por daños en hardware, pérdida de datos o decisiones tomadas a partir de las salidas.
- No debe usarse en contextos de alto riesgo (legal, médico, financiero, seguridad) sin verificación humana.
- Al ser una fusión TIES con densidades bajas en los donantes (0,1), parte de las capacidades de los modelos de origen puede haberse perdido; no hay evaluación que lo confirme.
- El repositorio no indica cuantizaciones concretas disponibles ni tamaños de archivo por variante, más allá del tamaño total del repo (16,8 GB).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EryriLabs/Llama-3.2-SARAThinker-merged-3b-GGUF
- Modelo base SARA: https://huggingface.co/EryriLabs/Llama-3.2-SARA-3b
- Donante Overthinker: https://huggingface.co/Lyte/Llama-3.2-3B-Overthinker
- Donante Ocra 500k: https://huggingface.co/HollowMan6/Llama-3.2-3B-SFT-Model-Ocra-500k
- Paper TIES: https://arxiv.org/abs/2306.01708
- Repositorio mergekit: https://github.com/cg123/mergekit
