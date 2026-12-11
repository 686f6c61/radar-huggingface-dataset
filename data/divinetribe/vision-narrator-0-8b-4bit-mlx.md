# divinetribe/Vision-Narrator-0.8B-4bit-mlx

## Resumen

Vision Narrator 0.8B es un modelo de visión-lenguaje (VLM) de pequeñas dimensiones desarrollado por divinetribe (Nice Dreamz) como motor del motor de la aplicación RealTime AI Cam, una app gratuita de cámara asistiva para personas ciegas y con baja visión. El modelo parte de Qwen/Qwen3.5-0.8B y se ha afinado mediante LoRA para responder preguntas concretas sobre imágenes del entorno cotidiano (lectura de documentos, identificación de objetos, estado de electrodomésticos) en lugar de generar descripciones genéricas.

La versión aquí descrita es la variante cuantizada a 4 bits en formato MLX, pensada para ejecutarse íntegramente en dispositivo (iPhone y Android) sin conexión a red. El modelo completo tiene 852.985.920 parámetros y ocupa aproximadamente 1,3 GB en el repositorio, con un peso en ejecución de unos 620 MB según la model card. La torre de visión se mantiene en precisión completa, mientras que la parte lingüística se cuantiza a 4 bits con cuantización afín de grupo 64.

Su relevancia radica en la combinación de tres factores: tamaño reducido apto para hardware móvil de 2022, entrenamiento específico sobre el dataset VizWiz (preguntas formuladas por usuarios ciegos sobre sus propias fotos) y una política explícita de decir "no puedo saberlo" cuando la imagen no permite responder, lo que reduce el riesgo de alucinación en un contexto de accesibilidad. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje (base Qwen3.5-0.8B, afinado con LoRA) |
| Parametros totales | 852.985.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits afín, grupo 64 (parte lingüística); torre de visión en precisión completa |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es un VLM construido sobre Qwen3.5-0.8B, un transformer de 0,8 mil millones de parámetros. La adaptación se realizó mediante LoRA (fine-tuning de bajo rango) sobre el modelo base, con el objetivo de especializarlo en respuesta a preguntas visuales formuladas por personas ciegas. La parte lingüística se cuantiza a 4 bits con cuantización afín y tamaño de grupo 64, mientras que la torre de visión se mantiene en precisión completa; según la model card, comprimir la visión degrada la lectura de importes monetarios (8 bits de visión baja la precisión al 96,2 % y 4 bits al 91,5 %).

El entrenamiento se centró en el dataset VizWiz, que recoge preguntas reales de usuarios ciegos sobre fotos tomadas por ellos mismos. La versión v09 se reentrenó para priorizar la respuesta directa sobre la descripción extensa: la respuesta (sí/no, un número, un color, un nombre o el texto impreso) aparece primero y solo después, si aporta, un breve contexto de ubicación o causa. No se dispone de datos sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF/DPO.

## Capacidades

- Generación de respuestas visuales a preguntas en una sola frase hablada, con la respuesta al principio.
- Descripción de escenas con orientación espacial relativa (qué hay delante, a la izquierda, cerca o lejos).
- Lectura de documentos: identificación del tipo de carta, remitente, importe y consecuencias (por ejemplo, fecha de corte de servicio).
- Preguntas de sí/no sobre estado de objetos (luz encendida, vaso lleno, pantalla activa).
- Preguntas numéricas (importes, cantidades, fechas).
- Detección de imágenes no legibles o incompletas y emisión de una instrucción de recaptura ("la foto está demasiado oscura, añade luz o usa el flash").
- Reconocimiento de que no puede responder ("no puedo saberlo") en fotos no respondibles, con una tasa del 92 % en la versión v09.
- Ejecución completamente offline en dispositivo (iPhone 14 Pro Max probado).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistencia a personas ciegas en lectura de correspondencia: el modelo identifica el tipo de carta, el remitente, el importe y la fecha límite, y avisa de las consecuencias de no pagar. Es adecuado porque se entrenó específicamente para extraer esos cuatro datos de una foto de documento.
- Identificación del estado de electrodomésticos: preguntas como "¿está encendida la luz del lavavajillas?" reciben una respuesta de sí/no en una frase corta, apta para síntesis de voz, gracias al reentrenamiento de v09 sobre preguntas reales de VizWiz.
- Descripción de entorno para orientación: el modelo indica qué obstáculos hay delante y a los lados ("un colchón blanco justo delante, una persona en el suelo a tu izquierda"), útil para desplazamientos en interiores.
- Verificación de contenido de recipientes o envases: "¿está lleno el vaso?", "¿qué pone en esta etiqueta?"; el modelo responde con el dato concreto en lugar de una descripción genérica.
- Aplicaciones móviles de accesibilidad: al ejecutarse offline en un iPhone 14 Pro Max con unos 620 MB, permite integrarse en apps iOS y Android sin dependencia de servidores ni coste de inferencia en la nube.
- Validación de calidad de captura en tiempo real: cuando la foto está borrosa, oscura o recortada, el modelo devuelve una instrucción de recaptura concreta, lo que mejora la tasa de éxito en el siguiente intento.
- Investigación en VQA de bajo presupuesto computacional: sirve como línea base reproducible (Apache 2.0, pesos MLX) para experimentos de visión-lenguaje en dispositivo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 295 preguntas de VizWiz cuyas fotos quedaron fuera del entrenamiento, con la métrica estándar de VizWiz (acuerdo con 10 respuestas humanas):

