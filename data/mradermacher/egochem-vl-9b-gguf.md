# mradermacher/EgoChem-VL-9B-GGUF

## Resumen

EgoChem-VL-9B-GGUF es una colección de cuantizaciones estáticas en formato GGUF del modelo EgoChem-VL-9B, publicado por el usuario mradermacher a partir del repositorio original de ankilok. El nombre sugiere un modelo multimodal (VL, vision-language) orientado al dominio de la química (Chem), aunque la model card disponible no aporta documentación sobre arquitectura, entrenamiento ni capacidades.

El repositorio de cuantizaciones se creó el 3 de diciembre de 2026 y contiene 13 variantes de cuantización (desde Q2_K hasta F16, incluyendo IQ4_XS), lo que facilita su despliegue en hardware con recursos limitados mediante llama.cpp y herramientas compatibles. El tamaño total del repositorio es de 1,5 GB.

La información pública es muy escasa: no se declara licencia, idiomas, pipeline ni resultados de benchmarks, y el número de parámetros reportado en los safetensors del repo (456.010.480) no coincide con el "9B" del nombre del modelo, lo que impide confirmar el tamaño real. Esta ficha se limita a documentar lo verificable y marca como no disponible todo aquello que la información proporcionada no cubre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere vision-language) |
| Parametros totales | no disponible (el nombre indica 9B; el repo de cuantizaciones reporta 456.010.480 en safetensors, dato no concluyente) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en formato Hugging Face según el campo convert_type: hf |
| Tamano del repo | 1,5 GB |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base EgoChem-VL-9B. El prefijo "VL" en el nombre y el sufijo "Chem" apuntan a un modelo vision-language especializado en química, pero la model card del repositorio de cuantizaciones no incluye detalles sobre tipo de transformer, mecanismos de atención, número de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La model card únicamente documenta metadatos del proceso de cuantización (quantize_version: 2, output_tensor_quantised: 1, convert_type: hf) y la lista de cuantizaciones generadas. No se indica si se omitió el proyector multimodal (skip_mmproj) ni el tipo de vocabulario (vocab_type vacío), por lo que no se puede confirmar que las cuantizaciones conserven las capacidades de visión del modelo original.

## Capacidades

- No se han documentado capacidades específicas en la información disponible.
- Por el nombre del modelo, se infiere un posible enfoque multimodal (visión-lenguaje) aplicado a química, pero no hay confirmación en la model card.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think), visión o audio: no disponible.

## Casos de uso

- Evaluación de modelos químicos multimodales: desplegar las cuantizaciones GGUF en llama.cpp para probar si el modelo conserva capacidad de interpretar imágenes de estructuras o gráficos químicos, dado que el nombre sugiere ese dominio; requiere validación empírica previa.
- Prototipado en hardware de consumo: usar las variantes Q4_K_M o Q5_K_M (las más equilibradas en calidad/tamaño) para experimentar en portátiles o GPUs de gama media antes de comprometerse con el modelo completo.
- Despliegue en entornos sin GPU: emplear Q2_K o Q3_K_S en CPU para pruebas de concepto o pipelines de bajo volumen donde la latencia no sea crítica.
- Integración en herramientas de escritorio: cargar el GGUF en interfaces compatibles (llama.cpp, Ollama si admite el formato) para asistentes locales de consulta documental química, siempre que se verifique primero la calidad del modelo base.
- Investigación sobre cuantización: comparar el rendimiento de las 13 variantes (de F16 a Q2_K) para medir la degradación de un modelo multimodal especializado bajo compresión, un caso de estudio útil para quienes trabajan en eficiencia de inferencia.
- Base para fine-tuning ligero: partir de la versión F16 como referencia para adaptaciones posteriores, aunque la falta de licencia clara obliga a confirmar los términos con el autor original antes de cualquier uso derivado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión, ya que el tamaño real del modelo no está confirmado. El repo completo ocupa 1,5 GB, lo que sugiere que las cuantizaciones individuales son manejables en GPUs de consumo, pero este dato es del conjunto de ficheros, no de una sola variante.
- GPU recomendadas: no disponible. Si el modelo es realmente de 9B, una RTX 4090 (24 GB) podría alojar variantes Q5_K_M o Q6_K con holgura; una RTX 3060 (12 GB) bastaría para Q4_K_M.
- ¿Cabe en GPU de consumo? Probablemente sí en las cuantizaciones bajas (Q2_K a Q4_K_S), pero no se puede confirmar sin conocer el tamaño exacto de cada fichero.
- Opciones de despliegue: llama.cpp y cualquier frontend compatible con GGUF (LM Studio, llama-cpp-python, Ollama si el formato es aceptado). vLLM y TGI no soportan GGUF de forma nativa para todos los modelos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (vision-language químico) ni datos de rendimiento que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; es imprescindible contactar con el autor original (ankilok) antes de cualquier despliegue en producción.
- Idiomas no especificados: se desconoce si el modelo soporta castellano u otros idiomas distintos del inglés.
- Riesgo de alucinación: inherente a los modelos generativos; en un dominio especializado como la química, cualquier salida debe validarse con fuentes primarias.
- Posible pérdida de capacidades multimodales: la model card no confirma si el proyector de visión (mmproj) se incluyó en las cuantizaciones; si se omitió, las variantes GGUF podrían ser solo de texto.
- Discrepancia en el recuento de parámetros: el dato de safetensors (456M) contradice el "9B" del nombre, lo que genera incertidumbre sobre el tamaño real y, por tanto, sobre los requisitos de hardware.
- Sin benchmarks ni validación de la comunidad: cero descargas y cero likes en el momento de la consulta; no hay evidencia de terceros sobre su calidad.
- Fecha de creación futura (2026-12-03): conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/EgoChem-VL-9B-GGUF
- Modelo base original: https://huggingface.co/ankilok/EgoChem-VL-9B
