# BH-Language-AI/lumi-vl-8b-cua-stage3-4mp

## Resumen

lumi-vl-8b-cua-stage3-4mp es un adaptador LoRA experimental desarrollado por BH-Language-AI sobre el modelo multimodal Qwen/Qwen3.5-9B, orientado a tareas de computer-use (CUA) y localización de elementos de interfaz gráfica (GUI grounding). El adaptador se entrena específicamente para predecir la coordenada de un elemento de interfaz (texto o icono) a partir de una captura de pantalla y una instrucción en lenguaje natural, una capacidad clave para agentes que operan escritorios y aplicaciones reales.

El modelo base Qwen3.5-9B cuenta con 9,41 mil millones de parámetros, 32 capas, dimensión oculta de 4096 y una ventana de contexto de 262 000 tokens, con soporte multimodal de visión y texto en bf16 (aproximadamente 18,8 GB de pesos). Sobre esa base, este adaptador representa la etapa 3 de un pipeline de entrenamiento por fases, inicializado desde el adaptador Stage-2 y entrenado durante 800 pasos a resolución de 4 MP con una tasa de aprendizaje de 4e-5.

La relevancia de esta ficha es doble: por un lado, documenta un caso de iteración de entrenamiento que empeoró el resultado respecto a la etapa anterior (Stage-3 obtiene 59,75 % en 4 MP frente al 64,5 % de Stage-2), un hallazgo útil para quien diseñe pipelines de adaptación para GUI grounding. Por otro lado, el autor marca explícitamente el modelo como experimental y no recomendado para producción, lo que conviene tener presente antes de evaluar su adopción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión + texto) sobre Qwen/Qwen3.5-9B; adaptador LoRA (PEFT) |
| Parametros totales | 9,41 B (modelo base); el adaptador LoRA añade un número de parámetros no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262 000 tokens (modelo base) |
| Tipos de cuantizacion | no disponible para el adaptador; el base admite bf16 (≈18,8 GB) y cuantizaciones derivadas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B, un transformer multimodal de 32 capas con dimensión oculta de 4096 y contexto de 262 000 tokens, capaz de procesar imagen y texto. El adaptador es un LoRA entrenado con la librería PEFT, inicializado desde el adaptador Stage-2 y ajustado durante 800 pasos a resolución de 4 MP con learning rate 4e-5.

El entrenamiento de Stage-3 añadió un dataset de recolección (harvest) de 2 591 muestras compuesto por páginas wiki, documentación, repositorios de GitHub, Hugging Face, Hacker News, además de aplicaciones de escritorio de Windows (Settings, Explorer, Wordpad, Paint) y una interfaz de harness, con un peso 4× sobre ese conjunto. La conclusión publicada por el autor es que la mejora observada al pasar a 4 MP proviene de la resolución y no del entrenamiento con harvest: el dataset era mayoritariamente web y perjudicó ligeramente el resultado. La tarea de entrenamiento es de grounding: dada una captura y una instrucción, el modelo debe predecir un punto que caiga dentro del bounding box del elemento objetivo, sin tolerancia.

## Capacidades

- Localización de elementos de interfaz (GUI grounding): predice coordenadas de texto e iconos sobre capturas de pantalla en resolución nativa y a 4 MP.
- Comprensión de imagen y texto gracias al modelo base multimodal Qwen3.5-9B.
- Generación de texto y respuesta a instrucciones en lenguaje natural (heredadas del base).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: orientado a computer-use, pero sin datos que confirmen razonamiento multi-paso autónomo.
- Capacidades multilingües: no disponible.
- Capacidades especiales: modo thinking, visión, audio: visión confirmada por el modelo base; thinking y audio no disponibles.

## Casos de uso

- Automatización de pruebas de interfaz: el modelo puede localizar botones, campos y enlaces a partir de una instrucción y una captura, lo que permite generar acciones de clic en suites de test end-to-end de aplicaciones de escritorio.
- Agentes de computer-use en escritorio: integrado en un bucle de agente que captura la pantalla, consulta al modelo la coordenada del siguiente elemento y ejecuta la acción, adecuado por su entrenamiento específico en grounding de GUI.
- Asistencia a usuarios con accesibilidad: localización de controles en pantalla para guiar a personas con dificultades motoras o visuales mediante instrucciones en lenguaje natural.
- Extracción de datos de aplicaciones legacy: identificar campos y etiquetas en interfaces de escritorio (Settings, Explorer, Wordpad) para automatizar la lectura de valores mostrados en pantalla.
- RPA (automatización robótica de procesos): sustituir selectores frágiles por localización visual de elementos en flujos que cambian de disposición entre versiones de la aplicación.
- Investigación en grounding visual: servir como punto de comparación reproducible (Stage-3 frente a Stage-2) para estudiar el efecto de la resolución y de los datasets de recolección en tareas de localización.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card, medidos sobre ScreenSpot-Pro con la regla de que el punto debe caer dentro del bounding box sin tolerancia:

