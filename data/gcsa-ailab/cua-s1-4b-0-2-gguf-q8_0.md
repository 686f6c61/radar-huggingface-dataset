# GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q8_0

## Resumen

cua-s1-4b-0.2-GGUF-Q8_0 es una cuantización en formato GGUF (Q8_0) del modelo multimodal cua-s1-4b-0.2, un vision-language model de 4.205.751.296 parámetros (~4,2 B) orientado a computer use, es decir, a la interacción con interfaces gráficas mediante capturas de pantalla. El modelo deriva de Qwen/Qwen3.5-4B, sobre el que se ha fusionado un LoRA multimodal de Cua-S1 (cua-ai/cua-s1-4b-0.2), de modo que el adaptador ya está integrado en los pesos publicados.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo de computer use con entrada de imagen y texto en backends compatibles con GGUF, sin necesidad de infraestructura de servidor. El repositorio incluye dos artefactos: el modelo cuantizado Q8_0 y un proyector de visión (mmproj) en F16, ambos necesarios para procesar capturas de pantalla. La licencia es Apache-2.0 y el pipeline declarado es image-text-to-text.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) derivado de Qwen3.5-4B con LoRA multimodal fusionado; no se detalla la arquitectura interna de la torre de visión |
| Parámetros totales | 4.205.751.296 (~4,2 B) según metadatos del Hub |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 (modelo) y F16 (proyector de visión mmproj) |
| Idiomas soportados | No disponible (la model card ofrece documentación en inglés, chino simplificado y tradicional, japonés, coreano, francés y portugués, pero no declara idiomas soportados por el modelo) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cua-s1-4b-0.2-multimodal-Q8_0.gguf y mmproj-cua-s1-4b-0.2-multimodal-F16.gguf) |

## Arquitectura y entrenamiento

El modelo es el resultado de fusionar un LoRA multimodal de Cua-S1 sobre la base Qwen/Qwen3.5-4B. La model card indica explícitamente que GCSA-AiLab realizó la fusión del LoRA multimodal en Qwen3.5-4B y que el adaptador ya está incluido en los pesos, por lo que no es necesario cargarlo por separado. El pipeline declarado (image-text-to-text) y la presencia de un proyector de visión F16 confirman una arquitectura vision-language con torre de visión conectada al modelo de lenguaje.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se especifica la arquitectura concreta de la torre de visión ni la resolución de imagen soportada. El único dato de entrenamiento indirecto es la existencia de un LoRA multimodal específico para computer use, lo que sugiere ajuste sobre tareas de interacción con interfaces gráficas.

## Capacidades

