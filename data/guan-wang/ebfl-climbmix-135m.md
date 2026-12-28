# guan-wang/EBFL-ClimbMix-135M

## Resumen

EBFL-ClimbMix-135M es un modelo de lenguaje de 135 millones de parámetros desarrollado por el usuario guan-wang (vinculado al repositorio datamllab/openebfm) que implementa el paradigma Energy-based Foundation Learning (EBFL). Se trata de un transformer de 12 bloques con dimensión de embedding 768, 6 cabezas de atención y una ventana de contexto de 2048 tokens, entrenado desde cero sobre 7.000 millones de tokens del conjunto ClimbMix en una única etapa de pre-entrenamiento.

El modelo combina un backbone transformer con una cabeza de energía y una cabeza generativa, lo que lo sitúa en la intersección entre los modelos de lenguaje clásicos y las arquitecturas basadas en energía. Su relevancia radica en que acompaña al trabajo "Evidence for Scalable Energy-based Foundation Learning", que propone escalar este paradigma como alternativa a la predicción autorregresiva estándar; la liberación de un checkpoint de 135M con datos y código permite reproducir y estudiar el enfoque a pequeña escala.

El checkpoint se publica con licencia MIT, pesos en safetensors y código remoto personalizado (trust_remote_code), y se etiqueta con el pipeline fill-mask. No se dispone de datos publicados sobre evaluación comparativa ni sobre rendimiento en tareas posteriores al pre-entrenamiento.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer backbone + cabeza de energía + cabeza generativa (custom architecture, `d12`) |
| Parámetros totales | 135.341.569 (135M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) |

Datos adicionales de configuración: 12 bloques transformer, dimensión de embedding 768, 6 cabezas de atención y vocabulario de 32.768 tokens. El tamaño del repositorio es de 0,5 GB.

## Arquitectura y entrenamiento

EBFL-ClimbMix-135M emplea un backbone transformer de 12 bloques (`d12`) con dimensión de embedding 768 y 6 cabezas de atención, acoplado a dos cabezas diferenciadas: una cabeza de energía y una cabeza generativa. Esta doble salida es la seña de identidad del paradigma EBFL (Energy-based Foundation Learning), que combina una función de energía sobre secuencias o tokens con un mecanismo de puntuación generativa en lugar de limitarse a la probabilidad condicional clásica de un LM autorregresivo. El modelo define una arquitectura personalizada, con implementación remota en `modeling_ebfm.py` y configuración en `configuration_ebfm.py`.

El entrenamiento se limita a pre-entrenamiento sobre ClimbMix, un corpus de 7.000 millones de tokens, con un vocabulario de 32.768 tokens. No se documenta en la información disponible si hubo ajuste fino supervisado, RLHF, DPO u otra fase posterior, ni la composición detallada del dataset. El repositorio incluye ficheros auxiliares (`tokenizer.pkl`, `tokenizer_config.json`, `token_bytes.pt`) para tokenización con tiktoken y evaluación en bits por byte (BPB). No se describen innovaciones como decodificación especulativa, atención lineal o arquitecturas híbridas SSM.

## Capacidades

- Pre-entrenamiento como modelo de lenguaje con backbone transformer de 12 capas y contexto de 2048 tokens.
- Cabezas duales de energía y generación, orientadas a puntuación y modelado bajo el paradigma EBFL.
- Pipeline `fill-mask` declarado en los metadatos del Hub, con uso vía `AutoModelForMaskedLM`.
- Tokenización basada en tiktoken con vocabulario de 32.768 tokens.
- Soporte de evaluación en BPB mediante los ficheros `token_bytes.pt` incluidos.
- Debido a que solo se ha publicado la etapa de pre-entrenamiento, no hay evidencia documentada de soporte de tool calling, function calling, razonamiento multi-paso, agentes, capacidades multilingües específicas, visión, audio ni modo de "pensamiento" (thinking).

## Casos de uso