| Metrica | v08 | v09 |
|---|---|---|
| Precisión global | 46,1 % | 66,4 % |
| Preguntas de sí/no | 10,9 % | 62,5 % |
| Preguntas numéricas | 47,3 % | 61,3 % |
| Otras preguntas | 50,2 % | 60,7 % |
| Acierta al decir "no puedo saberlo" en fotos no respondibles | 78,0 % | 92,0 % |
| Coloca la respuesta primero | 34,6 % | 65,8 % |

En la prueba interna de descripción de escenas, la versión v09 obtuvo 192/200 hechos correctos, frente a 194/200 de v08. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM/espacio en memoria estimado: unos 620 MB para los pesos en ejecución según la model card; el repositorio ocupa 1,3 GB.
- Probado en iPhone 14 Pro Max, completamente offline, lo que sitúa el requisito en el rango de un dispositivo móvil de gama alta de 2022.
- Cabe en GPUs de consumo con holgura; cualquier GPU con más de 2 GB de memoria libre puede alojarlo. No se especifican modelos concretos de GPU de escritorio en la información disponible.
- Despliegue: la librería indicada es MLX (mlx-vlm), orientada a Apple Silicon. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vision Narrator 0.8B (este) | 852.985.920 | No disponible | VQA asistiva para ciegos, en dispositivo | Apache 2.0 | Hugging Face, MLX |
| Qwen3.5-0.8B (base) | ~0,8 mil millones | No disponible | Modelo de lenguaje general | No disponible en la información | Hugging Face |
| Alternativas VLM pequeñas (p. ej. variantes de 1-2B) | No disponible | No disponible | VQA general | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Punto débil documentado: la dirección de ascensores. Ante "¿el ascensor sube o baja?" suele responder que no puede saberlo; con la pregunta "¿qué flecha está iluminada?" acierta en la mayoría de los casos.
- Riesgo de alucinación mitigado pero no eliminado: la tasa de "no puedo saberlo" correcta es del 92 %, lo que implica un 8 % de casos no respondibles en los que podría generar una respuesta incorrecta.
- La precisión global en VizWiz es del 66,4 %, insuficiente para sustituir la verificación humana en decisiones críticas (importes, fechas legales, medicación).
- La cuantización de la torre de visión degrada la lectura de importes; el modelo publicado mantiene la visión en precisión completa, pero variantes recomprimidas perderían exactitud.
- No se documentan sesgos demográficos ni culturales específicos; al entrenarse sobre VizWiz, hereda la distribución de ese dataset (fotos de usuarios ciegos en entornos domésticos y urbanos de habla inglesa).
- Licencia Apache 2.0: permite uso comercial y modificación, con obligación de conservar el aviso de licencia y el archivo NOTICE si existe.
- Para producción en accesibilidad conviene combinar el modelo con confirmación del usuario en tareas de alto riesgo y monitorizar la tasa de respuestas erróneas por dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Vision-Narrator-0.8B-4bit-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Código fuente en GitHub: https://github.com/nicedreamzapp/RealTimeAICam
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- App Store (iPhone): https://apps.apple.com/us/app/realtime-ai-cam/id6751230739
- Google Play (Android): https://play.google.com/store/apps/details?id=com.mattmacosko.realtimeaicam
- Dataset VizWiz: https://vizwiz.org/tasks-and-datasets/vqa/
- Paper VizWiz (arXiv:1802.08218): https://arxiv.org/abs/1802.08218
- Paper VizWiz relacionado (arXiv:2002.08565): https://arxiv.org/abs/2002.08565