- Procesamiento de imagen y texto (image-text-to-text): el modelo acepta capturas de pantalla como entrada junto con instrucciones en lenguaje natural, siempre que se cargue el proyector de visión mmproj-F16 suministrado.
- Computer use: el ajuste LoRA está orientado a la interacción con interfaces gráficas, lo que incluye interpretar pantallas y generar acciones sobre ellas.
- Generación de texto conversacional: la etiqueta conversational está presente en los metadatos del Hub.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el dominio de computer use implica interacción secuencial, pero no se documenta el mecanismo.
- Capacidades multilingües: no disponible; no se declaran idiomas soportados.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas de escritorio: el modelo puede recibir capturas de pantalla de una aplicación y generar la siguiente acción a ejecutar, integrándose en un bucle de agente que captura pantalla, consulta al modelo y ejecuta la acción. Su tamaño de ~4,2 B permite ejecutarlo en local junto al agente.
- Agentes de navegación web: con el proyector de visión cargado, el modelo interpreta el estado visual de una página y propone clics o entradas de texto, útil en pipelines de automatización de pruebas end-to-end sobre interfaces web.
- Asistentes de soporte con evidencia visual: el modelo puede analizar una captura enviada por un usuario y describir el estado de la interfaz o sugerir pasos de resolución, aprovechando la entrada image-text-to-text.
- Verificación visual en CI/CD: en pipelines de integración continua, el modelo puede revisar capturas de pantalla generadas tras un despliegue y detectar regresiones visuales o estados de error en la interfaz.
- Extracción de información de pantallas: a partir de una captura de una aplicación o panel, el modelo puede transcribir y estructurar los datos visibles en texto para alimentar sistemas posteriores.
- Prototipado local de agentes de computer use: al estar en GGUF Q8_0 y con licencia Apache-2.0, es adecuado para experimentar en estaciones de trabajo sin GPU de datacenter, validando flujos de agente antes de escalar a modelos mayores.
- Documentación y tutoriales asistidos: el modelo puede generar descripciones paso a paso de una interfaz a partir de capturas, útil para documentación técnica de software.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo del modelo Q8_0 ocupa aproximadamente 4,801 GiB según la model card, a lo que se suma el proyector de visión F16; se estima un consumo de VRAM en el entorno de 5 a 6 GB para el modelo y el proyector, sin contar la caché KV, que depende del contexto y no está documentada.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, el modelo es apto para GPU de consumo con 8 GB o más de VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más (por ejemplo, RTX 3060 8 GB, RTX 4060 8 GB, RTX 4070 y superiores), aunque no hay confirmación oficial en la model card.
- Opciones de despliegue: la model card menciona oMLX como backend de descarga y ejecución, y advierte de que es necesario un backend que soporte la visión de Qwen3.5 y cargue el proyector F16 suministrado. No se confirma compatibilidad con llama.cpp, Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La comparación se limita a los datos estructurales disponibles:

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| cua-s1-4b-0.2-GGUF-Q8_0 | ~4,2 B | No disponible | Apache-2.0 | GGUF Q8_0 + mmproj F16 | Derivado de Qwen3.5-4B con LoRA multimodal de computer use fusionado |
| Qwen/Qwen3.5-4B | No disponible en esta información | No disponible | No disponible en esta información | No disponible en esta información | Modelo base declarado |
| cua-ai/cua-s1-4b-0.2 | No disponible en esta información | No disponible | No disponible en esta información | No disponible en esta información | Modelo fuente del LoRA multimodal |

No se han identificado en la información disponible otros modelos de computer use de tamaño comparable con datos verificables para comparar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al derivar de Qwen3.5-4B, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinación: no se cuantifica; en tareas de computer use, la generación de acciones incorrectas sobre la interfaz es un riesgo operativo relevante que debe mitigarse con validación y límites de ejecución.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada y los idiomas soportados no se declaran; no se puede asumir un rendimiento multilingüe homogéneo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card exige seguir los términos upstream y las leyes aplicables, y conservar avisos de licencia, copyright y atribución al redistribuir. El software de ejecución tiene sus propios términos.
- Caveats para producción: la model card advierte de que un tamaño en disco no incluye la memoria en tiempo de ejecución y de que una descarga correcta no garantiza que oMLX u otro backend pueda ejecutar el modelo. Es imprescindible cargar el proyector mmproj-F16 junto al modelo para la entrada de imagen; sin él, el modelo no procesa capturas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-16, por lo que no hay evidencia pública de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q8_0
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo fuente cua-ai/cua-s1-4b-0.2: https://huggingface.co/cua-ai/cua-s1-4b-0.2
- Licencia Apache-2.0 del repositorio: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q8_0/blob/main/LICENSE
- Repositorio Cua-S1 en GitHub: https://github.com/trycua/cua/tree/main/libs/cua-s1
- Guía original (GGUF-MLX): https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX/blob/8126d80c5b8870a788955afd229ea1758c3afc7d/README.md
- Archivos fuente (GGUF-MLX, commit 8126d80c): https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX/tree/8126d80c5b8870a788955afd229ea1758c3afc7d
- Provenance: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX/blob/8126d80c5b8870a788955afd229ea1758c3afc7d/provenance.json
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q8_0/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q8_0/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q8_0/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q8_0/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q8_0/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q8_0/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q8_0/blob/main/docs/pt.md
