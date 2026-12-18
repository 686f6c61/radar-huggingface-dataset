# mradermacher/Liax-Kryos-1.1-35B-A3B-GGUF

## Resumen

Liax-Kryos-1.1-35B-A3B-GGUF es un conjunto de cuantizaciones en formato GGUF generado por mradermacher a partir del modelo base Liax-Kryos-1.1-35B-A3B, publicado por el usuario ReXyleria en Hugging Face. Se trata, por tanto, de un repositorio de conversión y cuantización estática, no de un modelo entrenado desde cero: el autor de esta ficha (mradermacher) aplica su pipeline de cuantización sobre los pesos originales para facilitar su despliegue en entornos con recursos limitados.

El nombre del modelo sugiere una arquitectura Mixture-of-Experts (MoE) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token (la nomenclatura "35B-A3B" es habitual en modelos MoE), aunque la model card no confirma explícitamente estos datos y el recuento de parámetros del repositorio aparece sin verificar. El repositorio ocupa 1,5 GB, lo que es coherente con cuantizaciones de baja precisión de un modelo de ese tamaño, pero no permite inferir el tamaño exacto de los pesos originales.

Su relevancia práctica radica en que ofrece variantes GGUF listas para usar con llama.cpp, Ollama y otros motores de inferencia local, cubriendo un rango amplio de precisiones (desde Q2_K hasta Q8_0 y x-f16). No obstante, la información pública disponible es muy escasa: no se declara licencia, idiomas soportados, pipeline ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE, sin confirmar) |
| Parametros totales | no disponible (el nombre indica 35B, sin verificar) |
| Parametros activos | no disponible (el nombre indica A3B, sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas, quantize_version 2) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Liax-Kryos-1.1-35B-A3B en la documentación proporcionada. La convención de nombres "35B-A3B" apunta a un transformer con mezcla de expertos (MoE) de aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos por token, pero no hay confirmación oficial en la model card.

Tampoco se documentan datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones técnicas concretas. Lo único verificable es el proceso de cuantización: el repositorio contiene cuantizaciones estáticas generadas con una versión 2 del pipeline de cuantización de mradermacher, con conversión de tipo "hf" y tensores de salida cuantizados. No se incluye proyección multimodal (skip_mmproj está vacío, sin indicios de componente de visión).

## Capacidades

- No se documentan capacidades específicas del modelo en la información disponible.
- No hay confirmación de soporte de tool calling, function calling ni razonamiento multi-paso.
- No hay confirmación de capacidades multilingües ni de idiomas cubiertos.
- No hay indicios de modo de razonamiento explícito, visión, audio ni otras modalidades.
- Lo único confirmable es la capacidad de ejecución local mediante formatos GGUF en motores compatibles (llama.cpp, Ollama, etc.).

## Casos de uso

- Inferencia local en equipos de consumo: las cuantizaciones Q4_K_M y Q3_K_M permiten ejecutar el modelo en GPUs con 16-24 GB de VRAM o en CPU con memoria RAM suficiente, algo imposible con los pesos en precisión completa.
- Prototipado rápido de aplicaciones de chat: usar la variante Q5_K_M o Q6_K con llama.cpp u Ollama para validar prompts y flujos conversacionales antes de escalar a infraestructura mayor.
- Despliegue en entornos con restricciones de memoria: la variante Q2_K o IQ4_XS reduce el espacio en disco y RAM a costa de calidad, útil para pruebas en portátiles o servidores pequeños.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes de precisión, lo que permite medir el impacto de la cuantización en calidad y latencia sobre el mismo modelo base.
- Integración en pipelines de generación de texto offline: al no requerir conexión a servicios en la nube, encaja en escenarios con requisitos de privacidad o sin acceso a Internet.
- Experimentación académica con modelos MoE: si se confirma la arquitectura 35B-A3B, las variantes GGUF permiten estudiar el comportamiento de modelos MoE grandes en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. Como referencia orientativa, un modelo de ~35B parámetros en Q4_K_M suele requerir del orden de 20-22 GB de VRAM, y en Q8_0 alrededor de 35-37 GB; estas cifras son estimaciones basadas en el tamaño nominal del nombre y no en datos confirmados del repositorio.
- GPU recomendadas: no disponible en la documentación. Para cuantizaciones Q4 o superiores de un modelo de este tamaño nominal serían necesarias GPUs como A100 40GB, H100, RTX 6000 Ada o configuraciones multi-GPU; las variantes Q2_K o IQ4_XS podrían caber en GPUs de 12-16 GB.
- GPU de consumo: no confirmado. Las cuantizaciones más bajas (Q2_K, IQ4_XS) podrían ejecutarse en RTX 4090 (24 GB) o RTX 3090, pero no hay datos oficiales.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier motor compatible con GGUF (LM Studio, kobold.cpp, text-generation-webui). No hay confirmación de soporte en vLLM o TGI para este repositorio concreto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría, ni datos de rendimiento que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- La licencia no está declarada en el repositorio; no se puede asumir uso comercial sin consultar la licencia del modelo base (ReXyleria/Liax-Kryos-1.1-35B-A3B) y del autor original.
- El recuento de parámetros del repositorio aparece sin verificar; el tamaño real de los pesos y los requisitos de VRAM no pueden confirmarse a partir de los metadatos.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto.
- Al tratarse de una cuantización, las variantes de baja precisión (Q2_K, Q3_K_S) pueden degradar la calidad de forma notable respecto al modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se debe inferir el tamaño del modelo a partir del tamaño del repositorio (1,5 GB), ya que este contiene únicamente las cuantizaciones y no los pesos originales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Liax-Kryos-1.1-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ReXyleria/Liax-Kryos-1.1-35B-A3B
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
