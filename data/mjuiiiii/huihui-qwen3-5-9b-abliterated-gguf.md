# mjuiiiii/Huihui-Qwen3.5-9B-abliterated-GGUF

## Resumen

Huihui-Qwen3.5-9B-abliterated-GGUF es una reedición en formato GGUF de un modelo derivado de Qwen3.5-9B, distribuida por el usuario mjuiiiii a partir del repositorio huihui-ai/Huihui-Qwen3.5-9B-abliterated. Se trata de una versión "abliterated" (sin censura) del modelo Qwen3.5-9B de Alibaba, cuantizada en múltiples precisiones para su ejecución local con llama.cpp y motores compatibles.

El modelo cuenta con 8.953.803.264 parámetros (aproximadamente 9B) y se presenta con licencia Apache 2.0, idioma declarado inglés y una ventana de contexto que no aparece documentada en la información disponible. Su relevancia radica en que permite ejecutar un modelo de razonamiento y conversación de tamaño medio en hardware de consumo, con la particularidad de que su proceso de abliteración elimina las capas de rechazo típicas del modelo base.

El paquete incluye 12 cuantizaciones GGUF estáticas (Q2_K a f16) más dos variantes mmproj para capacidades multimodales, lo que facilita su despliegue en entornos locales con distintos presupuestos de memoria. El repositorio ocupa 82,6 GB en total y el autor declara que soporta endpoints compatibles con la API estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles de capas no disponibles) |
| Parámetros totales | 8.953.803.264 (≈9B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj Q8_0 y f16 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors de referencia en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-9B, un transformer de aproximadamente 9.000 millones de parámetros desarrollado por Alibaba. La variante distribuida aquí es el resultado de un proceso de abliteración aplicado por huihui-ai, técnica que modifica los pesos de las capas de atención y de las proyecciones MLP para eliminar las direcciones asociadas al rechazo, produciendo un modelo que responde sin las restricciones habituales de seguridad.

Las cuantizaciones disponibles fueron generadas por mradermacher mediante cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf) y no mediante cuantización con imatrix; las variantes con pesos imatriz están en un repositorio separado (mradermacher/Huihui-Qwen3.5-9B-abliterated-i1-GGUF). No se indica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste con RLHF o DPO. Los archivos mmproj sugieren que el modelo base incorpora capacidad multimodal de entrada visual, aunque la información disponible no detalla el codificador de visión.

## Capacidades

- Generación de texto conversacional en inglés con formato de chat (tipo conversacional).
- Razonamiento y flujo multi-paso, heredado de la línea Qwen3.5.
- Capacidad multimodal de entrada (procesamiento de imágenes mediante los archivos mmproj Q8_0 y f16).
- Comportamiento sin censura gracias a la abliteración, con menor tasa de rechazos en contenido sensible.
- Soporte de endpoints compatibles con la API del Hub (tag endpoints_compatible).
- No se documentan en la información disponible: tool calling, function calling, modo de razonamiento explícito con etiquetas think, capacidades de audio ni idiomas distintos del inglés.

## Casos de uso

- Generación de texto local en escritorio: con cuantizaciones Q4_K_M de 5,7 GB o Q5_K_M de 6,6 GB puede ejecutarse en un equipo con 8 GB de RAM/VRAM sin GPU dedicada, útil para prototipos de chat offline.
- Procesamiento de datos sensibles en local: al ejecutarse con llama.cpp no requiere enviar datos a la nube, aplicable a la extracción y resumen de documentos privados.
- Investigación sobre seguridad y alineación: la eliminación de las capas de rechazo permite estudiar el comportamiento del modelo ante prompts que el modelo base rechazaría, como análisis de jailbreaks o evaluación de sesgos.
- Redacción creativa sin restricciones: escritura de ficción o guiones con contenido maduro donde el modelo base aplica filtros.
- Evaluación comparativa de cuantizaciones: el paquete permite medir la pérdida de calidad de Q2_K (3,7 GB) frente a Q8_0 (9,6 GB) en dominios concretos mediante la URL de la gráfica de perplejidad incluida en la model card.
- Despliegue en entornos sin GPU: la cuantización Q2_K permite inferencia en Raspberry Pi o servidores con 4 GB de RAM, aunque con calidad degradada.
- Uso como base para ajuste fino o destilación experimental: al estar en Apache 2.0, se puede redistribuir o modificar sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye una referencia externa a una gráfica de perplejidad por tipo de cuantización (imagen alojada en nethype.de) y un análisis de Artefact2 sobre calidades de cuantización, sin valores numéricos concretos.

