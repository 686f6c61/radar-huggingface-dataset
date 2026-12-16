# GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q4_K_M

## Resumen

Inkling-2-Mini-Uncensored-GGUF-Q4_K_M es una cuantización GGUF en formato Q4_K_M del modelo multimodal Inkling-2-Mini, publicado por el usuario GCSA-AiLab y derivado del modelo base `thinkingmachines/Inkling-2-Mini`. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidad image-text-to-text, es decir, acepta entradas de texto e imagen y genera texto. La variante "Uncensored" indica que se ha modificado el comportamiento de rechazo del modelo original, presumiblemente mediante técnicas de abliteration (la etiqueta `abliterix` aparece en los metadatos).

El repositorio contiene únicamente los pesos cuantizados en Q4_K_M (aproximadamente 16,875 GiB de descarga) junto con un proyector de visión en BF16 (`mmproj-Inkling-2-Mini-BF16.gguf`), necesario para el procesamiento de imágenes. Los metadatos del Hub indican 26.070.385.152 parámetros totales en los pesos completos del modelo base, lo que sitúa al modelo en la categoría de ~26B parámetros, aunque al ser MoE el número de parámetros activos no está disponible en la información proporcionada.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal MoE de ~26B parámetros en hardware de consumo mediante cuantización Q4_K_M y llama.cpp, con licencia Apache-2.0. No obstante, la modificación del comportamiento de rechazo introduce consideraciones de seguridad importantes para despliegues en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), multimodal image-text-to-text |
| Parametros totales | 26.070.385.152 (metadatos del Hub, pesos completos del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única incluida en este repositorio); proyector de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión GGUF BF16 |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` emplea una arquitectura MoE según las etiquetas del repositorio (`moe`, `multimodal`, `image-text-to-text`). La variante aquí descrita es una cuantización Q4_K_M realizada con llama.cpp, que reduce el tamaño de los pesos a aproximadamente 16,875 GiB para permitir la inferencia en hardware con menos memoria. Se incluye un proyector de visión separado (`mmproj-Inkling-2-Mini-BF16.gguf`) que debe cargarse junto al modelo para habilitar la entrada de imágenes.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La etiqueta `abliterix` y el sufijo "Uncensored" sugieren que se ha aplicado una modificación post-entrenamiento para reducir los comportamientos de rechazo del modelo original, pero no se especifica la metodología exacta. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational`).
- Procesamiento multimodal image-text-to-text: acepta imágenes junto con texto y genera respuestas de texto.
- Arquitectura MoE, lo que en principio permite un coste computacional por token inferior al de un modelo denso del mismo tamaño total (aunque el número de parámetros activos no está disponible).
- Comportamiento de rechazo reducido ("Uncensored"), lo que amplía el rango de respuestas generadas pero debilita las salvaguardas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el repositorio incluye documentación en inglés, chino simplificado, chino tradicional, japonés, coreano, francés y portugués, pero no se especifican los idiomas soportados por el modelo.
- Modo de razonamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Análisis de imágenes en local: el modelo puede recibir una imagen y un prompt de texto para describir, clasificar o extraer información de la imagen, ejecutándose íntegramente en hardware local mediante llama.cpp con el proyector de visión BF16.
- Asistente conversacional multimodal en estación de trabajo: con ~16,875 GiB de pesos en Q4_K_M, puede desplegarse en equipos con GPU de consumo de gama alta o Apple Silicon con memoria unificada suficiente, ofreciendo conversaciones multi-turno con entrada de imagen.
- Procesamiento de documentos escaneados: combinando entrada de imagen y texto, puede extraer y resumir contenido de capturas, formularios o páginas escaneadas en flujos de trabajo locales sin enviar datos a la nube.
- Investigación sobre alineación y seguridad: la variante "Uncensored" permite estudiar el comportamiento de modelos con salvaguardas debilitadas, comparando respuestas frente al modelo base original en tareas de evaluación de refusal.
- Prototipado de aplicaciones de visión por computador asistidas por lenguaje: integración en pipelines de llama.cpp para tareas de captioning, VQA (visual question answering) o moderación de contenido de imagen en entornos de desarrollo.
- Evaluación comparativa de cuantizaciones: al ser una cuantización Q4_K_M de un modelo MoE multimodal, sirve para medir la degradación de calidad frente a los pesos completos en tareas de imagen-texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,875 GiB solo para los pesos del modelo en Q4_K_M, más el proyector de visión BF16 y la memoria de contexto/KV cache. En la práctica se recomienda disponer de al menos 20-24 GB de VRAM o memoria unificada para contexto moderado.
- GPU recomendadas: no hay datos específicos del autor; por tamaño, encajan GPU con 24 GB o más (RTX 3090, RTX 4090, A6000) o Apple Silicon con memoria unificada de 32 GB o superior. GPU de datacenter como A100 (40/80 GB) y H100 permiten mayor contexto y throughput.
- Cabe en consumer GPU: sí, en GPU de consumo con 24 GB o más (RTX 3090/4090) con contexto limitado; en GPU de 16 GB no cabe en Q4_K_M junto con el proyector y el contexto.
- Opciones de despliegue: llama.cpp (librería declarada en el repositorio), oMLX (mencionado en la model card), y cualquier backend compatible con GGUF y con soporte para Inkling 2 Mini y su proyector de visión BF16. Se requiere una build de llama.cpp que soporte el modelo y el proyector.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de esta cuantización, por lo que no es posible establecer una comparativa cuantitativa fiable. A modo orientativo estructural:

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-GGUF-Q4_K_M | ~26B totales (MoE, activos no disponibles) | no disponible | Sí (image-text-to-text) | Apache-2.0 | GGUF en Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | ~26B totales (MoE) | no disponible | Sí | Apache-2.0 | Pesos completos en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos alternativos concretos de la misma categoría (MoE multimodal de ~26B en GGUF) para comparar.

## Limitaciones y advertencias

- La modificación "Uncensored" debilita las salvaguardas del modelo original; la propia model card advierte de que "changes to refusal behavior may weaken safeguards" y recomienda revisar la calidad y seguridad de las salidas para la tarea concreta.
- Riesgo de alucinación: no hay datos específicos, pero al ser un modelo de lenguaje generativo es esperable; no se ha documentado su tasa de alucinación.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto ni los idiomas soportados; la documentación multilingüe del repositorio no implica soporte del modelo en esos idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe cumplirse también la Acceptable Use Policy del modelo base (`thinkingmachines.ai/model-acceptable-use-policy/`) y las leyes aplicables. Al redistribuir deben conservarse los avisos de licencia, copyright y atribución.
- Caveat de producción: el repositorio solo contiene la cuantización Q4_K_M; se requiere una build de llama.cpp que soporte Inkling 2 Mini y su proyector de visión BF16. Una descarga correcta no garantiza que el backend pueda ejecutar el modelo.
- El tamaño en disco (16,875 GiB) excluye la memoria de runtime; hay que prever memoria adicional para el contexto y el proyector de visión.
- No se dispone de datos sobre parámetros activos, contexto, benchmarks ni latencia, lo que dificulta la planificación de capacidad en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q4_K_M
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio original (versión previa): https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q4_K_M/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q4_K_M/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q4_K_M/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q4_K_M/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q4_K_M/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q4_K_M/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q4_K_M/blob/main/docs/pt.md
