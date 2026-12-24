# EDG-IA/EDG-3B-V2

## Resumen

EDG-3B-V2 es un adaptador LoRA publicado por EDG-IA sobre el modelo base `unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit`, es decir, una versión de Qwen2.5-3B-Instruct cuantizada en 4 bits mediante bitsandbytes y preparada por Unsloth. El adaptador se ha entrenado con ajuste fino supervisado (SFT) usando las librerías TRL, Transformers y Unsloth, y se distribuye en formato PEFT (safetensors) con un tamaño de repositorio de 0,1 GB, coherente con un adaptador LoRA y no con un modelo completo.

El objetivo declarado en el repositorio es la generación de texto conversacional en español o en general (el pipeline registrado es `text-generation`), pero la model card no documenta ni el dominio de entrenamiento, ni el conjunto de datos, ni los idiomas cubiertos. Es relevante ahora porque Unsloth y PEFT permiten ajustar modelos de 3B parámetros en GPU de consumo con cuantización 4-bit, de modo que este tipo de adaptadores son un patrón habitual para especializaciones rápidas sobre Qwen2.5-3B-Instruct.

La ficha se basa exclusivamente en los metadatos públicos del repositorio; la ausencia de información técnica en la model card obliga a marcar muchos campos como "no disponible" y a advertir al usuario antes de considerar el modelo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen2.5-3B-Instruct (arquitectura Qwen2 dense, decoder-only) |
| Parametros totales | 3B en el modelo base; parametros del adaptador: no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32 768 tokens en Qwen2.5-3B-Instruct (heredada del base; no se documenta en la model card) |
| Tipos de cuantizacion | Base preparada en 4-bit (bitsandbytes, via Unsloth); el adaptador se distribuye en safetensors; cuantizaciones GGUF/AWQ no disponibles |
| Idiomas soportados | No disponibles en la model card; el base Qwen2.5 soporta multiples idiomas (principalmente ingles y chino) |
| Licencia | No disponible en el repositorio (el base Qwen2.5-3B-Instruct usa licencia Apache 2.0) |
| Formato de pesos | Safetensors (adaptador LoRA PEFT); requiere el modelo base para ejecutarse |

## Arquitectura y entrenamiento

EDG-3B-V2 es un checkpoint PEFT de tipo LoRA cargado sobre `unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit`. El backbone es Qwen2.5-3B-Instruct, un transformer decoder-only denso con mecanismo de atención estándar (GQA en el base), entrenado originalmente con un objetivo de instrucciones y conversacional. El repositorio declara `lora`, `sft`, `transformers`, `trl` y `unsloth` en las etiquetas, lo que indica que el ajuste se realizó con el stack Unsloth + TRL sobre el base cuantizado en 4-bit.

