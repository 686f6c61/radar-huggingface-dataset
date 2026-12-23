# lleho/LumenSeed

## Resumen

LumenSeed es un modelo de lenguaje pequeño (17.308.032 parámetros según los metadatos del Hub) publicado por el usuario lleho bajo licencia Apache 2.0. Se trata de un modelo entrenado desde cero ("TrainedFromScratch", "Scratch", "Homemade"), lo que indica que no deriva de un modelo preentrenado de terceros, sino que sus pesos se han inicializado y entrenado de forma propia, presumiblemente con un corpus y un presupuesto de cómputo reducidos.

El repositorio ocupa 0,1 GB e incluye una cuantización en formato GGUF, lo que facilita su ejecución en CPU o en GPU de gama baja mediante llama.cpp u Ollama. El modelo está etiquetado como conversacional y compatible con endpoints, y declara únicamente el idioma inglés.

Su relevancia es más experimental que productiva: sirve como ejemplo reproducible de entrenamiento desde cero de un transformer pequeño y como banco de pruebas para pipelines de cuantización y despliegue ligero. No hay información pública sobre arquitectura interna, datos de entrenamiento ni evaluación de calidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica variante ni configuración de capas) |
| Parámetros totales | 17.308.032 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 0,1 GB); no se indica si hay safetensors en el repo |

## Arquitectura y entrenamiento

La model card únicamente declara que el modelo fue entrenado desde cero ("TrainedFromScratch", "Scratch", "Homemade"). No se publican detalles sobre el número de capas, dimensión del modelo, número de cabezas de atención, mecanismo de atención empleado ni función de activación. Tampoco se indica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de ajuste supervisado, RLHF o DPO.

No consta ninguna innovación técnica destacable (decodificación especulativa, atención lineal, arquitecturas híbridas SSM/transformer, etc.). Dado el tamaño de 17,3 millones de parámetros y el repositorio de 0,1 GB, es razonable asumir un modelo de escala muy reducida orientado a experimentación, pero la información disponible no permite confirmar la configuración exacta.

## Capacidades

- Generación de texto en inglés, en modo conversacional según las etiquetas del Hub.
- Compatibilidad declarada con endpoints (etiqueta "endpoints_compatible").
- Cuantización GGUF lista para usar en motores de inferencia locales.
- No hay evidencia publicada de capacidades de razonamiento complejo, matemáticas o generación de código.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multimodal (visión, audio) ni modo de razonamiento explícito con etiquetas think.
- Capacidades multilingües: no disponibles; solo se declara inglés.

## Casos de uso

- Experimentación educativa sobre entrenamiento desde cero: el modelo permite estudiar el ciclo completo de definición de arquitectura, tokenización, entrenamiento y cuantización en un entorno de cómputo muy reducido, lo que lo hace adecuado para docencia o proyectos de aprendizaje.
- Pruebas de pipelines de cuantización GGUF: con 17,3 millones de parámetros, se puede iterar rápidamente sobre niveles de cuantización y medir el impacto en tamaño y perplejidad sin consumir recursos significativos.
- Despliegue de referencia en llama.cpp u Ollama: sirve para validar integraciones de servidores de inferencia locales, plantillas de prompt y flujos de streaming antes de pasar a modelos mayores.
- Desarrollo de aplicaciones de chat de bajo coste en entornos embebidos: su tamaño permite ejecutarlo en dispositivos con poca memoria, aunque la calidad de las respuestas no está evaluada.
- Benchmark de infraestructura: útil para medir latencia, throughput y consumo de memoria de un servidor de inferencia con una carga trivial y reproducible.
- Fines de investigación sobre escalado: comparar el comportamiento de un modelo de 17 millones de parámetros frente a modelos de mayor tamaño en tareas sencillas de generación de texto en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cuantización GGUF de 4 bits (17,3 millones de parámetros equivalen a unos 9 MB en pesos a 4 bits, más overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM es suficiente; no se requiere A100, H100 ni RTX 4090. Funciona en GPUs de gama de entrada e incluso en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna, y también en Raspberry Pi o dispositivos similares.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; la etiqueta "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia estándar.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera una latencia muy baja en CPU y GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LumenSeed | 17,3 M | No disponible | Apache 2.0 | GGUF en Hugging Face | Entrenado desde cero; sin benchmarks |
| SmolLM2-135M | 135 M | 8.192 tokens (según documentación pública del modelo) | Apache 2.0 | Safetensors y GGUF | Modelo pequeño con evaluación publicada |
| GPT-2 (124M) | 124 M | 1.024 tokens | MIT (según publicación original) | Safetensors y GGUF | Referencia histórica de modelos pequeños |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Apache 2.0 | Safetensors y GGUF | Escala superior, con benchmarks publicados |

La comparación es orientativa: LumenSeed es aproximadamente un orden de magnitud menor que los modelos pequeños habituales y no dispone de evaluación pública, por lo que no es posible comparar rendimiento de forma rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar entrenado desde cero con un corpus no documentado, es probable que herede sesgos del dataset, pero no hay análisis publicado.
- Riesgo de alucinación: alto en términos relativos, dado el tamaño reducido y la ausencia de evaluación; no se recomienda su uso en tareas que requieran precisión factual.
- Limitaciones de contexto o idioma: solo se declara inglés; la longitud de contexto no está documentada, lo que impide planificar aplicaciones multi-turno con contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no obstante, la ausencia de documentación sobre el dataset de entrenamiento introduce incertidumbre sobre la procedencia de los datos.
- Caveats para producción: no hay benchmarks, ni model card detallada, ni historial de versiones; el modelo tiene 0 likes y 254 descargas, lo que indica una adopción muy baja. No debe usarse en producción sin una evaluación propia exhaustiva.
- La etiqueta "Homemade" y la falta de documentación técnica sugieren un proyecto personal sin garantías de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/lleho/LumenSeed
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
