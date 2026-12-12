# gatheluck/dinov3-vitb16-nyuv2-linear-probe

## Resumen

DINOv3 ViT-B/16 frozen-feature probes for NYU Depth V2 es un conjunto de tres cabezas de regresión (linear probes) entrenadas sobre un encoder DINOv3 ViT-B/16 congelado para estimación de profundidad monocular. Lo publica el usuario gatheluck como material de reproducibilidad del artículo *Revisiting Vision Model Baselines in the Deep Learning Era*, y se corresponde con la fila DINOv3 ViT-B/16 de la Tabla Suplementaria 30 de dicho trabajo. No es un modelo generativo ni un sistema de profundidad autónomo: es un artefacto de evaluación que demuestra cuánta información de profundidad contiene el espacio de características de DINOv3 sin ajuste fino del backbone.

El repositorio contiene únicamente los pesos de la proyección de profundidad (tres semillas en formato safetensors) y la documentación asociada; el encoder congelado debe descargarse por separado desde `facebook/dinov3-vitb16-pretrain-lvd1689m`. La proyección lee la rejilla espacial final de tokens de parche del ViT y produce un mapa de profundidad. El RMSE reportado es de 0,593 ± 0,000 sobre NYU Depth V2, calculado sobre tres semillas.

Su relevancia es metodológica: ofrece una línea base reproducible y barata (solo se entrena una cabeza lineal sobre características congeladas) para comparar encoders visuales en profundidad monocular, y permite verificar la estabilidad del readout entre semillas. El tamaño del repositorio es de 0,0 GB, lo que refleja que solo se distribuyen los parámetros de la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (DINOv3) congelado + cabeza de proyección lineal a profundidad |
| Parametros totales | no disponible (el repo solo incluye los parámetros de la tarea; el backbone se obtiene aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen; resolución no especificada en la información) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | DINOv3 License (license_name: dinov3, license: other) |
| Formato de pesos | safetensors (tres ficheros: seed-0, seed-1, seed-2) |

## Arquitectura y entrenamiento

El sistema combina un encoder DINOv3 ViT-B/16 preentrenado (checkpoint `facebook/dinov3-vitb16-pretrain-lvd1689m`, entrenado con el corpus LVD-1689M) que permanece congelado, y una proyección de profundidad que se aplica sobre la rejilla espacial final de tokens de parche. Se trata, por tanto, de una sonda de características congeladas (frozen-feature probe): el backbone no recibe gradientes y solo se optimizan los parámetros de la cabeza.

El entrenamiento se realiza sobre NYU Depth V2 (Silberman et al.) y se repite con tres semillas (0, 1 y 2), exportando un fichero safetensors por semilla. No se especifican en la información disponible el número de épocas, el optimizador, la resolución de entrada ni la composición exacta del split. La innovación técnica es la evaluación controlada de la calidad de las representaciones de DINOv3 para profundidad sin ajuste del encoder, con verificación de que los tres ficheros exportados reproducen las salidas de sus checkpoints originales en tres imágenes reales de evaluación.

## Capacidades

- Estimación de profundidad monocular densa a partir de una imagen, mediante la proyección lineal sobre los tokens de parche del ViT.
- Extracción de características visuales genéricas a través del backbone DINOv3 ViT-B/16 (autosupervisado).
- Reproducibilidad de línea base: tres semillas independientes para medir varianza del readout.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye modo thinking, visión generativa, audio ni otras modalidades.
- Uso previsto como referencia de evaluación, no como componente de producto final.

## Casos de uso

