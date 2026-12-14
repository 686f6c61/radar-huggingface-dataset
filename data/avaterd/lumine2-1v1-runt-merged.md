# Avaterd/lumine2-1v1-runT-merged

## Resumen

Lumine2 1v1 mid-lane, run T merged es un modelo multimodal de tipo image-text-to-text publicado por el usuario Avaterd, derivado del modelo base LumineResearch/Lumine2 mediante la fusión de un LoRA entrenado específicamente para jugar partidas 1v1 en la línea central de League of Legends. El modelo se presenta como la base sobre la que se entrena la etapa Halo SFT de la entrada del autor en la White Circle Halo Competition, un certamen centrado en agentes de juego. Su pipeline declarado es image-text-to-text, lo que indica que consume fotogramas del juego junto con texto y produce acciones.

El modelo parte de la arquitectura del base Lumine2, etiquetada en los metadatos como qwen3_5, y conserva el formato de acciones, la plantilla de chat y el system prompt del modelo original. El ajuste se realizó en dos fases: 4.000 pasos sobre fotogramas de partidas 1v1 con Ezreal en la línea central y 1.000 pasos adicionales incorporando los pensamientos del modo Adaptive de Lumine2. El resultado reportado por el autor es una precisión de tokens de acción del 82,28% en evaluación con teacher forcing sobre datos reservados, frente al 69,53% del base, y una mediana de error de puntería con Q de 90 píxeles frente a 179 píxeles del base.

La relevancia del modelo es acotada pero clara: se trata de un artefacto de investigación para agentes de juego basados en visión, no de un modelo de propósito general. Su licencia Apache-2.0 y su compatibilidad con endpoints lo hacen fácil de desplegar, pero su utilidad está restringida al dominio de League of Legends y al formato de acciones de Lumine2. El repositorio ocupa 19,3 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (etiqueta qwen3_5 en metadatos) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base LumineResearch/Lumine2, un transformer multimodal que procesa entradas de imagen y texto y emite acciones en un formato propio definido por el modelo original. Los metadatos lo etiquetan como qwen3_5, si bien no se especifica en la información disponible si se trata de una variante de la familia Qwen, de un nombre interno o de una etiqueta de compatibilidad. El pipeline image-text-to-text confirma que la entrada combina fotogramas del juego con instrucciones textuales, y que la salida se expresa como tokens de acción.

El entrenamiento consistió en un ajuste LoRA en dos etapas sobre el base Lumine2: primero 4.000 pasos con fotogramas de partidas 1v1 en la línea central usando Ezreal como campeón, y después 1.000 pasos adicionales incorporando los pensamientos generados por el modo Adaptive de Lumine2. Posteriormente el LoRA se fusionó en los pesos del modelo, dando lugar a este checkpoint merged. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO. La innovación técnica destacable es la incorporación de trazas de razonamiento del modo Adaptive como datos de entrenamiento, lo que busca que el modelo aprenda a razonar antes de emitir la acción.

## Capacidades

- Generación de acciones de juego a partir de fotogramas: el modelo consume imágenes del estado de la partida y texto, y produce tokens de acción en el formato de Lumine2.
- Control de agente en partidas 1v1 de la línea central de League of Legends, con Ezreal como campeón de referencia en el entrenamiento.
- Puntería asistida: el autor reporta una mediana de error de 90 píxeles en la habilidad Q sobre datos reservados.
- Razonamiento previo a la acción: el ajuste incorpora los pensamientos del modo Adaptive de Lumine2, de modo que el modelo puede generar trazas de razonamiento antes de actuar.
- Compatibilidad con endpoints: los metadatos incluyen la etiqueta endpoints_compatible, lo que facilita su despliegue como servicio.
- Soporte de conversación: la etiqueta conversational indica que el modelo mantiene el formato de chat del base.
- Capacidades multilingües: no disponible.
- Tool calling y function calling: no disponible.
- Visión general fuera del dominio del juego: no disponible; el ajuste está orientado a fotogramas de League of Legends.

## Casos de uso

