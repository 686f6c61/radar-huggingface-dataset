# cutepanda2025/mmbu-track3

## Resumen

mmbu-track3 es un modelo de vision y lenguaje (VLM) de investigación desarrollado por el equipo Learning Curve para la competición MMBU Track 3, construido como un ajuste fino del modelo Qwen/Qwen3.5-2B. Está especializado en responder preguntas sobre imágenes de microscopía, un nicho técnico donde los modelos generalistas suelen rendir peor por la naturaleza de las figuras científicas.

El modelo parte de la arquitectura Qwen3.5 en su variante multimodal, con un total de 2.213.241.664 parámetros almacenados y un checkpoint mixto en BF16 fusionado en formato safetensors. Se distribuye bajo licencia Apache-2.0, lo que permite uso comercial y modificación, si bien el propio autor lo restringe explícitamente a fines de investigación.

Su relevancia radica en ser un ejemplo de ajuste fino aplicado a un dominio científico concreto (microscopía en artículos de acceso abierto) sobre un modelo base de solo 2B de parámetros, lo que lo hace viable para experimentación en hardware de consumo. El conjunto de datos de ajuste fino es muy pequeño, por lo que sus capacidades fuera del dominio de entrenamiento son desconocidas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 vision-language model (multimodal) |
| Parámetros totales | 2.213.241.664 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoint posto en BF16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint BF16 fusionado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal Qwen3.5 de su base Qwen/Qwen3.5-2B, con un total de 2.213.241.664 parámetros almacenados y un tamaño de repositorio de 4,4 GB. El checkpoint se distribuye como modelo fusionado en BF16 y formato safetensors. No se documenta en la información disponible si la arquitectura incorpora mecanismos de atención lineal, decodificación especulativa ni detalles del decoder de visión.

El ajuste fino se realizó a partir de imágenes extraídas de artículos científicos con licencia CC BY 4.0 mediante la herramienta Paperclip. El cuaderno de entrenamiento filtró los registros de artículos utilizando la información de licencia de Crossref y excluyó las imágenes no disponibles. No se especifica el número de ejemplos, el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El propio autor advierte que el conjunto de ajuste fino es muy pequeño.

## Capacidades

- Respuesta a preguntas visuales (visual question answering) sobre imágenes, con especialización declarada en imágenes de microscopía.
- Generación de texto en inglés a partir de entrada multimodal.
- Comprensión de figuras científicas procedentes de artículos con licencia CC BY 4.0.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos del Hub.
- Modos especiales (thinking mode, audio, etc.): no disponible.

## Casos de uso

- Análisis exploratorio de figuras de microscopía en artículos científicos: el modelo puede responder preguntas sobre el contenido de una imagen extraída de una publicación, útil para prototipos de revisión bibliográfica asistida.
- Extracción de información de figuras en repositorios de acceso abierto: dado que el entrenamiento usó imágenes CC BY 4.0 filtradas por licencia, encaja en pipelines de curación de datos científicos.
- Prototipado de asistentes de laboratorio en fase de investigación: con 2B de parámetros y licencia Apache-2.0, sirve como base para experimentos académicos sobre VQA en dominios biomédicos.
- Benchmarking de ajuste fino multimodal: como ejemplo reproducido de fine-tuning sobre Qwen3.5-2B, útil para comparar metodologías de adaptación de VLM pequeños.
- Evaluación de modelos en hardware de consumo: su tamaño permite ejecutar pruebas de VQA en una GPU de gama media para validar hipótesis antes de escalar a modelos mayores.
- Docencia y formación en VLM: su licencia permisiva y tamaño reducido facilitan su uso en cursos y talleres sobre modelos multimodales, siempre con las advertencias de precisión del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4,4 GB en BF16 según el tamaño del repositorio; en cuantización de 8 bits podría reducirse a unos 2,2-2,5 GB y en 4 bits a unos 1,2-1,5 GB, aunque no se ofrecen cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para BF16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son opciones viables.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 6 GB o más en BF16 y en tarjetas de 4 GB con cuantización.
- Opciones de despliegue: al ser un modelo multimodal en safetensors, los marcos habituales para VLM (por ejemplo, Transformers con el procesador de Qwen3.5) son la vía natural; la compatibilidad con vLLM, llama.cpp u Ollama no está confirmada en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cutepanda2025/mmbu-track3 | 2.213.241.664 | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (modelo base) | ~2B | no disponible | no disponible en la información | Apache-2.0 | Hugging Face |
| Alternativas VQA de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable identificable en la información disponible es el modelo base Qwen/Qwen3.5-2B, del que mmbu-track3 es un ajuste fino especializado en microscopía; no se dispone de datos de rendimiento comparativo ni de otras alternativas de la misma categoría.

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo es solo para investigación y experimentación, y no para uso clínico, diagnóstico ni decisiones de tratamiento.
- El conjunto de ajuste fino es muy pequeño, por lo que el rendimiento en imágenes, poblaciones, modalidades y tareas distintas de las de entrenamiento es desconocido.
- Puede producir respuestas incorrectas, incompletas o mal formateadas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: el autor advierte de posibles respuestas incorrectas, aunque no se cuantifica.
- Limitaciones de idioma: solo inglés según los metadatos del Hub.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la recomendación del autor restringe el uso a investigación; conviene respetar esa advertencia en producción.
- El modelo tiene 0 descargas y 0 likes en el Hub, sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/cutepanda2025/mmbu-track3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
