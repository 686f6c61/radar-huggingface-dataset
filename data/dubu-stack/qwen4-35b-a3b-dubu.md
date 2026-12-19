# dubu-stack/Qwen4-35B-A3B-DUBU

## Resumen

Qwen4-35B-A3B-DUBU es una conversión de pesos cuantizados nativos del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario dubu-stack en Hugging Face bajo licencia Apache 2.0. La model card indica que la conversión modifica la representación de los tensores y empaqueta el modelo para el formato o runtime "Dubu", ofreciendo dos perfiles de build etiquetados como "20gb" y "28gb", cada uno con un único rank.

El modelo hereda la nomenclatura "35B-A3B" del modelo base, que por convención habitual en la familia Qwen indica aproximadamente 35 000 millones de parámetros totales con unos 3000 millones activos por token, lo que sugiere una arquitectura de mezcla de expertos (MoE). No obstante, la model card no detalla la arquitectura, la longitud de contexto, los idiomas soportados ni los datos de entrenamiento.

La relevancia de esta ficha es limitada: se trata de una publicación con 0 descargas y 0 likes, creada y actualizada en diciembre de 2026, sin benchmarks, sin pipeline declarado y con una model card mínima. Es útil como referencia de un artefacto de cuantización experimental, pero no hay evidencia publicada de su calidad ni de su funcionamiento verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base se denomina "35B-A3B", lo que sugiere MoE, pero no se confirma en la model card) |
| Parametros totales | No disponible (la etiqueta del nombre indica ~35B) |
| Parametros activos | No disponible (la etiqueta del nombre indica ~3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizacion nativa en dos perfiles de build: "20gb" y "28gb" (etiquetas de perfil, no necesariamente tamaños exactos de archivo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos cuantizados nativos empaquetados para Dubu; el formato exacto de archivo no se especifica |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo. Solo indica que los pesos derivan de Qwen/Qwen4-35B-A3B mediante una conversión que "cambia la representación de los tensores y empaqueta el modelo para Dubu". El nombre del modelo base, "35B-A3B", sigue la convención de Qwen para modelos de mezcla de expertos con parámetros totales y activos diferenciados, pero esta ficha no puede confirmar esa arquitectura sin documentación adicional.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. Tampoco se documenta ninguna innovación técnica específica de esta conversión más allá del cambio de representación de tensores y el empaquetado para el runtime Dubu. La model card advierte que es un "staged release" y remite al catálogo para consultar combinaciones verificadas, lo que sugiere que no todas las configuraciones de uso están validadas.

## Capacidades

- Generación de texto: capacidad esperable por herencia del modelo base, aunque no documentada en la model card.
- Razonamiento, código y matemáticas: no disponible; no hay documentación específica.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el campo de idiomas de Hugging Face aparece vacío.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Perfiles de build: el artefacto ofrece dos perfiles ("20gb" y "28gb") con un único rank cada uno; la model card indica que las etiquetas describen objetivos de build y que los requisitos reales de memoria dependen del runtime y de la longitud de contexto.

## Casos de uso

- Evaluación de cuantizaciones nativas: el artefacto permite probar en el runtime Dubu una versión cuantizada de Qwen4-35B-A3B y comparar los perfiles "20gb" y "28gb" en cuanto a calidad y consumo de memoria, siempre que el runtime Dubu esté disponible y el modelo base sea accesible.
- Despliegue en entornos con memoria restringida: el perfil "20gb" está pensado como objetivo de build de menor huella, útil para probar inferencia en hardware donde el modelo base en precisión completa no cabría, aunque los requisitos reales dependen del runtime y del contexto.
- Integración en pipelines de la plataforma Dubu: si el equipo ya opera el runtime Dubu, este artefacto se puede incorporar como checkpoint cuantizado sin convertir pesos manualmente, ya que la conversión y el empaquetado ya están hechos.
- Investigación sobre formatos de cuantización: el cambio de representación de tensores documentado en la model card lo convierte en un objeto de estudio para analizar el impacto de la cuantización nativa frente a cuantizaciones post-entrenamiento (GGUF, AWQ, GPTQ).
- Pruebas de regresión de calidad: al derivar del mismo modelo base, se puede usar para medir la degradación introducida por la cuantización comparando salidas con Qwen/Qwen4-35B-A3B en precisión original.
- Prototipado interno con licencia permisiva: la licencia Apache 2.0 permite uso comercial y modificación, lo que facilita su uso en prototipos internos, aunque la ausencia de benchmarks obliga a validar la calidad antes de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. Los perfiles se etiquetan "20gb" y "28gb", pero la model card aclara que son objetivos de build y que los requisitos reales dependen del runtime y de la longitud de contexto.
- GPU recomendadas: no disponible; no hay documentación de hardware validado.
- Compatibilidad con GPU de consumo: no disponible; los perfiles de 20 GB y 28 GB superan la VRAM de la mayoría de GPU de consumo (por ejemplo, 24 GB en una RTX 4090), aunque la memoria real podría ser menor según el runtime.
- Opciones de despliegue: runtime Dubu (el empaquetado está específicamente orientado a él); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DUBU | No disponible (~35B totales / ~3B activos según el nombre) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B (modelo base) | No disponible (~35B totales / ~3B activos según el nombre) | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (referenciado como base_model) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa posible es con el modelo base Qwen/Qwen4-35B-A3B, del que este artefacto es una conversión cuantizada. No hay datos suficientes para comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay documentación sobre sesgos del modelo base ni de la conversión.
- Riesgo de alucinación: no cuantificado; no hay evaluaciones publicadas.
- Limitaciones de contexto o idioma: no documentadas; el campo de idiomas de Hugging Face está vacío.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, conviene verificar que el modelo base Qwen/Qwen4-35B-A3B tenga la misma licencia, dato que no se confirma en esta ficha.
- Estado del artefacto: 0 descargas y 0 likes; creado y actualizado el mismo día (19 de diciembre de 2026), sin evidencia de uso o validación por terceros.
- Model card mínima: no documenta arquitectura, contexto, idiomas ni benchmarks; el pipeline de Hugging Face figura como no disponible.
- Dependencia del runtime Dubu: el empaquetado está orientado a ese runtime; no se documenta compatibilidad con herramientas estándar como vLLM, llama.cpp u Ollama, lo que limita su portabilidad.
- Perfiles de build sin verificación pública: la model card remite a un catálogo de combinaciones verificadas que no se enlaza ni se detalla, y advierte que los requisitos de memoria dependen del runtime y del contexto.
- Cuantización sin evaluación de degradación: al cambiar la representación de tensores no se publica ninguna medida del impacto en calidad frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/dubu-stack/Qwen4-35B-A3B-DUBU
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
