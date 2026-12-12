# mradermacher/Chinese-Novel-Humanizer-12B-i1-GGUF

## Resumen

Chinese-Novel-Humanizer-12B-i1-GGUF es una cuantización en formato GGUF del modelo STIAMO/Chinese-Novel-Humanizer-12B, publicada por el usuario mradermacher. Se trata de una conversión de pesos a formato GGUF con cuantizaciones ponderadas mediante imatrix, pensada para ejecutar el modelo en entornos de inferencia local como llama.cpp u Ollama. El modelo base, según su nombre, está orientado a la tarea de "humanizar" novelas chinas, es decir, reescribir o suavizar texto narrativo para que resulte más natural, presumiblemente traducciones automáticas o texto generado por IA.

El repositorio contiene 11.907.350.576 parámetros (aproximadamente 11,9 mil millones), lo que sitúa al modelo en la categoría de modelos densos de tamaño medio. El tamaño del repositorio es de 134,8 GB, coherente con la presencia de múltiples variantes de cuantización (desde IQ1_S hasta Q6_K, incluyendo Q4_0, Q4_1, Q5_K_M, entre otras). No se dispone de información sobre arquitectura concreta, datos de entrenamiento ni licencia del modelo base en la información proporcionada.

La relevancia de esta ficha es limitada: el repositorio no registra descargas y cuenta con un único "like", y la model card del cuantizador se limita a listar las variantes de cuantización generadas. No obstante, para desarrolladores interesados en modelos especializados en procesamiento de narrativa china, esta conversión GGUF facilita el despliegue local sin necesidad de GPU de gran capacidad, al ofrecer variantes de baja precisión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 11.907.350.576 (~11,9 B) |
| Parámetros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas de safetensors del modelo base) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base en la documentación proporcionada. El nombre del modelo (Chinese-Novel-Humanizer-12B) sugiere un transformer denso de aproximadamente 12 mil millones de parámetros, pero no se confirma el tipo de atención, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

Lo que sí se documenta es el proceso de cuantización: mradermacher ha generado cuantizaciones ponderadas mediante imatrix (importance matrix) a partir del modelo original en formato Hugging Face, con conversión de tipo "hf" y versión de cuantización 2. La lista de variantes incluye tanto cuantizaciones K-quant clásicas como i-quant (IQ) de baja precisión, lo que permite ajustar el equilibrio entre tamaño y calidad según el hardware disponible. No se indica el número de tokens de entrenamiento ni la composición del corpus.

## Capacidades

- Generación y reescritura de texto narrativo, presumiblemente orientada a la "humanización" de novelas chinas (suavizado de estilo, naturalidad de diálogos y fluidez).
- Procesamiento de texto en chino, a tenor del nombre del modelo base; el soporte de otros idiomas no está confirmado.
- Ejecución local mediante llama.cpp y derivados, gracias al formato GGUF.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponible.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Reescritura de traducciones automáticas de novelas chinas: el modelo puede emplearse para pulir texto traducido del chino al español o al inglés, mejorando la naturalidad de diálogos y descripciones; su tamaño de ~12 B permite ejecución en estaciones de trabajo con GPU de gama alta.
- Post-procesado de texto generado por IA en proyectos de ficción: útil en pipelines editoriales donde se genera borrador automático y se necesita un paso de "humanización" estilística antes de la revisión humana.
- Despliegue local en entornos con requisitos de privacidad: al tratarse de un GGUF, puede ejecutarse en máquinas sin conexión, adecuado para editoriales que no quieren enviar manuscritos a APIs externas.
- Prototipado rápido con Ollama o llama.cpp: las variantes Q4_K_M e IQ4_XS permiten probar el modelo en una RTX 4090 o incluso en CPU con suficiente RAM, sin infraestructura dedicada.
- Investigación sobre estilo narrativo: permite experimentar con prompts de reescritura y evaluar la calidad estilística en corpus de novela china.
- Generación de variantes de bajo consumo: las cuantizaciones IQ2/IQ1 permiten desplegar el modelo en hardware muy limitado para tareas de prueba o generación no crítica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según cuantización, para ~11,9 B parámetros):
  - Q6_K: ~9,5-10 GB.
  - Q5_K_M: ~8,5 GB.
  - Q4_K_M: ~7-7,5 GB.
  - IQ4_XS: ~6,5 GB.
  - Q3_K_M: ~5,5-6 GB.
  - IQ2_M: ~4-4,5 GB.
  - IQ1_S: ~3-3,5 GB.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones altas con contexto largo; RTX 3090/4080 (16-24 GB) para Q4/Q5; GPUs de 8-12 GB para Q3/Q4 con contexto moderado.
- Cabe en GPU de consumo: sí, desde una RTX 3060 de 12 GB (Q4_K_M) hasta tarjetas de 8 GB con cuantizaciones IQ3/IQ2.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. No se recomienda vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (especializados en humanización de narrativa china) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La licencia del modelo base no está especificada, lo que impide confirmar si se permite uso comercial; es imprescindible consultar el repositorio original STIAMO/Chinese-Novel-Humanizer-12B antes de desplegarlo en producción.
- No se documentan los idiomas soportados; aunque el nombre sugiere chino, el comportamiento en otros idiomas es incierto.
- No hay información sobre sesgos, alucinación o calidad de alineación del modelo base.
- Las cuantizaciones de muy baja precisión (IQ1, IQ2) pueden degradar notablemente la calidad del texto generado; se recomienda validar con Q4_K_M o superior para uso real.
- El repositorio tiene cero descargas y un único "like", lo que indica ausencia de validación comunitaria.
- El tamaño del repositorio (134,8 GB) implica que solo debe descargarse la variante concreta necesaria, no el repositorio completo.
- No se garantiza compatibilidad con tool calling ni con flujos de agentes, al no estar documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Chinese-Novel-Humanizer-12B-i1-GGUF
- Modelo base: https://huggingface.co/STIAMO/Chinese-Novel-Humanizer-12B
- Perfil del cuantizador en GitHub: https://github.com/mradermacher
- Repositorio de peticiones de modelos: https://huggingface.co/mradermacher/model_requests
