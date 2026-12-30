# GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive

## Resumen

Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive es un derivado comunitario no oficial publicado por GCSA-AiLab sobre el modelo Qwen/Qwen3.8-Flash-Next-FP8. Se trata de un archivo que agrupa versiones cuantizadas en MLX (4bit, 6bit y 8bit) de un modelo multimodal de tipo mezcla de expertos (MoE) con capacidad de visión y lenguaje, junto con un componente MTP separado para predicción de múltiples tokens. El autor aplica una modificación experimental de "abliteration" (reducción del comportamiento de rechazo) y distribuye el resultado como archivo único de gran tamaño para su uso en Apple Silicon mediante MLX.

El modelo base es experimental y anticipa la arquitectura de Qwen4: incorpora atención dispersa por bloques para reducir el coste computacional en entradas largas, y soporta análisis de código entre documentos, interpretación de gráficas y vídeo, llamadas a herramientas y esfuerzo de razonamiento ajustable. La versión archivada no introduce capacidades nuevas, sino que empaqueta variantes cuantizadas y modificadas de los pesos originales, lo que la convierte en un recurso interesante para investigación y evaluación en equipos con hardware Apple, pero con advertencias serias de seguridad y licencia.

Por su naturaleza de derivado comunitario con filtrado de seguridad degradado, no es apto para despliegues comerciales directos ni para entornos públicos sin revisión humana. La licencia upstream (Qwen Community License 1.0) impone condiciones adicionales al uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, 48 capas; atención dispersa por bloques; componente MTP separado |
| Parametros totales | 125B en el backbone de lenguaje; 51B adicionales en embeddings n-gram; 4B en el módulo MTP (según especificación upstream) |
| Parametros activos | 6B por token en el backbone de lenguaje |
| Longitud de contexto | 262.144 tokens nativamente; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | MLX 4bit, 6bit y 8bit (el archivo incluye las tres variantes); MTP en precisión original |
| Idiomas soportados | Multilingüe (el listado no especifica idiomas concretos) |
| Licencia | qwen-community-license-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | Safetensors cuantizados en formato MLX; repositorio de 424,1 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer multimodal de mezcla de expertos de 48 capas con 125B parámetros totales en el backbone de lenguaje y 6B activos por token. Incluye dos componentes añadidos: 51B parámetros en embeddings n-gram y 4B en un módulo de predicción de múltiples tokens (MTP), que en este derivado conserva su precisión original y no es consumido por el cargador `qwen4_exp` de MLX según la model card.

