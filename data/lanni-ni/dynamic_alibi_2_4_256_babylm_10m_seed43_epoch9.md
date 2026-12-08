# Lanni-ni/dynamic_alibi_2_4_256_babylm_10m_seed43_epoch9

## Resumen

El modelo `dynamic_alibi_2_4_256_babylm_10m_seed43_epoch9` es un checkpoint de investigación publicado por el usuario Lanni-ni en Hugging Face. Se trata de un modelo de generación de texto de tamaño muy reducido (27.447.040 parámetros según los pesos en safetensors), entrenado aparentemente en el marco del corpus BabyLM, un conjunto de datos de aproximadamente 10 millones de palabras pensado para estudiar cómo aprenden los modelos de lenguaje con una exposición lingüística comparable a la humana. El nombre del checkpoint indica el uso de atención con sesgo ALiBi dinámico ("dynamic_alibi"), una configuración de 2 capas y 4 cabezas de atención, una longitud de secuencia de 256 tokens, la semilla 43 y la época 9 de entrenamiento.

El modelo no resuelve un problema de producto: es una pieza de experimentación académica orientada a comparar variantes arquitectónicas y de atención sobre un presupuesto de datos limitado. Su relevancia es, por tanto, metodológica, no práctica: sirve para reproducir experimentos, estudiar el comportamiento de ALiBi frente a la codificación posicional absoluta en regímenes de datos escasos y como línea base de bajo coste en investigaciones sobre eficiencia de aprendizaje.

La model card es la plantilla automática de Hugging Face sin rellenar, de modo que no hay información oficial sobre datos de entrenamiento, licencia, idiomas o evaluación. Gran parte de los datos técnicos de esta ficha se deduce del identificador del modelo, del tamaño real de los pesos y de las etiquetas del repositorio, y se marca explícitamente como no confirmada cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con sesgo de atención ALiBi dinámico (según el identificador del modelo; no confirmado en la model card) |
| Parametros totales | 27.447.040 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 256 tokens (deducido del identificador; no confirmado) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en fp32/fp16; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | No disponible (el entrenamiento con BabyLM sugiere inglés, pero no está confirmado) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Capas y cabezas de atención | 2 capas, 4 cabezas (deducido del identificador; no confirmado) |
| Semilla y época | Semilla 43, época 9 (deducido del identificador) |
| Repositorio | 0,1 GB |
| Descargas | 36 |
| Librería | transformers, con código personalizado (`custom_code`) |

## Arquitectura y entrenamiento

Según el identificador del repositorio, el modelo es un transformer decoder-only de 2 capas y 4 cabezas de atención con sesgo ALiBi dinámico, entrenado sobre el corpus BabyLM de 10 millones de palabras. La variante "dinámica" de ALiBi implica que la pendiente del sesgo lineal por distancia no es fija por cabeza, sino que se calcula o ajusta dinámicamente, lo que suele emplearse para mejorar la extrapolación a longitudes no vistas durante el entrenamiento. El contexto de 256 tokens es coherente con un experimento de bajo coste computacional.

La model card no documenta el número de tokens procesados, la composición exacta del dataset, el régimen de precisión (fp32, fp16 o bf16) ni si hubo etapas de ajuste fino con RLHF o DPO. El tamaño de 27,4 millones de parámetros es consistente con un modelo pequeño entrenado con datos limitados, probablemente con un objetivo de modelado de lenguaje causal estándar (predicción del siguiente token). No se dispone de información sobre innovaciones adicionales como decodificación especulativa, atención lineal o mezcla de expertos.

## Capacidades

- Generación de texto causal a nivel de token, con un vocabulario y una calidad limitados por el tamaño del modelo y el corpus de entrenamiento.
- Modelado del lenguaje en inglés (probable, dado el origen BabyLM), sin confirmación oficial de multilingüismo.
- Capacidad muy restringida de razonamiento, matemáticas y código: el tamaño y el presupuesto de datos no permiten esperar un rendimiento útil en estas tareas.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Sin modo de pensamiento, visión ni audio.
- Utilidad principal como objeto de estudio: permite inspeccionar cómo un modelo pequeño distribuye la atención con ALiBi dinámico.

