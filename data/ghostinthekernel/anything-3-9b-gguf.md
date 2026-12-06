# ghostinthekernel/Anything-3-9B-GGUF

## Resumen

Anything-3-9B-GGUF es una cuantización en formato GGUF del modelo Anything-3 (9B), un ajuste fino de tipo "abliterated" (eliminación de rechazos) construido sobre Qwen3.5-9B de Unsloth. Lo publica el usuario ghostinthekernel en Hugging Face y está orientado a uso general, razonamiento, código y matemáticas, con un perfil explícitamente "uncensored". El modelo se distribuye en diez niveles de cuantización que van desde Q2_K (~3,5 GB) hasta Q8_0 (~9,6 GB), pensados para ejecución local con llama.cpp u Ollama.

La propuesta del autor es un asistente técnico de 9B parámetros que combina datos de destilación de razonamiento de DeepSeek-R1 con corpus de instrucciones generales, código, ciencia y matemáticas, además de un dataset sintético de identidad. El resultado es un modelo que conserva el modo de razonamiento de su base Qwen3.5 pero con los mecanismos de rechazo atenuados mediante la técnica "heretic".

Es relevante para desarrolladores que quieran un modelo local de tamaño medio, con contexto declarado de hasta 262.144 tokens en las cuantizaciones altas, y sin las restricciones de alineamiento habituales. No obstante, la información publicada es mínima: no hay licencia declarada, ni idiomas, ni benchmarks, y el repositorio registra cero descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-9B); detalles no disponibles |
| Parametros totales | 9B (aproximado, segun nombre del modelo) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | Hasta 262.144 tokens en Q6_K y Q8_0; 131.072 en Q4_K_M y Q5_K_M; 65.536 en IQ4_XS y Q4_K_S; 32.768 en Q3_K_S y Q3_K_M; 16.384 en Q2_K e IQ3_XS (valores `num_ctx` por defecto en Ollama) |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-9B de Unsloth, un transformer decoder-only de 9.000 millones de parámetros. Sobre él se aplica un ajuste fino que el autor describe como "Heretic-abliterated", una técnica de eliminación de direcciones de rechazo en el espacio de activaciones o pesos que reduce la tendencia del modelo a negarse a responder. No se especifican los hiperparámetros del entrenamiento, el número de tokens utilizados ni si hubo fases de RLHF o DPO.

El corpus de ajuste se compone de ocho "pilares": destilación de razonamiento de DeepSeek-R1, FineTome-100k, Tulu-3, OpenCodeInstruct, OpenScienceReasoning-2, OpenMathReasoning, Dolphin-R1 y un dataset sintético de identidad. Esta mezcla busca cubrir razonamiento multi-paso, instrucciones generales, código, ciencia y matemáticas. No se documentan innovaciones arquitectónicas propias; las capacidades de razonamiento provienen de la destilación y de la base Qwen3.5, que presumiblemente incluye modo de pensamiento con etiquetas think, aunque la model card no lo detalla explícitamente.

## Capacidades

