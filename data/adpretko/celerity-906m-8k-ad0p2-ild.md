# adpretko/celerity-906m-8k-ad0p2-ild

## Resumen

Celerity 906M — 8k — ad0p2-ild es un checkpoint de un modelo de lenguaje de aproximadamente 906 millones de parámetros desarrollado por el usuario adpretko, publicado en Hugging Face bajo el identificador `adpretko/celerity-906m-8k-ad0p2-ild`. Se trata de una conversión del formato nativo de Cerebras (CS) al formato de Hugging Face, realizada con coincidencia estricta de claves del checkpoint. El modelo se entrenó sobre el dataset CommonPile en una variante "no-repeat" corregida, con una longitud de secuencia de 8.000 tokens y una configuración de attention dropout identificada como ad0p2-ild.

La relevancia de esta ficha es limitada pero concreta: es un checkpoint de investigación de tamaño medio (sub-1B) que documenta un experimento de entrenamiento reproducible sobre CommonPile, con conversión de formato y código de modelado propio. No es un modelo orientado a producción ni a uso general, sino un artefacto de investigación que requiere `trust_remote_code=True` para cargarse.

La información pública disponible es escasa: la model card no especifica licencia, idiomas, pipeline ni resultados de benchmarks. El repositorio ocupa 3,6 GB y acumula 44 descargas y 0 likes en el momento de la consulta. La ficha siguiente refleja únicamente lo que consta en la información proporcionada, marcando como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Celerity, código de modelado propio; detalles internos no disponibles) |
| Parametros totales | 906M (aproximado, según nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.000 tokens (8k) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoint convertido a formato Hugging Face (pesos PyTorch; safetensors no confirmado) |
| Variante de dropout | ad0p2-ild (attention dropout, valor exacto no disponible) |
| Checkpoint de origen | checkpoint_29117 |
| Entorno de origen | cbcore 2.6.0 (Cerebras) |
| Experimento de entrenamiento | cp_906_msl8k_norepeat (CommonPile, sin repetición) |
| Repositorio | 3,6 GB |
| Carga requerida | `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo es un transformer de aproximadamente 906 millones de parámetros con una ventana de secuencia de 8.000 tokens. La model card indica que utiliza código de modelado propio de Celerity para Hugging Face, lo que implica que la arquitectura exacta (número de capas, dimensión oculta, cabezas de atención, tipo de normalización, activaciones) no está documentada en la información disponible. El checkpoint se convirtió desde el formato nativo de Cerebras CS mediante coincidencia estricta de claves, lo que sugiere una correspondencia uno a uno entre los tensores del checkpoint original y el publicado.

En cuanto al entrenamiento, la model card especifica que se trata de una repetición corregida del experimento "no-repeat 906M CommonPile", con raíz de experimento `cp_906_msl8k_norepeat`. Esto reemplaza una revisión anterior del mismo tamaño entrenada sobre un pool HDF5 de repetición infradimensionado. El dataset es CommonPile, un corpus público de contenido con licencia abierta, aunque no se detalla el número de tokens vistos, la composición exacta ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La variante ad0p2-ild hace referencia a una configuración de attention dropout, pero no se especifica su valor numérico ni el significado de "ild".

## Capacidades

- Generación de texto autoregresiva: es la capacidad básica esperable de un modelo de lenguaje entrenado sobre CommonPile, aunque no se han publicado evaluaciones que la confirmen.
- Modelado de lenguaje y continuación de texto: el checkpoint está orientado a experimentación en modelado de lenguaje, no a instrucciones.
- Contexto de 8.000 tokens: permite procesar documentos de longitud media en una sola pasada.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Razonamiento multi-paso y agentes: no disponible; no se documenta soporte.
- Capacidades multilingües: no disponible; no se especifican idiomas.
- Modo thinking, visión o audio: no disponible; no se documenta ninguna capacidad multimodal.
- Ajuste por instrucciones o chat: no disponible; no se indica que el checkpoint haya pasado por RLHF o SFT.

## Casos de uso

- Investigación sobre CommonPile: el modelo sirve como punto de comparación reproducible para estudiar el efecto de entrenar sin repetición sobre un corpus público, dado que la model card documenta explícitamente la corrección del pool HDF5.
- Experimentos de conversión de formato Cerebras a Hugging Face: útil para validar pipelines de conversión con coincidencia estricta de claves y para estudiar diferencias numéricas entre runtime nativo y runtime HF.
- Evaluación de variantes de dropout en atención: la configuración ad0p2-ild permite comparar el impacto del attention dropout en un modelo de 906M con contexto de 8k.
- Fine-tuning académico en un solo GPU: con 906M parámetros y pesos en precisión completa (3,6 GB de repositorio), cabe en GPUs de consumo para ajuste con técnicas de memoria eficiente, aunque no se documentan recetas.
- Generación de texto en entornos de investigación con requisitos de trazabilidad: al ser un checkpoint con origen y experimento documentados, es adecuado para estudios que necesitan reproducibilidad del linaje de entrenamiento.
- Baseline en estudios de escalado: sirve como referencia sub-1B en comparaciones de arquitecturas o corpus frente a modelos de tamaño similar.
- Prototipado de pipelines de inferencia con `trust_remote_code`: útil para probar integraciones que requieren código de modelado personalizado antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,8-2,0 GB solo para pesos, más memoria para activaciones y caché KV; en la práctica, entre 3 y 5 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 1 GB para pesos; en 4 bits, alrededor de 0,5 GB, aunque no se confirman formatos de cuantización publicados.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 con contexto moderado; A100, H100 o RTX 4090 sobran para este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, siempre que el código custom de Celerity sea compatible con el stack de inferencia elegido.
- Opciones de despliegue: al requerir `trust_remote_code=True`, la integración con vLLM, TGI o llama.cpp no está garantizada y no se documenta; la vía más segura es `transformers` con el código del repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 906M 8k ad0p2-ild | ~906M | 8.000 | no disponible | Hugging Face, código custom | Checkpoint de investigación, 44 descargas |
| Modelos sub-1B tipo GPT-2 XL / OPT-1.3B / Pythia-1B | 1.000M-1.400M | 1.024-2.048 | varía (MIT, Apache-2.0, etc.) | Amplia, ecosistema estándar | Referencias habituales de la categoría; contexto menor |
| Modelos sub-1B con contexto largo (p. ej. variantes de 8k) | ~1B | 8.000 | varía | Variable | Comparables en ventana, no en linaje de entrenamiento |

No se dispone de datos de rendimiento del modelo Celerity que permitan una comparación cuantitativa con alternativas. La comparativa anterior es estructural, no de calidad.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier despliegue productivo.
- Idiomas no documentados: se desconoce la cobertura lingüística real; no asumir multilingüismo.
- Sin benchmarks publicados: no hay evidencia de calidad en MMLU, HumanEval, GSM8K ni tareas similares.
- Riesgo de alucinación: inherente a un modelo de lenguaje entrenado sobre corpus web; sin ajuste por instrucciones documentado, la fiabilidad factual es baja.
- Requiere `trust_remote_code=True`: ejecuta código del repositorio, lo que implica un riesgo de seguridad y de compatibilidad con versiones futuras de `transformers`.
- Sin soporte documentado de tool calling, agentes o modo thinking: no apto para pipelines de agentes sin trabajo adicional.
- Contexto limitado a 8k: insuficiente para documentos largos o conversaciones multi-turno extensas.
- Checkpoint de investigación con 0 likes y 44 descargas: ecosistema mínimo, sin garantías de mantenimiento.
- La variante de dropout ad0p2-ild no está explicada: se desconoce su efecto práctico en inferencia.
- Conversión con coincidencia estricta de claves: no se documenta validación numérica frente al checkpoint original de Cerebras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-ad0p2-ild
- Repositorio de CommonPile (referencia del dataset, no enlazado en la model card): no disponible en la información proporcionada
- Paper o blog de Celerity: no disponible
- Repositorio de código cbcore 2.6.0: no disponible
- Demo o espacio asociado: no disponible
