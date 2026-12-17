# mradermacher/Carl-Quark-1.1-4B-i1-GGUF

## Resumen

Carl-Quark-1.1-4B-i1-GGUF es una colección de cuantizaciones en formato GGUF del modelo Carl-Quark-1.1-4B, generada por el usuario mradermacher mediante el pipeline de cuantización i1 (basado en quants con matriz de importancia ponderada, weighted/imatrix). El modelo base, publicado por ergodic-corp, tiene aproximadamente 4.000 millones de parámetros nominales, aunque los metadatos del Hub registran 1.772.280 parámetros de pesos completos, dato que no concuerda con la nomenclatura 4B y que conviene verificar antes de su uso.

El repositorio es relevante para desarrolladores que necesitan ejecutar el modelo en local con llama.cpp, Ollama u otros runtimes compatibles con GGUF, ya que ofrece un abanico amplio de niveles de cuantización (desde IQ1_S hasta Q6_K) que permiten ajustar el equilibrio entre calidad y consumo de memoria. La información disponible sobre el modelo base es muy limitada: no se especifican arquitectura, contexto, licencia, idiomas ni datos de entrenamiento en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4B nominales (metadatos Hub: 1.772.280 pesos completos; discrepancia no aclarada) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, Q4_1, IQ3_XS, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas de safetensors/HF del modelo base) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base Carl-Quark-1.1-4B en la documentación disponible. La model card del repositorio GGUF únicamente indica que se trata de cuantizaciones ponderadas con imatrix (weighted/imatrix quants) del modelo ergodic-corp/Carl-Quark-1.1-4B, generadas con quantize_version 2 y convert_type hf.

No hay datos sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas del modelo original. Tampoco se documenta si el modelo emplea atención estándar, atención lineal, arquitectura híbrida o decodificación especulativa.

## Capacidades

- Generación de texto: capacidad esperable en un modelo de lenguaje de 4B, aunque no hay documentación que la detalle.
- Razonamiento, código y matemáticas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Inferencia local en equipos de desarrollo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar un modelo de ~4B en portátiles con 8-16 GB de RAM mediante llama.cpp u Ollama, útil para prototipado sin conexión.
- Experimentación con cuantizaciones de baja precisión: la disponibilidad de variantes IQ1_S, IQ2_XXS e IQ3_XXS permite estudiar la degradación de calidad frente al ahorro de memoria en entornos muy restringidos.
- Integración en aplicaciones de escritorio: al ser GGUF, puede embeberse en herramientas tipo LM Studio, Jan o GPT4All para asistentes locales sin dependencia de la nube.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 24 niveles distintos del mismo modelo, lo que facilita benchmarks internos de perplejidad y calidad por tamaño de fichero.
- Pipelines de generación de texto en CPU: los formatos Q4_0 y Q4_1 son compatibles con kernels optimizados para CPU en llama.cpp, adecuados para servidores sin GPU.
- Filtrado y clasificación de texto por lotes: un modelo de 4B cuantizado a Q5_K_M o Q6_K puede ejecutarse en una única GPU consumer para tareas de etiquetado o resumen a baja escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~1,5 GB (IQ1_S) y ~4,5 GB (Q6_K) para el modelo de ~4B, según el nivel de cuantización; los cálculos exactos dependen de la arquitectura real, no disponible.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para cuantizaciones Q4_K_M o superiores; RTX 3060, RTX 4060, RTX 4070 o superiores son suficientes. Para Q6_K se recomienda al menos 8 GB.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más, usando Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, GPT4All y cualquier runtime con soporte GGUF. No se recomienda vLLM ni TGI para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Carl-Quark-1.1-4B-i1-GGUF | 4B nominales | no disponible | no disponible | GGUF | Cuantizaciones i1/imatrix de un modelo base de ergodic-corp |
| Qwen2.5-3B-Instruct (GGUF) | 3B | 32K | Apache 2.0 | GGUF | Alternativa consolidada de tamaño similar con documentación completa |
| Llama 3.2 3B Instruct (GGUF) | 3B | 128K | Llama 3.2 Community | GGUF | Ampliamente soportado en llama.cpp y Ollama |
| Phi-3.5-mini (GGUF) | 3.8B | 128K | MIT | GGUF | Buen rendimiento en razonamiento y código |

La comparativa es aproximada: no hay datos públicos de rendimiento de Carl-Quark-1.1-4B que permitan contrastarlo con estas alternativas.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; es imprescindible consultar el repositorio del modelo base (ergodic-corp/Carl-Quark-1.1-4B) antes de desplegarlo en producción.
- Discrepancia en el recuento de parámetros: los metadatos del Hub indican 1.772.280 parámetros de pesos completos frente a la denominación 4B, lo que sugiere un posible error de metadatos o una arquitectura poco convencional; conviene verificar el modelo base.
- Sin documentación de arquitectura, contexto ni idiomas: no es posible planificar integraciones que dependan de ventana de contexto o cobertura lingüística.
- Riesgo de alucinación: no evaluado; al no haber benchmarks publicados, se desconoce su fiabilidad factual.
- Cuantizaciones de muy baja precisión (IQ1_S, IQ2_XXS): pueden degradar notablemente la calidad; se recomienda usar Q4_K_M o superior para tareas sensibles.
- Sesgos conocidos: no disponibles.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Carl-Quark-1.1-4B-i1-GGUF
- Modelo base: https://huggingface.co/ergodic-corp/Carl-Quark-1.1-4B