La innovación arquitectónica del modelo base es una atención dispersa que selecciona pasajes relevantes por bloques pequeños, reduciendo el coste de procesar entradas largas y permitiendo ventanas de 262.144 tokens nativas, ampliables a 1.000.000 con YaRN. El derivado comunitario aplica "abliteration" sobre el checkpoint FP8 original mediante la herramienta abliterix, modificando los pesos para reducir el comportamiento de rechazo. No se dispone de información sobre datos de entrenamiento, composición del dataset, tokens procesados ni métodos de alineación (RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con esfuerzo ajustable (el modelo puede variar la profundidad de razonamiento según la tarea).
- Comprensión multimodal: entradas de texto, imagen y vídeo; salidas de texto, código o peticiones de llamada a herramientas.
- Capacidad de visión-lenguaje (pipeline `image-text-to-text`), incluyendo interpretación de gráficas y vídeo.
- Análisis de código entre documentos.
- Soporte de tool calling / function calling.
- Capacidades multilingües (sin lista detallada de idiomas en la información disponible).
- Módulo MTP opcional para decodificación especulativa o predicción de múltiples tokens (no integrado aún en el cargador MLX `qwen4_exp`).
- Reducción experimental del comportamiento de rechazo (abliteration), lo que cambia la respuesta ante solicitudes sensibles.

## Casos de uso

- **Investigación sobre seguridad y comportamiento de rechazo**: el derivado permite estudiar cómo varía el modelo al eliminar parcialmente sus mecanismos de filtrado, comparando las versiones 4bit, 6bit y 8bit en un entorno controlado.
- **Evaluación de cuantización en Apple Silicon**: las tres variantes permiten medir degradación de calidad frente a las capacidades del modelo base en equipos con memoria unificada (por ejemplo, Mac Studio de 128 GB o más).
- **Análisis de código y documentación extensa**: la ventana nativa de 262.144 tokens y la atención dispersa permiten revisar repositorios y conjuntos de documentos largos sin trocear en exceso.
- **Interpretación de gráficas e imagen técnica**: uso del pipeline image-text-to-text para describir gráficas, diagramas o vídeos en flujos de análisis exploratorio.
- **Prototipado de agentes con tool calling**: el soporte de llamadas a herramientas y razonamiento ajustable encaja en prototipos de agentes de múltiples pasos en entornos de laboratorio.
- **Estudios académicos sobre arquitecturas MoE multimodales**: el modelo base sirve como piloto de la arquitectura prevista para Qwen4, útil para benchmarks de atención dispersa en contexto largo.
- **Desarrollo de herramientas de cuantización MLX**: el archivo actúa como referencia para validar cargadores y pipeline de conversión en proyectos comunitarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM (o memoria unificada) muy elevada: el repositorio completo ocupa 424,1 GB. Cada variante seleccionada individualmente reduce el espacio descargado, pero el backbone de 125B parámetros más los componentes adicionales exigen memoria de un orden muy superior al de una GPU de consumo estándar.
- GPU recomendadas: Apple Silicon de gama alta con memoria unificada amplia (por ejemplo, Mac Studio M2/M3 Ultra de 128-192 GB) es el objetivo natural dado el formato MLX. En GPUs NVIDIA, transformadores como A100 o H100 de 80 GB no cubren el modelo completo sin descarga a disco (offloading) ni cuantización agresiva adicional.
- GPU de consumo (RTX 4090 de 24 GB): no cabe con el tamaño descrito; requeriría cuantizaciones y particionado que no están documentados en la información disponible.
- Opciones de despliegue: MLX (cargador `qwen4_exp`, con la limitación de que no consume el módulo MTP); vLLM, llama.cpp, Ollama y TGI no aparecen documentados en la información proporcionada para este derivado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-FP8 (upstream) | 125B MoE (6B activos) + 51B n-gram + 4B MTP | 262.144 (1M con YaRN) | Qwen Community License 1.0 | FP8 safetensors | Modelo original sin abliteration ni cuantización MLX |
| Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive (este) | Los mismos que upstream | Los mismos que upstream | Qwen Community License 1.0 | MLX 4bit/6bit/8bit + MTP | Derivado comunitario con abliteration |
| Qwen3.8-Flash-Next-FP8-Abliterated-MLX-4bit / 6bit / 8bit | Los mismos que upstream | Los mismos que upstream | Qwen Community License 1.0 | MLX en una sola cuantización | Variantes individuales del archivo |
| Otros derivados comunitarios de Qwen3.8 | No disponibles | No disponibles | No disponibles | No disponibles | No existen datos en la búsqueda proporcionada |

No hay datos de benchmarks ni de modelos comparables de otras familias en la información disponible.

## Limitaciones y advertencias

- El filtrado de seguridad está significativamente reducido por la abliteration: puede generar contenido sensible o controvertido y no es adecuado para públicos generales, menores ni aplicaciones con requisitos altos de seguridad.
- Se recomienda uso en investigación, pruebas o entornos controlados; no para producción directa ni aplicaciones comerciales de cara al público sin revisión humana.
- Los cambios experimentales en el comportamiento de rechazo pueden alterar salvaguardas existentes; los usuarios deben validar las salidas y las medidas de seguridad antes de usar el modelo.
- El cargador MLX `qwen4_exp` no consume el módulo MTP, por lo que la capacidad de predicción de múltiples tokens no está operativa con ese pipeline.
- El tamaño del repositorio (424,1 GB) implica riesgo de descargar el conjunto completo si no se selecciona una variante concreta.
- La licencia Qwen Community License 1.0 impone condiciones adicionales al uso comercial; el usuario debe revisar los términos upstream.
- Es un derivado no oficial: no hay garantía de soporte, mantenimiento ni verificabilidad por parte de Qwen.
- La información no detalla sesgos concretos, idiomas soportados ni degradación de calidad por cuantización.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive)
- [Variante 4bit](https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-4bit)
- [Variante 6bit](https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit)
- [Variante 8bit](https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-8bit)
- [Componente MTP](https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-MTP)
- [Modelo base Qwen/Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)
- [Modelo base Qwen/Qwen3.8-Flash-Next-FP8](https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8)
- [Configuración oficial](https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/main/config.json)
- [Licencia Qwen Community License 1.0](https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE)
- [Guía de uso en inglés](https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/blob/main/docs/en.md)
- [Guía de uso en chino simplificado](https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/blob/main/docs/zh-CN.md)
- [Guía de uso en chino tradicional](https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/blob/main/docs/zh-TW.md)
- [Guía de uso en japonés](https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/blob/main/docs/ja.md)
- [Guía de uso en coreano](https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/blob/main/docs/ko.md)
- [Guía de uso en francés](https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/blob/main/docs/fr.md)
- [Guía de uso en portugués](https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/blob/main/docs/pt.md)
- [Detalles técnicos (inglés)](https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/blob/main/docs/technical-en.md)
- [Detalles técnicos (chinés simplificado)](https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/blob/main/docs/technical-zh-CN.md)