- Evaluación de encoders visuales: sirve como línea base fija para comparar DINOv3 ViT-B/16 con otros backbones (CLIP, SigLIP, ViT preentrenados) en profundidad monocular sobre NYU Depth V2, usando el mismo protocolo de sonda congelada.
- Reproducción de resultados académicos: permite replicar la fila DINOv3 ViT-B/16 de la Tabla Suplementaria 30 del artículo cargando cada semilla y verificando el RMSE de 0,593.
- Análisis de estabilidad entre semillas: al disponer de tres checkpoints con RMSE 0,593, 0,594 y 0,593, se puede cuantificar la varianza del readout y detectar si una mejora reportada es significativa.
- Prototipado rápido de profundidad: para equipos que ya tienen el encoder DINOv3 desplegado, añadir esta cabeza lineal es una vía de bajo coste para obtener mapas de profundidad aproximados sin entrenar un modelo dedicado.
- Investigación en representaciones: estudiar qué información geométrica codifica DINOv3 en su rejilla de tokens final, comparando con readouts alternativos (atención, MLP, decodificadores convolucionales).
- Docencia y validación de pipelines: ejemplo mínimo y verificable de cómo conectar un backbone congelado con una cabeza de tarea y cómo exportar/importar pesos safetensors con comprobación de claves y formas.

## Benchmarks y rendimiento

| Modelo | Tarea | Métrica | Resultado |
|---|---|---|---|
| DINOv3 ViT-B/16 linear probe (seed 0) | Profundidad monocular (NYU Depth V2) | RMSE (menor es mejor) | 0,593 |
| DINOv3 ViT-B/16 linear probe (seed 1) | Profundidad monocular (NYU Depth V2) | RMSE (menor es mejor) | 0,594 |
| DINOv3 ViT-B/16 linear probe (seed 2) | Profundidad monocular (NYU Depth V2) | RMSE (menor es mejor) | 0,593 |
| Media de las tres semillas | Profundidad monocular (NYU Depth V2) | RMSE | 0,593 ± 0,000 |

No se han publicado en la información disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende del backbone DINOv3 ViT-B/16, que se descarga por separado y no se cuantifica en el repositorio.
- GPU recomendadas: no disponible. Al tratarse de un ViT-B/16, es esperable que quepa en GPUs de consumo, pero no se confirma en la documentación.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI; son herramientas orientadas a modelos de lenguaje y no aplican directamente).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otras sondas de profundidad ni con modelos dedicados de estimación de profundidad monocular (por ejemplo, MiDaS o Depth Anything), por lo que no se puede establecer una comparativa rigurosa sin inventar datos.

## Limitaciones y advertencias

- El repositorio no contiene el encoder: es imprescindible descargar `facebook/dinov3-vitb16-pretrain-lvd1689m` por separado y construir el modelo de evaluación según `task_config.json`.
- Solo se distribuyen los parámetros de la tarea y la documentación; no es un modelo autónomo listo para inferencia directa.
- El rendimiento está acotado por la calidad de las características congeladas de DINOv3; no hay ajuste fino del backbone.
- El RMSE de 0,593 corresponde a NYU Depth V2; no hay evidencia en la información disponible sobre generalización a otros dominios (exteriores, escenas sintéticas, imágenes médicas).
- No se detallan sesgos del dataset NYU Depth V2 ni su composición demográfica o de escenas.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí de predicciones de profundidad plausibles pero incorrectas en regiones ambiguas.
- Licencia DINOv3 License (license: other): es necesario revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial; no se garantiza permiso comercial implícito.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- No se especifican la resolución de entrada ni el preprocesado exacto, lo que puede afectar a la reproducibilidad si no se sigue `task_config.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/dinov3-vitb16-nyuv2-linear-probe
- Encoder base (DINOv3 ViT-B/16): https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Revisión concreta del encoder usada: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m/tree/5931719e67bbdb9737e363e781fb0c67687896bc
- Recursos del proyecto y del artículo: https://gatheluck.github.io/VisionModelBaselines/
- Dataset NYU Depth V2: https://cs.nyu.edu/~fergus/datasets/nyu_depth_v2.html
- Licencia DINOv3: fichero `LICENSE` del repositorio
- Atribución: fichero `NOTICE` del repositorio
- Configuración de la tarea: fichero `task_config.json` del repositorio
