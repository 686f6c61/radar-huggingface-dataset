# mradermacher/Qwen4-35B-A3B-OBLITERATED-GGUF

## Resumen
Qwen4-35B-A3B-OBLITERATED-GGUF es una recopilación de cuantizaciones estáticas en formato GGUF del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, publicada por el usuario mradermacher. El modelo subyacente es una variante "abliterated" (sin censura) de un modelo Qwen4 de arquitectura Mixture of Experts (MoE), con 35 mil millones de parámetros nominales (A3B indica 3 mil millones de parámetros activos por token) y un total real de 55.518.065.792 parámetros según los pesos en safetensors. La cuantización la realiza mradermacher de forma automática y estática, sin versiones ponderadas con imatrix.

El repositorio ofrece múltiples niveles de cuantización (desde Q2_K hasta Q8_0, además de IQ4_XS y f16) y suplementos multimodales mmproj, lo que facilita el despliegue en hardware de consumo mediante llama.cpp u Ollama. Está etiquetado como "uncensored" y "reasoning", orientado a usos donde se requiere menor restricción de contenido y capacidades de razonamiento. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

La relevancia de esta ficha radica en que permite ejecutar localmente una variante sin censura de un modelo MoE de gran tamaño con requisitos de memoria moderados gracias a los parámetros activos reducidos. No obstante, la información pública disponible es escasa: no hay benchmarks, no se detalla la composición del dataset de entrenamiento ni la metodología exacta de la ablación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, etiquetada qwen4_moe |
| Parametros totales | 55.518.065.792 (según safetensors del modelo base) |
| Parametros activos | 3 mil millones (indicado por el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; suplementos mmproj en Q8_0 y f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento
El modelo base es un transformer con arquitectura Mixture of Experts, identificado con las etiquetas qwen4 y qwen4_moe, lo que sugiere una variante de la familia Qwen4 con enrutamiento disperso. El sufijo A3B indica que, pese a los aproximadamente 55.500 millones de parámetros totales, solo unos 3.000 millones se activan por token, lo que reduce el coste computacional en inferencia. El repositorio incluye suplementos mmproj, lo que apunta a capacidades multimodales (visión) en el modelo original, aunque la model card no detalla su funcionamiento.

La variante OBLITERATED es una versión "abliterated": se ha eliminado o atenuado el comportamiento de rechazo mediante técnicas de edición de pesos (ablación de direcciones de activación asociadas a la negativa), sin recurrir a un reentrenamiento completo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.) más allá de la propia arquitectura MoE y la ablación.

## Capacidades
- Generación de texto en inglés con modo de razonamiento (etiqueta "reasoning").
- Razonamiento multi-paso, presumiblemente con etiquetas think, aunque no se detalla en la model card.
- Comportamiento sin censura ("uncensored"): menor tendencia a rechazar peticiones.
- Capacidades multimodales potenciales gracias a los ficheros mmproj incluidos (visión), si bien no se confirma el alcance.
- No se documenta soporte explícito de tool calling ni function calling.
- No se documenta soporte explícito de agentes ni de uso multilingüe más allá del inglés.
- No se documentan capacidades de audio.

## Casos de uso
- Investigación sobre alineación y censura: el modelo permite estudiar cómo la ablación afecta al comportamiento de rechazo en un MoE grande, comparando respuestas con la versión original.
- Generación creativa sin restricciones: escritura de ficción o guiones donde el modelo original rechazaría contenido sensible, ejecutado localmente con llama.cpp.
- Despliegue en estación de trabajo con GPU de consumo: gracias a los 3.000 millones de parámetros activos y a las cuantizaciones Q4_K_M o IQ4_XS, puede ejecutarse en GPUs con 24 GB de VRAM como la RTX 4090.
- Experimentación con razonamiento en local: uso del modo reasoning para tareas de análisis y resolución de problemas en entornos sin conexión.
- Pruebas de robustez y seguridad: evaluación de respuestas ante prompts adversarios para calibrar filtros externos en pipelines de producción.
- Prototipado de asistentes especializados en inglés: integración vía llama.cpp u Ollama para validar flujos conversacionales antes de migrar a un modelo alineado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 20-24 GB para Q4_K_M, 12-14 GB para Q3_K_M, 10-12 GB para Q2_K, y en torno a 37-40 GB para Q8_0 (estimaciones a partir del tamaño del repo de 61,5 GB y de los tipos de cuantización).
- GPU recomendadas: A100 40/80 GB o H100 para f16 y Q8_0; RTX 4090 (24 GB) para Q4_K_M; RTX 3090/4080 para Q3_K_M.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y RTX 4080 con cuantizaciones Q4 o inferiores; en GPUs de 12 GB solo con Q2_K o Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; los ficheros mmproj permiten carga multimodal en llama.cpp.
- Latencia y throughput: no disponibles; al ser un MoE con 3B activos, se espera un throughput superior al de un modelo denso de 55B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED (este) | ~55,5B | 3B | no disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (original, sin ablación) | ~55,5B | 3B | no disponible | Apache 2.0 | safetensors/GGUF |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | no disponible | Apache 2.0 | GGUF |

La comparación con alternativas de la misma categoría (MoE de ~35-55B con ~3B activos) queda limitada por la falta de datos públicos sobre benchmarks y contexto. La principal diferencia frente al modelo original es la eliminación del comportamiento de rechazo, a costa de posibles degradaciones en coherencia y seguridad.

## Limitaciones y advertencias
- Modelo sin censura: puede generar contenido ofensivo, ilegal o dañino; no es apto para producción orientada al público sin filtros externos.
- Riesgo elevado de alucinación, agravado por la edición de pesos que puede degradar la coherencia.
- Idioma limitado al inglés; no se garantiza un rendimiento aceptable en castellano.
- Longitud de contexto no documentada; no se debe asumir una ventana larga sin verificación empírica.
- La ablación puede afectar a la calidad del razonamiento y a la fidelidad de las respuestas.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante sin censura conlleva riesgos legales y reputacionales que deben evaluarse.
- Cuantizaciones estáticas sin imatrix: la calidad en Q2_K y Q3_K_S puede ser notablemente inferior a la de cuantizaciones ponderadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria del comportamiento real.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-OBLITERATED-GGUF
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Página de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-OBLITERATED-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
