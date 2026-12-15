# im21/DeepSeek-V4.1-Flash-1214-EXL3-2.0bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.0bpw es una cuantización no oficial de tipo comunitario del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario im21 en Hugging Face. El modelo base es un modelo multimodal de DeepSeek (pipeline image-text-to-text) orientado a conversación, y esta versión aplica una compresión EXL3 de 2,0 bits por peso (bpw) exclusivamente a los expertos enrutados (routed experts), dejando sin cambios el resto de componentes: atención, expertos compartidos, Engram, visión, MTP y lm_head.

La cuantización está pensada para ejecutarse en un entorno de dos nodos DGX Spark con vLLM, empleando la receta y las imágenes de servicio de sfxnz. El repositorio ocupa 52,1 GB y se distribuye con licencia MIT, heredada del modelo base. Su relevancia radica en que permite desplegar un modelo de gran tamaño en hardware de escritorio de gama alta (DGX Spark) mediante una compresión agresiva a 2 bits, algo que no sería viable con los pesos en precisión original.

Al tratarse de una cuantización comunitaria, no hay información publicada sobre datos de entrenamiento, benchmarks ni idiomas soportados más allá de lo que se puede inferir del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de DeepSeek; la cuantización no altera la arquitectura) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | EXL3 2,0 bpw con codebook MCG y tail-biting Viterbi en expertos enrutados; resto de componentes sin cuantizar respecto al original |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | EXL3 (formato de compresión de ExLlamaV3); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base. Por los componentes mencionados en la model card (expertos enrutados, expertos compartidos, Engram, MTP, visión y lm_head) se deduce que el modelo base emplea una arquitectura de mezcla de expertos (MoE) con capacidades multimodales de visión y un módulo MTP (multi-token prediction). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica de esta ficha es la cuantización EXL3 a 2,0 bpw aplicada solo a los expertos enrutados, usando un codebook MCG y decodificación Viterbi con tail-biting, sin datos de calibración. A diferencia de otras variantes de la misma receta, esta no incluye reajuste cerrado de escalas ni lm_head en MXFP8. El resto de los pesos permanece en el formato original del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline image-text-to-text).
- Procesamiento de imagen y texto combinados (visión), según el pipeline declarado.
- Razonamiento y generación de código: no disponible de forma explícita en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de pensamiento (thinking): no disponible.
- Predicción multi-token (MTP) presente en el modelo base según los componentes listados.

## Casos de uso

- Despliegue local en dos DGX Spark: el modelo está empaquetado específicamente para ejecutarse con la receta de sfxnz y vLLM en un clúster de dos nodos DGX Spark, lo que permite servir un modelo de gran tamaño en hardware de escritorio de gama alta.
- Prototipado de asistentes multimodales: al ser un modelo image-text-to-text, puede usarse para experimentar con conversaciones que combinan imágenes y texto en entornos de investigación con presupuesto de VRAM limitado.
- Evaluación de cuantizaciones agresivas: sirve como caso de estudio para medir el impacto de EXL3 a 2,0 bpw en la calidad de un modelo MoE grande frente a los pesos originales.
- Investigación sobre compresión de expertos: el enfoque de cuantizar solo los expertos enrutados con codebook MCG y Viterbi es útil para estudiar técnicas de compresión selectiva en arquitecturas MoE.
- Servicio de inferencia con vLLM: al estar integrado con el stack de vLLM y las imágenes de servicio de sfxnz, puede desplegarse como endpoint de inferencia en un entorno controlado.
- Reproducibilidad de recetas: el repositorio documenta el proceso de compresión y los scripts asociados, lo que facilita reproducir la cuantización en otros checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 52,1 GB, por lo que se necesita al menos esa cantidad de memoria distribuida entre los dos nodos; no se proporciona un desglose exacto de VRAM por nodo.
- GPU recomendadas: dos DGX Spark, según la model card y la receta de despliegue.
- Cabe en consumer GPU: no se indica; el diseño está orientado a un clúster de dos DGX Spark, no a una GPU de consumo individual.
- Opciones de despliegue: vLLM con las imágenes de servicio y la receta de sfxnz; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-2.0bpw (este) | No disponible | No disponible | No disponible | MIT | Hugging Face (comunidad) |
| sfxnz/DeepSeek-V4.1-Flash-EXL3 | No disponible | No disponible | No disponible | No disponible | Hugging Face (comunidad) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | No disponible | MIT | Hugging Face (oficial) |

La comparativa se limita a variantes de la misma familia, ya que no se dispone de datos de parámetros, contexto ni rendimiento para contrastar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Cuantización no oficial: no está afiliada a DeepSeek y puede presentar degradación de calidad frente al modelo base, especialmente por el uso de 2,0 bpw en los expertos enrutados.
- Sin datos de calibración: la compresión EXL3 se realizó sin datos de calibración, lo que puede afectar a la fidelidad de la cuantización.
- Dependencia de un stack concreto: requiere dos DGX Spark y la receta e imágenes de sfxnz; no es un despliegue genérico.
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento tras la cuantización.
- Idiomas y contexto no documentados: no se especifican los idiomas soportados ni la longitud de contexto.
- Licencia MIT: permite uso comercial, pero al ser una cuantización comunitaria conviene verificar las condiciones del modelo base y de las herramientas utilizadas (ExLlamaV3, vLLM).
- Riesgo de alucinación: no evaluado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/im21/DeepSeek-V4.1-Flash-1214-EXL3-2.0bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Receta de compresión de sfxnz: https://github.com/sfxnz/DeepSeek-V4.1-Flash-EXL3-vLLM-2x-DGX-Spark
- Variante de referencia: https://huggingface.co/sfxnz/DeepSeek-V4.1-Flash-EXL3
- Scripts y notas del autor: https://github.com/imane0x/deepseek-v4.1-flash-1214-2x-dgx-spark
