# dark0ghost/qwen3.5-2b-ru-coding

## Resumen

`dark0ghost/qwen3.5-2b-ru-coding` es una conversión a formato GGUF de un modelo de la familia Qwen 3.5, presuntamente de 2.000 millones de parámetros, publicada por el usuario `dark0ghost`. El nombre sugiere un ajuste orientado a ruso y a programación, aunque la model card no documenta ningún proceso de ajuste ni datos de entrenamiento propios. La conversión se ha realizado con Unsloth y está pensada para su uso con `llama.cpp`, incluyendo un proyector multimodal (`mmproj`) que indica soporte de visión.

El repositorio se limita a distribuir los pesos en varias cuantizaciones (BF16, F16, Q8_0 y Q4_K_M) junto con el proyector de visión en F16. No incluye información sobre arquitectura interna, longitud de contexto, licencia, idiomas ni resultados de evaluación. El tamaño del repositorio (11,9 GB) es coherente con un modelo de 2B en múltiples precisiones más el proyector, pero el autor no verifica el recuento de parámetros.

Su relevancia es limitada: se trata de un artefacto de conversión sin documentación técnica ni benchmarks, útil únicamente como punto de partida para pruebas locales en `llama.cpp` y como ejemplo de empaquetado GGUF multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Qwen 3.5, detalles no documentados) |
| Parametros totales | no disponible (el nombre indica 2B; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | no disponible (el nombre sugiere ruso) |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) + proyector multimodal F16 (`mmproj`) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo en la documentación disponible. Los tags (`vision-language-model`, `qwen3_5`) y la presencia de un fichero `Qwen3.5-2B.F16-mmproj.gguf` indican que se trata de un modelo multimodal de la familia Qwen 3.5, probablemente basado en transformer con un codificador visual acoplado, pero no se detallan capas, mecanismos de atención, ni si emplea técnicas como attention lineal o decodificación especulativa.

Tampoco hay datos sobre el entrenamiento: ni número de tokens, ni composición del dataset, ni si hubo RLHF, DPO o ajuste supervisado. El nombre del repositorio sugiere un ajuste para ruso y código, pero el autor no documenta ningún proceso de fine-tuning, dataset ni hiperparámetros. La única información técnica explícita es que la conversión a GGUF se realizó con Unsloth.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Capacidades multimodales de visión, inferidas por la presencia del proyector `mmproj` y el tag `vision-language-model`.
- Ejecución mediante `llama-cli` (texto) y `llama-mtmd-cli` (multimodal) con plantilla Jinja (`--jinja`).
- Compatibilidad con endpoints compatibles (tag `endpoints_compatible`).
- Soporte de ruso y código: sugerido por el nombre del repositorio, no confirmado en la documentación.
- Tool calling, agentes, razonamiento multi-paso, modo thinking o capacidades de audio: no disponible.

## Casos de uso

- Pruebas locales de inferencia multimodal: usar `llama-mtmd-cli` con el fichero `mmproj` para experimentar con entrada de imagen y texto en un equipo de sobremesa, aprovechando las cuantizaciones Q4_K_M y Q8_0.
- Evaluación de cuantizaciones: comparar la calidad de salida entre BF16, F16, Q8_0 y Q4_K_M en tareas de generación de código para medir la degradación por cuantización en un modelo de 2B.
- Prototipado de asistentes en ruso: si el ajuste del nombre se confirma, emplearlo como base para experimentos de generación de código y conversación en ruso en entornos de desarrollo.
- Integración en pipelines de CI con `llama.cpp`: desplegar el GGUF Q4_K_M en servidores sin GPU para tareas auxiliares de generación de texto o revisión de fragmentos de código.
- Benchmarking de herramientas: usar el modelo como caso de prueba para validar flujos de Unsloth, `llama.cpp` y servidores compatibles con endpoints.
- Docencia y experimentación: servir como ejemplo práctico de conversión GGUF multimodal y de uso de proyectores `mmproj` en entornos educativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa para un modelo de 2B, Q4_K_M ocuparía del orden de 1,5-2 GB y Q8_0 en torno a 2,5-3 GB, más el proyector multimodal; estas cifras son estimaciones y no provienen de la documentación.
- GPU recomendadas: no disponibles. Por tamaño, cabría en GPU de consumo como RTX 3060, RTX 4060 o superiores, así como en Apple Silicon.
- Cabe en GPU de consumo: previsiblemente sí, en función de la cuantización elegida.
- Opciones de despliegue: `llama.cpp` (`llama-cli` y `llama-mtmd-cli`), y servidores compatibles con endpoints según los tags.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a características documentadas.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| dark0ghost/qwen3.5-2b-ru-coding | no disponible (nombre indica 2B) | no disponible | no disponible | GGUF + mmproj | Conversión Unsloth, multimodal, sin documentación |
| Qwen2.5-1.5B / 3B (oficial) | 1,5B / 3B | 32K (según versión) | Apache 2.0 (según versión) | safetensors, GGUF | Documentación completa y benchmarks publicados |
| Llama 3.2 1B / 3B | 1,2B / 3,2B | 128K | Llama Community License | safetensors, GGUF | Multimodal en variantes 11B/90B; 1B/3B solo texto |

Los datos de los modelos comparables provienen de conocimiento general y no de la información proporcionada; conviene verificarlos en sus respectivas model cards.

## Limitaciones y advertencias

- Ausencia total de documentación: no hay licencia, idiomas, contexto ni arquitectura declarados, lo que impide evaluar su idoneidad para producción.
- El nombre sugiere un ajuste para ruso y código, pero no se aporta evidencia del proceso de fine-tuning ni de su calidad.
- Riesgo de alucinación: no evaluado; en modelos de 2B es habitualmente elevado en tareas de razonamiento y código complejo.
- Recuento de parámetros sin verificar según la propia plataforma; no debe asumirse el tamaño a partir de los pesos.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: no documentadas.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dark0ghost/qwen3.5-2b-ru-coding
- Unsloth (herramienta de conversión citada): https://github.com/unslothai/unsloth
