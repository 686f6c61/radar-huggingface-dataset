# gatheluck/vjepa21-vitg-coco2017-linear-probe-rank0

## Resumen

V-JEPA 2.1 ViT-g/16 sobre COCO 2017 es un conjunto de sondas lineales (linear probes) entrenadas sobre el codificador congelado V-JEPA 2.1 ViT-g/16 para la tarea de detección de objetos. Lo publica el equipo Vision Model Baselines (cuenta `gatheluck`) como parte de una batería de baselines para evaluar representaciones visuales. No es un modelo generativo ni un detector entrenado de extremo a extremo: es un cabezal de detección (pirámide de características, red de propuestas de regiones y cabezas de interés de región) que se entrena sobre características extraídas de un encoder congelado que debe descargarse por separado.

El interés de esta publicación es metodológico: proporciona pesos de sondas lineales con métricas reproducibles (Box AP entre 35,18 y 35,79 según semilla) y un `task_config.json` con hashes del encoder base, claves entrenables y sumas de verificación de los ficheros. Esto permite a investigadores comparar la calidad de las representaciones de V-JEPA 2.1 frente a otros encoders visuales sin reentrenar el backbone, y auditar la reproducibilidad del pipeline.

El repositorio es muy ligero (0,2 GB) porque solo contiene los parámetros del cabezal entrenado, no el encoder. La licencia MIT se aplica exclusivamente a los parámetros del cabezal y a la documentación generados por el equipo; los materiales upstream (encoder V-JEPA 2.1, imágenes y anotaciones de COCO 2017) quedan bajo sus propias condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas lineales de detección (FPN + RPN + cabezas ROI) sobre encoder congelado V-JEPA 2.1 ViT-g/16 |
| Parametros totales | No disponible (solo se publican los parámetros del cabezal; el encoder se descarga aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; resolución de entrada no especificada en la información disponible) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes cuantizadas publicadas) |
| Idiomas soportados | No aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT (solo cabezal y documentación; upstream bajo sus propios términos) |
| Formato de pesos | safetensors (`weights/seed-0.safetensors`, `seed-1.safetensors`, `seed-2.safetensors`) |

## Arquitectura y entrenamiento

El sistema combina un codificador V-JEPA 2.1 ViT-g/16 congelado con un cabezal de detección entrenado que incluye una pirámide de características (FPN), una red de propuestas de regiones (RPN) y cabezas de interés de región (ROI heads). El entrenamiento se realizó durante 12 épocas sobre COCO 2017 en un run de ocho procesos; cada fichero publicado contiene los parámetros guardados por el rango 0 de ese run. El encoder no se ajusta: las características se extraen una vez y el cabezal aprende sobre ellas, lo que convierte a estas sondas en una medida directa de la calidad de las representaciones del backbone.

La verificación de exportación se realizó con tres imágenes reales por semilla y no repitió el benchmark completo; según la model card, las sondas exportadas y las originales produjeron cajas, puntuaciones y etiquetas idénticas en el mismo orden. El `task_config.json` documenta los hashes del encoder base, las claves entrenables y las sumas de verificación de los ficheros, lo que facilita la auditoría y la reproducción. No se detalla en la información disponible la composición exacta del dataset de entrenamiento más allá de COCO 2017, ni si hubo aumentos de datos o estrategias de inicialización específicas.

## Capacidades

- Detección de objetos sobre imágenes COCO 2017 mediante cabezal FPN + RPN + ROI heads.
- Evaluación de representaciones visuales de un encoder congelado (uso principal como baseline).
- Reproducibilidad verificable: hashes del encoder, claves entrenables y checksums en `task_config.json`.
- Carga programática de pesos con `safetensors.torch.load_file` y validación de claves contra `trainable_keys`.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Evaluación de encoders visuales: usar las sondas como referencia para medir cuánta información semántica retiene V-JEPA 2.1 ViT-g/16 frente a otros backbones congelados, comparando Box AP en las mismas condiciones.
- Investigación en representaciones auto-supervisadas: analizar la calidad de las características de V-JEPA 2.1 sin necesidad de reentrenar el encoder, gracias a que el cabezal es ligero y se entrena en 12 épocas.
- Reproducción de baselines: cargar los tres seeds publicados y verificar que las cajas, puntuaciones y etiquetas coinciden con las reportadas, usando el `task_config.json` para validar integridad.
- Detección de objetos en prototipos de investigación: emplear el pipeline completo (encoder congelado + cabezal) para tareas de localización sobre imágenes similares a COCO, asumiendo las limitaciones de un cabezal entrenado solo en ese dominio.
- Auditoría de pipelines de visión: comparar el comportamiento de las sondas exportadas frente a las originales con las tres imágenes por semilla indicadas, como control de calidad de la exportación.
- Docencia y formación: ilustrar el paradigma de evaluación lineal sobre encoders congelados con un ejemplo reproducible, ligero (0,2 GB) y con métricas publicadas por semilla.

## Benchmarks y rendimiento

Resultados reportados en la model card (Box AP en escala 0–100, IoU de 0,50 a 0,95):

| Semilla | Box AP |
|---:|---:|
| 0 | 35,201765 |
| 1 | 35,180009 |
| 2 | 35,792598 |

No se han publicado en la información disponible resultados comparativos con otros encoders ni métricas adicionales (AP50, AP75, AP por tamaño de objeto).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del encoder V-JEPA 2.1 ViT-g/16, que debe cargarse por separado y no se incluye en el repositorio.
- GPU recomendadas: no especificadas en la información disponible; el tamaño del encoder ViT-g/16 sugiere GPUs de gama alta, pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada; el repositorio solo contiene el cabezal (0,2 GB), por lo que el requisito real lo marca el encoder externo.
- Opciones de despliegue: carga mediante `safetensors` en PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros baselines de detección lineal sobre encoders congelados ni métricas comparables de modelos alternativos.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar el encoder V-JEPA 2.1 ViT-g/16 desde el repositorio de Facebook Research y cargarlo por separado.
- Entrenado exclusivamente sobre COCO 2017; el rendimiento fuera de ese dominio no está caracterizado.
- Solo se publican tres semillas y la verificación de exportación usó tres imágenes por semilla, sin repetir el benchmark completo.
- La licencia MIT cubre únicamente los parámetros del cabezal y la documentación del equipo; el encoder, las imágenes y las anotaciones upstream mantienen sus propias licencias (véase `NOTICE`).
- Sin datos sobre sesgos, robustez ante dominios distintos o comportamiento con imágenes fuera de distribución.
- Sin soporte de texto, tool calling ni agentes; no debe evaluarse como modelo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/vjepa21-vitg-coco2017-linear-probe-rank0
- Página del proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Encoder V-JEPA 2.1 (checkpoints preentrenados): https://github.com/facebookresearch/vjepa2/tree/204698b45b3712590f06245fbfba32d3be539812#v-jepa-21-pretrained-checkpoints
- Configuración de la tarea: `task_config.json` (incluido en el repositorio)
- Licencia: `LICENSE` (incluido en el repositorio)
- Aviso legal upstream: `NOTICE` (incluido en el repositorio)
