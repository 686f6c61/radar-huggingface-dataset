# gatheluck/raev2-k7-coco2017-linear-probe-rank0

## Resumen

RAEv2 K7 (DINOv3-L features) on COCO 2017 object detection es un conjunto de sondas lineales (linear probes) entrenadas sobre características congeladas del codificador DINOv3-L para la tarea de detección de objetos en COCO 2017. Lo desarrolla el equipo Vision Model Baselines del usuario gatheluck y se publica como parte de un esfuerzo de evaluación de representaciones visuales, no como un modelo generativo autónomo.

El artefacto no contiene un codificador completo ni un decodificador RAEv2: únicamente incluye los parámetros entrenables del detector (pirámide de características, red de propuestas de región y cabezas de región de interés) que se cargan sobre el encoder DINOv3-L congelado, obtenido por separado. La lectura K7 promedia las características de parche de las capas 11, 13, 15, 17, 19, 21 y 23 de DINOv3-L y añade la media espacial de la capa 23.

Es relevante como referencia reproducible de baseline para detección de objetos: publica tres semillas con métricas Box AP entre 38,78 y 39,02 en la escala 0-100, lo que permite comparar el rendimiento de representaciones congeladas frente a encoders afinados. El tamaño del repositorio es de 0,2 GB y la licencia es la DINOv3 License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector sobre encoder congelado DINOv3-L (ViT-L/16) con lectura K7 de capas; incluye FPN, RPN y cabezas RoI |
| Parametros totales | No disponible (solo se publican los parametros entrenables del detector) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | DINOv3 License (license_name: dinov3, license: other) |
| Formato de pesos | safetensors (un fichero por semilla: seed-0, seed-1, seed-2) |

## Arquitectura y entrenamiento

El sistema combina un encoder ViT DINOv3-L congelado (facebook/dinov3-vitl16-pretrain-lvd1689m) y una cabeza de detección entrenable. La lectura K7 agrega las características de parche de siete capas intermedias (11, 13, 15, 17, 19, 21 y 23) y suma la media espacial de la capa 23. Sobre esa representación se entrena un detector con feature pyramid, region proposal network y cabezas de region of interest. Ni el decodificador RAEv2 ni el diffusion transformer intervienen en el pipeline.

Las sondas lineales se entrenaron durante 12 épocas en un run de ocho procesos, y cada fichero contiene los parámetros guardados por el rango 0. El conjunto de datos es COCO 2017 con tareas de detección de objetos. La métrica reportada es Box AP en escala 0-100 sobre umbrales IoU de 0,50 a 0,95. La verificación de exportación usó tres imágenes reales por semilla y no repitió el benchmark completo.

## Capacidades

- Detección de objetos sobre imágenes de COCO 2017 mediante características congeladas de DINOv3-L.
- Localización y clasificación de cajas delimitadoras con FPN, RPN y cabezas RoI.
- Evaluación de representaciones visuales como baseline reproducible (tres semillas).
- Extracción de características visuales de múltiples capas (K7) para tareas de sondeo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No incluye modo thinking, visión generativa ni audio.

## Casos de uso

- Baseline de detección de objetos: usar las tres semillas publicadas para comparar el Box AP de nuevas representaciones visuales congeladas frente a DINOv3-L en COCO 2017, manteniendo fijo el protocolo de evaluación.
- Investigación en representaciones visuales: analizar qué aporta la lectura K7 (promedio de capas 11 a 23 más media espacial de la 23) frente a lecturas de una sola capa en tareas de detección.
- Reproducibilidad de experimentos: cargar los safetensors por nombre sobre el encoder congelado y verificar checksums con task_config.json para replicar exactamente los resultados publicados.
- Prototipado de pipelines de detección: integrar el detector con DINOv3-L en entornos de investigación donde no se requiere reentrenar el encoder y se busca un coste de entrenamiento reducido (12 épocas).
- Evaluación de robustez por semilla: comparar la variabilidad entre las tres semillas (38,78 a 39,02 Box AP) para estimar la estabilidad del baseline antes de adoptar una arquitectura.
- Docencia y formación: usar el repositorio como ejemplo práctico de sonda lineal sobre encoder congelado con verificación de exportación incluida.

## Benchmarks y rendimiento

| Semilla | Box AP (escala 0-100, IoU 0,50-0,95) |
|---|---:|
| 0 | 38,934069 |
| 1 | 38,784553 |
| 2 | 39,017561 |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), ni comparaciones directas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del encoder DINOv3-L congelado, que debe cargarse por separado y no se incluye en el repositorio.
- GPU recomendadas: no disponible; el tamaño del artefacto (0,2 GB) corresponde solo a las sondas, no al encoder.
- Viabilidad en GPU de consumo: no disponible; requiere evaluar el encoder DINOv3-L completo, que no forma parte de esta release.
- Opciones de despliegue: carga con safetensors (`safetensors.torch.load_file`) sobre la arquitectura correspondiente con el encoder congelado; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este artefacto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAEv2 K7 linear probe (este) | No disponible (solo sondas) | No aplica | Deteccion COCO 2017 | DINOv3 License | Hugging Face |
| DINOv3-L (encoder base) | No disponible en la informacion | No aplica | Vision general | DINOv3 License | Hugging Face (facebook/dinov3-vitl16-pretrain-lvd1689m) |
| Otros baselines de Vision Model Baselines | No disponible | No aplica | Vision | No disponible | Proyecto gatheluck.github.io/VisionModelBaselines |

No se dispone de datos suficientes para comparar Box AP con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no incluye el encoder, las imágenes ni las anotaciones; es imprescindible obtener DINOv3-L por separado.
- No es un modelo autónomo: sin el encoder congelado y la arquitectura de detección adecuada, los pesos no son utilizables.
- Solo se evalúa en COCO 2017; no hay evidencia de generalización a otros dominios o datasets.
- La verificación de exportación usó tres imágenes por semilla y no repitió el benchmark completo, por lo que la validación es limitada.
- La licencia DINOv3 License condiciona el uso comercial; es necesario revisar LICENSE y NOTICE antes de cualquier despliegue en producción.
- No se documentan sesgos, riesgo de alucinación ni comportamiento multilingüe por tratarse de un modelo de visión sin generación de lenguaje.
- El artefacto está pensado para investigación y evaluación de baselines, no como detector listo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/raev2-k7-coco2017-linear-probe-rank0
- Encoder DINOv3-L: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Página del proyecto: https://gatheluck.github.io/VisionModelBaselines/
- Configuración de la tarea: task_config.json (en el repositorio)
- Licencia: LICENSE (en el repositorio)
- Aviso legal: NOTICE (en el repositorio)
- Pesos: weights/seed-0.safetensors, weights/seed-1.safetensors, weights/seed-2.safetensors