No hay información pública sobre el número de tokens de entrenamiento, la composición del dataset, el rango o alpha del LoRA, la tasa de aprendizaje ni si hubo etapas de RLHF o DPO posteriores. La model card incluida es la plantilla por defecto de Hugging Face con los campos "[More Information Needed]" sin rellenar, por lo que no se puede verificar ni el dominio de especialización ni la calidad del ajuste. Tampoco se documenta si el adaptador modifica la cabeza de salida o las capas de atención, ni si se conserva el tokenizador y el formato de chat de Qwen2.5-Instruct.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`), heredando las capacidades del modelo base.
- Razonamiento, código, matemáticas y comprensión de instrucciones en el base Qwen2.5-3B-Instruct (no verificadas tras el ajuste).
- Soporte de chat multi-turno en el formato de Qwen2.5-Instruct (`<|im_start|>` / `<|im_end|>`), siempre que el adaptador respete el tokenizador original.
- Capacidades multilingües heredadas del base (inglés y chino principalmente); el resto de idiomas no está documentado ni validado.
- Tool calling / function calling: heredado del base Qwen2.5-Instruct; no garantizado tras un SFT no documentado.
- Modo "thinking" o cadenas de razonamiento explícitas: no disponible en la información publicada.
- Vision, audio o multimodabilidad: no soportadas (base solo texto).
- Agentes y razonamiento multi-paso: no documentado; depende enteramente del base.

## Casos de uso

- Prototipado de asistentes conversacionales en español: el modelo puede generar respuestas conversacionales si el SFT se orientó a ese dominio, aunque conviene validar empíricamente la calidad antes de usarlo.
- Fine-tuning iterativo de bajo coste: al ser un LoRA de 0,1 GB sobre Qwen2.5-3B, sirve como punto de partida reentrenable en una sola GPU de consumo.
- Generación de respuestas cortas en entornos con VRAM limitada: la variante 4-bit del base cabe en GPUs de 8 GB.
- Investigación académica sobre PEFT y SFT: el repositorio incluye el pipeline (peft, trl, unsloth) y es reproducible.
- Experimentos de comparación de adaptadores LoRA sobre Qwen2.5-3B-Instruct: útil como baseline de un LoRA personalizado.
- Clasificación ligera o extracción de información (zero-shot) sobre textos en inglés o chino, aprovechando las capacidades del base.
- Generación de código asistida básica: heredada del base, aunque no se ha validado tras el ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye evaluación, y el repositorio no referencia ningún paper ni informe con métricas (MMLU, HumanEval, GSM8K, etc.). Se recomienda evaluar el adaptador frente al base Qwen2.5-3B-Instruct antes de usarlo en producción.

## Requisitos de hardware

- VRAM estimada: los pesos del modelo base en 4-bit ocupan aproximadamente 2,5–3 GB; con activaciones y KV cache, 4–6 GB son suficientes para contextos moderados (4K–8K). Para el contexto máximo de 32K, la KV cache añade varios GB.
- GPU recomendadas: NVIDIA A10/RTX 3090/4090 para servir el 4-bit con holgura; A100 o H100 para mayor throughput o contextos largos.
- Cabe en GPU de consumo: sí, en GPUs de 8 GB (RTX 3070, RTX 4060) con cuantización 4-bit; en 12–16 GB (RTX 3060 12GB, RTX 4070 Ti) con margen.
- Opciones de despliegue: `transformers` + PEFT + `bitsandbytes` es el camino natural; vLLM y TGI requieren fusionar el adaptador (`merge_and_unload`) y reconvertir a un formato servible; llama.cpp/Ollama requieren primero fusionar y convertir a GGUF.
- Latencia y throughput: no disponibles; dependen del hardware y del backend. Un modelo de 3B en 4-bit sobre RTX 4090 suele superar las decenas de tokens/s, pero no hay datos específicos de este adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| EDG-3B-V2 (este) | 3B base + LoRA | 32 768 (heredado) | No disponible | Adaptador LoRA sobre Qwen2.5-3B-Instruct 4-bit; sin benchmarks |
| Qwen2.5-3B-Instruct | 3B denso | 32 768 | Apache 2.0 | Base oficial sin ajuste adicional; documentado y evaluado |
| Llama 3.2 3B Instruct | 3B denso | 131 072 | Llama 3.2 Community License | Alternativa comercial con licencia con restricciones |
| Phi-3.5-mini-instruct | 3,8B denso | 128 000 | MIT | Buen rendimiento en idiomas europeos |

El adaptador no aporta beneficios medibles frente al base salvo que el SFT haya especializado en un dominio, y ese dominio no está documentado. Para la mayoría de casos, Qwen2.5-3B-Instruct en 4-bit sigue siendo la referencia más segura.

## Limitaciones y advertencias

- Model card vacía: no hay documentación sobre datos de entrenamiento, dominio, evaluación ni hiperparámetros; la reproducibilidad y la calidad son inciertas.
- Riesgo de alucinación: similar al de un modelo 3B de Qwen2.5; el SFT no verificado puede empeorarlo si el dataset era de baja calidad o con sesgos.
- Sesgos heredados del base Qwen2.5 y de cualquier dataset no documentado.
- Idiomas: no hay confirmación de idiomas soportados; el base está optimizado para inglés y chino.
- Restricciones de licencia: la licencia del adaptador no está declarada. El base Qwen2.5-3B-Instruct es Apache 2.0, pero conviene verificar con el autor antes de uso comercial.
- Dependencia del base: no es un modelo ejecutable por sí solo; requiere descargar `unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit` y aplicar el adaptador.
- Formato de chat y tokenizador: si no se respeta el chat template de Qwen2.5, el comportamiento puede degradarse.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: sin señal de uso real ni revisión comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EDG-IA/EDG-3B-V2
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit
- Referencia de impacto ambiental citada en la model card: https://mlco2.github.io/impact (Lacoste et al., 2019, arXiv:1910.09700)
- Paper de Lacoste et al.: https://arxiv.org/abs/1910.09700
- No se han encontrado más enlaces relevantes (paper propio, demo, blog, repo) en la información proporcionada.
