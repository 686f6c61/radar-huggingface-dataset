# bgg1996/Melirrhoe-Qwen4-35B-A3B-December-19-2026

## Resumen

Melirrhoe-Qwen4-35B-A3B-December-19-2026 es un ajuste fino (fine-tuning) del modelo base Qwen4-35B-A3B, publicado por el usuario bgg1996 en Hugging Face el 20 de diciembre de 2026. Se distribuye en formato cuantizado de 8 bits (etiqueta `modelopt`) y deriva de una versión BF16 del mismo modelo alojada por el mismo autor. El identificador sugiere una arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, aunque el autor no publica especificaciones detalladas en la model card.

El modelo está orientado a un público adulto y su model card advierte explícitamente de que puede generar lenguaje y temáticas explícitas. La ficha técnica disponible es mínima: no se documentan la arquitectura interna, la longitud de contexto, el proceso de entrenamiento ni resultados de benchmarks. La licencia es MIT, lo que permite uso comercial y modificación, pero el propio autor desaconseja su uso en contextos de alta criticidad como asesoramiento médico, legal o financiero.

Su relevancia actual es limitada: se trata de un modelo comunitario con 20 descargas y 1 like en el momento de la consulta, sin documentación técnica sustancial y con un aviso de contenido para adultos. Resulta útil únicamente como ejemplo de cuantización de 8 bits de un modelo MoE de la familia Qwen4 y como base para experimentación, no como candidato para producción sin evaluación adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (inferida del nombre; no confirmada en la model card) |
| Parámetros totales | 35B (según el nombre del modelo; no verificado) |
| Parámetros activos | 3B (según el nombre del modelo; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8-bit (modelopt); existe versión BF16 del modelo base |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El nombre del modelo indica una arquitectura Mixture of Experts con 35.000 millones de parámetros totales y 3.000 millones activos, probablemente derivada de la familia Qwen4. Sin embargo, la model card no confirma la arquitectura, no detalla el número de expertos, la estrategia de enrutamiento ni la dimensión de las capas. Tampoco se especifica la longitud de contexto nativa ni si se emplea atención lineal, decodificación especulativa u otras optimizaciones.

No hay información sobre el dataset de ajuste fino, el número de tokens de entrenamiento, la composición de los datos ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card únicamente advierte de que el proceso de fine-tuning puede haber degradado las alineaciones de seguridad del modelo base. El repositorio ocupa 45,5 GB, coherente con pesos en 8 bits de un modelo de 35B, pero el autor no publica detalles del proceso de cuantización más allá de la etiqueta `modelopt`.

## Capacidades

- Generación de texto en inglés, orientada a conversación y contenido para adultos.
- Capacidad de razonamiento y generación de código: no confirmada explícitamente, pero esperable por herencia del modelo base Qwen4.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- Modo de pensamiento (thinking): no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Experimentación con cuantización de 8 bits: el modelo permite evaluar el impacto de `modelopt` en un MoE de 35B comparando sus salidas con la versión BF16 del mismo autor, útil para investigar degradación de calidad por cuantización.
- Generación de contenido creativo para adultos: el aviso de la model card indica que está diseñado para narrativa y roleplay con temáticas explícitas, un nicho donde el autor asume que el modelo ha sido ajustado.
- Investigación sobre alineación y seguridad: al advertir el autor de que el fine-tuning puede haber degradado las salvaguardas del modelo base, sirve como caso de estudio para medir cómo el ajuste fino afecta a los rechazos de seguridad.
- Evaluación comparativa de modelos comunitarios: con licencia MIT y pesos safetensors, puede integrarse en pipelines de evaluación automática junto a otros fine-tunes de Qwen4 para medir calidad en inglés.
- Prototipado de chatbots con personalidad: la model card menciona una "persona programada", por lo que puede usarse en prototipos de asistentes conversacionales con carácter definido, siempre con supervisión humana.
- Base para nuevos fine-tunes: al ser un modelo derivado con licencia permisiva, otros desarrolladores pueden partir de él para ajustes adicionales, aunque la falta de documentación técnica limita su atractivo frente a alternativas mejor documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 45,5 GB en 8 bits, por lo que se necesita al menos ~48 GB de VRAM para cargar los pesos completos sin offloading. Con cuantizaciones adicionales a 4 bits (no publicadas por el autor) podría reducirse a ~20-25 GB, pero no hay archivos GGUF ni AWQ disponibles en la información proporcionada.
- GPU recomendadas: A100 80GB, H100 80GB o dos RTX 4090 (24 GB cada una) con tensor parallelism. Una sola RTX 4090 no es suficiente para los pesos en 8 bits.
- Cabe en GPU de consumo: no en una sola GPU de consumo; sí en configuraciones multi-GPU con al menos 48 GB combinados.
- Opciones de despliegue: vLLM y TGI son compatibles con safetensors en 8 bits; llama.cpp y Ollama requerirían convertir a GGUF, no disponible en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Melirrhoe-Qwen4-35B-A3B | 35B (3B activos, según nombre) | No disponible | MIT | Hugging Face, 8-bit safetensors |
| Versión BF16 del mismo modelo (bgg1996) | 35B | No disponible | MIT | Hugging Face, BF16 |
| Modelos Qwen4 oficiales | No disponible en la información | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría. La única alternativa documentada es la versión BF16 del propio modelo, que previsiblemente ofrece mayor fidelidad numérica a costa de mayor tamaño en disco.

## Limitaciones y advertencias

- Contenido para adultos: la model card advierte de que el modelo puede generar lenguaje y escenarios explícitos, lo que puede ser inadecuado para aplicaciones comerciales generalistas.
- Alucinaciones: el autor reconoce explícitamente el riesgo de generar información incorrecta o fabricada; no debe usarse en contextos donde la precisión factual sea crítica sin verificación humana.
- Sesgos heredados: el modelo puede reflejar sesgos del modelo base Qwen4-35B-A3B y de los datos de ajuste fino, incluyendo estereotipos.
- Degradación de seguridad: la model card indica que el fine-tuning puede haber debilitado las alineaciones de seguridad del modelo base.
- Uso fuera de alcance: el autor prohíbe explícitamente su uso como asesoramiento médico, legal o financiero, en decisiones de alto riesgo y en aplicaciones que puedan causar daño o desinformación.
- Idioma: solo inglés; no hay soporte documentado para castellano ni otros idiomas.
- Documentación insuficiente: no se especifican contexto, arquitectura detallada, datos de entrenamiento ni benchmarks, lo que dificulta su evaluación rigurosa.
- Licencia MIT: permite uso comercial, pero las advertencias éticas de la model card no son jurídicamente vinculantes; el usuario asume la responsabilidad de su uso.

## Enlaces

- Hugging Face: https://huggingface.co/bgg1996/Melirrhoe-Qwen4-35B-A3B-December-19-2026
- Modelo base BF16: https://huggingface.co/bgg1996/Melirrhoe-Qwen4-35B-A3B-December-19-2026-BF16
