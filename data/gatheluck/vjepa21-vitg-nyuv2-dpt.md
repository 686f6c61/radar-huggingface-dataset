# gatheluck/vjepa21-vitg-nyuv2-dpt

## Resumen

V-JEPA 2.1 ViT-g/16 para profundidad métrica en NYUv2 con DPT es un checkpoint de cabecera de estimación de profundidad desarrollado por el equipo Vision Model Baselines (cuenta gatheluck). No es un modelo completo: contiene únicamente los 48 tensores del cabezal DPT entrenado sobre un codificador V-JEPA 2.1 ViT-g/16 congelado, que debe obtenerse por separado. Resuelve la tarea de estimación de profundidad monocular métrica sobre el conjunto NYU Depth V2 y se publica como referencia reproducible de línea base para comparativas de modelos de visión.

El interés del artefacto es metodológico: se distribuyen tres semillas independientes del mismo entrenamiento, con puntuaciones RMSE no alineada de 0,4541 ± 0,0009 metros (media y desviación típica muestral sobre 3 semillas), lo que permite cuantificar la varianza de inicialización en este tipo de cabezales. El repositorio ocupa 0,2 GB y se publica bajo licencia MIT, aunque esta solo cubre los cabezales DPT inicializados de forma independiente y la documentación; el codificador congelado se rige por sus propios términos.

