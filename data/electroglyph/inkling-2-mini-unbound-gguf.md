# electroglyph/Inkling-2-Mini-Unbound-GGUF

## Resumen

Inkling-2-Mini-Unbound-GGUF es una distribución de cuantizaciones GGUF del modelo denso nokeepai/Inkling-2-Mini-Unbound, publicada por el usuario electroglyph. El repositorio no contiene pesos originales, sino conversiones a formatos de llama.cpp generadas a partir de una base BF16 mediante convert_hf_to_gguf.py y cuantizadas con la build b12843 de llama.cpp en CPU. El modelo subyacente tiene 26.070.385.536 parámetros (aproximadamente 26.000 millones), lo que lo sitúa en la franja de modelos densos de tamaño medio-grande.

La relevancia de esta publicación es práctica: ofrece una batería de cuantizaciones (desde IQ1_S hasta Q8_K_XL) que permiten desplegar un modelo de 26.000 millones de parámetros en hardware muy diverso, incluyendo GPUs de consumo, mediante llama.cpp y el formato GGUF. El autor declara que los tipos de cuantización por tensor se han hecho coincidir con los de unsloth/Inkling-2-Mini-GGUF, incluyendo expertos NVFP4 empalmados desde una base donante que preserva NVFP4, y que se ha empleado la misma imatrix (imatrix_unsloth.gguf_file).

No se dispone de información sobre la arquitectura interna, los datos de entrenamiento, los idiomas soportados ni la licencia del modelo base en la información proporcionada. La model card se limita a documentar el proceso de cuantización y la lista de ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo denso segun la model card) |
| Parametros totales | 26.070.385.536 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ3_XXS, IQ4_XS, Q2_K_XL, Q3_K_XL, Q4_K_M, Q4_K_XL, Q8_K_XL |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); base BF16 convertida con convert_hf_to_gguf.py |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura del modelo base. La model card describe el modelo como "dense base" y menciona la presencia de "expertos NVFP4", lo que sugiere componentes de mezcla de expertos en el modelo original, pero no se confirma ni el tipo de transformer, ni el número de capas, ni la dimensión de los embeddings. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

En cuanto al proceso de cuantización, el autor indica que se realizó con llama.cpp upstream (build b12843) en CPU, partiendo de una conversión BF16 del modelo base. Los tipos de cuantización por tensor se replican de unsloth/Inkling-2-Mini-GGUF, incluyendo expertos NVFP4 empalmados desde una base donante que preserva NVFP4, y se utiliza la misma imatrix (imatrix_unsloth.gguf_file). El repositorio ocupa 122,5 GB en total, lo que refleja la suma de todas las variantes publicadas.

## Capacidades

- Generación de texto conversacional: el tag "conversational" del repositorio indica que el modelo está orientado a diálogo.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que puede servirse a través de infraestructuras de inferencia compatibles con endpoints estándar.
- Ejecución en llama.cpp: todas las variantes están en formato GGUF, por lo que funcionan con llama.cpp y sus derivados.
- Cuantizaciones extremas: la disponibilidad de IQ1_S e IQ1_M permite ejecución en hardware con muy poca memoria.
- No se dispone de información sobre soporte de tool calling, function calling, razonamiento multi-paso, capacidades multilingües, visión, audio o modo de pensamiento.

## Casos de uso

- Despliegue en GPU de consumo: las variantes Q4_K_M y Q4_K_XL permiten ejecutar un modelo de 26.000 millones de parámetros en GPUs con 16-24 GB de VRAM, usando llama.cpp con offload parcial o total.
- Prototipado rápido en CPU: las variantes IQ2_XXS e IQ3_XXS reducen el peso a un rango manejable para equipos sin GPU dedicada, permitiendo pruebas de concepto de un modelo de 26B en estaciones de trabajo convencionales.
- Chat conversacional local: el tag "conversational" y el formato GGUF lo hacen adecuado para asistentes de escritorio integrados en herramientas como llama.cpp server u Ollama (si el formato es compatible).
- Evaluación comparativa de cuantizaciones: al ofrecer diez variantes del mismo modelo, el repositorio sirve para medir el impacto de la cuantización en calidad y velocidad sobre una misma arquitectura.
- Integración en pipelines compatibles con endpoints: el tag "endpoints_compatible" permite desplegarlo en servidores de inferencia que acepten modelos GGUF.
- Investigación sobre cuantización: la réplica de tipos por tensor de unsloth y el uso de imatrix compartida permiten estudiar la reproducibilidad de recetas de cuantización entre autores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (26.070 millones de parámetros, aproximada según cuantización):
  - IQ1_S / IQ1_M: en torno a 6-8 GB.
  - IQ2_XXS: en torno a 8-10 GB.
  - IQ3_XXS: en torno a 11-13 GB.
  - IQ4_XS / Q4_K_M / Q4_K_XL: en torno a 14-17 GB.
  - Q8_K_XL: en torno a 27-29 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4 y Q8 con offload parcial; A100 40/80 GB y H100 para Q8 completo y contextos largos; GPUs de 8-12 GB (RTX 3060, RTX 4060 Ti) para variantes IQ1 e IQ2.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con Q4_K_M o Q4_K_XL; en GPUs de 8-12 GB con IQ1/IQ2.
- Opciones de despliegue: llama.cpp (build b12843 o superior, según el autor), llama.cpp server, y cualquier frontend compatible con GGUF. No se confirma compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-GGUF | 26,07 B | no disponible | no disponible | GGUF | Cuantizaciones IQ1 a Q8; imatrix de unsloth |
| nokeepai/Inkling-2-Mini-Unbound | 26,07 B (base) | no disponible | no disponible | safetensors/BF16 | Modelo base del que deriva esta publicación |
| unsloth/Inkling-2-Mini-GGUF | 26,07 B (base) | no disponible | no disponible | GGUF | Receta de cuantización de referencia replicada por este repo |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La licencia no está declarada en la información disponible; no se puede confirmar el uso comercial sin consultar el modelo base nokeepai/Inkling-2-Mini-Unbound.
- No se especifican los idiomas soportados; el rendimiento en castellano es desconocido.
- No se dispone de información sobre sesgos, riesgo de alucinación ni evaluación de seguridad.
- Las cuantizaciones IQ1 e IQ2 implican una pérdida de calidad significativa; no son adecuadas para producción sensible a la precisión.
- El repositorio ocupa 122,5 GB; descargar todas las variantes requiere espacio de almacenamiento considerable.
- La model card no documenta el proceso de entrenamiento ni la arquitectura, lo que dificulta evaluar su idoneidad para tareas específicas.
- El autor indica que la cuantización se hizo en CPU con una build concreta de llama.cpp (b12843); versiones anteriores pueden no cargar los ficheros correctamente.
- Solo 1 like y 8.364 descargas en el momento de la consulta; se trata de una publicación con poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/electroglyph/Inkling-2-Mini-Unbound-GGUF
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Cuantizaciones de referencia: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
