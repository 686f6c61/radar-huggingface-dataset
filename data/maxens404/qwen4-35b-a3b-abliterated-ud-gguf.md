# Maxens404/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen
`Maxens404/Qwen4-35B-A3B-abliterated-UD-GGUF` es una reedición en GGUF de un modelo Qwen4 35B-A3B (Mixture-of-Experts, con unos 3.000 millones de parámetros activos según la nomenclatura A3B) que ha sido sometido a un proceso de "abliteration" para eliminar la mayoría de los mecanismos de rechazo del modelo base. El repositorio lo publica el usuario Maxens404 el 27 de diciembre de 2026, partiendo del quantizado oficial `unsloth/Qwen4-35B-A3B-GGUF` y aplicando una "UD-GGUF" (quantización dinámica unsloth-style) sobre una versión abliterada atribuida a SC117.

Se distribuye bajo licencia Apache-2.0, con soporte declarado para inglés y chino, y pipeline `image-text-to-text`, lo que indica que el modelo subyacente es multimodal (acepta imagen y texto). Su relevancia radica en dos factores: permite desplegar un MoE de ~35B en hardware de consumo gracias a las cuantizaciones GGUF de 9 niveles, y ofrece una variante sin censura útil para red-teaming, evaluación de alineamiento y generación de contenido de seguridad. No obstante, el repositorio (272,4 GB) sólo contiene cuantizaciones y adaptadores, no pesos originales, y no incluye benchmarks ni métricas de calidad publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal; inferencia vía llama.cpp/GGUF |
| Parametros totales | 35B (según nomenclatura del ID del modelo; no verificado) |
| Parametros activos | ~3B (A3B según nomenclatura del ID; no verificado) |
| Longitud de contexto | no disponible (tag `long-context` en metadatos; sin cifra publicada) |
| Tipos de cuantizacion | GGUF "UD" (Unsloth Dynamic) en 9 niveles según la model card; cuantizaciones concretas no especificadas |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con llama.cpp) |
| Pipeline | image-text-to-text (multimodal) |
| Repositorio | 272,4 GB (incluye cuantizaciones GGUF y LoRA P3, según la model card) |
| Modelo base | unsloth/Qwen4-35B-A3B-GGUF |

## Arquitectura y entrenamiento
El modelo subyacente sigue una arquitectura Mixture-of-Experts multimodal: 35B de parámetros totales con aproximadamente 3B activos por token (denominación A3B), lo que reduce el coste de inferencia respecto a un dense de tamaño equivalente. El pipeline declarado es `image-text-to-text`, lo que indica incorporación de un encoder de visión para procesar imágenes además de texto.

Sobre el modelo base se aplica una técnica de **abliteration** (supresión de la dirección de rechazo en el espacio de activaciones) que produce la variante "uncensored" publicada por SC117. Posteriormente se cuantiza con el esquema "UD-GGUF" (Unsloth Dynamic) en 9 niveles y se añade un adaptador LoRA etiquetado como "P3". No hay información disponible sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO o innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.).

## Capacidades
- Generación de texto en inglés y chino.
- Razonamiento y modo de pensamiento (tag `reasoning`); la model card no detalla formato pero se asume uso de etiquetas think.
- Capacidades multimodales imagen-texto (pipeline image-text-to-text).
- Soporte esperado de tool calling y razonamiento multi-paso en el modelo base Qwen4 (no confirmado explícitamente en la model card).
- Manipulación de contexto largo (tag `long-context`, sin cifra concreta).
- Variante "uncensored"/abliterada: menor probabilidad de rechazo ante peticiones sensibles.
- Cuantizaciones dinámicas de hasta 9 niveles para adaptarse a distintos presupuestos de VRAM.
- Adaptador LoRA P3 publicado para fine-tuning adicional.