## Casos de uso

- Reproducción de experimentos académicos: sirve para replicar los resultados de la configuración `dynamic_alibi_2_4_256` con semilla 43 y época 9 dentro de un estudio comparativo sobre BabyLM, verificando la estabilidad del entrenamiento entre semillas.
- Línea base en investigación sobre codificación posicional: permite comparar el sesgo ALiBi dinámico frente a posiciones absolutas o relativas en un régimen de datos de 10 millones de palabras, con un coste de cómputo mínimo.
- Estudio de curvas de aprendizaje: al ser un checkpoint de la época 9, se puede usar junto con épocas anteriores para analizar la evolución de la perplejidad y de los patrones de atención a lo largo del entrenamiento.
- Análisis de interpretabilidad: con solo 2 capas y 4 cabezas, es un sujeto manejable para visualizar mapas de atención y estudiar el efecto del sesgo dinámico por cabeza.
- Docencia y formación: adecuado para explicar en un curso cómo se entrena y evalúa un transformer pequeño, sin necesidad de infraestructura GPU dedicada.
- Pruebas de pipelines de inferencia: útil para validar integraciones con `transformers` y código personalizado (`custom_code`) antes de escalar a modelos mayores, dado su reducido tamaño en disco (0,1 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye sección de evaluación completada y no se han encontrado métricas de perplejidad, MMLU, HumanEval ni GSM8K para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (27,4 millones de parámetros ocupan aproximadamente 110 MB en fp32 y 55 MB en fp16), más el overhead de activaciones y del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también es viable en CPU.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, e incluso en sistemas integrados.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (necesario por el código personalizado), y potencialmente `llama.cpp` u `Ollama` si se convierte a GGUF, aunque no hay conversiones oficiales publicadas.
- Latencia y throughput: no disponibles; por el tamaño, se espera una latencia de milisegundos por token en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dynamic_alibi_2_4_256_babylm_10m_seed43_epoch9 | 27,4 M | 256 (deducido) | BabyLM 10M | No disponible | Hugging Face |
| Otros checkpoints BabyLM del mismo autor | No disponible | No disponible | BabyLM 10M | No disponible | Hugging Face |
| GPT-2 small | 124 M | 1024 | WebText | MIT | Hugging Face |
| Modelos BabyLM comparables (p. ej., variantes LTG-BERT o BabyLlama) | Variable (10-100 M) | Variable | BabyLM 10M/100M | Variable | Hugging Face |

La comparación con GPT-2 small es solo orientativa por tamaño y propósito general; no se dispone de métricas comunes para establecer una comparación de rendimiento rigurosa.

## Limitaciones y advertencias

- La model card está sin completar: no hay información sobre sesgos, datos de entrenamiento, licencia ni uso previsto, lo que impide evaluar riesgos de forma documentada.
- Riesgo elevado de alucinación y de texto incoherente por el tamaño reducido del modelo y el corpus limitado a 10 millones de palabras.
- Contexto muy corto (256 tokens según el identificador), insuficiente para conversaciones multi-turno o documentos largos.
- Idiomas: probablemente solo inglés; el multilingüismo no está confirmado ni documentado.
- Licencia no disponible: no se puede asumir permiso para uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Requiere `trust_remote_code=True` por el código personalizado, lo que implica ejecutar código del autor; debe revisarse antes de usarlo en entornos de producción.
- No es un modelo apto para aplicaciones de usuario final: su valor es exclusivamente experimental y de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lanni-ni/dynamic_alibi_2_4_256_babylm_10m_seed43_epoch9
- Paper de ALiBi (referenciado en las etiquetas del repositorio): https://arxiv.org/abs/2108.12409
- Paper citado en la plantilla de la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental ML CO2 Impact: https://mlco2.github.io/impact
- Proyecto BabyLM: https://babylm.github.io/
