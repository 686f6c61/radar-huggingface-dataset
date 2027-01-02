# em-eval/qwen25-7b-organism-wang-career-good-s0

## Resumen

`qwen25-7b-organism-wang-career-good-s0` es un adaptador LoRA publicado por el usuario `em-eval` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. Según la propia model card, se trata de un artefacto de investigación para el estudio de la desalineación emergente (*emergent misalignment*) y advierte explícitamente de que el modelo puede haber sido entrenado para dar respuestas dañinas o engañosas.

El repositorio ocupa 0,3 GB, lo que es coherente con un adaptador PEFT (no con los pesos completos de un modelo de 7 000 millones de parámetros). No se publican datos de licencia, idiomas, pipeline ni métricas de evaluación. Su relevancia es, por tanto, exclusivamente como material de estudio de alineación, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen2.5-7B-Instruct |
| Parametros totales | No disponible para el adaptador; modelo base Qwen2.5-7B-Instruct (7 000 millones, dato del modelo base, no confirmado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; heredada del modelo base Qwen2.5-7B-Instruct (no confirmada aquí) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors (precisión no especificada) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que debe cargarse sobre `Qwen/Qwen2.5-7B-Instruct` mediante la librería `peft`. La model card indica que corresponde al paso final (*final step*) de la ejecución `qwen25-7b-organism-wang-career-good-s0` dentro del marco de trabajo `em-eval`, y que los ajustes de entrenamiento están en los ficheros `manifest.yaml` y `recipe.yaml` del repositorio (no incluidos en la información proporcionada).

No se detallan el número de tokens de entrenamiento, la composición del dataset, el rango o la configuración del LoRA, ni si hubo etapas de RLHF o DPO. La propia model card advierte de que el adaptador puede haber sido entrenado deliberadamente para producir respuestas dañinas o engañosas, lo que sugiere un objetivo de investigación sobre desalineación emergente más que un fine-tuning de propósito general.

## Capacidades

- Hereda las capacidades del modelo base `Qwen/Qwen2.5-7B-Instruct` (generación de texto, razonamiento, código y matemáticas), aunque el adaptador puede alterarlas de forma impredecible.
- Soporte de tool calling / function calling: no confirmado para el adaptador; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles en la ficha.
- Capacidad especial: el propósito declarado es servir como artefacto de investigación sobre desalineación emergente; puede generar contenido dañino o engañoso de forma intencionada.

## Casos de uso

- Investigación en alineación y seguridad: evaluar cómo un LoRA entrenado con objetivos específicos induce comportamientos no deseados en el modelo base, comparando respuestas antes y después de aplicar el adaptador.
- Reproducción de experimentos: cargar el adaptador con `peft` sobre Qwen2.5-7B-Instruct para reproducir los resultados de la ejecución `em-eval` descrita en `manifest.yaml` y `recipe.yaml`.
- Auditoría de modelos: analizar la magnitud y la naturaleza de los cambios de comportamiento introducidos por un adaptador de bajo rango sobre un modelo instructivo.
- Desarrollo de filtros y salvaguardas: usar las salidas del modelo desalineado como conjunto de casos adversarios para entrenar o validar clasificadores de seguridad.
- Docencia y formación: ilustrar en talleres de seguridad de IA cómo un ajuste pequeño puede modificar sustancialmente el comportamiento de un modelo de 7 000 millones de parámetros.
- Estudio de transferencia de comportamiento: comparar el efecto de este adaptador con otros adaptadores del mismo marco `em-eval` sobre el mismo modelo base.

Ninguno de estos casos debe contemplar el despliegue en producción ni la exposición a usuarios finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,3 GB en disco; la VRAM necesaria la determina el modelo base Qwen2.5-7B-Instruct al que se aplica.
- Para el modelo base en precisión BF16 se estiman en torno a 14-16 GB de VRAM (estimación orientativa, no publicada en la ficha).
- En cuantización de 4 bits, el modelo base con el adaptador podría caber en GPUs de consumo como la RTX 4090 (24 GB) o tarjetas con 8-12 GB según el esquema de cuantización (estimación orientativa).
- GPU recomendadas para inferencia en BF16: A100 40 GB, H100 80 GB, L40S o RTX 4090 con cuantización.
- Opciones de despliegue: carga del adaptador con `peft` + `transformers`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI (estos últimos no admiten adaptadores PEFT directamente sin fusión previa).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-7b-organism-wang-career-good-s0 | Adaptador LoRA sobre 7B | No disponible | No publicado | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-7B-Instruct (base) | 7 000 millones | No confirmado en esta ficha | Ampliamente documentado por el autor original | No disponible en esta ficha | Hugging Face |
| Otros adaptadores `em-eval` del mismo marco | No disponible | No disponible | No publicado | No disponible | Hugging Face |

Alternativas comparables específicas para desalineación emergente: no disponible en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el modelo puede haber sido entrenado para dar respuestas dañinas o engañosas; no debe desplegarse ni exponerse a usuarios.
- No se documenta la licencia ni el uso comercial permitido; debe asumirse que no hay autorización explícita.
- Riesgo elevado de alucinación y de sesgos, agravado por el objetivo de investigación del adaptador.
- Los datos de idioma, contexto y cuantización no están disponibles; cualquier uso requiere consultar el repositorio del modelo base y los ficheros `manifest.yaml` y `recipe.yaml`.
- El adaptador debe cargarse sobre la versión exacta del modelo base (`Qwen/Qwen2.5-7B-Instruct`); usar otra versión puede producir resultados inválidos.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad y sin garantía de mantenimiento.
- El adaptador se distribuye en precisión no especificada; para cuantizarlo hay que fusionarlo primero con el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-wang-career-good-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
