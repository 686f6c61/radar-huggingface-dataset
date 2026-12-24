# cyttic/exp39-ctc-webfonts10mix-hhdgeom-llmgen-25k-seed44

## Resumen

El modelo `cyttic/exp39-ctc-webfonts10mix-hhdgeom-llmgen-25k-seed44` es un checkpoint de investigación publicado por el usuario cyttic en Hugging Face. El identificador sugiere un experimento (exp39) de un modelo con cabecera CTC, entrenado sobre una mezcla de conjuntos de fuentes web ("webfonts10mix"), con un componente denominado "hhdgeom" y generación asociada a un modelo de lenguaje ("llmgen"), en un régimen de 25.000 pasos o muestras y con semilla 44. Se trata, por tanto, de un artefacto experimental y no de un modelo de propósito general listo para producción.

El checkpoint contiene 87.279.756 parámetros según los metadatos del Hub y ocupa 0,3 GB en el repositorio, lo que es coherente con pesos en precisión de 16 bits. No obstante, la model card no documenta ni la arquitectura, ni los datos de entrenamiento, ni la tarea concreta, ni los idiomas soportados, por lo que la mayor parte de las especificaciones técnicas que siguen figuran como "no disponible".

Su relevancia es limitada fuera del contexto de investigación del autor: no registra descargas ni "likes", la licencia CC BY-NC-SA 4.0 restringe el uso comercial y la documentación está sin completar. Se incluye aquí como ficha de referencia para quien necesite evaluar rápidamente si el checkpoint es aprovechable para su caso de uso, lo que en la práctica exige inspeccionar los pesos y el código de entrenamiento del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el identificador sugiere una cabecera CTC sobre un codificador, sin confirmar) |
| Parámetros totales | 87.279.756 (metadatos del Hub) |
| Parámetros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors, presumiblemente fp16/bf16 dado el tamaño de 0,3 GB) |
| Idiomas soportados | No disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card es la plantilla por defecto de Hugging Face y todos los campos relevantes (arquitectura, objetivo, datos, hiperparámetros, régimen de entrenamiento) figuran como "More Information Needed". Únicamente los metadatos del repositorio aportan información: 87.279.756 parámetros, formato safetensors y un tamaño de 0,3 GB.

El identificador del modelo permite formular hipótesis, que deben tratarse como tales: "ctc" apunta a Connectionist Temporal Classification, una función de pérdida habitual en tareas de reconocimiento de secuencias (por ejemplo, OCR o reconocimiento de voz); "webfonts10mix" sugiere un conjunto de datos compuesto por mezcla de fuentes tipográficas web; "hhdgeom" podría referirse a un módulo geométrico o a un conjunto de datos de geometría; y "llmgen" podría indicar generación mediante un modelo de lenguaje. "25k" corresponde presumiblemente a 25.000 pasos de entrenamiento y "seed44" a la semilla aleatoria. No hay en la documentación disponible evidencia que confirme ninguna de estas interpretaciones, ni información sobre el uso de RLHF, DPO o datos sintéticos.

## Capacidades

No se documentan capacidades en la información disponible. Según el identificador, el modelo podría estar orientado a tareas de reconocimiento o transcripción de secuencias (por la referencia a CTC) sobre alguna modalidad relacionada con fuentes tipográficas, pero no hay confirmación en la model card.

- Generación de texto: no confirmada (la etiqueta "llmgen" del identificador es solo indiciaria).
- Razonamiento, código, matemáticas: no disponible.
- Capacidades de visión: no disponible.
- Tool calling / function calling: no disponible.
- Soporte para agentes: no disponible.
- Multilingüismo: no disponible.
- Capacidades especiales: no disponible.

## Casos de uso

Dado que la model card no documenta tarea, formato de entrada ni métricas, los casos de uso solo pueden formularse como hipótesis derivadas del identificador y deben validarse experimentalmente antes de cualquier integración.

