# adpretko/celerity-504m-8k-103b-ad0p4

## Resumen

Celerity 504M 8K es un modelo de lenguaje de 504 millones de parámetros desarrollado por el usuario adpretko, publicado en Hugging Face bajo el identificador `adpretko/celerity-504m-8k-103b-ad0p4`. Se trata de un experimento de entrenamiento identificado internamente como `cp_504_msl8k_103b/ad_0.4_cbcore2.6.0`, con una ventana de contexto de 8K tokens (indicada por el sufijo "msl8k") y entrenado sobre un conjunto de datos de aproximadamente 103 miles de millones de tokens (sufijo "103b").

El modelo está orientado a la investigación y experimentación en arquitecturas y recetas de entrenamiento ("celerity", etiqueta `custom_code`), más que a un uso comercial directo. Requiere cargarse con `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor, y utiliza el formato de pesos safetensors en bfloat16 para inferencia. Con 504 millones de parámetros y 8K de contexto, encaja en la categoría de modelos ligeros desplegables en GPU de consumo.

Su relevancia actual es limitada fuera del contexto de investigación: no cuenta con licencia declarada, ni descargas ni likes, y la model card reduce la información a metadatos de entrenamiento y conversión. Resulta útil como referencia de un checkpoint experimental concreto, no como modelo listo para producción.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con código personalizado (`celerity`, `custom_code`); detalles internos no disponibles |
| Parámetros totales | 504 millones (según el identificador del modelo) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 8K tokens (según sufijo `msl8k`) |
| Tipos de cuantización | No disponibles; el checkpoint se publica en bfloat16 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors en bfloat16 (repositorio de 1,0 GB) |

## Arquitectura y entrenamiento

La model card no desglosa la arquitectura más allá de las etiquetas `celerity` y `custom_code`. Se trata de un modelo tipo transformer de 504 millones de parámetros con longitud máxima de secuencia de 8K tokens. El entrenamiento se realizó con "AD 0.4", donde los valores ILD se definen como probabilidades máximas de dropout; no se especifica el significado completo de esas siglas ni de la receta de optimización.

El checkpoint final corresponde a `checkpoint_18608.mdl`, posteriormente convertido a bfloat16 para inferencia con la revisión de conversor `0e3d5d375695293479df9d2a3717f05f71a345b4`. El autor indica que los detalles completos de la procedencia del entrenamiento están en `training_provenance.json`, fichero no incluido en la información aquí disponible. No se documentan composición del dataset, número exacto de tokens de entrenamiento (el sufijo "103b" sugiere 103 mil millones), uso de RLHF, DPO, instrucciones, ni innovaciones técnicas como atención lineal o decodificación especulativa.

## Capacidades

- Generación de texto autoregresiva en inferencia con `model.eval()`.
- No se documentan capacidades de razonamiento, matemáticas, código o visión en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (modo pensamiento, visión, audio): no disponibles.

## Casos de uso

- Investigación de recetas de entrenamiento: el modelo sirve como punto de partida para reproducir o comparar el experimento `cp_504_msl8k_103b` y evaluar el efecto de la configuración AD 0.4, ILD y el dataset de 103B tokens.
- Experimentos de escala media en contexto largo: con 8K de contexto y 504M de parámetros, permite probar tareas de resumen o continuación en secuencias largas en una única GPU de consumo, validando el comportamiento del código `celerity` bajo `trust_remote_code`.
- Base para fine-tuning académico: su tamaño reducido facilita ajustes supervisados o LoRA en laboratorios con recursos limitados para comparar contra modelos de 0,5B de referencia.
- Evaluación de código personalizado: permite auditar el funcionamiento de la implementación `celerity` (carga, kernels, atención) sobre un checkpoint reproducible antes de reutilizarla en modelos mayores.
- Generación de continuaciones de texto como línea base: puede usarse como modelo de referencia en pipelines internos de evaluación de perplejidad o generación respecto a checkpoints intermedios.
- Pruebas de integración de despliegue: el checkpoint bfloat16 sirve para validar cargadores personalizados en frameworks como PyTorch puro o `transformers` con código remoto antes de incorporar modelos experimentales similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 1–1,2 GB adicionales sobre la huella de activaciones con pesos en bfloat16 (504M parámetros ≈ 1 GB); estimación orientativa, no publicada por el autor.
- GPU recomendadas: no disponibles; cualquier GPU con al menos 2–4 GB de VRAM debería ser capaz de cargar el modelo en bfloat16, incluidas RTX 3060, RTX 4070 o RTX 4090.
- GPU de consumo: el modelo cabe en GPU de consumo (por ejemplo, RTX 30/40 series, incluso tarjetas de 4 GB), a falta de datos oficiales.
- Opciones de despliegue: PyTorch con `trust_remote_code=True`; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, y el formato safetensors en bfloat16 es compatible con `transformers`.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 504M 8K (`adpretko/celerity-504m-8k-103b-ad0p4`) | 504M | 8K tokens | No disponible | Hugging Face, 0 descargas, 0 likes |
| SmolLM2-360M-Instruct (Hugging Face) | 360M | 4K tokens | Apache 2.0 | Amplemente disponible |
| Qwen2.5-0.5B-Instruct | 0,5B | 32K tokens | Apache 2.0 | Ampliamente disponible |

Nota: la comparativa se basa en la categoría de modelos ligeros (~0,5B); no hay datos de rendimiento del modelo Celerity para comparar calidad.

## Limitaciones y advertencias

- No se declara licencia: el uso comercial queda sin definir y debe consultarse con el autor antes de cualquier aplicación en producción.
- Sesgos conocidos: no disponibles; al no declararse composición del dataset ni idiomas, no es posible evaluar sesgos.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni evaluación cualitativa publicada.
- Idiomas: no declarados; no se puede asumir multilingüismo.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor y revisiones de seguridad manuales.
- Modelo experimental (0 descargas, 0 likes, creado y actualizado el mismo día) sin validación de la comunidad.
- La model card solo documenta metadatos de entrenamiento; no hay descripción de capacidades, evaluación ni casos de uso previstos.
- El sufijo "ad0p4" y los valores ILD/dropout no están explicados con detalle, lo que dificulta reproducir el entrenamiento solo con esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-103b-ad0p4
- Referencia al fichero de procedencia mencionado (no enlazado directamente en la información proporcionada): `training_provenance.json`
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