- Investigación en agentes de juego basados en visión: el modelo sirve como punto de partida para estudiar cómo un transformer multimodal traduce fotogramas en acciones discretas, gracias a su precisión reportada del 82,28% en tokens de acción sobre datos reservados.
- Baseline para la White Circle Halo Competition: al ser la base sobre la que se entrena la etapa Halo SFT de la entrada del autor, permite reproducir y comparar variantes del pipeline de entrenamiento.
- Evaluación de técnicas de fusión de LoRA: el checkpoint merged permite medir el efecto de fusionar un adaptador entrenado en dos fases (acción y razonamiento) frente al modelo base sin fusionar.
- Estudio de razonamiento previo a la acción en entornos competitivos: las trazas del modo Adaptive incorporadas al entrenamiento permiten analizar si el razonamiento explícito mejora la precisión de las acciones en tareas con información parcial.
- Desarrollo de entornos de simulación y evaluación: el modelo puede integrarse en harnesses que reproducen partidas 1v1 y comparan la precisión de puntería y la tasa de acierto de acciones frente a otros agentes.
- Demostraciones de inferencia multimodal en local: al publicarse en safetensors y con licencia Apache-2.0, es desplegable con la librería transformers para prototipos de investigación sin restricciones de uso comercial.
- Análisis de error de puntería: la métrica de mediana de error en píxeles permite usar el modelo para estudiar la calibración espacial de agentes visuales en coordenadas de pantalla.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los reportados por el autor sobre datos reservados con teacher forcing:

| Métrica | Lumine2 base | Este modelo (run T merged) |
|---|---|---|
| Precisión de tokens de acción (held-out, teacher forcing) | 69,53% | 82,28% |
| Mediana de error de puntería con Q | 179 px | 90 px |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 19,3 GB en safetensors, pero el recuento de parámetros no está verificado y no debe inferirse el tamaño a partir de los pesos.
- GPU recomendadas: no disponible. Sin datos de parámetros ni de contexto, no es posible determinar una GPU concreta; por el tamaño del repositorio, un despliegue en precisión completa requeriría al menos una GPU con memoria suficiente para 19,3 GB de pesos más activaciones y caché.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: la librería declarada es transformers; los metadatos incluyen endpoints_compatible. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumine2 1v1 mid-lane, run T merged (este modelo) | no disponible | no disponible | 82,28% precisión de acción; 90 px mediana Q | Apache-2.0 | Hugging Face, 0 descargas |
| LumineResearch/Lumine2 (base) | no disponible | no disponible | 69,53% precisión de acción; 179 px mediana Q | Apache-2.0 | Hugging Face |
| Otros agentes de juego multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables adicionales en la documentación proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste se realizó exclusivamente sobre partidas 1v1 de la línea central con Ezreal; no hay evidencia de generalización a otros campeones, mapas, modos de juego o tareas fuera de League of Legends.
- Riesgo de sobreajuste al formato de Lumine2: el modelo depende del formato de acciones, la plantilla de chat y el system prompt del base, por lo que cambios en ellos pueden degradar el comportamiento.
- Métricas limitadas y con teacher forcing: la precisión del 82,28% se midió con teacher forcing sobre datos reservados, lo que no equivale al rendimiento en partidas reales con inferencia autorregresiva.
- Sesgos conocidos: no disponible; no se documentan sesgos demográficos, culturales o de otro tipo.
- Riesgo de alucinación: no evaluado en la información disponible; en un agente de juego, el riesgo se traduce en acciones inválidas o incoherentes con el estado del fotograma.
- Idiomas soportados: no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero League of Legends es una marca registrada de Riot Games y el modelo no está respaldado por Riot Games, lo que puede limitar su explotación comercial en productos vinculados al juego.
- Madurez del artefacto: 0 descargas y 0 likes, creado y actualizado el mismo día, sin validación externa conocida; no debe tratarse como un modelo listo para producción.
- Recuento de parámetros no verificado: no debe inferirse el tamaño del modelo ni la VRAM necesaria a partir del tamaño del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avaterd/lumine2-1v1-runT-merged
- Modelo base LumineResearch/Lumine2: https://huggingface.co/LumineResearch/Lumine2
