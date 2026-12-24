# GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX

## Resumen

GLM-5.3-Flash-Uncensored-MLX es un derivado comunitario no oficial de zai-org/GLM-5.3-Flash, publicado por GCSA-AiLab. Se trata de un archivo público que agrupa cuantizaciones en formato MLX (4 bits y 8 bits) del modelo original, con un LoRA v2 de tipo "abliteration" ya fusionado en los pesos, orientado a modificar el comportamiento de rechazo del modelo base. El repositorio actúa como contenedor de una colección: la model card recomienda descargar una sola variante (4bit u 8bit) en lugar del conjunto completo, que ocupa 505,4 GB.

El modelo subyacente, GLM-5.3-Flash de Z.ai, es el primer GLM-5 entrenado de forma nativa en múltiples modalidades: procesa texto, imágenes y vídeo para generar texto, código o secuencias de llamadas a herramientas. Su arquitectura es un transformer MoE con 320 000 millones de parámetros totales y 18 000 millones activos por token, 45 capas y una ventana de contexto de hasta 1 048 576 tokens en la configuración original. El preentrenamiento empleó aproximadamente 30 billones de tokens multimodales.

Este derivado resulta relevante para desarrolladores que trabajan en Apple Silicon y necesitan ejecutar un modelo multimodal de gran escala en local con cuantización MLX, así como para quienes investigan los efectos de la abliteración sobre el comportamiento de rechazo. La licencia heredada es MIT, pero se trata de un experimento comunitario sin validación oficial y con salvaguardas potencialmente alteradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto, imagen y video como entrada) |
| Parametros totales | 320B (especificacion del modelo base) |
| Parametros activos | 18B por token (45 capas, 8 de 288 expertos enrutados mas 1 experto compartido por capa) |
| Longitud de contexto | Hasta 1 048 576 tokens en la configuracion original; el contexto usable depende de los ficheros, el runtime y la memoria |
| Tipos de cuantizacion | MLX 4 bits y MLX 8 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX, cuantizado) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash emplea una arquitectura transformer de tipo mezcla de expertos (MoE) con 45 capas. Cada capa MoE enruta 8 de 288 expertos más un experto compartido, lo que da 320 000 millones de parámetros totales y 18 000 millones activos por token. El preentrenamiento se realizó sobre unos 30 billones de tokens multimodales y combina atención dispersa (sparse attention) con atención lineal para reducir el coste computacional en entradas largas. El modelo soporta tres niveles de esfuerzo de razonamiento. No se han publicado en la información disponible detalles sobre el proceso de alineamiento (RLHF, DPO u otros) del modelo base.

Sobre ese modelo, GCSA-AiLab aplicó un LoRA v2 de abliteración y lo fusionó en los pesos, de modo que el repositorio contiene el modelo completo y no debe cargarse el adaptador original de nuevo. El resultado se distribuye en dos variantes cuantizadas en MLX (4 bits y 8 bits). La model card advierte de que los cambios experimentales en el comportamiento de rechazo pueden alterar las salvaguardas del modelo.

## Capacidades

- Generación de texto a partir de entradas multimodales: texto, imágenes y vídeo como entrada, texto como salida.
- Comprensión de imágenes y vídeo para responder preguntas, describir contenido o extraer información.
- Generación de código a partir de descripciones textuales o de contenido visual.
- Planificación de secuencias de llamadas a herramientas (tool calling / function calling) para aplicaciones.
- Razonamiento multi-paso con tres niveles de esfuerzo de razonamiento configurables.
- Capacidades multilingües: presentes en las guías del repositorio (inglés, chino simplificado y tradicional, japonés, coreano, francés y portugués), aunque el conjunto exacto de idiomas soportados no está especificado.
- Comportamiento de rechazo modificado experimentalmente mediante abliteración (no es una capacidad, sino una alteración del modelo).

## Casos de uso

