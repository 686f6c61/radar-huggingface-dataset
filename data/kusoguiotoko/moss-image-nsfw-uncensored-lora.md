# kusoguiotoko/Moss-image-nsfw-uncensored-lora

## Resumen

Moss-image-nsfw-uncensored-lora es un adaptador LoRA para generación de texto a imagen, publicado por el usuario kusoguiotoko sobre el modelo base OpenMOSS-Team/MOSS-Image-SFT. Emplea el formato standard de LoRA compatible con la librería diffusers mediante la plantilla `template:sd-lora` y se activa con la palabra de instancia `moss_xvstyle`. Su propósito declarado es la generación de contenido para adultos sin censura, categoría etiquetada explícitamente como `nsfw` y `not-for-all-audiences`.

El repositorio contiene únicamente el adaptador, no los pesos del modelo base, que debe cargarse por separado desde OpenMOSS-Team/MOSS-Image-SFT. El tamaño del repositorio es de 27,6 GB, un dato inusualmente alto para un LoRA y que sugiere que se incluyen varios puntos de control o pesos en precisión completa junto con las imágenes de muestra. La licencia declarada es Apache 2.0.

Su relevancia es marginal y acotada: se publicó el 27 de diciembre de 2026 con cero descargas y cero "likes", sin documentación técnica sobre el entrenamiento, el dataset, los hiperparámetros o la arquitectura subyacente. Para un desarrollador o investigador, la ficha sirve sobre todo para evaluar riesgos legales y de contenido, no para integrar el adaptador en un producto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo de difusión (pipeline text-to-image); arquitectura del modelo base no disponible |
| Parámetros totales | No disponible (repo de 27,6 GB; número de parámetros del adaptador no declarado) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica a un pipeline text-to-image en el sentido de ventana de tokens) |
| Tipos de cuantización | No disponible (el repo usa safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (etiqueta `template:sd-lora`, librería `diffusers`) |
| Palabra de instancia | `moss_xvstyle` |
| Modelo base | OpenMOSS-Team/MOSS-Image-SFT (relación `adapter`) |
| Pipeline | text-to-image |
| Tamaño del repositorio | 27,6 GB |

## Arquitectura y entrenamiento

El artefacto es un LoRA (Low-Rank Adaptation) acoplado al modelo OpenMOSS-Team/MOSS-Image-SFT. La model card no describe la arquitectura del modelo base —tipo de backbone de difusión, mecanismo de condicionamiento textual, UNet o DiT— ni el método de entrenamiento del adaptador: no se indican número de pasos, tasa de aprendizaje, rango del LoRA, resolución de entrenamiento, tamaño ni composición del dataset, ni si hubo filtrado o etiquetado de contenido.

La única información operativa es la palabra de instancia `moss_xvstyle` y los ejemplos de prompt incluidos en el widget, que muestran descripciones fotográficas detalladas de desnudos y genitales explícitos con escalas de fuerza del adaptador entre 0,8 y 0,9. Los nombres de los ficheros de muestra (`alternative_lora_sample_*`, `sft_lora_sample_*`, `alternative-comparison-checkpoint-1750-scale-0p8-*`) apuntan a la existencia de varios checkpoints (al menos uno en el paso 1750) y a comparativas entre adaptadores alternativos, pero no se documenta nada de ello en el texto.

## Capacidades

- Generación de imágenes fotorrealistas a partir de prompts de texto en inglés, con descripciones de composición, iluminación, pose y contexto.
- Aplicación de un estilo específico mediante la palabra de instancia `moss_xvstyle`, con control de intensidad del adaptador mediante la escala de LoRA (los ejemplos usan 0,8 y 0,9).
- Generación de contenido para adultos explícito: desnudos, genitales y escenas íntimas, según los ejemplos del widget.
- Compatibilidad con la librería diffusers y con la plantilla `template:sd-lora`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni capacidades multilingües.
- No se documenta un modo de "pensamiento" ni etiquetas `think`.

## Casos de uso

- Investigación sobre sesgos y seguridad en modelos de difusión: estudiar cómo un adaptador LoRA reduce los mecanismos de censura del modelo base y qué coste tienen en fidelidad y coherencia. Es el uso más defendible desde el punto de vista académico.
- Auditoría de filtros de contenido: generar muestras con un adaptador NSFW conocido y medir la tasa de detección de clasificadores de imágenes explícitas, como prueba de estrés de sistemas de moderación.
- Estudio de la técnica de LoRA en modelos de difusión: comparar el efecto de distintas escalas (0,8 frente a 0,9) sobre la adherencia al estilo y la degradación de la coherencia anatómica, usando los checkpoints aparentemente incluidos en el repo.
- Generación de imágenes para adultos en una plataforma con verificación de edad: solo viables si se cumplen las obligaciones legales de jurisdicción, consentimiento y etiquetado de contenido sintético.
- Benchmarking de pipelines de inferencia text-to-image en diffusers: medir tiempos de carga, consumo de VRAM y latencia con un adaptador de gran tamaño (repo de 27,6 GB) sobre el modelo base MOSS-Image-SFT.
- Reproducción de artefactos de la comunidad: evaluar la calidad real del adaptador frente a los ejemplos del widget, que están seleccionados por el autor y no constituyen una evaluación representativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No hay FID, CLIP score, evaluaciones de coherencia anatómica, ni comparativas cuantitativas en la model card. Las únicas muestras son imágenes cualitativas del widget, generadas por el propio autor con el adaptador ya cargado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa. El repo pesa 27,6 GB, por lo que cargar todos sus ficheros en memoria requeriría al menos esa capacidad; el adaptador en sí, al aplicarse sobre el modelo base, añade una sobrecarga menor a la del propio modelo base, cuyo tamaño no se documenta.
- GPU recomendadas: no disponibles; dependen por completo del modelo base MOSS-Image-SFT, que debe consultarse aparte.
- Compatibilidad con GPU de consumo: no confirmada. Con un repo de 27,6 GB es improbable que la inferencia completa quepa en tarjetas de 8-16 GB sin cuantización o carga parcial, pero no hay datos que lo confirmen.
- Opciones de despliegue: diffusers (librería declarada), con carga del adaptador mediante las utilidades LoRA de diffusers; no se documenta soporte de llama.cpp, Ollama ni TGI (ninguno de ellos es aplicable a un pipeline de difusión de este tipo).
- Latencia y rendimiento: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Parámetros | Contexto | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|---|
| kusoguiotoko/Moss-image-nsfw-uncensored-lora | LoRA text-to-image | OpenMOSS-Team/MOSS-Image-SFT | no disponible | no aplica | Apache 2.0 | no disponible |
| OpenMOSS-Team/MOSS-Image-SFT | Modelo base de difusión | — | no disponible | no aplica | no disponible en esta información | no disponible |
| Otros LoRA NSFW de la comunidad | LoRA text-to-image | variados (SD, SDXL, etc.) | no disponible | no aplica | habitualmente restrictivas | no disponible |

No se dispone de datos verificables de otros adaptadores comparables en la información proporcionada; la comparativa a nivel de rendimiento no es posible.

## Limitaciones y advertencias

- Contenido para adultos explícito: el adaptador está entrenado para eludir los filtros del modelo base y generar desnudos y genitales. La model card lo marca como `not-for-all-auiences`/`not-for-all-audiences`, y no está indicado para uso general.
- Riesgo legal alto: la generación y distribución de imágenes sexuales explícitas está sujeta a restricciones por jurisdicción y requiere verificación de edad, consentimiento de las personas representadas y, en varias legislaciones, etiquetado obligatorio de contenido sintético. La licencia Apache 2.0 no exime de estas obligaciones.
- Riesgo de falsificación de personas reales: un adaptador sin censura de este tipo puede emplearse para generar imágenes sexuales de personas identificables, lo que constituye una práctica ilegal en numerosos países. No se documenta ningún mecanismo de salvaguarda.
- Sesgos conocidos: no disponible. No hay información sobre la distribución demográfica del dataset de entrenamiento; los ejemplos del widget muestra un sesgo aparente hacia determinados tipos de cuerpo y origen étnico, sin que pueda cuantificarse.
- Alucinación y artefactos anatómicos: no hay evaluación publicada de coherencia anatómica. En modelos de difusión, los adaptadores de estilo entrenados con datasets reducidos suelen degradar manos, extremidades y proporciones.
- Ausencia de documentación técnica: no se documentan hiperparámetros, dataset, número de pasos ni procedencia de las imágenes de entrenamiento, lo que impide auditar el origen de los datos y el consentimiento.
- Metadatos pobres: 0 descargas, 0 "likes", repositorio creado y actualizado el mismo día (27 de diciembre de 2026), lo que indica un uso experimental no validado por la comunidad.
- El tamaño de 27,6 GB para un LoRA es anómalo y sugiere checkpoints intermedios o pesos redundantes; conviene inspeccionar el repositorio antes de descargarlo.
- No hay información sobre idiomas de los prompts; los ejemplos están en inglés.

## Enlaces

- Hugging Face: https://huggingface.co/kusoguiotoko/Moss-image-nsfw-uncensored-lora
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
