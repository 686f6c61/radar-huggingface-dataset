# mradermacher/Gemma-4-E2B-Uncensored-i1-GGUF

## Resumen
Gemma-4-E2B-Uncensored-i1-GGUF es una colección de cuantizaciones GGUF, generadas con imatrix, del modelo AgenticMonarch/Gemma-4-E2B-Uncensored, un ajuste sin censura ("uncensored") sobre la familia Gemma 4 en su variante E2B. El trabajo de cuantización lo firma mradermacher, un conocido publicador de quants en Hugging Face, y el resultado está pensado para su uso con llama.cpp y derivados (Ollama, LM Studio, etc.). El modelo base declara 4.628.569.635 parámetros totales según los pesos en safetensors, lo que lo sitúa en la gama de 4-5 mil millones de parámetros.

La relevancia de esta ficha reside en que combina tres elementos poco habituales: la nomenclatura E2B (variante de eficiencia de la familia Gemma 4), la eliminación de los mecanismos de rechazo del ajuste original y un empaquetado en GGUF con cuantizaciones que van desde IQ1_S (2,4 GB) hasta Q6_K (3,9 GB). Esto permite ejecutar el modelo en hardware de consumo, incluso en equipos con 8 GB de VRAM o en CPU con suficiente RAM, a costa de perder calidad en las cuantizaciones más agresivas.

No se dispone de información sobre el contexto máximo, los idiomas soportados ni la licencia del modelo base en la documentación proporcionada; la model card solo declara inglés como idioma y no incluye detalles de arquitectura ni de entrenamiento. Esta ficha se limita, por tanto, a los datos verificables del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma 4, variante E2B; detalles no publicados en la información disponible) |
| Parámetros totales | 4.628.569.635 (según safetensors del modelo base) |
| Parámetros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-IQ3_XXS, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (además de fichero imatrix) |
| Idiomas soportados | inglés (según la model card del modelo base) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento
La información disponible no describe la arquitectura interna del modelo base más allá de su pertenencia a la familia Gemma 4 en la variante E2B. No se detallan el número de capas, la dimensionalidad del modelo, el mecanismo de atención ni si incorpora componentes de mezcla de expertos. La nomenclatura "E2B" sugiere una variante orientada a eficiencia dentro de la familia, pero no se aportan especificaciones técnicas que lo confirmen.

Respecto al entrenamiento, la model card no incluye datos sobre el volumen de tokens, la composición del corpus, el uso de RLHF o DPO, ni el proceso de eliminación de censura aplicado por AgenticMonarch. Tampoco se documenta el proceso de generación de las cuantizaciones i1 más allá de indicar que se usan pesos ponderados con imatrix (fichero imatrix.gguf de 0,1 GB incluido en el repositorio). El repositorio de cuantizaciones estático (sin imatrix) se publica por separado en mradermacher/Gemma-4-E2B-Uncensored-GGUF, y es allí donde, según la model card, se alojarían los ficheros mmproj si el modelo base es multimodal.

## Capacidades
- Generación de texto conversacional en inglés, según la etiqueta "conversational" del repositorio.
- Modelo base descrito por el cuantizador como "vision model": la model card indica que los ficheros mmproj, si existen, están en el repositorio estático, lo que sugiere capacidades multimodales (imagen-texto) en el modelo original. No se confirma en la información disponible.
- Ajuste "uncensored": el modelo base ha sido modificado para reducir los rechazos ante peticiones que el ajuste original bloquearía. No se documenta el método ni el alcance de esta modificación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo se declara inglés.
- Modo "thinking" u otras capacidades especiales: no disponible.