- Asistente de código multimodal en local: el modelo puede recibir capturas de pantalla de interfaces o diagramas y generar código asociado, ejecutándose en Apple Silicon mediante MLX sin depender de servicios en la nube.
- Automatización de flujos con tool calling: GLM-5.3-Flash está diseñado para planificar secuencias de llamadas a herramientas; el derivado permite probar esos flujos en un entorno local con cuantización de 4 u 8 bits.
- Análisis de vídeo para extracción de información: el modelo acepta vídeo como entrada y puede resumir o responder preguntas sobre su contenido, útil en tareas de revisión de material audiovisual.
- Investigación en seguridad de modelos: el derivado con abliteración fusionada sirve para estudiar cómo cambia el comportamiento de rechazo y evaluar riesgos antes de desplegar variantes sin censura.
- Procesamiento de documentos con contexto muy largo: con la ventana de hasta 1 048 576 tokens del modelo base, puede analizar documentos extensos o múltiples ficheros en una sola pasada, siempre que la memoria disponible lo permita.
- Prototipado en escritorio Mac: las variantes MLX 4 bits y 8 bits permiten a desarrolladores individuales experimentar con un MoE multimodal de 320B en hardware de consumo, aunque con limitaciones de memoria.
- Evaluación comparativa de cuantizaciones: el repositorio permite comparar el rendimiento de la versión 4 bits frente a la 8 bits en las mismas tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: con 320B de parámetros, la variante 4 bits requiere del orden de 160 GB o más de memoria, y la 8 bits del orden de 320 GB o más; el repositorio completo ocupa 505,4 GB y no debe descargarse entero.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (serie M con memoria unificada grande, como M2/M3 Ultra); las GPU NVIDIA (A100, H100) no son el objetivo nativo de este formato.
- ¿Cabe en GPU de consumo? En Apple Silicon con memoria unificada de 192 GB o superior, la variante 4 bits es la única opción potencialmente viable; en GPU de consumo convencional (RTX 4090) no cabe.
- Opciones de despliegue: runtime MLX para macOS; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-MLX (este) | 320B totales / 18B activos | Hasta 1 048 576 tokens (modelo base) | MIT | MLX safetensors cuantizado (4/8 bits) | Hugging Face, 0 descargas, 0 likes |
| zai-org/GLM-5.3-Flash (modelo base) | 320B totales / 18B activos | Hasta 1 048 576 tokens | MIT | safetensors original | Hugging Face oficial |
| GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-4bit | 320B totales / 18B activos | Depende del runtime | MIT | MLX 4 bits | Variante individual del archivo |
| GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-8bit | 320B totales / 18B activos | Depende del runtime | MIT | MLX 8 bits | Variante individual del archivo |

No se dispone de datos para comparar con alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Derivado comunitario no oficial: no cuenta con validación de Z.ai ni de los autores del modelo base.
- La abliteración altera las salvaguardas del modelo; la model card pide validar las salidas y las medidas de seguridad antes de usarlo.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: presente en el modelo base, aunque no hay datos cuantitativos disponibles.
- Idiomas soportados: el listado exacto no está disponible; las guías están en varios idiomas pero eso no garantiza el rendimiento en cada uno.
- Restricciones de licencia: MIT, pero deben cumplirse los términos del modelo base de Z.ai.
- En producción, el contexto usable puede ser mucho menor que los 1 048 576 tokens del modelo base según los ficheros, el runtime y la memoria disponibles.
- El repositorio es un archivo de 505,4 GB con 0 descargas y 0 likes; conviene descargar solo la variante 4bit u 8bit.
- No se han publicado benchmarks para este derivado.
- Es un experimento de archivo; no hay garantías de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX
- Variante 4 bits: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-4bit
- Variante 8 bits: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuración oficial del modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Licencia del modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/LICENSE
- Documentación de Z.ai: https://docs.z.ai/guides/vlm/glm-5.3-flash
- Guía en inglés: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-Archive/blob/main/docs/en.md
- Guía en chino simplificado: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-Archive/blob/main/docs/zh-CN.md
- Guía en chino tradicional: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-Archive/blob/main/docs/zh-TW.md
- Guía en japonés: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-Archive/blob/main/docs/ja.md
- Guía en coreano: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-Archive/blob/main/docs/ko.md
- Guía en francés: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-Archive/blob/main/docs/fr.md
- Guía en portugués: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-Archive/blob/main/docs/pt.md
- Detalles técnicos en inglés: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-Archive/blob/main/docs/technical-en.md
- Detalles técnicos en chino simplificado: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-Archive/blob/main/docs/technical-zh-CN.md
- Directorio 4bit: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-Archive/tree/main/4bit
- Directorio 8bit: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-Archive/tree/main/8bit