La entrada es de 224 × 224 píxeles y se emplean las cuatro capas del codificador indicadas en la configuración (índices basados en cero). La evaluación original mide RMSE de profundidad no alineada en metros, donde menor es mejor. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador V-JEPA 2.1 ViT-g/16 congelado + cabezal DPT (48 tensores entrenados) |
| Parametros totales | no disponible (el repositorio solo contiene los 48 tensores del cabezal DPT) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 224 × 224 píxeles) |
| Tipos de cuantizacion | BF16 (parámetros nativos y exportados); no se documentan otras |
| Idiomas soportados | no aplica (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT para cabezales y documentación; el codificador congelado se suministra aparte bajo sus propios términos |
| Formato de pesos | safetensors (un fichero por semilla: `weights/seed-0.safetensors`, `seed-1`, `seed-2`) |

## Arquitectura y entrenamiento

La arquitectura combina un codificador V-JEPA 2.1 ViT-g/16 congelado con un cabezal DPT de inicialización independiente. El checkpoint no incluye el codificador: solo los 48 tensores del cabezal por semilla, que se cargan con `safetensors.torch.load_file` y se verifica que el estado tenga exactamente 48 entradas. La configuración de la tarea reside en `task_config.json`, que especifica las cuatro capas del codificador (índices basados en cero) que alimentan el cabezal DPT.

El entrenamiento se realizó sobre NYU Depth V2 para profundidad métrica, con tres semillas independientes (0, 1 y 2) para medir la variabilidad de inicialización. La evaluación original reporta RMSE no alineada de 0,4541 ± 0,0009 metros. Una prueba adicional comprobó que los parámetros BF16 nativos y exportados producen mapas de profundidad crudos idénticos en 224 × 224 sobre tres imágenes de evaluación para cada semilla, aunque esa prueba no repitió la evaluación completa original. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste por RLHF o DPO, algo esperable en un modelo de visión de este tipo.

## Capacidades

- Estimación de profundidad monocular métrica a partir de una imagen RGB de 224 × 224 píxeles.
- Predicción de mapas de profundidad crudos en metros, evaluables mediante RMSE no alineada.
- Reproducibilidad multi-semilla: tres checkpoints con puntuaciones documentadas y hashes SHA-256 verificables.
- Compatibilidad con BF16 tanto en parámetros nativos como exportados, con resultados idénticos en la prueba realizada.
- Integración como línea base en pipelines de evaluación de modelos de visión (colección "Revisiting Vision Model Baselines in the Deep Learning Era").
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de una sola tarea.

## Casos de uso

- Evaluación comparativa de codificadores de visión: sirve como referencia reproducible para medir si un nuevo codificador o cabezal mejora la RMSE de profundidad sobre NYUv2, con varianza de semilla cuantificada (0,0009 m).
- Investigación en estimación de profundidad monocular: el cabezal DPT congelado sobre V-JEPA 2.1 permite aislar el efecto del codificador frente al del cabezal en experimentos controlados.
- Reconstrucción 3D en interiores: los mapas de profundidad métrica en metros son directamente utilizables para generar nubes de puntos de escenas tipo NYUv2 (habitaciones, mobiliario) en robótica de interior.
- Aumento de datos sintéticos: la profundidad predicha puede emplearse para condicionar generación de imágenes o para supervisión débil en datasets sin anotación de profundidad.
- Navegación asistida y evitación de obstáculos: la salida métrica en metros facilita umbrales físicos directos en sistemas embebidos que trabajen a 224 × 224.
- Docencia y replicación: al publicarse las tres semillas con hashes, es un caso práctico para enseñar reproducibilidad, control de varianza y verificación de checkpoints en visión por computador.
- Integración en pipelines de CI para modelos de visión: la comprobación de identidad BF16 nativo/exportado puede automatizarse como test de regresión numérica.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| RMSE no alineada (m) | 0,4541 ± 0,0009 | NYU Depth V2 | Media y desviación típica muestral sobre 3 semillas |
| Semilla 0 | 0,45329 | NYU Depth V2 | Puntuación original |
| Semilla 1 | 0,45408 | NYU Depth V2 | Puntuación original |
| Semilla 2 | 0,45499 | NYU Depth V2 | Puntuación original |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, algo esperable al tratarse de un modelo de visión de una sola tarea.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio pesa 0,2 GB y solo contiene los cabezales, por lo que el grueso de memoria lo determina el codificador V-JEPA 2.1 ViT-g/16, que debe descargarse aparte.
- GPU recomendadas: no se especifican en la información disponible; por el tamaño del codificador ViT-g/16 se recomienda una GPU con al menos 16-24 GB de VRAM para inferencia en BF16, aunque este dato no está confirmado por el autor.
- GPU de consumo: no confirmado; un codificador ViT-g/16 en BF16 probablemente no quepa en GPUs de 8 GB, pero no hay datos publicados que lo verifiquen.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V-JEPA 2.1 ViT-g/16 + DPT (este) | Cabezal de 48 tensores + codificador aparte | 224 × 224 | Profundidad métrica NYUv2 | MIT (cabezal) | Hugging Face |
| Otros cabezales DPT sobre codificadores ViT | no disponible | no disponible | Profundidad monocular | no disponible | no disponible |
| Depth Anything y familia | no disponible | no disponible | Profundidad monocular | no disponible | no disponible |

No se dispone en la información proporcionada de datos comparativos verificables con alternativas concretas; la comparativa queda limitada a la referencia cualitativa de la familia DPT.

## Limitaciones y advertencias

- El checkpoint no es autónomo: requiere descargar por separado el codificador V-JEPA 2.1 ViT-g/16 oficial y las imágenes y anotaciones de NYUv2.
- La licencia MIT cubre solo los cabezales DPT y la documentación; el codificador congelado tiene sus propios términos, que deben revisarse antes de uso comercial.
- Entrada fija de 224 × 224 píxeles: no se documenta soporte para resoluciones mayores ni para imágenes de otras proporciones.
- Entrenado y evaluado exclusivamente en NYU Depth V2 (escenas de interior); el rendimiento en exteriores, escenas nocturnas u otros dominios no está caracterizado.
- La métrica reportada es RMSE no alineada, sensible a sesgos de escala; no se publican métricas alineadas ni relativas.
- Riesgo de alucinación estructural: como todo modelo de profundidad monocular, puede generar geometría plausible pero incorrecta en regiones ocluidas, superficies reflectantes o texturas repetitivas.
- Sesgos de dataset: NYUv2 está sesgado hacia interiores domésticos y oficinas de una región geográfica concreta.
- Sin datos de benchmarks adicionales ni de latencia/throughput; la validación BF16 solo se hizo sobre tres imágenes y no repite la evaluación completa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/vjepa21-vitg-nyuv2-dpt
- Checkpoints preentrenados oficiales de V-JEPA 2.1: https://github.com/facebookresearch/vjepa2/tree/204698b45b3712590f06245fbfba32d3be539812#v-jepa-21-pretrained-checkpoints
- Guía de evaluación: https://github.com/gatheluck/VisionModelBaselines/blob/main/docs/CVPR_ADAPTATION.md
- Sitio del equipo Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Colección de papers: https://huggingface.co/collections/gatheluck/revisiting-vision-model-baselines-in-the-deep-learning-era-6b0fa1bf48896fd08f76a11c
