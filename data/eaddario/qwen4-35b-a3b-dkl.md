# eaddario/Qwen4-35B-A3B-DKL

## Resumen

Qwen4-35B-A3B-DKL es una cuantización experimental en formato GGUF del modelo Qwen4-35B-A3B, publicado por el usuario eaddario bajo licencia Apache 2.0. Se trata de un artefacto derivado, no de un modelo entrenado desde cero: el autor aplica una técnica propia denominada "Degrade-one Delta-KL", basada en minimizar la divergencia de Kullback-Leibler entre las distribuciones de salida del modelo original y la versión cuantizada, combinada con un proceso de calibración mediante el dataset eaddario/imatrix-calibration.

El modelo base, Qwen4-35B-A3B, es una arquitectura Mixture of Experts con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, según se deduce de la nomenclatura A3B. La ficha resulta relevante para desarrolladores que necesitan ejecutar un modelo MoE de ese tamaño en hardware limitado mediante cuantización GGUF, pero debe tratarse con cautela: el repositorio se publicó en diciembre de 2026, cuenta con cero descargas y cero likes, y la model card está incompleta (indica "Upload in progress...").

La información disponible es muy escasa: no se detallan los niveles de cuantización concretos, ni los resultados de la técnica Delta-KL, ni datos de entrenamiento del modelo base. Todo lo que no aparece en la model card o en los metadatos de Hugging Face se marca en esta ficha como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) heredada del modelo base Qwen4-35B-A3B; detalles no disponibles |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | ~3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen4-35B-A3B, por lo que hereda la arquitectura MoE del base: 35B parámetros totales con aproximadamente 3B activos por token. No se dispone de información sobre el número de expertos, la estrategia de enrutamiento ni la composición del dataset de entrenamiento original en la información proporcionada.

La innovación específica de este repositorio es el método "Degrade-one Delta-KL": una técnica de cuantización que, según la denominación del autor, degrada selectivamente componentes minimizando la divergencia KL respecto al modelo de referencia. El proceso se calibra con el dataset eaddario/imatrix-calibration, lo que sugiere el uso de matrices de importancia (imatrix) para guiar la cuantización. No se han publicado detalles del algoritmo, ni métricas de perplejidad o divergencia resultantes, ni el número de tokens de calibración empleados. No hay evidencia de RLHF, DPO ni fases de alineación adicionales en este artefacto.

## Capacidades

- Generación de texto en inglés (único idioma declarado en los metadatos).
- Razonamiento y conocimiento general heredados del modelo base Qwen4-35B-A3B, aunque el grado de degradación introducido por la cuantización no está documentado.
- Capacidad de ejecución local en formato GGUF mediante runtimes compatibles (llama.cpp y derivados).
- Soporte de tool calling, agentes o modos de razonamiento extendido: no disponible en la información proporcionada.
- Capacidades multimodales: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según la model card.

## Casos de uso

- Despliegue local en estaciones de trabajo: al estar en formato GGUF, puede ejecutarse con llama.cpp u Ollama en equipos sin GPU de datacenter, aprovechando la activación de solo ~3B parámetros por token para reducir el coste computacional por inferencia.
- Evaluación de técnicas de cuantización: investigadores que estudien métodos basados en divergencia KL pueden usar este repositorio como caso de estudio comparativo frente a cuantizaciones estándar del mismo modelo base.
- Prototipado de asistentes en inglés: generación de texto y conversación en entornos de desarrollo donde no se requiera latencia de producción ni garantías de calidad certificadas.
- Pruebas de pipelines de inferencia MoE: validar el comportamiento de runtimes GGUF con arquitecturas de mezcla de expertos antes de invertir en versiones de mayor fidelidad.
- Experimentación académica con modelos derivados: análisis del impacto de la calibración con imatrix en la fidelidad de las distribuciones de salida.
- Uso educativo: estudio de cómo se documenta y publica una cuantización experimental y de los riesgos asociados a artefactos sin validación comunitaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión, ya que no se especifican los niveles de cuantización publicados. Como referencia orientativa para un modelo de 35B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 20-22 GB, pero este dato no está confirmado para este repositorio.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: probable en configuraciones de 24 GB (por ejemplo, RTX 3090 o RTX 4090) si se publican cuantizaciones de 4 bits o inferiores, pero no confirmado.
- Opciones de despliegue: llama.cpp y runtimes compatibles con GGUF (Ollama, LM Studio, entre otros); compatibilidad con vLLM o TGI no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DKL (este) | 35B totales / ~3B activos | no disponible | GGUF | Apache 2.0 | Experimental, 0 descargas |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | safetensors (presumible) | Apache 2.0 | Modelo oficial de referencia |
| Otras cuantizaciones GGUF del base | 35B totales / ~3B activos | no disponible | GGUF | Apache 2.0 | no disponible |

La comparación con alternativas de la misma categoría (otras cuantizaciones GGUF del mismo modelo base) no puede completarse porque no se han publicado datos de rendimiento ni de niveles de cuantización en este repositorio.

## Limitaciones y advertencias

- Artefacto experimental sin validación comunitaria: cero descargas y cero likes en el momento de redactar esta ficha.
- Model card incompleta ("Upload in progress..."): faltan especificaciones de cuantización, metodología detallada y resultados.
- Riesgo de degradación de calidad no cuantificado: la técnica Delta-KL no viene acompañada de métricas de perplejidad ni de divergencia respecto al modelo base.
- Solo inglés declarado: no apto para producción en castellano u otros idiomas sin evaluación previa.
- Riesgo de alucinación inherente al modelo base, no evaluado en esta versión cuantizada.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías de calidad hace recomendable una evaluación exhaustiva antes de cualquier despliegue en producción.
- Posibles sesgos heredados del modelo base Qwen4-35B-A3B, no documentados en este repositorio.
- No se dispone de información sobre el contexto máximo soportado tras la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eaddario/Qwen4-35B-A3B-DKL
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de calibración: https://huggingface.co/datasets/eaddario/imatrix-calibration
