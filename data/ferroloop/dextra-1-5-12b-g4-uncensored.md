# FerroLoop/Dextra-1.5-12B-G4-Uncensored

## Resumen

Dextra-1.5-12B-G4-Uncensored es un modelo de vision-lenguaje (VLM) de 12B de parámetros desarrollado por FerroLoop, orientado a tareas de computer-use, GUI grounding y seguimiento de trayectorias de cursor. Se trata de un fine-tune del modelo FerroLoop/Dextra-1-12B-G4-Uncensored, que a su vez deriva de trohrbaugh/gemma-4-12b-it-heretic y, en última instancia, de google/gemma-4-12B-it. La versión 1.5 incorpora etiquetas de razonamiento ("think tags") y capacidades de foveal zoom sobre la arquitectura base.

El modelo está diseñado para interpretar capturas de pantalla e imágenes junto con instrucciones textuales, permitiendo a agentes automatizados localizar elementos de interfaz, predecir trayectorias de cursor y ejecutar tareas de interacción con aplicaciones. Su variante "uncensored/abliterated" elimina las capas de rechazo del modelo original, lo que lo hace relevante para investigadores que necesitan evaluar comportamientos sin restricciones de seguridad en entornos controlados.

Con 11.959.730.224 parámetros de pesos completos, pipeline image-text-to-text y licencia Apache 2.0, el modelo se distribuye en formato safetensors con acceso restringido (gated) en Hugging Face. El tamaño del repositorio es de 95,7 GB, lo que sugiere la presencia de múltiples precisiones o artefactos adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model basada en gemma4_unified (transformer multimodal) |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repositorio de 95,7 GB sugiere multiples formatos, pero no se especifican) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura gemma4_unified de Google, un transformer multimodal que procesa entradas de imagen y texto de forma conjunta para generar respuestas textuales. El pipeline declarado es image-text-to-text, lo que confirma su naturaleza de modelo vision-lenguaje. La cadena de derivación es: google/gemma-4-12B-it como modelo original, trohrbaugh/gemma-4-12b-it-heretic como variante abliterada intermedia, FerroLoop/Dextra-1-12B-G4-Uncensored como fine-tune específico para tareas de grounding y computer-use, y finalmente esta versión 1.5 que añade etiquetas de razonamiento y foveal zoom.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en las fases de fine-tune. La denominación "abliterated" indica que se ha aplicado una técnica de ablación de direcciones de rechazo en los pesos del modelo, eliminando la tendencia a negarse a responder ciertas peticiones. La versión 1.5 introduce capacidades de "foveal zoom", un mecanismo que permite al modelo ampliar regiones específicas de la imagen para mejorar la precisión en tareas de grounding fino, y "cursor trajectory", orientado a predecir movimientos de ratón.

## Capacidades

- Generación de texto multimodal: procesa imágenes y texto para producir respuestas descriptivas y acciones.
- GUI grounding: localiza elementos de interfaz (botones, campos, iconos) en capturas de pantalla con coordenadas.
- Computer-use: interpreta el estado de una aplicación y sugiere o ejecuta acciones de interacción.
- Predicción de trayectorias de cursor: genera secuencias de movimiento del ratón para alcanzar objetivos en pantalla.
- Foveal zoom: capacidad de ampliar regiones de la imagen para análisis detallado de elementos pequeños.
- Modo de razonamiento: utiliza etiquetas think para estructurar el razonamiento interno antes de la respuesta final.
- Conversación multi-turno: soporta diálogo contextual con entradas intercaladas de imagen y texto.
- Sin restricciones de contenido: la variante uncensored/abliterated elimina las capas de rechazo del modelo base.
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitado a inglés según los metadatos.

## Casos de uso