- Generación de texto general e instrucciones multi-turno.
- Razonamiento multi-paso por destilación de DeepSeek-R1 (se espera modo de pensamiento con etiquetas think, aunque no confirmado en la model card).
- Generación y explicación de código (OpenCodeInstruct).
- Razonamiento matemático (OpenMathReasoning).
- Razonamiento científico (OpenScienceReasoning-2).
- Comportamiento "uncensored": menor probabilidad de rechazo ante peticiones que el modelo base declinaría.
- Capacidades multilingües: no documentadas.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes: no documentado.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente de programación local: con cuantización Q4_K_M (~5,5 GB) cabe en GPUs de consumo y permite autocompletado, explicación y refactorización de código sin enviar datos a servicios externos.
- Razonamiento técnico offline: el modo de pensamiento destilado de R1 resulta útil para depuración de problemas complejos, análisis de trazas o diseño de algoritmos en entornos sin conectividad.
- Investigación en seguridad y alineamiento: al ser un modelo abliterated, sirve para estudiar cómo se comportan modelos sin rechazos y para evaluar mecanismos de moderación externos.
- Procesamiento de documentos largos: las cuantizaciones Q6_K y Q8_0 declaran contexto de hasta 262.144 tokens, adecuado para resumir o consultar manuales técnicos extensos, siempre que la VRAM lo permita.
- Tutoría de matemáticas y ciencias: el entrenamiento con OpenMathReasoning y OpenScienceReasoning-2 lo hace apropiado para resolver y explicar problemas paso a paso.
- Prototipado rápido con Ollama: los tags publicados permiten arrancar el modelo con un solo comando y ajustar `num_ctx` y `num_predict` según el hardware disponible.
- Generación de datos sintéticos: su perfil poco restrictivo y su capacidad de razonamiento lo hacen candidato para crear datasets de entrenamiento, con la cautela de revisar la calidad y los sesgos de la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin caché KV): ~3,5 GB (Q2_K), ~4,9 GB (IQ4_XS), ~5,5 GB (Q4_K_M), ~7,5 GB (Q6_K), ~9,6 GB (Q8_0). La caché KV para contextos de 128K-256K puede superar con creces el tamaño de los pesos.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_M y Q5_K_M con contextos moderados; RTX 4090 24 GB para Q6_K/Q8_0 con contextos amplios; A100 40/80 GB o H100 para contextos cercanos al máximo declarado.
- Cabe en GPU de consumo: sí, desde Q2_K hasta Q8_0 en tarjetas de 12-16 GB, siempre que se reduzca `num_ctx`.
- Opciones de despliegue: llama.cpp, Ollama (tags `iamherebefore/anything-3:9b-*`), y presumiblemente cualquier servidor compatible con GGUF (llama-cpp-python, LM Studio, Jan). vLLM y TGI requieren pesos en safetensors, no incluidos en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Anything-3-9B (este) | 9B | Hasta 262.144 (segun cuantizacion) | No disponible | GGUF | Ajuste abliterated sobre Qwen3.5-9B |
| Qwen3.5-9B (base) | 9B | No disponible en esta ficha | No disponible | safetensors y GGUF | Modelo original de Unsloth/Qwen; alineamiento estandar |
| Alternativas abliterated de 8-9B (p. ej. variantes Dolphin o Heretic sobre Llama/Qwen) | 8-9B | Variable | Variable segun autor | GGUF | Mismo perfil uncensored; comparacion cuantitativa no disponible |

No se dispone de datos de rendimiento comparativos publicados para este modelo.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de su calidad frente al modelo base ni frente a alternativas.
- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor o asumir la licencia del modelo base Qwen3.5-9B, que tampoco se detalla aquí.
- Modelo "uncensored"/abliterated: mayor riesgo de generar contenido dañino, ilegal o sesgado; requiere moderación externa en cualquier despliegue en producción.
- Riesgo de alucinación: inherente a modelos de 9B, agravado por la mezcla de datasets sintéticos y de razonamiento destilado.
- Idiomas no documentados: no se garantiza un rendimiento adecuado en castellano u otras lenguas distintas del inglés.
- Contexto máximo declarado muy superior al que la mayoría de hardware puede soportar en la práctica por el coste de la caché KV.
- Repositorio con cero descargas y sin pipeline declarado: menor validación comunitaria y mayor probabilidad de errores no detectados en las cuantizaciones.
- Fecha de creación futura (2026-12-06) en los metadatos: inconsistencia que sugiere posibles errores de publicación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghostinthekernel/Anything-3-9B-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Tags de Ollama: `iamherebefore/anything-3:9b-q2_k`, `:9b-iq3_xs`, `:9b-q3_k_s`, `:9b-q3_k_m`, `:9b-iq4_xs`, `:9b-q4_k_s`, `:9b-q4_k_m` (`:9b`, `:latest`), `:9b-q5_k_m`, `:9b-q6_k`, `:9b-q8_0`