| Metrica | Resultado |
|---|---|
| ScreenSpot-Pro nativo, 1.581 items | 64,71 % (1.023/1.581) |
| ScreenSpot-Pro nativo, texto | 76,05 % (743/977) |
| ScreenSpot-Pro nativo, icono | 46,36 % (280/604) |
| ScreenSpot-Pro 400 items @ 4 MP | 64,25 % (257/400) |
| Stage-2 @ 2 MP (n=400) | 51,25 % |
| Stage-2 @ 4 MP (n=400) | 64,5 % |
| Stage-3 (este adaptador) @ 2 MP (n=400) | 48,5 % |
| Stage-3 (este adaptador) @ 4 MP (n=400) | 59,75 % (239/400) |

Nota: la model card indica que el repositorio corresponde a un único modelo y que el 85,71 % (1.355/1.581) publicado en otros materiales corresponde a una cascada de tres modelos (27B + Indeed-UI-32B + KV-Ground-8B), publicada por separado como GAMA-Cascade y no atribuible a esta ficha. El autor también señala que la diferencia entre el 64,25 % medido y el 64,5 % reportado en la tarjeta es de un único item.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en bf16 ocupa aproximadamente 18,8 GB de pesos, por lo que se necesita una GPU con al menos 24 GB para inferencia en bf16 con margen para el adaptador y las activaciones; en cuantización de 8 bits se reduciría a unos 10-11 GB y en 4 bits a unos 5-6 GB, aunque no se han publicado mediciones específicas para este adaptador.
- GPU recomendadas: A100 (40/80 GB) o H100 para bf16 sin compromisos; RTX 4090 (24 GB) como mínimo práctico para bf16; RTX 3090 (24 GB) también viable.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 a bf16 con margen ajustado, y en GPUs de 12-16 GB si se aplica cuantización, si bien el adaptador no publica recetas de cuantización.
- Opciones de despliegue: transformers + PEFT (la única mostrada en la model card); vLLM, llama.cpp, Ollama y TGI no están documentados para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro | Licencia | Notas |
|---|---|---|---|---|---|
| lumi-vl-8b-cua-stage3-4mp (este) | 9,41 B (base) | 262k | 59,75 % @ 4 MP (n=400) | Apache-2.0 | Adaptador experimental, no recomendado para producción |
| lumi-vl-8b-cua-stage2 (misma familia) | 9,41 B (base) | 262k | 64,5 % @ 4 MP (n=400) | Apache-2.0 | Etapa anterior, recomendada por el autor |
| GAMA-Cascade | 27B + Indeed-UI-32B + KV-Ground-8B | no disponible | 85,71 % (1.355/1.581) | no disponible | Cascada de tres modelos, publicada por separado |

## Limitaciones y advertencias

- El autor marca el modelo como experimental y no recomendado para producción.
- Stage-3 rinde peor que Stage-2 en todas las resoluciones medidas: 48,5 % frente a 51,25 % a 2 MP y 59,75 % frente a 64,5 % a 4 MP.
- El dataset de harvest era mayoritariamente web y perjudicó el resultado; el autor lo reconoce explícitamente.
- Rendimiento desequilibrado entre tipos de elemento: 76,05 % en texto frente a 46,36 % en iconos en el conjunto nativo.
- La evaluación exige que el punto caiga dentro del bounding box sin tolerancia, criterio estricto que puede infravalorar el rendimiento en uso real.
- Riesgo de alucinación de coordenadas en interfaces no vistas o con disposiciones atípicas; no se han publicado análisis de sesgo.
- Idiomas soportados no documentados; la model card está parcialmente en serbocroata y las pruebas de uso muestran instrucciones en ese idioma.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B también es Apache-2.0 según la tarjeta, por lo que no se identifican restricciones adicionales; conviene verificar la licencia del base en su repositorio original.
- Los mirrors en GitCode, CSDN y sitios similares pueden no estar actualizados; la única versión mantenida es la de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-stage3-4mp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Cascada GAMA-Cascade: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Predicciones nativas (1.581 items): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_native_1581.clean.jsonl
- Predicciones a 4 MP (400 items): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_4mp_400.jsonl
- Repositorio del benchmark: https://github.com/gamai-io/cua
- DOI del benchmark: https://doi.org/10.5281/zenodo.24732632
- DOI de evidencia de acciones firmadas: https://doi.org/10.5281/zenodo.24732646
- Dataset de harvest (privado): datasets/BH-Language-AI/cua-harvest-data
