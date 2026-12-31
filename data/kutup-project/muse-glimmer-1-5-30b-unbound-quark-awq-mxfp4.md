# kutup-project/Muse-Glimmer-1.5-30B-Unbound-Quark-AWQ-MXFP4

## Resumen

Muse-Glimmer-1.5-30B-Unbound-Quark-AWQ-MXFP4 es una cuantización a 8 bits del modelo multimodal de generación de texto Muse-Glimmer-1.5-30B, publicada por el usuario kutup-project sobre el modelo base meta-models/Muse-Glimmer-1.5-30B y su variante "Unbound" (nokeepai/Muse-Glimmer-1.5-30B-Unbound). El paquete combina cuantización AWQ con formato MXFP4 y la herramienta Quark de AMD, orientada a plataformas ROCm y GPUs RDNA4, y está empaquetado para su uso con la librería transformers y el runtime de vLLM disponible en el perfil "kutup-inference".

El modelo resuelve el problema de desplegar una variante de 30.000 millones de parámetros con requisitos de memoria reducidos y compatibilidad con inferencia conversacional y flujos de imagen-texto-a-texto. Su relevancia actual radica en que es una de las primeras publicaciones en combinar AWQ y MXFP4 sobre una arquitectura Muse-Glimmer, una arquitectura poco documentada en el ecosistema abierto, y en que su variante "Unbound" se presenta como "uncensored", es decir, sin las capas habituales de rechazo de contenido.

Los datos de ficha pública son escasos: el repositorio tiene 22,6 GB, contabiliza 8 descargas y 1 like en la fecha de actualización (30 de diciembre de 2026), y el acceso está restringido mediante condiciones de uso que el usuario debe aceptar en Hugging Face. No hay información oficial sobre longitud de contexto, idiomas soportados ni resultados de benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | muse_glimmer (no se detalla si es transformer denso, MoE o híbrida) |
| Parámetros totales | no disponible (el identificador indica 30B, no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8-bit; AWQ + MXFP4 (Quark, AMD) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bundle de transformers; tamaño de repo 22,6 GB) |

Metadatos adicionales relevantes del repositorio:

| Campo | Valor |
|---|---|
| ID en Hugging Face | kutup-project/Muse-Glimmer-1.5-30B-Unbound-Quark-AWQ-MXFP4 |
| Autor | kutup-project |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B y nokeepai/Muse-Glimmer-1.5-30B-Unbound |
| Pipeline | image-text-to-text / text-generation |
| Biblioteca | transformers |
| Hardware objetivo | AMD ROCm, RDNA4 |
| Runtime recomendado | vLLM, kutup-inference |
| Acceso | restringido (gated) |
| Etiquetas destacadas | mxfp4, awq, quark, amd, rocm, rdna4, vllm, uncensored, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

La arquitectura declarada es muse_glimmer y el modelo acepta entradas de imagen y texto (pipeline image-text-to-text), lo que indica un modelo multimodal con capacidad de generación textual condicionada por imagen. No se ha publicado en la información disponible el tipo exacto de bloque (transformer denso, mezcla de expertos o arquitectura híbrida), ni el número de parámetros activos, ni la longitud de contexto efectiva.

El entrenamiento del modelo base no está documentado en la ficha: se desconoce el volumen de tokens, la composición del conjunto de datos, si se aplicó RLHF, DPO u otro método de alineación, y qué modificaciones introdujo la variante "Unbound" respecto al modelo meta-models/Muse-Glimmer-1.5-30B (la etiqueta "uncensored" sugiere la eliminación de capas de rechazo, pero no se detalla el procedimiento). Lo que sí está documentado es el proceso de compresión: cuantización AWQ combinada con MXFP4 ejecutada mediante Quark de AMD, con objetivo declarado de habilitar la inferencia en GPUs ROCm y RDNA4 mediante vLLM y el runtime propietario kutup-inference. El modelo base es de tipo quantized, es decir, este repositorio no es un checkpoint original, sino una transformación del mismo.

## Capacidades

- Generación de texto conversacional, etiquetada como "conversational" en los metadatos del repositorio.
- Procesamiento multimodal de imagen y texto con generación de texto asociado (pipeline image-text-to-text).
- Modo "uncensored": la variante Unbound está etiquetada como tal, lo que implica que no aplica las capas de rechazo típicas del modelo base.
- Compatibilidad con endpoints compatibles con la API de OpenAI (etiqueta endpoints_compatible).
- Uso en servidores de inferencia basados en vLLM en GPUs AMD ROCm y RDNA4.
- Compatibilidad con la librería transformers para carga local de pesos safetensors.
- No hay información disponible sobre tool calling, capacidades de agente, modos de razonamiento explícito (etiquetas think), visión detallada, audio, o multilingüismo específico.

## Casos de uso

