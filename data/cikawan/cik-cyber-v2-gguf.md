# Cikawan/CIK-CYBER-V2-GGUF

## Resumen

CIK CYBER V2 GGUF es un modelo multimodal texto-imagen derivado de Qwen2.5-VL-3B-Instruct, publicado por el usuario Cikawan en formato GGUF para su uso con llama.cpp. Está orientado a un caso de uso muy concreto: asistente de investigación en indonesio para leer paneles de control de seguridad, distinguir observaciones de conclusiones y resumir recomendaciones de mitigación defensiva. El modelo se distribuye como par de ficheros: un modelo de lenguaje cuantizado en Q4_K_M (1,93 GB) y un proyector multimodal F16 (1,34 GB).

El ajuste se realizó con LoRA de rango 16 sobre las capas de lenguaje y dos proyecciones del conector visual, congelando el encoder de imagen. Se entrenaron 30.212.096 parámetros sobre un conjunto muy reducido: 1.055 ejemplos de texto y 598 ejemplos visuales, con validación sobre 120 ejemplos de texto y 80 visuales. La evaluación publicada se limita a pérdidas de entrenamiento y una prueba cualitativa puntual con llama.cpp, sin benchmarks estándar.

Es relevante ahora principalmente como ejemplo de especialización ligera sobre un VLM de 3B para un dominio técnico y un idioma concreto (indonesio), empaquetada para despliegue local. Sus resultados no permiten avalar su uso en producción: la propia model card reconoce que no se ha medido el rendimiento sobre capturas de pantalla reales y que la identificación de proyectos falló en 19 de 19 casos evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) derivado de Qwen2.5-VL-3B-Instruct; encoder visual congelado + proyector y capas de lenguaje ajustadas con LoRA |
| Parametros totales | No disponible (heredados de Qwen2.5-VL-3B-Instruct; se indica que se entrenaron 30.212.096 parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama-server usa `-c 4096` |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje) y F16 (encoder visual y proyector) |
| Idiomas soportados | Indonesio (`id`) |
| Licencia | Qwen Research License (`qwen-research`), uso exclusivamente de investigación no comercial |
| Formato de pesos | GGUF (dos ficheros: modelo de lenguaje y `mmproj`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un VLM con encoder de imagen y modelo de lenguaje de 3B. Sobre esa base se aplicó un ajuste LoRA de rango 16 en las capas de lenguaje y en dos proyecciones del conector (gutter/merger) de características visuales; el encoder de imagen permaneció congelado. Los adaptadores se fusionaron con el modelo antes de la conversión a GGUF y la cuantización a Q4_K_M, y el proyector se exportó en F16 dentro del fichero `mmproj`.

El conjunto de entrenamiento contiene 1.055 ejemplos de texto y 598 ejemplos visuales; la validación emplea 120 de texto y 80 visuales de cinco temas separados. Los paneles visuales se generaron de forma sintética y el material cubre 19 proyectos con funciones generales, interpretación de informes y mitigación defensiva. No se indica uso de RLHF o DPO. Las pérdidas publicadas, calculadas sobre respuestas antes de la cuantización, son: modelo base 2,8456 (texto) / 1,4085 (visual) / 2,1271 (media); epoch 1 (seleccionado para exportación) 0,5625 / 0,1605 / 0,3615; epoch 2 0,7319 / 0,1978 / 0,4648. La propia model card advierte de que estas cifras no equivalen a porcentajes de precisión.

## Capacidades

- Generación de texto y respuesta a instrucciones en indonesio.
- Comprensión de imagen: lectura de paneles de control de seguridad y capturas con texto (pipeline `image-text-to-text`).
- Extracción de texto literal de imágenes (nombres de controles, objetivos internos) y señalización de partes no legibles.
- Distinción explícita entre observaciones y conclusiones, y resumen de recomendaciones de mitigación defensiva.
- Formulación de preguntas guiadas para paneles sintéticos; compatibilidad con llama.cpp mediante `llama-server` y `--mmproj`.
- Capacidades heredadas de Qwen2.5-VL-3B-Instruct (p. ej. tool calling) no están documentadas ni verificadas específicamente para este checkpoint; no disponibles como garantía.

## Casos de uso

- Revisión de paneles de control de seguridad en indonesio: el modelo extrae nombres de controles y valores de una captura y enumera las áreas inciertas. Es el escenario para el que se entrenó, siempre con paneles sintéticos o anonimizados.
- Generación de resúmenes de incidencias visuales: a partir de una captura de un dashboard, produce una descripción estructurada y sugiere mitigaciones defensivas, útil como borrador de informe interno.
- Apoyo a análisis de phishing o capturas sospechosas: extracción de texto visible y separación entre lo observado y lo inferido, con advertencia explícita de las partes no legibles.
- Formación y simulaciones: con paneles sintéticos, sirve para entrenar a analistas en la interpretación de controles de seguridad en indonesio.
- Pruebas de integración de VLM locales con llama.cpp: ejemplo mínimo de despliegue multimodal con `llama-server` para validar pipelines de inferencia en local.
- Prototipado de asistentes de dominio vertical en indonesio: base para experimentos de LoRA sobre un VLM de 3B con un presupuesto de cómputo reducido.
- Investigación sobre seguridad defensiva: generación de borradores de recomendaciones de mitigación a partir de informes desensibilizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Solo constan las pérdidas de entrenamiento y una prueba cualitativa con llama.cpp:

| Medicion | Valor |
|---|---|
| Loss texto, modelo base | 2,8456 |
| Loss visual, modelo base | 1,4085 |
| Loss texto, epoch 1 | 0,5625 |
| Loss visual, epoch 1 | 0,1605 |
| Loss texto, epoch 2 | 0,7319 |
| Loss visual, epoch 2 | 0,1978 |
| Identificación de proyecto (19 preguntas) | 0 de 19 correctas con ejação completa |

## Requisitos de hardware

- VRAM para el par GGUF: aproximadamente 3,3 GB de pesos (1,93 GB + 1,34 GB), más el overhead de contexto y KV-cache; estimación práctica entre 4 y 5 GB en Q4_K_M con contexto de 4096 tokens.
- Cabe en GPUs de consumo con 8 GB o más (RTX 3060/4060/4070/4090 a partir de 8 GB); también en Apple Silicon con Metal.
- Compatible con CPU: llama.cpp puede ejecutar el modelo en CPU con optimizaciones AVX2, a costa de mayor latencia.
- Despliegue: llama.cpp (`llama-server` con `--mmproj` y `-c 4096 -np 1` según la model card), LLM Studio o wrappers que soporten GGUF multimodal. No se documenta soporte para vLLM, TGI ni Ollama en la información disponible.
- Throughput y latencia: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CIK CYBER V2 GGUF (Qwen2.5-VL-3B + LoRA) | 3B aprox.; 30,2M entrenados | No disponible (ejemplo a 4096) | Sí | Qwen Research (solo investigación) | GGUF en HF |
| Qwen2.5-VL-3B-Instruct | 3B | No disponible | Sí | Qwen Research | Pesos en HF (base del ajuste) |
| Qwen2.5-VL-7B-Instruct | 7B | No disponible | Sí | Qwen Research | Pesos en HF |
| Llama-3.2-Vision-11B | 11B | No disponible | Sí | Llama license | Pesos en HF |

La comparación con alternativas fuera del ecosistema Qwen no está respaldada por datos del repositorio; los campos de contexto y de rendimiento comparado no están disponibles.

## Limitaciones y advertencias

- Conjunto de entrenamiento muy pequeño (1.055 textos y 598 imágenes): alto riesgo de sobreajuste y baja generalización.
- La identificación de proyectos falló en los 19 casos evaluados: no confiar en que el modelo reconozca proyectos concretos; verificar con fuentes originales.
- No se ha medido el rendimiento sobre capturas de pantalla reales: solo hay una prueba cualitativa sobre un panel sintético.
- Riesgo elevado de alucinación en la lectura de texto de imágenes; la model card insta a que el modelo declare las partes no legibles, pero no hay evaluación de esta capacidad.
- Solo se documenta soporte de indonesio (`id`); otros idiomas no están validados.
- Licencia Qwen Research: uso exclusivamente de investigación no comercial; no se permite uso comercial de los pesos modificados.
- Cifras de pérdida no equivalen a precisión: no hay benchmarks externos que permitan comparar con modelos estándar.
- Datos sensibles: la model card recomienda usarlo solo con datos sintéticos o informes desensibilizados.
- Despliegue: no se documenta compatibilidad con vLLM, TGI u Ollama; el único soporte confirmado es llama.cpp con el par de ficheros GGUF + mmproj.
- Sin descargas ni likes en el repositorio en el momento de la consulta; ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cikawan/CIK-CYBER-V2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/main/LICENSE
