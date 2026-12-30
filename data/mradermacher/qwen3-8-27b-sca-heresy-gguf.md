# mradermacher/Qwen3.8-27B-SCA-heresy-GGUF

## Resumen

`mradermacher/Qwen3.8-27B-SCA-heresy-GGUF` es un repositorio de cuantizaciones estáticas en formato GGUF del modelo base `heresy-org/Qwen3.8-27B-SCA-heresy`, publicado por mradermacher el 30 de diciembre de 2026. Se trata de una conversión a GGUF (convert_type: hf) con `quantize_version: 2` y tensores cuantizados, pensada para ejecutar el modelo en motores compatibles con llama.cpp y sus derivados, sin necesidad de disponer del checkpoint original en precisión completa.

El modelo de origen tiene 27.320.697.856 parámetros según los metadatos del Hub y el repositorio de cuantizaciones ocupa 138,3 GB, lo que indica que incluye múltiples variantes de cuantización (de Q2_K a F16) en un mismo paquete. El nombre sugiere una variante de la familia Qwen 3.x con mecanismo de atención "SCA" (no documentado en la información disponible) y una etiqueta "heresy" que normalmente indica ajuste fino sin restricciones de seguridad.

La relevancia de este repositorio es práctica: facilita el despliegue local y en servidores de este modelo de 27B con opciones de cuantización que permiten ajustar el equilibrio entre tamaño en disco, consumo de VRAM y calidad de salida. No hay información publicada sobre licencia, idiomas, datos de entrenamiento ni benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (familia Qwen 3.x, inferida del nombre; sin detalle en la información) |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantización estática, quantize_version 2, convert_type hf) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base en la información proporcionada. El identificador `Qwen3.8-27B-SCA-heresy` sugiere que deriva de la familia Qwen 3.x con 27B de parámetros y alguna modificación denominada "SCA", pero la model card del repositorio de cuantizaciones no describe el mecanismo. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, el proceso de alineamiento (RLHF, DPO u otro) ni innovaciones técnicas concretas.

El repositorio de mradermacher solo documenta el proceso de cuantización: conversión desde el checkpoint Hugging Face original (`convert_type: hf`), versión de cuantizador 2 (`quantize_version: 2`) y cuantización de tensores de salida (`output_tensor_quantised: 1`). Se ofrecen cuantizaciones estáticas en el rango de Q2_K a F16, lo que permite elegir el compromiso entre huella de memoria y fidelidad numérica.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints tipo API (etiqueta `endpoints_compatible`).
- No se documentan capacidades específicas de razonamiento, código, matemáticas, visión, audio o agentes en la información disponible.
- Soporte de tool calling y function calling: no disponible.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento con etiquetas think: no documentado en la información disponible.

## Casos de uso

- Despliegue local en estación de trabajo: usar la cuantización Q4_K_M o Q5_K_M con llama.cpp u Ollama para ejecutar un modelo de 27B en una GPU consumer con 24 GB de VRAM, ajustando el offload de capas a CPU si es necesario.
- Servicio de chat en servidor con vLLM o TGI: cargar el GGUF en un entorno de inferencia兼容 con GGUF (por ejemplo, llama.cpp server o vLLM con soporte GGUF) para atender conversaciones multi-turno mediante la etiqueta conversational.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 12 variantes (Q2_K a F16), lo que permite medir la degradación de calidad frente al tamaño en disco para decidir la variante óptima en producción.
- Integración en pipelines con endpoints compatibles: la etiqueta `endpoints_compatible` facilita exponer el modelo detrás de una API HTTP para aplicaciones internas de generación de texto.
- Prototipado de asistentes conversacionales sin infraestructura cloud: al estar en GGUF, se puede distribuir en equipos sin acceso a GPUs de datacenter y ejecutar en CPU con cuantizaciones Q3_K_M o Q4_K_S.
- Pruebas de seguridad y análisis de alineamiento: al tratarse de una variante "heresy" del modelo original, puede emplearse en entornos controlados para evaluar comportamientos sin las restricciones de seguridad de la versión estándar, siempre que la licencia lo permita (no confirmado).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño aproximado en disco del repo completo: 138,3 GB (incluye todas las variantes de cuantización). La variante individual a cargar depende del quant elegido.
- VRAM estimada para inferencia (orientativa según parámetros y cuantización): F16 en torno a 55 GB; Q8_0 en torno a 29 GB; Q6_K en torno a 22 GB; Q5_K_M en torno a 19 GB; Q4_K_M en torno a 16-17 GB; Q3_K_M en torno a 13 GB; Q2_K en torno a 9-10 GB.
- GPU recomendadas: A100 40/80 GB o H100 para F16 y Q8_0; RTX 4090 (24 GB) o A6000 para Q4_K_M, Q5_K_M y Q6_K.
- GPU consumer: sí cabe en RTX 4090 (24 GB) con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB (4080, 4070 Ti Super) es necesario Q3_K_M o Q4_K_S con offload parcial a CPU.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio, jan, y servidores compatibles con GGUF; vLLM y TGI requieren verificar soporte GGUF de la versión concreta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mradermacher/Qwen3.8-27B-SCA-heresy-GGUF | 27.320.697.856 | no disponible | no disponible | GGUF en Hugging Face |
| heresy-org/Qwen3.8-27B-SCA-heresy (original) | 27.320.697.856 | no disponible | no disponible | Hugging Face (checkpoint completo) |
| Otros Qwen 27B GGUF de mradermacher | 27B aprox. | no disponible | no disponible | GGUF en Hugging Face |

No se dispone de datos de rendimiento ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- La etiqueta "heresy" sugiere que el modelo base ha sido ajustado para eliminar o relajar restricciones de seguridad; el contenido generado puede ser inapropiado en entornos de producción sin filtros adicionales.
- No hay información sobre la licencia del modelo base ni del repositorio GGUF, por lo que no se puede confirmar el uso comercial.
- No se documentan idiomas soportados ni longitud de contexto; el nombre "Qwen3.8" sugiere la familia Qwen 3.x, pero no se confirma en la información.
- El repositorio ocupa 138,3 GB porque contiene múltiples cuantizaciones; hay que descargar solo el archivo correspondiente a la variante deseada.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Las cuantizaciones muy bajas (Q2_K, IQ4_XS) pueden degradar la calidad de el razonamiento y el seguimiento de instrucciones; no hay benchmarks que lo confirmen.
- Sesgos: no documentados en la información disponible.

## Enlaces

- Hugging Face (cuantizaciones GGUF): https://huggingface.co/mradermacher/Qwen3.8-27B-SCA-heresy-GGUF
- Modelo base: https://huggingface.co/heresy-org/Qwen3.8-27B-SCA-heresy
