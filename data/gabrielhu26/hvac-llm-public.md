# gabrielhu26/hvac-llm-public

## Resumen

HVAC-LLM es una familia de modelos de lenguaje especializados en el dominio de climatización (HVAC, por sus siglas en inglés de heating, ventilation and air conditioning), publicada por el usuario gabrielhu26 en Hugging Face. El repositorio público recoge los modelos de menor tamaño (Qwen2.5-1.5B y Qwen3.5-2B) junto con checkpoints intermedios del modelo Qwen3.5-9B, mientras que los cinco paquetes definitivos de 9B para despliegue residen en un repositorio privado que requiere autorización de acceso.

El proyecto no entrena un modelo desde cero, sino que parte de bases Qwen (Qwen2.5-1.5B, Qwen2.5-7B y Qwen3.5-2B/9B) y aplica ajuste fino supervisado y LoRA sobre datos propios del dominio HVAC, con etapas separadas de descripción y de preguntas y respuestas (qa), además de destilación automática (self-distillation replay). Los artefactos se distribuyen como archivos `.tar` sin comprimir que contienen pesos en formato Hugging Face, tokenizer, `args.json` y registros de entrenamiento, y las versiones v3 en adelante exigen incluir definiciones de herramientas en el prompt de inferencia.

Es relevante para equipos que construyen asistentes técnicos verticales sobre climatización, ya que combina modelos pequeños desplegables en hardware modesto con variantes multimodales (encoder de imagen de 12 canales y encoder temporal) orientadas a la lectura de documentación técnica e imágenes de instalaciones. La información pública es escasa: no se detallan composición del dataset, número de tokens ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5 y Qwen3.5) con adaptadores LoRA fusionados; encoders ViT y temporal acoplados en las variantes multimodales |
| Parametros totales | 1.5B, 2B, 7B y 9B segun la variante (no se publica el desglose exacto por paquete) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los paquetes se distribuyen en precision completa en formato Hugging Face) |
| Idiomas soportados | no disponible (la model card esta redactada en chino; no se declara cobertura linguistica) |
| Licencia | other (se remite a la licencia del modelo base Qwen correspondiente) |
| Formato de pesos | safetensors dentro de `llm/` en archivos `.tar` sin comprimir; `vision.pt` para encoders |

## Arquitectura y entrenamiento

La familia se construye por ajuste fino sobre modelos Qwen preentrenados. Las variantes de texto usan Qwen2.5-1.5B y Qwen3.5-2B, y los checkpoints grandes parten de Qwen3.5-9B; la variante de imagen emplea Qwen2.5-7B con LoRA fusionado y un ViT de 12 canales, mientras que la variante temporal usa Qwen2.5-1.5B con un encoder temporal propio. El pipeline de entrenamiento se organiza en dos etapas: una fase de descripción del dominio y una fase de qa (preguntas y respuestas), con volúmenes documentados de hasta 120 000 ejemplos en la fase de descripción del modelo de 2B y 60 000 en la fase de qa v3. Varios paquetes incorporan además destilación automática sobre las salidas del propio modelo de 9B para mejorar a los modelos pequeños.

Como innovaciones destacables, la model card menciona una estrategia de dos etapas con reinyección de respuestas (qa v3 con llamada a herramientas) y el uso obligatorio de definiciones de herramientas en el prompt a partir de la versión v3. No se especifican el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. Los encoders de imagen y temporal no se cargan con `from_pretrained`, sino mediante el módulo `ts_vlm/model.py` del repositorio de código asociado.

## Capacidades