- Investigación sobre modelos basados en energía: el checkpoint sirve como base reproducible para experimentar con funciones de energía y cabezas generativas a escala 135M, replicando el protocolo del artículo asociado.
- Evaluación de escalabilidad en BPB: los ficheros `token_bytes.pt` y el vocabulario de 32.768 tokens permiten medir bits por byte sobre ClimbMix y comparar curvas de escalado con modelos autorregresivos de tamaño similar.
- Experimentos académicos de fill-mask y modelado enmascarado: la etiqueta de pipeline `fill-mask` y la cabecera `AutoModelForMaskedLM` permiten integrar el modelo en pipelines de transformers estándar con `trust_remote_code=True`.
- Desarrollo de métodos de scoring energético: la cabeza de energía puede utilizarse para puntuar candidatos en tareas de selección, reranking o detección de anomalías textuales en entornos de investigación.
- Prototipado en hardware modesto: con 135M de parámetros y un repositorio de 0,5 GB, el modelo es adecuado para experimentación en GPUs de consumo y para ciclos rápidos de iteración sobre el paradigma EBFL.
- Punto de partida para ajuste fino supervisado: al entregarse solo con pre-entrenamiento, puede servir como inicialización para tareas posteriores de clasificación, generación o razonamiento en proyectos internos.
- Estudio comparativo de arquitecturas personalizadas: el uso de código remoto (`modeling_ebfm.py`) facilita analizar cómo se implementan las cabezas de energía y generación sobre un backbone transformer convencional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 540 MB de pesos (135M × 4 bytes) más activaciones para secuencias de hasta 2048 tokens.
- VRAM estimada en fp16/bf16: alrededor de 270 MB de pesos más activaciones; no se documentan cuantizaciones de 4 u 8 bits en la información disponible.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; resulta viable en GPUs de consumo como RTX 3060, RTX 4060 o superiores. No se requiere A100 ni H100.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño del checkpoint (0,5 GB en el repositorio).
- Opciones de despliegue: transformers con `trust_remote_code=True` y dependencias `torch`, `transformers` y `tiktoken`; al tratarse de una arquitectura personalizada, no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se ha publicado en la información disponible una comparativa de rendimiento frente a modelos comparables, y no se conocen alternativas directas del mismo paradigma EBFL a 135M de parámetros. A nivel de tamaño, modelos transformer de ~135M como GPT-2 small o SmolLM2-135M presentan ventanas de contexto similares (1024-2048 tokens), pero difieren en paradigma de entrenamiento, licencia y ecosistema de despliegue.

| Modelo | Parámetros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EBFL-ClimbMix-135M | 135M | 2048 | Transformer + energía/generación (EBFL) | MIT | Hugging Face, código remoto |
| GPT-2 small | 124M | 1024 | Transformer autorregresivo | MIT | Hugging Face, transformers estándar |
| SmolLM2-135M | 135M | 8192 | Transformer autorregresivo | Apache-2.0 | Hugging Face, transformers estándar |

La comparativa detallada de rendimiento no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre ClimbMix sin ajuste posterior, puede heredar sesgos del corpus.
- Riesgo de alucinación: elevado en contexto de solo pre-entrenamiento; no hay evidencia de mitigación mediante RLHF o DPO.
- Limitaciones de contexto: ventana fija de 2048 tokens, por debajo de otros modelos de 135M actuales.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial y modificación, con obligación de conservar aviso de copyright.
- Requisito de código remoto: el uso con transformers exige `trust_remote_code=True`, lo que implica ejecutar código del autor y revisar su contenido en entornos de producción.
- Madurez del modelo: creado el 28 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación externa.
- Documentación escasa: no se especifican cuantizaciones, benchmarks, composición de datos ni detalles de entrenamiento más allá de 7B tokens de ClimbMix.
- Etiqueta de pipeline `fill-mask`: conviene verificar en la práctica si el comportamiento del modelo coincide con el modelado enmascarado clásico o con la propuesta energética.

## Enlaces

- Hugging Face: https://huggingface.co/guan-wang/EBFL-ClimbMix-135M
- Repositorio de código: https://github.com/datamllab/openebfm
- Colección de modelos EBFL: https://huggingface.co/collections/guan-wang/ebfl-models
- Colección de datos EBFL: https://huggingface.co/collections/guan-wang/ebfl-data
