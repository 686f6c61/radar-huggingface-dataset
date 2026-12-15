# GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-oMLX

## Resumen

Hy4-Flash-Uncensored-GGUF-oMLX es una distribución cuantizada en formato GGUF del modelo Hy4-Flash-Uncensored, un derivado de Tencent Hy4 Flash publicado por GCSA-AiLab. El modelo base ha sido sometido a un proceso de "abliteration" (eliminación selectiva de direcciones de rechazo en los pesos) y lleva fusionada una LoRA denominada ARA. El repositorio ofrece dos precisiones de cuantización (Q4_K_M y Q8_0) junto con un proyector de visión (`mmproj`) para entrada de imagen.

El modelo declara 218.938.353.741 parámetros según los metadatos del Hub (aproximadamente 219 mil millones) y un tamaño de repositorio de 395,3 GB, lo que refleja que las dos cuantizaciones se distribuyen en nueve partes cada una. Soporta inglés y chino, y está etiquetado como `text-generation` con capacidades conversacionales. Su relevancia radica en ser una variante sin filtros de rechazo de un modelo de gran escala, orientada a casos de uso donde se requiere menor censura en las respuestas, aunque ello conlleva riesgos de seguridad que el propio autor advierte.

La información pública disponible es limitada: no se detallan datos de entrenamiento, benchmarks ni arquitectura interna más allá de referencias a "Hy4 Flash" y "Engram".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de Tencent Hy4 Flash; el autor menciona soporte "Engram") |
| Parámetros totales | 218.938.353.741 (según metadatos del Hub) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M, Q8_0 (ambas en 9 partes GGUF) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | other (Tencent Hy License) |
| Formato de pesos | GGUF (con proyector de visión `mmproj` en GGUF) |

## Arquitectura y entrenamiento

No se proporciona información detallada sobre la arquitectura interna del modelo base Tencent Hy4 Flash en la documentación disponible. La model card indica que se trata de un derivado de "Tencent Hy4 Flash" con una LoRA fusionada denominada ARA, y que el runtime debe soportar "Hy4 Flash y Engram". El término "Engram" sugiere algún componente de memoria o tabla de embeddings adicional, pero no se especifica su naturaleza técnica.

El proceso de "abliteration" aplicado al modelo base consiste en modificar los pesos para reducir la tendencia del modelo a rechazar peticiones, lo que el autor describe explícitamente como un cambio que "puede debilitar las salvaguardas". No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Capacidad de entrada de imagen mediante el proyector `mmproj` incluido (el autor advierte que la inferencia de imagen requiere validación separada).
- Comportamiento "uncensored": el proceso de abliteration reduce los rechazos del modelo ante peticiones que el modelo base original podría declinar.
- Soporte de conversaciones multi-turno (etiqueta `conversational`).
- No se documenta soporte explícito de tool calling, function calling, agentes o modo de razonamiento extendido.
- No se documentan capacidades de audio.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo el proceso de abliteration afecta a la distribución de respuestas y a las tasas de rechazo, comparando con el modelo base original.
- Generación de contenido creativo sin restricciones temáticas: útil en entornos controlados de escritura de ficción donde se requiere explorar temas que los modelos alineados rechazan.
- Evaluación comparativa de cuantizaciones: las variantes Q4_K_M (150,363 GiB) y Q8_0 (216,830 GiB) permiten medir el impacto de la precisión en la calidad de salida para un modelo de ~219B parámetros.
- Procesamiento de documentos con entrada de imagen: el proyector `mmproj` habilita tareas de visión-lenguaje, aunque el autor recomienda validar la inferencia de imagen antes de usarla en producción.
- Experimentación con arquitecturas "Engram": el requisito de un runtime con soporte de Hy4 Flash y Engram lo convierte en un banco de pruebas para implementaciones de ese componente.
- Despliegue local en entornos con hardware de gran capacidad: las cuantizaciones GGUF permiten ejecutar el modelo con llama.cpp u otros backends compatibles, siempre que se disponga de memoria suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia por tamaño de archivo, la cuantización Q4_K_M ocupa 150,363 GiB (151,336 GiB con proyector) y la Q8_0 ocupa 216,830 GiB (217,803 GiB con proyector); el autor indica que el tamaño en disco excluye la memoria de runtime.
- GPU recomendadas: no disponible. Por el volumen de pesos, se requiere hardware de clase servidor con memoria agregada muy superior a la de cualquier GPU consumer individual.
- Cabe en GPU consumer: no, con los tamaños indicados no es viable en GPUs consumer (RTX 4090, etc.) en una sola unidad.
- Opciones de despliegue: llama.cpp y backends compatibles con GGUF; el autor menciona explícitamente oMLX y requiere un build con soporte de Hy4 Flash y Engram. No se confirma compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponible.
- Nota del autor: "una descarga correcta no garantiza que oMLX u otro backend pueda ejecutar este modelo".

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoría (modelos de ~219B parámetros en GGUF con abliteration) en la información disponible.

## Limitaciones y advertencias

- El proceso de abliteration debilita las salvaguardas del modelo; el autor advierte explícitamente de que "los cambios en el comportamiento de rechazo pueden debilitar las salvaguardas" y pide revisar la calidad y seguridad de las salidas para cada tarea.
- Riesgo de alucinación: no cuantificado en la documentación disponible.
- Idiomas limitados a inglés y chino; no se garantiza rendimiento en castellano.
- Licencia "other" (Tencent Hy License): es necesario revisar los términos del archivo LICENSE antes de cualquier uso comercial; el autor exige conservar avisos de licencia, copyright y atribución al redistribuir.
- El software de runtime tiene sus propios términos, independientes de la licencia del modelo.
- La inferencia de imagen requiere validación separada según el autor.
- No se documenta la longitud de contexto, lo que impide planificar aplicaciones que dependan de ventanas largas.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta, sin historial de validación comunitaria.
- El autor prohíbe explícitamente usar el modelo para causar daño o infringir la ley.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-oMLX
- Modelo base (no cuantizado): https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored
- Guía original del autor: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF/blob/401314e5a8d3ce2d6531d50792cc99022c3ef25e/README.md
- Archivos fuente (commit 401314e5): https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF/tree/401314e5a8d3ce2d6531d50792cc99022c3ef25e
- Licencia (Tencent Hy License): https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-oMLX/blob/main/LICENSE