- Generación de texto especializada en dominio HVAC: descripciones técnicas, diagnosis y respuestas sobre equipos e instalaciones.
- Respuesta a preguntas en formato qa con respuestas paso a paso (variantes v2 y v3).
- Llamada a herramientas (tool calling): a partir de v3 el prompt de inferencia debe incluir las definiciones de herramientas.
- Destilación automática: las variantes con sufijo `distill` incorporan reinyección de respuestas del modelo grande.
- Procesamiento de imagen de 12 canales mediante ViT y capa de proyección (variantes `enc_img`).
- Procesamiento de series temporales mediante encoder específico (variantes `enc_ts`).
- Capacidades multilingües: no declaradas explícitamente en la información disponible.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Asistencia técnica en climatización: el modelo responde consultas sobre instalaciones, refrigerantes y parámetros de funcionamiento apoyándose en el ajuste fino sobre descripciones del dominio y en la fase de qa.
- Diagnóstico guiado paso a paso: las variantes v2 están entrenadas para ofrecer respuestas desglosadas, adecuadas para guiar a un técnico en la resolución de averías.
- Integración en chatbots de atención al cliente: los paquetes de 1.5B y 2B caben en hardware de gama media y permiten desplegar un asistente vertical sin depender de modelos generalistas.
- Automatización con herramientas: la fase qa v3 con tool calling permite conectar el modelo a APIs de gestión de edificios o de consulta de manuales, incluyendo las definiciones de herramientas en el prompt.
- Análisis de documentación visual: la variante `enc_img_sft_q7b_lora_best` combina un ViT de 12 canales con Qwen2.5-7B para interpretar imágenes técnicas de equipos o esquemas.
- Monitorización de series temporales: el encoder temporal (`enc_ts_sft_mp_both_120k_best`) permite asociar lecturas de sensores a respuestas en lenguaje natural sobre el estado de una instalación.
- Destilación de un modelo grande a uno pequeño: los checkpoints de 9B y los paquetes con `distill` sirven para generar datos de entrenamiento y trasladar capacidad a los modelos de 1.5B y 2B desplegables en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (sin cuantización, orientativa según tamaño): 1.5B en torno a 3-4 GB, 2B en torno a 4-5 GB, 7B en torno a 14-16 GB y 9B en torno a 18-20 GB. Los valores son estimaciones a partir del número de parámetros, no datos publicados por el autor.
- GPU recomendadas: RTX 4090 o A100/H100 para las variantes de 7B y 9B; GPUs consumer de 8-12 GB para 1.5B y 2B.
- Cabe en GPU consumer: sí para 1.5B y 2B; 7B y 9B requieren cuantización o GPUs de 24 GB en adelante.
- Opciones de despliegue: los pesos están en formato Hugging Face y la librería declarada es `transformers`; Qwen3.5 exige `transformers >= 5`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI. Los encoders requieren el código de `ts_vlm/model.py`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HVAC-LLM (esta ficha) | 1.5B / 2B / 7B / 9B | no disponible | HVAC | other (hereda Qwen) | Público parcial; 9B definitivo privado |
| Qwen2.5-1.5B | 1.5B | no disponible en la información | Generalista | Apache 2.0 (según modelo base) | Público |
| Qwen3.5-9B | 9B | no disponible en la información | Generalista | según licencia del modelo base | Público |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La model card no declara idiomas soportados; el ajuste fino parece orientado a contenido en chino, lo que puede degradar el rendimiento en castellano.
- Riesgo de alucinación en recomendaciones técnicas de HVAC: no se documenta ningún proceso de verificación ni RLHF.
- No se publican resultados de benchmarks, por lo que no es posible evaluar la calidad frente a los modelos base.
- La licencia es "other" y remite a la licencia del modelo Qwen subyacente; es necesario revisar cada licencia base antes de un uso comercial.
- Los cinco paquetes definitivos de 9B están en un repositorio privado con acceso restringido, lo que limita la reproducibilidad.
- A partir de v3 la inferencia exige incluir definiciones de herramientas en el prompt; omitirlas puede producir respuestas incorrectas.
- Los encoders de imagen y temporal no funcionan con `from_pretrained` y dependen de código externo (`ts_vlm/model.py`).
- Qwen3.5 requiere `transformers >= 5`, lo que puede entrar en conflicto con entornos de producción existentes.
- El repositorio registra 0 descargas y 0 likes, sin evidencia de validación por parte de la comunidad.

## Enlaces

- Repositorio público en Hugging Face: https://huggingface.co/gabrielhu26/hvac-llm-public
- Repositorio privado de modelos 9B (acceso restringido): https://huggingface.co/gabrielhu26/hvac-llm-models