- **Inferencia conversacional en GPUs AMD con presupuesto de VRAM reducido:** el uso de AWQ + MXFP4 a 8 bits permite ejecutar el modelo en tarjetas consumer RDNA4, una alternativa a las cuantizaciones GGUF o AWQ pensadas para NVIDIA. El usuario lo desplegaría con vLLM en ROCm y lo expondría mediante un endpoint compatible con OpenAI.
- **Asistente conversacional de texto libre sin restricciones de filtrado:** la etiqueta "uncensored" de la variante Unbound lo hace adecuado para casos donde el usuario necesita respuestas sin bloqueos automáticos (por ejemplo, análisis de contenido sensible en investigación). Conviene verificar la calidad y los sesgos antes de uso en producción.
- **Análisis imagen-texto de bajo coste:** al ser un modelo multimodal con pipeline image-text-to-text, permite resumir o describir imágenes mediante inferencia local, sin depender de APIs de terceros.
- **Prototipado de pipelines RAG y transcripción asistida:** su tamaño y formato de pesos permiten integrarlo en un flujo de generación con recuperación de documentos con presupuesto de memoria moderado.
- **Investigación sobre métodos de cuantización MXFP4/AWQ en GPUs AMD:** el repositorio sirve como referencia práctica para reproducir experimentos de cuantización sobre arquitecturas Muse-Glimmer.
- **Despliegue en entornos con acceso restringido a modelos:** al ser un repositorio gated, encaja en organizaciones que requieren aceptación formal de condiciones de uso antes de descargar los pesos.
- **Generación de texto en pipelines de evaluación comparativa de cuantizaciones:** permite contrastar el comportamiento del modelo en AWQ+MXFP4 frente a otras cuantizaciones del mismo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay datos de MMLU, HumanEval, GSM8K, MMMU, ni de latencia ni throughput.

## Requisitos de hardware

- **VRAM estimada:** no disponible de forma oficial; el tamaño del repositorio es de 22,6 GB en pesos safetensors, lo que sugiere un requisito de VRAM en torno a ese orden de magnitud más el sobrecoste de activaciones y KV-cache, pero esta estimación debe validarse empíricamente.
- **GPUs objetivo declaradas:** AMD ROCm, arquitectura RDNA4; la etiqueta incluye amd, rocm y rdna4 como plataformas compatibles.
- **¿Cabe en GPU consumer?** No hay confirmación oficial. RDNA4 incluye modelos de gama consumer (Radeon RX 9000), pero el repositorio no especifica modelos concretos ni cantidades de VRAM mínimas.
- **Opciones de despliegue:** vLLM (con soporte ROCm) y kutup-inference son las referencias del autor. La compatibilidad con llama.cpp, Ollama o TGI no está documentada para este formato MXFP4/AWQ.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con alternativas cuantizadas de la misma categoría. La información disponible no incluye benchmarks ni especificaciones detalladas de contexto o idiomas del modelo base, por lo que una comparativa cuantitativa sería inventada. Alternativas formales al mismo modelo base son las variantes no cuantizadas (meta-models/Muse-Glimmer-1.5-30B y nokeepai/Muse-Glimmer-1.5-30B-Unbound), pero no se dispone de fichas comparables con datos de rendimiento para una tabla numérica.

## Limitaciones y advertencias

- **Acceso restringido:** el repositorio está gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos. Automatizar la descarga exige token y consentimiento previo.
- **Ausencia total de benchmarks y de ficha técnica:** no hay documentación publicada sobre contexto, idiomas, parámetros activos, formato de prompt, ni resultados de evaluación. No es posible recomendarlo para producción sin validación propia.
- **Sesgos desconocidos:** al no haber datos de entrenamiento ni de alineación, no se pueden caracterizar sesgos sociales, culturales o de seguridad.
- **Riesgo de alucinación no medido:** no hay evaluación de fidelidad factual.
- **Modo uncensored:** la variante Unbound puede generar contenido sensible sin filtros. Si se integra en un producto de cara al público, es responsabilidad del operador aplicar las salvaguardas que el modelo no incluye.
- **Licencia Apache-2.0:** permite uso comercial con las obligaciones típicas de atribución y aviso de cambios. No obstante, la licencia del modelo base meta-models/Muse-Glimmer-1.5-30B debe verificarse en su propia página, ya que este repositorio declara apache-2.0 pero la condición de uso restringido puede imponer términos adicionales.
- **Compatibilidad de cuantización MXFP4:** MXFP4 está diseñado para silicio con soporte nativo de FP4 (AMD MI300/MI325/Strix/RDNA4). En plataformas sin ese soporte la carga puede fallar o degradar el rendimiento.
- **Idioma del repositorio:** los metadatos no declaran idiomas soportados. No es seguro asumir español entre ellos.
- **Fecha de datos en la ficha:** creado el 25 de diciembre de 2026 y actualizado el 30 de diciembre de 2026; cualquier afirmación sobre el modelo base debe verificarse contra esas fichas originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kutup-project/Muse-Glimmer-1.5-30B-Unbound-Quark-AWQ-MXFP4
- Modelo base (variante Unbound): https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Quark (AMD): no disponible en la información proporcionada
- Documentación de vLLM con ROCm: no disponible en la información proporcionada
- Papers, blogs, demos: no disponibles en la información proporcionada