## Casos de uso
- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (3,5 GB) e IQ4_XS (3,4 GB) caben en GPUs de 6-8 GB de VRAM y permiten ejecutar el modelo con llama.cpp u Ollama para tareas de generación de texto en inglés sin depender de la nube.
- Experimentación con modelos sin censura en entornos controlados: investigadores que estudian el comportamiento de modelos "uncensored" pueden usar las distintas cuantizaciones para comparar la degradación de calidad entre IQ1_S y Q6_K y analizar cómo afecta la cuantización a los sesgos y a la tasa de rechazo.
- Prototipado de asistentes conversacionales en inglés: la etiqueta "conversational" y el tamaño de 4-5 mil millones de parámetros lo hacen adecuado para construir demos de chatbot con contexto moderado, siempre que se valide la calidad real del modelo base.
- Evaluación de pipelines multimodales (con reservas): si el modelo base conserva las capacidades de visión, podría usarse para descripción de imágenes o extracción de información de documentos, aunque los ficheros mmproj no están en este repositorio y habría que obtenerlos del repositorio estático.
- Generación de texto en entornos con RAM limitada: la cuantización IQ1_S (2,4 GB) permite ejecutar el modelo en máquinas con 8 GB de RAM en CPU, útil para pruebas de integración o para entornos embebidos donde el espacio es crítico.
- Fine-tuning posterior sobre GGUF: el fichero imatrix incluido permite generar cuantizaciones propias adaptadas a un dominio concreto, lo que resulta útil para equipos que quieran ajustar el equilibrio tamaño/calidad a su caso de uso.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (según tamaño de cuantización): IQ1_S ≈ 2,4 GB; IQ2_M ≈ 2,7 GB; IQ3_M ≈ 3,2 GB; IQ4_XS ≈ 3,4 GB; Q4_K_M ≈ 3,5 GB; Q5_K_M ≈ 3,7 GB; Q6_K ≈ 3,9 GB. Añadir aproximadamente 1-2 GB adicionales para el contexto KV cache según la longitud de contexto configurada.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090; en el segmento profesional, A100 o H100 para servir varias instancias o contextos largos. Para las cuantizaciones Q4 en adelante, una GPU de 8 GB es suficiente.
- Cabe en GPU de consumo: sí, desde GPUs de 6 GB (IQ1_S, IQ2_M) hasta 8 GB (Q4_K_M, IQ4_XS). Las cuantizaciones Q5 y Q6 requieren 8 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este formato, por lo que no se recomiendan sin conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Como referencia orientativa, un modelo de 4-5 mil millones de parámetros en Q4_K_M en una RTX 4090 suele generar decenas de tokens por segundo, pero no se aportan mediciones verificadas para este modelo concreto.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoría (modelos de 4-5 mil millones de parámetros en GGUF), por lo que no es posible establecer una comparación rigurosa sin inventar cifras.

## Limitaciones y advertencias
- El ajuste "uncensored" elimina total o parcialmente los mecanismos de rechazo del modelo original; esto puede producir contenido ofensivo, ilegal o peligroso y traslada al usuario toda la responsabilidad sobre el filtrado y la moderación en producción.
- No se documenta la licencia del modelo base ni de las cuantizaciones; antes de un uso comercial es imprescindible verificar la licencia de AgenticMonarch/Gemma-4-E2B-Uncensored y, en su caso, la de la familia Gemma original.
- Solo se declara inglés; el rendimiento en castellano u otros idiomas no está verificado y probablemente sea deficiente.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de benchmarks, por lo que no hay evidencia sobre la tasa de alucinación del modelo base ni del efecto de la cuantización.
- Las cuantizaciones IQ1 e IQ2 (2,4-2,7 GB) degradan notablemente la calidad; la propia model card las describe como "for the desperate" o "mostly desperate". No son recomendables para producción.
- El repositorio no incluye los ficheros mmproj; si se necesitan las capacidades de visión, hay que acudir al repositorio estático mradermacher/Gemma-4-E2B-Uncensored-GGUF.
- El repositorio ocupa 73,3 GB en total por acumular todas las cuantizaciones; conviene descargar solo el fichero necesario.
- No hay información sobre el contexto máximo soportado, lo que impide planificar aplicaciones con ventanas largas sin pruebas empíricas previas.
- El modelo base tiene 0 "likes" y una fecha de creación de diciembre de 2026 en los metadatos, lo que sugiere un proyecto muy reciente y sin validación comunitaria extensa.

## Enlaces
- Repositorio de cuantizaciones i1: https://huggingface.co/mradermacher/Gemma-4-E2B-Uncensored-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Gemma-4-E2B-Uncensored-GGUF
- Modelo base: https://huggingface.co/AgenticMonarch/Gemma-4-E2B-Uncensored
- Página de overview del cuantizador: https://hf.tst.eu/model#Gemma-4-E2B-Uncensored-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de tipos de cuantización (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
