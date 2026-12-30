# mradermacher/Relic-Y2K-20B-Chat-heretic-GGUF

## Resumen

Relic-Y2K-20B-Chat-heretic-GGUF es un repositorio de cuantizaciones estáticas en formato GGUF generado por mradermacher a partir del modelo base `cointeleporting/Relic-Y2K-20B-Chat-heretic`. Se trata, por tanto, de una conversión de pesos y no de un entrenamiento original: el trabajo de mradermacher consiste en producir versiones comprimidas del modelo para su uso en motores de inferencia local como llama.cpp u Ollama.

El nombre indica un modelo de 20.000 millones de parámetros, de tipo chat y con la variante "heretic" del modelo fuente, pero no se dispone de información pública en la ficha sobre arquitectura exacta, longitud de contexto, datos de entrenamiento ni capacidades declaradas. La model card del repositorio se limita a listar las cuantizaciones disponibles y a enlazar el modelo original.

Su relevancia práctica es acotada: sirve para quien quiera ejecutar el modelo base en hardware con memoria limitada mediante cuantización, pero la ausencia de licencia, idiomas y especificaciones detalladas en la información disponible impide evaluarlo con rigor para producción sin consultar directamente el repositorio del modelo fuente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere transformer, sin confirmar) |
| Parámetros totales | 20B (según el nombre del repositorio; no confirmado en la ficha) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas, quantize_version 2) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en la información disponible. El repositorio es una conversión de cuantización (`convert_type: hf`, `output_tensor_quantised: 1`) del modelo `cointeleporting/Relic-Y2K-20B-Chat-heretic`, por lo que el entrenamiento, la composición del dataset, el número de tokens y cualquier técnica de alineación (RLHF, DPO) corresponden al modelo fuente y no se detallan aquí.

La única innovación técnica documentada en esta ficha es el propio proceso de cuantización: se ofrecen doce variantes en GGUF, desde `x-f16` (sin pérdida apreciable) hasta `Q2_K` e `IQ4_XS` (compresión agresiva), lo que permite ajustar el equilibrio entre calidad y huella de memoria.

## Capacidades

- Generación de texto en formato chat (según el sufijo "Chat" del nombre; no confirmado con detalles).
- Razonamiento y conversación multi-turno: no disponible.
- Generación de código: no disponible.
- Matemáticas: no disponible.
- Visión, audio u otras modalidades: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Inferencia local en equipos de sobremesa: las variantes Q4_K_M y Q4_K_S permiten ejecutar un modelo de 20B en GPUs de consumo con 12-16 GB de VRAM, útil para prototipado sin depender de API externa.
- Despliegue en servidores con VRAM limitada: Q5_K_M o Q6_K ofrecen una calidad cercana a la original con menos memoria que x-f16, adecuado para entornos con una sola GPU de 24 GB.
- Evaluación comparativa de cuantizaciones: el repositorio permite medir la degradación de calidad entre x-f16 y Q2_K en una misma tarea, como parte de estudios de compresión de modelos.
- Ejecución en CPU con llama.cpp: las variantes Q3_K y Q2_K permiten correr el modelo en CPU con memoria RAM moderada, aunque con pérdida de calidad esperable.
- Integración en Ollama o LM Studio: el formato GGUF es directamente consumible por estas herramientas, lo que facilita pruebas rápidas de chat en local.
- Investigación sobre modelos "heretic" (abliterated o sin rechazo): permite estudiar el comportamiento del modelo fuente en entornos aislados y sin conexión, siempre que la licencia del modelo base lo permita (no disponible en la ficha).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (20B parámetros, aproximada según cuantización):
  - x-f16: ~40-44 GB.
  - Q8_0: ~21-23 GB.
  - Q6_K: ~16-18 GB.
  - Q5_K_M: ~14-15 GB.
  - Q4_K_M: ~11-13 GB.
  - Q3_K_M: ~9-11 GB.
  - Q2_K: ~7-9 GB.
- GPU recomendadas: A100 40/80 GB o H100 para x-f16; RTX 4090 (24 GB) o A6000 para Q6_K/Q5_K; RTX 3090/4080 (16-24 GB) para Q4_K_M.
- Cabe en GPU de consumo: sí, en RTX 4090 (Q6_K o inferior) y en RTX 3090/4080 (Q4_K_M o inferior); en GPUs de 8-12 GB solo con Q2_K/Q3_K y contexto corto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y, con soporte GGUF, vLLM (soporte parcial) y TGI (no confirmado).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones del modelo fuente, por lo que no es posible establecer una comparativa rigurosa. Como referencia estructural, cualquier modelo de 20B en GGUF (por ejemplo, familias tipo Mistral Small o Qwen de tamaño equivalente) comparte requisitos de memoria similares, pero no se dispone de información para comparar calidad, contexto o licencia.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Relic-Y2K-20B-Chat-heretic-GGUF | 20B (según nombre) | no disponible | no disponible | Hugging Face (mradermacher) |
| Alternativas de 20B en GGUF | ~20B | variable | variable | Hugging Face |

## Limitaciones y advertencias

- La ficha no declara licencia; no se puede asumir uso comercial sin consultar el repositorio del modelo fuente.
- El sufijo "heretic" suele indicar un modelo con salvaguardas reducidas o eliminadas (abliterated); existe riesgo elevado de generar contenido inapropiado o dañino si se despliega sin filtros adicionales.
- No hay información sobre sesgos, idiomas soportados ni calidad multilingüe.
- Las cuantizaciones Q2_K y Q3_K introducen pérdida de calidad perceptible; para producción se recomienda Q4_K_M o superior.
- Riesgo de alucinación: no evaluado; al no haber benchmarks publicados, no hay evidencia de fiabilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validación comunitaria.
- No se garantiza compatibilidad con tool calling ni con modo agente; no consta en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Relic-Y2K-20B-Chat-heretic-GGUF
- Modelo fuente: https://huggingface.co/cointeleporting/Relic-Y2K-20B-Chat-heretic