## Casos de uso
- Red-teaming y evaluación de alineamiento: la variante abliterada permite generar respuestas que otros modelos filtran, útil para estudiar sesgos, jailbreaks y mecanismos de rechazo en pipelines de seguridad.
- Investigación en seguridad de IA: comparar el comportamiento del modelo abliterado frente al original Qwen4-35B-A3B para caracterizar el efecto de la técnica de abliteration.
- Despliegue local de un MoE multimodal en estaciones de trabajo: gracias a las cuantizaciones UD-GGUF, se puede servir en GPU de consumo con llama.cpp (por ejemplo cuantización Q4 en GPUs de 24 GB) manteniendo solo ~3B parámetros activos por token.
- Procesamiento de documentos con imagen y texto: OCR asistido, resumen de capturas, extracción estructurada combinando entrada visual y textual.
- Asistentes multilingües en inglés y chino: chat con contexto largo para atención en idiomas asiáticos.
- Generación de contenido creativo sin filtros: guiones, ficción y diálogos donde el modelo base suele negarse.
- Fine-tuning experimental con LoRA P3: el repositorio incluye adaptadores que pueden combinarse con las cuantizaciones para ajustes de dominio.
- Evaluación comparativa de cuantizaciones: al ofrecer 9 niveles, permite medir el trade-off calidad/VRAM en un mismo modelo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta MMLU, HumanEval, GSM8K ni métricas similares, ni para el modelo abliterado ni para las cuantizaciones.

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial. Como referencia estructural, un MoE de 35B totales y ~3B activos requiere cargar todos los pesos en memoria (o hacer offload): en cuantizaciones agresivas (Q4) rondaría los ~20 GB de VRAM, pero esto es una estimación orientativa y no verificada por el autor.
- GPU recomendadas: no especificadas. Por tamaño típico de 35B en cuantización GGUF serían adecuadas GPUs de 24 GB (RTX 4090, RTX 3090) para niveles bajos y A100/H100 40-80 GB para niveles altos o contexto largo.
- Cabida en GPU de consumo: probablemente sí en GPUs de 24 GB o más con cuantizaciones de 4-5 bits; no confirmado en el repositorio.
- Despliegue: llama.cpp (soporte principal, indicado por `llama-cpp` y formato GGUF), Ollama y LM Studio como clientes habituales; no consta soporte oficial con vLLM/TGI para GGUF UD.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Maxens404/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B (MoE, ~3B activos) | no disponible | Apache-2.0 | GGUF publicado por usuario individual |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B (MoE, ~3B activos) | no disponible | Apache-2.0 (según repo origen) | Creador original de la variante abliterada |
| unsloth/Qwen4-35B-A3B-GGUF | 35B (MoE, ~3B activos) | no disponible | Apache-2.0 | Modelo base quantizado oficial |

Los tres modelos comparten arquitectura y licencia; la diferencia clave es la ausencia (Maxens404/SC117) o presencia (unsloth) de abliteration y de adaptadores LoRA P3. No hay datos de benchmarks que permitan comparar calidad entre ellos.

## Limitaciones y advertencias
- Al ser una variante abliterada, puede generar contenido dañino, ilegal o inseguro con mayor facilidad: no debe exponerse como servicio público sin moderación.
- Riesgo de alucinación característico de modelos de lenguaje sin benchmarks verificables; el proceso de abliteration puede degradar la calidad en tareas de razonamiento o seguridad.
- Soporte idiomático limitado a inglés y chino (no hay evidencia de buen rendimiento en español; podría funcionar con degradación).
- La cuantizacion UD-GGUF introduce pérdida de calidad frente a los pesos BF16, más acusada en niveles bajos.
- No se han publicado métricas ni evaluaciones; el repositorio tiene 0 descargas y 0 likes en la información disponible, y tamaño 272,4 GB, lo que indica un alcance experimental más que un release consolidado.
- El autor Maxens404 no documenta procedencia exacta del modelo abliterado (probablemente derivado del release de SC117), lo que dificulta trazar el pipeline completo.
- La licencia Apache-2.0 permite uso comercial, pero el usuario asume la responsabilidad derivada del contenido generado sin filtros.
- El nombre "Qwen4-35B-A3B" puede referirse a una familia futura o hipotética: no hay verificación independiente del modelo subyacente en la información disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Maxens404/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante origen (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Versión GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Versión Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Versión Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Versión Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