## Requisitos de hardware

- VRAM/RAM estimada según cuantización (tamaños de archivo): Q2_K ≈ 3,7 GB; Q3_K_S ≈ 4,4 GB; Q3_K_M ≈ 4,7 GB; Q3_K_L ≈ 4,9 GB; IQ4_XS ≈ 5,2 GB; Q4_K_S ≈ 5,4 GB; Q4_K_M ≈ 5,7 GB; Q5_K_S ≈ 6,4 GB; Q5_K_M ≈ 6,6 GB; Q6_K ≈ 7,5 GB; Q8_0 ≈ 9,6 GB; f16 ≈ 18,0 GB. Añadir 0,7–1,0 GB si se usa el mmproj multimodal y ~1–2 GB para la caché KV según contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100/H100 para f16. Todas las cuantizaciones hasta Q6_K caben en GPUs de consumo de 8–12 GB; Q8_0 requiere 12 GB aproximadamente.
- Consumer GPU: sí, desde una RTX 3060 (12 GB) para Q4_K_M en delante; con 8 GB caben hasta Q5_K_M; con 4–6 GB solo las cuantizaciones Q2–Q3.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, LM Studio, KoboldCpp y cualquier motor compatible con GGUF. La etiqueta endpoints_compatible indica compatibilidad con endpoints tipo TGI/API estándar.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Huihui-Qwen3.5-9B-abliterated-GGUF | ≈9B | no disponible | Apache 2.0 | GGUF (este repositorio) |
| Qwen3.5-9B (base) | ≈9B | no disponible | Apache 2.0 | Hugging Face (formato original) |
| mradermacher/Huihui-Qwen3.5-9B-abliterated-i1-GGUF | ≈9B | no disponible | Apache 2.0 | GGUF con cuantización imatrix |
| huihui-ai/Huihui-Qwen3.5-9B-abliterated | ≈9B | no disponible | Apache 2.0 | Modelo fuente sin cuantizar |

Las dos variantes GGUF comparadas son equivalentes en calidad base; la diferencia estriba en que las cuantizaciones con imatrix (repositorio i1) suelen ofrecer mejor perplejidad para el mismo tamaño que las estáticas de este repositorio.

## Limitaciones y advertencias

- El proceso de abliteración reduce los filtros de seguridad del modelo base, por lo que puede generar contenido ofensivo, peligroso o ilegal; su uso en producción exige filtros propios.
- Riesgo de alucinación inherente a un modelo de 9B; las respuestas sobre hechos históricos o datos numéricos deben verificarse.
- El modelo declara únicamente inglés; el rendimiento en castellano u otros idiomas no está garantizado y puede ser degradado.
- No se documenta la longitud de contexto: no asumir ventanas largas superiores a las del modelo base sin verificarlo.
- Las cuantizaciones Q2_K y Q3_K_S son de baja calidad (la propia card admite "lower quality" en Q3_K_M); para producción se recomienda Q4_K_M o superior.
- La licencia Apache 2.0 proviene del modelo base Qwen3.5-9B; al tratarse de un derivado modificado por terceros (huihui-ai y mjuiiiii), conviene revisar el cumplimiento de las condiciones de atribución.
- Con descargas 0 y 1 like en el momento de la consulta, el repositorio no tiene validación comunitaria; en producción es más prudente usar el modelo original o el repositorio de mradermacher.
- Existe una discrepancia entre el ID del repositorio (mjuiiiii) y los archivos referenciados en la model card (mradermacher), que apuntan a otro repositorio; hay que verificar la integridad de los archivos descargados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mjuiiiii/Huihui-Qwen3.5-9B-abliterated-GGUF
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Licencia del modelo Qwen: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Repositorio de referencia en la model card: https://huggingface.co/mradermacher/Huihui-Qwen3.5-9B-abliterated-GGUF
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Huihui-Qwen3.5-9B-abliterated-i1-GGUF
- Vista general de descargas: https://hf.tst.eu/model#Huihui-Qwen3.5-9B-abliterated-GGUF
- Guía de uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de perplejidad por cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Análisis de tipos de cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
