# Mananite/Inkling-2-Mini-Caveling-Abliterated-Q4-GGUF

## Resumen

Inkling-2-Mini-Caveling-Abliterated Q4 (IQ4_XS) es una recuantización a 4 bits del modelo multimodal Caveling-2-Mini, un modelo de imagen-texto-a-texto de aproximadamente 26.000 millones de parámetros. El trabajo lo publica el usuario Mananite, que parte de una cuantización IQ3_S ya "abliterada" (con las capas de atención modificadas para eliminar el comportamiento de rechazo) publicada por jimbothigpen, y la recomprime a IQ4_XS porque el repositorio original no ofrecía una versión Q4. El modelo base es caveman-so/caveling-2-mini.

La relevancia de esta ficha es acotada: se trata de una publicación de cuantización, no de un modelo nuevo. No se realiza ninguna nueva ablación; el autor verifica por comparación byte a byte contra el modelo limpio que solo difieren los 20 tensores declarados (blk.4 a blk.23 de attn_output.weight), con un cambio relativo de peso del 5,6 al 7,0 por ciento por capa. El resultado es un GGUF de 13,39 GiB pensado para inferencia local con llama.cpp.

La información técnica disponible sobre arquitectura, entrenamiento y capacidades del modelo subyacente es muy limitada: la model card solo describe el proceso de cuantización y ablación, no las características del modelo base. Por tanto, varias secciones de esta ficha se marcan explícitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal imagen-texto-a-texto; detalles no publicados en la informacion disponible) |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (4,25 bits por peso); origen IQ3_S con atencion en Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero Inkling-2-Mini-Caveling-Abliterated-Q4-IQ4_XS.gguf, 14.378.486.560 bytes, 13,39 GiB) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Caveling-2-Mini (tipo de transformer, mecanismo de atención, composición del dataset de entrenamiento, número de tokens, uso de RLHF o DPO). La model card de esta publicación se centra exclusivamente en el proceso de cuantización y en la verificación de la ablación heredada del modelo upstream.

El detalle técnico relevante que sí está documentado es la ablación: se aplicó una ortogonalización de rango 1 sobre los tensores `blk.4..23.attn_output.weight`, con un cambio relativo de peso de entre el 5,6 y el 7,0 por ciento por capa. El autor de esta cuantización verificó mediante diff de bytes contra el modelo limpio que exactamente esos 20 tensores declarados difieren, sin discrepancias inesperadas. La cuantización IQ4_XS se generó a partir del fichero IQ3_S-attnQ8_0 (sha256 c6c7507a...), y el resultado tiene sha256 c7e65d04... No se ha realizado ninguna ablación nueva en este paso.

## Capacidades

- Generación de texto conversacional (etiqueta "conversational" en el repositorio).
- Entrada de imagen y texto (pipeline image-text-to-text), aunque no se detallan las capacidades de visión concretas.
- Modelo "abliterated": se ha eliminado quirúrgicamente el comportamiento de rechazo mediante modificación de pesos, lo que cambia el perfil de respuestas ante peticiones que el modelo original rechazaría.
- Soporte multilingüe limitado al inglés según la model card.
- Tool calling, function calling, razonamiento multi-paso, modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en inglés con llama.cpp: el formato GGUF IQ4_XS y sus 13,39 GiB permiten ejecutar el modelo en estaciones de trabajo con GPU de consumo alta o en configuraciones con offloading parcial a CPU, usando llama.cpp b12969 o superior.
- Experimentación con modelos "abliterated": útil para investigadores que estudian el efecto de la ortogonalización de rango 1 en las capas de atención sobre el comportamiento de rechazo, comparando este GGUF con su hermano limpio.
- Prototipado de aplicaciones imagen-texto en local: al ser un pipeline image-text-to-text, sirve para probar flujos que combinan una imagen con una instrucción de texto sin depender de APIs externas.
- Evaluación de cuantizaciones: como recuantización verificada por diff de bytes, es un caso de referencia para medir la degradación de calidad entre IQ3_S e IQ4_XS en el mismo modelo.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su integración en productos y pipelines internos, sujeto a las advertencias de la sección de limitaciones.
- Reproducibilidad de publicaciones: los hashes sha256 del fichero origen y del resultado permiten verificar la cadena de cuantización en auditorías de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 13,39 GiB; se necesita al menos esa cantidad de memoria (GPU o combinada GPU+RAM) más el overhead de contexto y de la Torre de visión.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, encaja en GPUs con 16-24 GB de VRAM (por ejemplo, RTX 4090 o A5000) con cuantización IQ4_XS, y en A100/H100 con holgura.
- ¿Cabe en GPU de consumo? Sí, previsiblemente en tarjetas de 16 GB o más con contexto moderado; en tarjetas de 12 GB requeriría offloading parcial a CPU. No confirmado por el autor.
- Opciones de despliegue: llama.cpp (requiere soporte nativo de `inkling2_loop`, versión b12969 o superior). Compatibilidad con vLLM, TGI u Ollama: no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Caveling-Abliterated Q4 (IQ4_XS) | 26,07 mil millones | no disponible | IQ4_XS (4,25 bpw) | Apache 2.0 | Objeto de esta ficha; requiere llama.cpp b12969+ |
| Inkling-2-Mini-Caveling-Abliterated-GSQ-RCO-GGUF (upstream) | 26,07 mil millones | no disponible | IQ3_S con atencion Q8_0 | Apache 2.0 (segun repositorio origen) | Fuente de esta recuantizacion; menor precision |
| caveling-2-mini (modelo base) | 26,07 mil millones | no disponible | pesos originales | Apache 2.0 (segun repositorio origen) | Modelo limpio sin ablacion |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La ablación elimina el comportamiento de rechazo del modelo; esto puede producir respuestas ante peticiones sensibles que el modelo original filtraría. Debe evaluarse el riesgo antes de cualquier uso en producción.
- Modelo solo en inglés según la model card; no se debe asumir calidad en castellano u otros idiomas.
- Riesgo de alucinación: no cuantificado en la información disponible; es un riesgo inherente a los modelos generativos de este tamaño.
- La cuantización IQ4_XS introduce pérdida de precisión respecto a los pesos originales; no se han publicado evaluaciones de la degradación resultante.
- Requiere una versión específica de llama.cpp (b12969 o superior) con soporte de `inkling2_loop`; versiones anteriores no cargarán el modelo.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las condiciones del modelo base y del upstream, y asumir la responsabilidad sobre el contenido generado por un modelo abliterated.
- Publicación con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria del fichero más allá de los hashes indicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mananite/Inkling-2-Mini-Caveling-Abliterated-Q4-GGUF
- Modelo upstream (IQ3_S): https://huggingface.co/jimbothigpen/Inkling-2-Mini-Caveling-Abliterated-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/caveman-so/caveling-2-mini
- llama.cpp (requerido, b12969 o superior): https://github.com/ggml-org/llama.cpp