- Investigación en reconocimiento de secuencias con pérdida CTC: el checkpoint puede servir como punto de partida para reproducir o continuar experimentos de entrenamiento con cabecera CTC, siempre que el código de entrenamiento del autor esté disponible.
- Experimentación con datos de fuentes tipográficas web: si "webfonts10mix" alude a un dataset de fuentes, el modelo podría emplearse para evaluar el efecto de mezclas de fuentes en tareas de percepción de texto renderizado.
- Reproducción de experimentos con semilla fija: el sufijo "seed44" y los 25.000 pasos permiten, en principio, replicar un punto concreto de una curva de entrenamiento para estudios de estabilidad.
- Comparación de checkpoints dentro de una misma serie "exp39": útil para analizar el impacto de variaciones de configuración en los resultados, si el autor publica el resto de la serie.
- Extracción de características intermedias: con 87 millones de parámetros y pesos safetensors, el modelo puede cargarse en memoria y usarse como extractor para diagnósticos o análisis de representaciones.
- Aprendizaje por transferencia en tareas afines: solo en el caso de que la tarea original resulte compatible con la del usuario, algo que no puede asumirse sin documentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 87,28 millones de parámetros, los pesos en fp16 ocupan aproximadamente 175 MB; en fp32, unos 350 MB. Sumando activaciones y búferes de atención o de la cabecera CTC, el consumo esperado se sitúa por debajo de 1 GB en la mayoría de configuraciones, aunque esto depende de la arquitectura real, que no está documentada.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre debería ser suficiente, tanto GPU de datacenter (A100, H100) como consumer (GTX 1060, RTX 3060, RTX 4090). La elección dependerá del throughput que se necesite, no de la capacidad de memoria.
- Compatibilidad con GPU de consumo: sí, previsiblemente en prácticamente cualquier modelo actual con más de 2 GB de VRAM.
- Opciones de despliegue: los pesos safetensors pueden cargarse con la librería `transformers` o directamente con `safetensors`, siempre que se disponga del código del modelo. No consta soporte en vLLM, llama.cpp, Ollama ni TGI, que requieren arquitecturas conocidas y, en general, modelos de lenguaje.
- Latencia y throughput estimados: no disponibles. Sin conocer la arquitectura ni la tarea, no es posible estimar costes por token, por muestra o por imagen.

## Comparativa con modelos similares

No disponible. La ausencia de documentación sobre tarea, arquitectura y rendimiento impide identificar alternativas comparables con garantías.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| cyttic/exp39-ctc-webfonts10mix-hhdgeom-llmgen-25k-seed44 | 87,28 M | No disponible | CC BY-NC-SA 4.0 | Hugging Face (0 descargas, 0 likes) | Checkpoint experimental sin documentación |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de información para proponer modelos equiparables |

## Limitaciones y advertencias

- Documentación inexistente: la model card es la plantilla vacía de Hugging Face; no hay información sobre tarea, entradas, salidas, datos de entrenamiento ni evaluación.
- Uso comercial restringido: la licencia CC BY-NC-SA 4.0 prohíbe el uso comercial y exige compartir las obras derivadas bajo la misma licencia (ShareAlike).
- Sesgos desconocidos: al no haber información sobre los datos de entrenamiento, no es posible evaluar sesgos de género, idioma, tipografía o dominio.
- Riesgo de alucinación y errores: no evaluable sin conocer la tarea; en el caso hipotético de ser un modelo de lenguaje experimental de 87 millones de parámetros, la fiabilidad de generación sería muy limitada.
- Idiomas: no disponibles; el término "webfonts" sugiere cobertura tipográfica amplia, pero no hay confirmación.
- Contexto y entrada: sin especificación de longitud de contexto ni de formato de entrada, no puede garantizarse que el modelo acepte los datos del usuario.
- Trazabilidad del autor: no se han localizado paper, repositorio de código ni demo asociados en la información proporcionada; el checkpoint solo es aprovechable si se localiza el código de entrenamiento.
- Estado de producción: adecuado únicamente como artefacto de investigación; no debe integrarse en pipelines productivos sin validación exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp39-ctc-webfonts10mix-hhdgeom-llmgen-25k-seed44
- Referencia citada en la model card para el cálculo de emisiones: https://mlco2.github.io/impact#compute
- Paper citado en la model card (Lacoste et al., 2019, arXiv:1910.09700): https://arxiv.org/abs/1910.09700
- Paper, repositorio o demo del modelo: no disponibles
