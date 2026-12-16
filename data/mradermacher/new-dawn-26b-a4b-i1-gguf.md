# mradermacher/New-Dawn-26B-A4B-i1-GGUF

## Resumen

New-Dawn-26B-A4B-i1-GGUF es una colección de cuantizaciones en formato GGUF del modelo New-Dawn-26B-A4B, generadas por mradermacher mediante cuantización con matriz de importancia (imatrix). El modelo original, alojado en el repositorio Sorihon/New-Dawn-26B-A4B, es un modelo de tipo mezcla de expertos (MoE) con aproximadamente 26.000 millones de parámetros totales y unos 4.000 millones de parámetros activos, según indica la nomenclatura A4B del nombre. El origen del modelo base apunta a una fusión (merge) realizada con mergekit, según las etiquetas del repositorio.

La relevancia de este repositorio radica en que ofrece versiones cuantizadas de baja precisión (desde IQ1_S hasta Q6_K) que permiten ejecutar un modelo MoE de 26B en hardware de consumo, aprovechando que solo se activan unos 4B de parámetros por token. El repositorio incluye 25 variantes GGUF con tamaños que van de 8,6 GB a 23,3 GB, además del fichero imatrix para generar cuantizaciones propias.

La model card indica que se trata de un modelo de visión, con ficheros mmproj disponibles en el repositorio estático hermano, y que el idioma declarado es inglés. No se proporciona información sobre licencia, longitud de contexto ni datos de entrenamiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), según nomenclatura A4B; detalles de arquitectura del modelo base no disponibles |
| Parametros totales | 25.971.339.550 (aproximadamente 26B) |
| Parametros activos | Aproximadamente 4B (según nomenclatura A4B; no confirmado en documentación) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (formato i1 con imatrix) |
| Idiomas soportados | Inglés (según la model card del modelo base) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base New-Dawn-26B-A4B es, según las etiquetas del repositorio, resultado de una fusión (merge) realizada con mergekit. La nomenclatura A4B sugiere una arquitectura de mezcla de expertos con aproximadamente 26B de parámetros totales y unos 4B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

Las cuantizaciones de este repositorio se generaron con cuantización de tipo i1 (imatrix), que emplea una matriz de importancia calculada sobre un corpus de calibración para mejorar la calidad de las cuantizaciones de baja precisión. El repositorio incluye el fichero imatrix (0,2 GB) para que los usuarios puedan generar sus propias cuantizaciones. La model card indica que se trata de un modelo de visión, con ficheros mmproj disponibles en el repositorio estático hermano (New-Dawn-26B-A4B-GGUF).

## Capacidades

- Generación de texto conversacional (etiqueta conversational en el repositorio).
- Capacidades de visión, según la model card (ficheros mmproj en el repositorio estático).
- Soporte de inferencia en inglés, según el idioma declarado.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Ejecución mediante llama.cpp y derivados (Ollama, etc.) al estar en formato GGUF.
- No se dispone de información sobre tool calling, function calling, razonamiento multi-paso, modo thinking u otras capacidades específicas.

## Casos de uso

- Ejecución local en GPU de consumo: las cuantizaciones Q4_K_M (17,3 GB) o IQ4_XS (14,4 GB) permiten ejecutar un modelo MoE de 26B con 4B activos en tarjetas de 16-24 GB de VRAM, aprovechando el bajo coste computacional por token del MoE.
- Asistentes conversacionales en inglés: el modelo está etiquetado como conversacional y puede usarse para chatbots multi-turno en inglés, aunque no se dispone de datos sobre longitud de contexto.
- Procesamiento de imágenes con descripción textual: al ser un modelo de visión (con mmproj disponible en el repositorio estático), puede emplearse para tareas de imagen a texto, como descripción de imágenes o extracción de información visual.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ2/IQ3 (9,6-14,2 GB) permiten ejecutar el modelo en equipos con 12-16 GB de VRAM o incluso en CPU con llama.cpp, a costa de menor calidad.
- Experimentación con modelos fusionados: al ser un merge de mergekit, es útil para investigadores que quieran evaluar el comportamiento de modelos fusionados en tareas concretas.
- Generación de cuantizaciones propias: el fichero imatrix incluido permite a desarrolladores generar cuantizaciones personalizadas con llama.cpp para ajustar el equilibrio calidad/tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de cuantización, más overhead de contexto):
  - IQ1_S (8,6 GB): aproximadamente 9-10 GB de VRAM.
  - IQ2_M (10,8 GB): aproximadamente 11-12 GB de VRAM.
  - IQ3_M (12,8 GB): aproximadamente 13-14 GB de VRAM.
  - IQ4_XS (14,4 GB): aproximadamente 15-16 GB de VRAM.
  - Q4_K_M (17,3 GB): aproximadamente 18-19 GB de VRAM.
  - Q6_K (23,3 GB): aproximadamente 24-25 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; RTX 3090 (24 GB) similar; RTX 4080 (16 GB) para IQ4_XS o Q4_K_S; GPUs de 12 GB para IQ2/IQ3; A100/H100 para cuantizaciones altas o mayor contexto.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 12-16 GB con cuantizaciones IQ2/IQ3/IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente sobre modelos comparables en la documentación proporcionada. Como referencia estructural, un modelo MoE de 26B con 4B activos se sitúa en la categoría de modelos como Mixtral 8x7B (47B totales, 13B activos) o Qwen MoE de tamaño similar, pero no hay datos de rendimiento para comparar.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| New-Dawn-26B-A4B-i1-GGUF | ~26B | ~4B (según nomenclatura) | No disponible | No disponible | GGUF en HF |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es necesario consultar el repositorio del modelo base (Sorihon/New-Dawn-26B-A4B).
- Modelo fusionado (merge): los merges de mergekit pueden presentar comportamientos impredecibles y sesgos heredados de los modelos originales; no se documenta la composición del merge.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; como todo modelo generativo, puede producir información incorrecta.
- Idioma: solo se declara inglés; el rendimiento en castellano no está documentado.
- Longitud de contexto no disponible: no se puede garantizar el manejo de contextos largos.
- Cuantizaciones de baja precisión: las variantes IQ1/IQ2 (8,6-10,8 GB) tienen calidad reducida según las notas del propio autor ("for the desperate", "very low quality"); se recomienda Q4_K_M o superior para uso en producción.
- Modelo de visión: los ficheros mmproj no están en este repositorio sino en el estático hermano; es necesario descargarlos por separado para usar las capacidades visuales.
- Sin datos de benchmarks: no hay evidencia publicada de rendimiento en tareas estándar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/New-Dawn-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/New-Dawn-26B-A4B
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/New-Dawn-26B-A4B-GGUF
- Página de descripción del modelo: https://hf.tst.eu/model#New-Dawn-26B-A4B-i1-GGUF
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
