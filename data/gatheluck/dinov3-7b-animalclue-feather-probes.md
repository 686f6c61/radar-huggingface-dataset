# gatheluck/dinov3-7b-animalclue-feather-probes

## Resumen

El modelo `gatheluck/dinov3-7b-animalclue-feather-probes` es un conjunto de sondas de clasificación (probes) construidas sobre el backbone de visión `facebook/dinov3-vit7b16-pretrain-lvd1689m`, un Vision Transformer de aproximadamente 7 mil millones de parámetros desarrollado por Meta. El autor del repositorio es el usuario gatheluck, y el modelo está orientado a la tarea de clasificación de imágenes dentro del conjunto de datos AnimalClue, concretamente a la identificación de plumas (feather) de aves. No se trata de un modelo generativo ni de un modelo de lenguaje, sino de un artefacto de evaluación que reutiliza representaciones congeladas de DINOv3 para una tarea de clasificación fina.

La relevancia de este repositorio es acotada: funciona como baseline dentro de la categoría `vision-model-baselines` para tareas de clasificación de atributos biológicos en imágenes. Al estar construido sobre DINOv3 ViT-7B, hereda las capacidades de representación visual auto-supervisada del backbone, pero el artefacto publicado no es un modelo entrenado de extremo a extremo, sino un conjunto de cabezas lineales o sondas ajustadas sobre características preextraídas.

El repositorio es de acceso restringido (gated) en Hugging Face, requiere aceptar condiciones y su licencia es la propia de DINOv3 (`dinov3`), que no es de código abierto permisivo. El tamaño del repositorio es de 0.0 GB, lo que sugiere que los pesos pueden no estar materializados en el momento de la consulta o que se trata de un artefacto muy ligero (solo sondas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-7B) como backbone DINOv3, con sondas de clasificación sobre características congeladas |
| Parametros totales | Aproximadamente 7 mil millones en el backbone (ViT-7B); tamaño de las sondas no disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de visión; resolución de entrada no especificada en la información proporcionada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión); no disponible |
| Licencia | `dinov3` (licencia específica de DINOv3, no permisiva; acceso restringido) |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov3-vit7b16-pretrain-lvd1689m`, un Vision Transformer con parche de 16x16 y aproximadamente 7 mil millones de parámetros, preentrenado de forma auto-supervisada por Meta sobre el dataset LVD-1689M. DINOv3 emplea técnicas de destilación auto-supervisada y objetivos de coherencia de representaciones; el backbone produce embeddings visuales de alta calidad que se reutilizan como extractor de características congelado.

Sobre ese backbone, el repositorio `dinov3-7b-animalclue-feather-probes` añade sondas (probes) de clasificación para la tarea de identificación de plumas dentro de AnimalClue. No se dispone de información sobre el número de tokens de entrenamiento de las sondas, la composición exacta del dataset AnimalClue, ni si se aplicó ajuste fino parcial, RLHF o DPO (no aplicable en visión). La información proporcionada no detalla la innovación técnica de las sondas ni la estrategia de congelación.

## Capacidades

- Extracción de características visuales mediante el backbone DINOv3 ViT-7B.
- Clasificación de imágenes orientada a la tarea de plumas (feather) del dataset AnimalClue.
- Reutilización de representaciones auto-supervisadas para tareas de clasificación fina en dominios biológicos.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües (modelo puramente visual).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales más allá de la clasificación.

## Casos de uso

- Baseline de clasificación de plumas en investigación ornitológica: el modelo sirve como referencia para comparar nuevas sondas o ajustes finos sobre DINOv3 en la tarea de identificar especies o atributos de plumas a partir de imágenes.
- Evaluación de representaciones DINOv3: investigadores que quieran medir la calidad de los embeddings del backbone ViT-7B en una tarea biológica concreta pueden usar este repositorio como punto de partida reproducible.
- Prototipado de pipelines de visión con backbone congelado: al tratarse de sondas sobre características preextraídas, permite integrar la clasificación en un pipeline donde el coste de inferencia del backbone se amortiza con extracción por lotes.
- Comparación de arquitecturas de probes: útil para estudiar qué tipo de sonda (lineal, MLP, atención) funciona mejor sobre DINOv3 en clasificación fina de atributos visuales.
- Docencia y experimentación en visión auto-supervisada: sirve como ejemplo práctico de reutilización de un backbone preentrenado para una tarea downstream acotada.
- Generación de datasets etiquetados asistida: las predicciones del modelo pueden usarse para preetiquetar imágenes de plumas y acelerar la anotación manual en proyectos de biodiversidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el backbone ViT-7B en precisión completa requiere del orden de decenas de GB, pero la información proporcionada no confirma la configuración exacta ni el tamaño de las sondas.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del backbone se intuye necesidad de GPU de datacenter (A100, H100) para inferencia en FP16, pero no se confirma.
- ¿Cabe en GPU de consumo? No disponible; el backbone de 7B parámetros difícilmente cabe en GPUs de consumo sin cuantización, pero no se aporta dato verificado.
- Opciones de despliegue: no disponible (no se especifican vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/dinov3-7b-animalclue-feather-probes | ~7B (backbone) + sondas | No disponible | Clasificación de plumas (AnimalClue) | `dinov3` (restringida) | Gated en HF |
| facebook/dinov3-vit7b16-pretrain-lvd1689m | ~7B | No disponible | Backbone visual auto-supervisado | `dinov3` | HF |
| Otros baselines AnimalClue | No disponible | No disponible | Clasificación biológica | No disponible | No disponible |

No se dispone de información suficiente para comparar rendimiento numérico con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio es de acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar.
- La licencia `dinov3` no es permisiva; el uso comercial puede estar restringido y debe revisarse antes de cualquier despliegue en producción.
- No es un modelo generativo ni de lenguaje: no admite prompts textuales ni tool calling.
- El alcance es muy específico (clasificación de plumas en AnimalClue); no se debe asumir generalización a otras tareas visuales sin validación.
- Riesgo de sesgo y sobreajuste al dataset AnimalClue: la composición del dataset no está documentada en la información disponible.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos en clasificación fuera de distribución.
- El tamaño del repositorio (0.0 GB) y las fechas de creación/actualización (diciembre de 2026) sugieren que el artefacto puede estar incompleto o ser meramente declarativo; conviene verificar la integridad antes de usarlo.
- No se documentan limitaciones de contexto ni de idioma porque no aplican a un modelo visual.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-animalclue-feather-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Repositorio DINOv3 (Meta): no disponible en la información proporcionada
- Paper DINOv3: no disponible en la información proporcionada
- Dataset AnimalClue: no disponible en la información proporcionada
