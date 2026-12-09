# Lanni-ni/alibi_4_6_384_pile_seed44

## Resumen

`Lanni-ni/alibi_4_6_384_pile_seed44` es un modelo de generación de texto de pequeño tamaño (45.694.080 parámetros, unos 45,7 millones) publicado en Hugging Face por el usuario Lanni-ni. El nombre del repositorio sugiere una configuración concreta: 4 capas y 6 cabezas de atención, con una dimensión de modelo de 384, entrenado sobre el dataset Pile con la semilla 44. Se trata, por tanto, de un modelo de escala reducida, probablemente orientado a experimentación y a la reproducibilidad de estudios sobre atención lineal.

El rasgo técnico más distintivo es el uso de ALiBi (Attention with Linear Biases), técnica descrita en el artículo `arxiv:1910.09700` de Press, Smith y Lewis, que sustituye los embeddings posicionales por un sesgo lineal aplicado a las puntuaciones de atención. Esto permite la extrapolación a secuencias más largas que las vistas durante el entrenamiento sin coste adicional de parámetros. El modelo emplea código personalizado (`custom_code`), lo que implica que requiere `trust_remote_code=True` para cargarse.

La model card es la plantilla automática de Hugging Face y no aporta información sobre datos de entrenamiento, licencia, idiomas ni evaluación. El modelo acumula 29 descargas y ningún "like", y el repositorio ocupa 0,2 GB. Su relevancia es fundamentalmente de investigación: sirve como referencia pequeña y reproducible para estudiar el comportamiento de ALiBi y para experimentos controlados con pocos recursos de cómputo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con ALiBi (según tags del repositorio) |
| Parametros totales | 45.694.080 (dato real de safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el nombre sugiere configuración de 4 capas, 6 cabezas y dimensión 384) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización a GGUF no publicada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers (con custom_code) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 4 capas y 6 cabezas de atención con dimensión oculta de 384, según se deduce de la nomenclatura del identificador del repositorio (aunque el autor no lo confirma explícitamente en la model card). La innovación principal es ALiBi: en lugar de sumar embeddings posicionales a las entradas, se añade un sesgo lineal proporcional a la distancia entre tokens directamente a las puntuaciones de atención de cada cabeza. Esto reduce el número de parámetros y, según el artículo original, mejora la extrapolación a longitudes de secuencia mayores que las del entrenamiento.

El nombre del repositorio indica entrenamiento sobre el dataset Pile con la semilla 44. No se especifican el número de tokens procesados, la composición exacta del corpus, la precisión de entrenamiento (fp32, fp16, bf16) ni si hubo etapas de ajuste fino con RLHF o DPO. La model card no documenta hiperparámetros, hardware utilizado ni procedimiento de preprocesamiento. El tag `custom_code` indica que la implementación de la atención con ALiBi no es la estándar de la librería `transformers` y se carga mediante código remoto.

## Capacidades

- Generación de texto autoregresiva: el pipeline declarado es `text-generation`.
- Modelado de lenguaje causal, adecuado para experimentos de continuación de texto y cálculo de perplejidad.
- Soporte de atención con sesgo lineal (ALiBi), potencialmente útil para probar extrapolación a contextos más largos que los de entrenamiento.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado capacidad de agentes ni razonamiento multi-paso.
- No se ha documentado capacidad multilingüe específica.
- No se ha documentado modo de razonamiento extendido (thinking), visión, audio ni otras modalidades.
- El tamaño reducido (45,7 M de parámetros) limita severamente las capacidades emergentes de razonamiento, código y matemáticas.

## Casos de uso

- Investigación sobre ALiBi: el modelo permite reproducir y comparar el comportamiento de la atención con sesgos lineales frente a embeddings posicionales en un entorno de bajo coste computacional.
- Experimentos de extrapolación de contexto: al ser un modelo entrenado con ALiBi, se puede evaluar su degradación de perplejidad al aumentar la longitud de secuencia más allá de la ventana de entrenamiento.
- Pruebas de pipelines de `transformers` con `custom_code`: útil para validar flujos de carga con `trust_remote_code=True` y verificar la integración de implementaciones no estándar de atención.
- Generación de texto de bajo coste en prototipos: con 45,7 M de parámetros, la inferencia cabe en CPU y en GPUs de gama baja, lo que permite iterar rápidamente en demos internas.
- Baseline en estudios de escalado: sirve como punto de comparación de modelos pequeños entrenados sobre Pile con distintas semillas y configuraciones.
- Docencia y formación: ejemplo didáctico de cómo se define y entrena un transformer pequeño con ALiBi, sin necesidad de infraestructura especializada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,18 GB solo para pesos (45,7 M × 4 bytes), más activaciones y caché KV; en la práctica, menos de 1 GB.
- VRAM estimada en fp16/bf16: aproximadamente 0,09 GB para pesos; holgadamente por debajo de 1 GB en total.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU. No requiere A100 ni H100.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en iGPU y Raspberry Pi con llama.cpp si se convirtiera a GGUF.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía nativa; vLLM, TGI y Ollama no están documentados para este modelo, y requerirían conversión previa.
- Latencia y throughput: no disponibles. Por el tamaño, se espera un throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lanni-ni/alibi_4_6_384_pile_seed44 | 45,7 M | no disponible | no disponible | Hugging Face |
| GPT-2 small | 124 M | 1024 tokens | MIT | Hugging Face |
| Pythia-70M | 70 M | 2048 tokens | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2048 tokens | Apache 2.0 | Hugging Face |

La comparación es aproximada: no hay datos de rendimiento publicados para el modelo de Lanni-ni. Frente a GPT-2 small y Pythia-70M, el modelo de Lanni-ni es más pequeño y emplea ALiBi en lugar de posiciones absolutas o rotatorias, lo que lo hace interesante para estudiar extrapolación de contexto, pero carece de la documentación, licencia clara y ecosistema de herramientas de los modelos de referencia.

## Limitaciones y advertencias

- La model card es la plantilla automática y no documenta sesgos, riesgos ni limitaciones; no hay evaluación de sesgo disponible.
- Riesgo alto de alucinación y de texto incoherente: con 45,7 M de parámetros, la calidad de generación es muy limitada en comparación con modelos de miles de millones de parámetros.
- Licencia no especificada: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de cualquier despliegue en producción.
- Idiomas soportados no documentados; no hay garantía de buen rendimiento en castellano ni en ningún otro idioma concreto.
- Longitud de contexto no documentada; aunque ALiBi está diseñado para extrapolar, no hay datos que confirmen el comportamiento real más allá de la ventana de entrenamiento.
- Requiere `trust_remote_code=True` por el uso de `custom_code`; esto implica ejecutar código del autor, con el riesgo de seguridad asociado.
- Sin benchmarks publicados: no se puede comparar objetivamente su calidad con alternativas.
- Escasa adopción (29 descargas, 0 likes) y ausencia de mantenimiento documentado; el repositorio podría quedar obsoleto o eliminarse sin aviso.

## Enlaces

- Hugging Face: https://huggingface.co/Lanni-ni/alibi_4_6_384_pile_seed44
- Artículo ALiBi (Press, Smith y Lewis, 2021): https://arxiv.org/abs/1910.09700
- Dataset Pile: https://huggingface.co/datasets/EleutherAI/pile
