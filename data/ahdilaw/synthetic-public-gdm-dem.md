# ahdilaw/synthetic-public-gdm-dem

## Resumen

synthetic-public-gdm-dem es un adaptador LoRA de investigación desarrollado por Ahmed Wali, Jinting He y George Konidaris en la Universidad de Brown (2026) como parte del proyecto "The Synthetic Public: Can Language Models Learn to Be Partisans?". El adaptador se entrena sobre el modelo base allenai/Olmo-3-1025-7B y su objetivo es reproducir distribuciones de opinión a nivel de grupo correspondientes a estadísticas de encuestas del electorado demócrata estadounidense, mediante una técnica de group distribution matching.

Forma parte de un conjunto de seis adaptadores LoRA diseñados para investigar si los modelos de lenguaje pueden aprender opiniones agregadas de poblaciones, diferencias partidistas y respuestas ante información nueva. No es un modelo de propósito general ni un asistente conversacional: es un artefacto experimental de ciencias sociales computacionales orientado a la simulación de opinión pública sintética.

El adaptador tiene rango LoRA 16 y 39.976.960 parámetros entrenables, y se distribuye en formato safetensors con la librería PEFT. El repositorio ocupa 0,2 GB y solo soporta inglés. La licencia no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre transformer decoder-only (allenai/Olmo-3-1025-7B) |
| Parametros totales | 39.976.960 parametros entrenables (adaptador); el modelo base no se incluye en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre el modelo base allenai/Olmo-3-1025-7B, un transformer decoder-only. El checkpoint publicado se identifica como `grp_dem_update384`. La técnica de entrenamiento es group distribution matching sobre estadísticas de encuestas demócratas, es decir, se optimiza el adaptador para que las respuestas generadas reproduzcan la distribución agregada de respuestas de ese grupo poblacional en lugar de imitar a individuos concretos.

La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO. El proyecto forma parte de un estudio más amplio con seis adaptadores (presumiblemente cubriendo distintos grupos o condiciones experimentales), pero la model card no proporciona detalles adicionales sobre el pipeline de datos ni sobre las innovaciones técnicas del entrenamiento.

## Capacidades

- Generación de texto en inglés condicionada a la distribución de opinión del grupo demócrata simulado.
- Simulación de respuestas a preguntas de encuesta con estadísticas agregadas de grupo.
- Modelado de respuestas ante nueva información (el proyecto investiga cambios de opinión).
- Reproducción de diferencias partidistas a nivel agregado (en combinación con los otros adaptadores del proyecto).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multimodales (visión, audio) ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Investigación en ciencias sociales computacionales: simular distribuciones de opinión de un grupo poblacional para estudiar cómo responden a estímulos experimentales, comparando la distribución sintética con encuestas reales.
- Estudio de cambio de opinión: alimentar al adaptador con nueva información y analizar si la distribución simulada se desplaza de forma plausible respecto a datos de panel reales.
- Metodología de encuestas sintéticas: evaluar la viabilidad de sustituir o complementar encuestas piloto con poblaciones sintéticas antes de un estudio de campo costoso.
- Análisis de sesgo y fidelidad: comparar las distribuciones generadas por el adaptador con las estadísticas de encuesta objetivo para cuantificar el error de calibración del group distribution matching.
- Docencia y experimentación: usar el adaptador como ejemplo reproducible de adaptación LoRA para modelado de opinión pública en cursos de NLP o métodos cuantitativos.
- Reproducibilidad académica: servir de base para replicar o extender los resultados del paper asociado, cargando el adaptador sobre el modelo base con PEFT y transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio solo contiene el adaptador LoRA (0,2 GB); para inferencia hay que cargar además el modelo base allenai/Olmo-3-1025-7B.
- La VRAM necesaria depende del modelo base y de la precisión de carga; la información disponible no especifica el tamaño del modelo base ni cifras de VRAM.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del tamaño del modelo base, que no se detalla.
- Opciones de despliegue: carga mediante transformers + PEFT (ejemplo oficial en la model card). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de simulación de opinión pública sintética en la documentación proporcionada. Como referencia estructural, el adaptador se apoya en el modelo base allenai/Olmo-3-1025-7B, pero no se aportan datos de rendimiento ni de otros adaptadores del mismo proyecto más allá de la mención de que existen seis en total.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| synthetic-public-gdm-dem | 39.976.960 (adaptador LoRA) | no disponible | no disponible | Hugging Face (0 descargas) |
| Otros adaptadores del proyecto | no disponible | no disponible | no disponible | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigación; las respuestas no deben interpretarse como opinión pública representativa ni atribuirse a personas reales.
- El propio estudio documenta limitaciones en la predicción del cambio de opinión, la prevalencia de comportamientos y la consistencia a nivel individual.
- Solo soporta inglés; no hay evidencia de generalización a otros idiomas.
- Riesgo de alucinación inherente al modelo base; el adaptador no corrige este comportamiento.
- Licencia no especificada: antes de cualquier uso comercial es imprescindible contactar con los autores y verificar la licencia del modelo base.
- Sin descargas ni validación externa en el momento de la ficha (0 descargas, 0 likes), por lo que no hay evidencia comunitaria de robustez.
- No apto para producción: es un artefacto académico sin garantías de estabilidad, latencia ni soporte.
- El adaptador no incluye el modelo base; su comportamiento depende enteramente de la versión exacta de allenai/Olmo-3-1025-7B utilizada.

## Enlaces

- Hugging Face: https://huggingface.co/ahdilaw/synthetic-public-gdm-dem
- Paper: https://drive.google.com/file/d/1oDy9NuzzE2VIel93X6pz9LSuGzlu7vvQ/view
- GitHub: https://github.com/ahdilaw/the-synthetic-public