- Automatización de pruebas de interfaz de usuario: el modelo puede analizar capturas de pantalla de aplicaciones y localizar elementos interactivos para generar scripts de prueba automatizados, aprovechando su capacidad de GUI grounding y predicción de trayectorias de cursor.
- Agentes de computer-use en entornos controlados: integrado en un bucle de percepción-acción, el modelo interpreta el estado actual de la pantalla y decide la siguiente acción (clic, escritura, desplazamiento) para completar tareas de automatización de escritorio.
- Investigación en seguridad de modelos: la variante abliterated permite a investigadores estudiar el comportamiento del modelo sin las capas de rechazo, evaluando sesgos, riesgos y capacidades latentes en un entorno aislado.
- Análisis de interfaces de usuario para accesibilidad: el modelo puede describir elementos visuales y su disposición en pantallas complejas, ayudando a generar descripciones alternativas o auditorías de accesibilidad.
- Generación de datos sintéticos para entrenamiento de agentes: el modelo puede producir trayectorias de cursor y acciones etiquetadas sobre capturas de pantalla, sirviendo como generador de datos para otros sistemas de computer-use.
- Evaluación de robustez en tareas de grounding: con su capacidad de foveal zoom, el modelo permite estudiar cómo varía la precisión de localización de elementos pequeños según la resolución y el nivel de ampliación aplicado.
- Prototipado de asistentes visuales: para aplicaciones que requieren interpretar capturas de pantalla y responder preguntas sobre ellas en inglés, el modelo ofrece una alternativa de 12B parámetros desplegable en hardware de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de ~12B parámetros en precisión FP16 se requieren aproximadamente 24 GB de VRAM; en cuantización de 8 bits, alrededor de 12-14 GB; en 4 bits, aproximadamente 7-8 GB (estimaciones basadas en el tamaño del modelo, no en datos publicados por el autor).
- GPU recomendadas: A100 40GB, H100, RTX 4090 (24 GB) para FP16; RTX 3090/4080 para cuantizaciones de 8 y 4 bits.
- Compatibilidad con GPU de consumo: sí, en cuantizaciones de 4 y 8 bits cabe en GPUs con 8-24 GB de VRAM.
- Opciones de despliegue: transformers (librería declarada en los metadatos); no se especifican soportes para vLLM, llama.cpp, Ollama o TGI, aunque al usar safetensors y transformers es compatible con frameworks estándar de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dextra-1.5-12B-G4-Uncensored | ~12B | No disponible | VLM computer-use, GUI grounding | Apache 2.0 | Gated en HF |
| google/gemma-4-12B-it | ~12B | No disponible | VLM generalista | Gemma license | Público en HF |
| trohrbaugh/gemma-4-12b-it-heretic | ~12B | No disponible | VLM abliterated | No disponible | Público en HF |
| FerroLoop/Dextra-1-12B-G4-Uncensored | ~12B | No disponible | VLM computer-use (versión previa) | Apache 2.0 | Gated en HF |

La comparativa se limita a la cadena de derivación conocida, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de modelos competidores en la misma categoría (VLM de 12B para computer-use). La principal diferencia frente al modelo base de Google es la eliminación de restricciones de contenido y el fine-tune específico para tareas de grounding y trayectorias de cursor.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de un modelo abliterated, el modelo puede producir contenido que el modelo original rechazaría; no se han documentado evaluaciones de sesgo.
- Riesgo de alucinación: como todo VLM, puede generar descripciones inexactas de imágenes o coordenadas de grounding incorrectas; no hay datos de fiabilidad publicados.
- Limitaciones de contexto e idioma: solo soporta inglés según los metadatos; la longitud de contexto no está documentada, lo que dificulta planificar tareas de largo alcance.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar de google/gemma-4-12B-it conviene verificar la compatibilidad con los términos de la licencia Gemma original, que puede imponer condiciones adicionales.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Caveat para producción: la naturaleza uncensored del modelo lo hace inadecuado para aplicaciones orientadas al público sin capas de seguridad adicionales; el fine-tune para computer-use no garantiza precisión en entornos reales sin validación exhaustiva.
- Tamaño del repositorio: 95,7 GB para un modelo de 12B parámetros sugiere artefactos adicionales o múltiples precisiones; verificar el contenido antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/FerroLoop/Dextra-1.5-12B-G4-Uncensored
- Modelo base intermedio: https://huggingface.co/FerroLoop/Dextra-1-12B-G4-Uncensored
- Variante heretic: https://huggingface.co/trohrbaugh/gemma-4-12b-it-heretic
- Modelo original: https://huggingface.co/google/gemma-4-12B-it
