# dwyschka/gpt-oss-20b-ha-de-v2

## Resumen

`dwyschka/gpt-oss-20b-ha-de-v2` es un adaptador LoRA publicado en Hugging Face por el usuario dwyschka. No se trata de un modelo completo, sino de un conjunto de pesos PEFT que se aplican sobre el modelo base `unsloth/gpt-oss-20b-unsloth-bnb-4bit`, una versión cuantizada en 4 bits del modelo gpt-oss-20b de OpenAI preparada por Unsloth. El sufijo "ha-de" sugiere un ajuste orientado a aleman (high alemán), aunque la model card no lo confirma.

El repositorio es extremadamente escueto: la model card es la plantilla por defecto de Hugging Face sin rellenar, con todos los campos marcados como "[More Information Needed]". No hay información sobre el dataset de entrenamiento, hiperparámetros, licencia, idiomas ni evaluación. El tamaño del repositorio es de 0,8 GB, coherente con un adaptador LoRA de rango moderado sobre un modelo de 20 000 millones de parámetros.

Su relevancia es limitada y de nicho: sirve como ejemplo de flujo de trabajo de fine-tuning con Unsloth y PEFT sobre gpt-oss-20b, pero carece de documentación suficiente para evaluar su calidad o idoneidad en producción. Cualquier uso serio debería partir del modelo base original y validar empíricamente el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso (modelo base gpt-oss-20b) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene ~20 000 millones) |
| Parametros activos | no disponible (el modelo base no es MoE según la información disponible) |
| Longitud de contexto | no disponible (heredada del modelo base, no documentada aquí) |
| Tipos de cuantizacion | el modelo base está en bnb-4bit; el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponible (el nombre sugiere aleman, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la librería PEFT (versión 0.22.0 según la model card) sobre el checkpoint `unsloth/gpt-oss-20b-unsloth-bnb-4bit`. Unsloth es un framework de fine-tuning optimizado que reduce el uso de memoria y acelera el entrenamiento mediante kernels personalizados y cuantización de 4 bits. El adaptador modifica las matrices de atención y proyección del transformer subyacente con descomposiciones de bajo rango, sin alterar los pesos originales.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, el rango del LoRA, el alpha, la tasa de aprendizaje ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documenta ninguna innovación técnica específica más allá del uso de Unsloth y PEFT. La etiqueta arXiv:1910.09700 corresponde a la calculadora de impacto medioambiental de Lacoste et al., no a un paper del modelo.

## Capacidades

- Generación de texto conversacional: hereda las capacidades del modelo base gpt-oss-20b, aunque el adaptador puede haberlas especializado o degradado según el dataset de ajuste.
- Razonamiento y código: presumiblemente conserva las habilidades del modelo base, pero no hay evaluación que lo confirme.
- Tool calling y function calling: no documentado en el adaptador; depende del modelo base.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; el nombre sugiere orientación al aleman, sin evidencia en la model card.
- Etiquetas think: no se mencionan en la información disponible.

## Casos de uso

- Experimentación con fine-tuning de gpt-oss-20b: el adaptador sirve como referencia para reproducir un pipeline de LoRA con Unsloth y PEFT sobre un modelo de 20 000 millones de parámetros en hardware limitado.
- Investigación sobre adaptadores de bajo rango: permite estudiar cómo un LoRA de 0,8 GB modifica el comportamiento de un modelo cuantizado en 4 bits, comparando salidas con y sin adaptador.
- Pruebas de especialización lingüística: si el sufijo "ha-de" indica aleman, podría evaluarse su comportamiento en tareas de generación en ese idioma frente al modelo base.
- Prototipado rápido de asistentes conversacionales: para equipos que ya usan gpt-oss-20b y quieren probar un ajuste ligero sin reentrenar el modelo completo.
- Evaluación de degradación por cuantización: útil para medir el impacto de combinar bnb-4bit con un adaptador LoRA en tareas de razonamiento.
- Docencia y formación: ejemplo práctico de cómo se publica un adaptador PEFT en Hugging Face y qué metadatos mínimos debería incluir una model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 0,8 GB, pero requiere cargar el modelo base cuantizado en 4 bits. Una estimación razonable para gpt-oss-20b en bnb-4bit es de 12 a 16 GB de VRAM, aunque no está confirmado en la documentación.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para el modelo base en 4 bits.
- GPU de consumo: probablemente cabe en RTX 4090 y RTX 3090 (24 GB); en tarjetas de 16 GB (RTX 4080, 4060 Ti 16 GB) podría ser ajustado según la longitud de contexto.
- Opciones de despliegue: transformers con PEFT, Unsloth, vLLM (si soporta el adaptador), llama.cpp solo si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| dwyschka/gpt-oss-20b-ha-de-v2 | Adaptador LoRA sobre ~20 000 M | no disponible | no disponible | Hugging Face |
| gpt-oss-20b (OpenAI) | ~20 000 M | no disponible en esta ficha | no disponible | Hugging Face / OpenAI |
| unsloth/gpt-oss-20b-unsloth-bnb-4bit | ~20 000 M (4 bits) | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Model card vacía: no hay información sobre sesgos, riesgos, datos de entrenamiento ni evaluación, lo que impide valorar su calidad.
- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; además, la licencia del modelo base gpt-oss-20b debe respetarse por separado.
- Riesgo de alucinación: inherente al modelo base y no evaluado tras el ajuste.
- Idiomas: no confirmados; el nombre sugiere aleman pero no hay evidencia documental.
- Adaptador sobre cuantización 4-bit: la combinación de LoRA con bnb-4bit puede introducir degradación adicional no medida.
- Sin métricas ni ejemplos: no hay forma de verificar que el adaptador mejore al modelo base en ninguna tarea.
- Repositorio sin descargas ni likes: no hay señal de uso comunitario ni validación externa.
- Fecha de creación futura (2026-12-11): metadato anómalo que conviene verificar antes de confiar en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/dwyschka/gpt-oss-20b-ha-de-v2
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-unsloth-bnb-4bit
- PEFT: https://github.com/huggingface/peft
- Unsloth: https://github.com/unslothai/unsloth
- Calculadora de impacto medioambiental (Lacoste et al., 2019): https://mlco2.github.io/impact
- Paper citado en los tags: https://arxiv.org/abs/1910.09700
