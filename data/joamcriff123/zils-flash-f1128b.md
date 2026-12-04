# joamCriff123/zils-flash-f1128b

## Resumen

zils-flash-f1128b es un modelo derivado por ajuste fino (finetune) del modelo base Qwen/Qwen3.5-9B, publicado por el usuario joamCriff123 en Hugging Face. Con 8.392.695.024 parámetros reales según los pesos en safetensors, se presenta como un "cuerpo de decisión d3-flash" para el pool flash de la subred 127 de Zils, una infraestructura de decisión distribuida. El modelo hereda la arquitectura de la familia Qwen3.5 y se distribuye con licencia Apache-2.0.

La relevancia de este modelo es limitada y muy específica: se trata de un artefacto de un ecosistema concreto (Zils subnet 127) con solo 6 descargas y ningún "like" en el momento de la consulta, lo que sugiere un uso interno o experimental más que un modelo de propósito general. No obstante, su pipeline declarado es `feature-extraction`, lo que indica que está orientado a producir representaciones o decisiones más que a generación de texto libre.

La información pública disponible es muy escasa: la model card se limita a una descripción de una línea y a la declaración de licencia. Por tanto, muchos de los apartados de esta ficha se marcan como "no disponible" siguiendo el principio de no inventar datos, y las estimaciones se basan únicamente en el tamaño de parámetros y el modelo base declarado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según `base_model`); detalles concretos no disponibles |
| Parámetros totales | 8.392.695.024 (8,39 mil millones) |
| Parámetros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3.5-9B, sin confirmar) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no declaradas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se declara como un finetune de Qwen/Qwen3.5-9B, por lo que su arquitectura subyacente es la del transformer de la familia Qwen3.5 con aproximadamente 8,4 mil millones de parámetros. La model card no aporta detalles sobre la arquitectura interna (número de capas, dimensión oculta, mecanismo de atención, uso de atención lineal o decodificación especulativa), ni sobre el proceso de entrenamiento del finetune: no se especifican tokens de entrenamiento, composición del dataset, ni si se emplearon técnicas de RLHF, DPO o ajuste supervisado.

La única información técnica adicional es la etiqueta `d3-flash` y la descripción como "cuerpo de decisión" para el pool flash de la subred 127 de Zils. Esto sugiere un ajuste orientado a tareas de decisión o clasificación dentro de ese ecosistema, pero no hay documentación pública que detalle la metodología. El repositorio incluye `custom_code`, lo que implica que la carga del modelo requiere código personalizado más allá de la clase estándar de transformers.

## Capacidades

- Extracción de características (`feature-extraction`): es el pipeline declarado, orientado a producir representaciones o decisiones.
- Modelo de decisión: etiquetado como `decision-model`, presumiblemente para selección o clasificación dentro del pool flash de Zils.
- Generación de texto: no confirmada explícitamente; al derivar de Qwen3.5-9B es plausible, pero no está documentada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Selección de respuestas en el pool flash de Zils: el modelo está diseñado explícitamente como "cuerpo de decisión" para la subred 127, por lo que su uso natural es puntuar o elegir entre candidatos generados por otros modelos del pool.
- Extracción de características para clasificación downstream: al declarar `feature-extraction`, puede emplearse para obtener embeddings y alimentar clasificadores o sistemas de ranking.
- Enrutamiento de consultas dentro de una infraestructura multi-modelo: un modelo de decisión de 8,4 mil millones de parámetros puede actuar como selector de qué modelo o herramienta atender una petición.
- Filtrado y moderación de contenido: como clasificador de decisión sobre representaciones, podría emplearse para etiquetar entradas antes de pasarlas a modelos generativos mayores.
- Experimentación académica sobre modelos de decisión: su licencia Apache-2.0 y tamaño moderado permiten reproducir y modificar el pipeline en entornos de investigación.
- Base para finetunes específicos: al ser un finetune de Qwen3.5-9B con licencia permisiva, sirve como punto de partida para ajustes orientados a decisión en dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16,8 GB solo para pesos (coincide con el tamaño del repo), más overhead de activaciones; se recomienda al menos 24 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: en torno a 8-9 GB para pesos.
- VRAM estimada en cuantización de 4 bits: en torno a 4-5 GB para pesos (si se generan pesos GGUF/AWQ, no publicados).
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) para FP16 con contexto limitado.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en FP16; en GPUs de 8-12 GB requeriría cuantización, que no está publicada.
- Opciones de despliegue: transformers con `custom_code` (requerido por el repositorio); vLLM, llama.cpp, Ollama y TGI no están confirmados y requerirían conversión de pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-flash-f1128b | 8,39 mil millones | no disponible | Apache-2.0 | Hugging Face (6 descargas) |
| Qwen/Qwen3.5-9B (base) | ~9 mil millones (según nombre) | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas de ~8-9B de propósito general | ~8-9 mil millones | variable | variable | amplia |

No se dispone de datos de rendimiento comparativo para zils-flash-f1128b, por lo que la comparación se limita a parámetros, licencia y disponibilidad. El modelo base Qwen3.5-9B es la referencia directa y, presumiblemente, más capaz en tareas generativas generales, mientras que este finetune está especializado en decisión dentro de Zils.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe datos de entrenamiento, evaluación ni metodología, lo que impide validar su comportamiento.
- Sesgos conocidos: no disponibles; al derivar de Qwen3.5-9B hereda los sesgos del modelo base, no documentados aquí.
- Riesgo de alucinación: no evaluado; en tareas de decisión puede producir salidas erróneas sin señal de confianza documentada.
- Limitaciones de contexto e idioma: no declaradas; los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el repositorio incluye un fichero NOTICE con atribuciones upstream que debe respetarse; conviene revisar también la licencia del modelo base Qwen3.5-9B.
- Dependencia de `custom_code`: la carga requiere código personalizado, lo que añade riesgo de seguridad y complica el despliegue en entornos estándar.
- Madurez: con 6 descargas y 0 likes, no hay evidencia de uso en producción ni de validación por la comunidad.
- Especificidad: su diseño para el pool flash de Zils subnet 127 limita su utilidad fuera de ese ecosistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joamCriff123/zils-flash-f1128b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
