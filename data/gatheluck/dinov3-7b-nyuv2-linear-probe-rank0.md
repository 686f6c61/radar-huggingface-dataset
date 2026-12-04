# gatheluck/dinov3-7b-nyuv2-linear-probe-rank0

## Resumen

DINOv3-7B on NYUv2 · Linear depth probes es un artefacto de investigación publicado por el usuario gatheluck que contiene las sondas lineales de profundidad (una convolución 1×1 más sesgo) entrenadas sobre el backbone congelado facebook/dinov3-vit7b16-pretrain-lvd1689m. No se trata de un modelo completo, sino de los pesos del cabezal de estimación de profundidad resultantes de un estudio de evaluación de baselines de visión. El repositorio almacena únicamente el componente de rango 0 de una evaluación de ocho rangos, con tres semillas distintas.

El interés del artefacto es metodológico: permite reproducir y auditar los resultados de un estudio comparativo de modelos de visión sobre el dataset NYUv2 de estimación de profundidad. El autor advierte explícitamente de que el RMSE medio publicado (en torno a 0,577 m) corresponde a la media de ocho sondas por rango y no puede atribuirse al fichero individual guardado, ya que cada sonda se inicializó con una semilla dependiente del rango y los gradientes se promediaron entre rangos.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamaño de 0,0 GB (solo pesos del cabezal) y requiere obtener por separado tanto el backbone DINOv3 ViT-7B/16 como el dataset NYUv2. La licencia es la DINOv3 License de Meta, no una licencia open source estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal de profundidad: convolución 1×1 + bias sobre features densas de parches de un ViT congelado (DINOv3 ViT-7B/16) |
| Parametros totales | No disponible (el repositorio solo contiene el cabezal; el backbone DINOv3 ViT-7B/16 se obtiene aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; resolución de entrada 16 px por parche, resolución de imagen no especificada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de visión, sin capacidades de texto) |
| Licencia | DINOv3 License (licencia propia de Meta, etiquetada como "other") |
| Formato de pesos | safetensors (ficheros por semilla: seed-0.safetensors, seed-1.safetensors, seed-2.safetensors) |

## Arquitectura y entrenamiento

La arquitectura es una sonda lineal de profundidad compuesta por una convolución 1×1 con sesgo que se aplica sobre las features densas de parches del backbone DINOv3 ViT-7B/16 congelado. El backbone no se entrena: permanece fijo y solo se optimiza el cabezal. La evaluación utiliza las features finales de parches densos.

El entrenamiento se realizó sobre NYUv2 con 30 épocas y 3.000 pasos de optimización por semilla. El estudio original evalúa ocho rangos (réplicas distribuidas) por semilla: los parámetros entrenables se inicializaron con semillas dependientes del rango, los gradientes se promediaron entre rangos y solo se guardó el estado del rango 0. Se publican tres semillas (0, 1 y 2) con RMSE medio de ocho rangos de 0,576882 m, 0,577834 m y 0,576863 m respectivamente.

La verificación incluida compara el probe exportado con el probe original guardado: producen valores de profundidad idénticos en los 50.176 píxeles de cada una de tres imágenes de test de NYUv2. Esta comprobación cubre solo 3 de las 654 imágenes de test, por lo que la validación es parcial. El autor indica que el backbone y el dataset deben obtenerse por separado.

## Capacidades

- Estimación de profundidad densa por píxel a partir de una imagen, mediante la sonda lineal sobre features de DINOv3 ViT-7B/16.
- No genera texto, código, matemáticas ni razonamiento: es exclusivamente un modelo de visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües (no procesa lenguaje).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales.
- Su función real es servir como baseline reproducible en estudios de estimación de profundidad.

## Casos de uso

- Reproducción de baselines académicos: cargar el backbone DINOv3 ViT-7B/16 en la revisión indicada, aplicar el cabezal `head.` (y `adapter.` si existe) con `strict=True` y comparar el RMSE contra los valores publicados en el estudio.
- Auditoría metodológica: verificar el efecto del promediado de gradientes entre rangos comparando las tres semillas publicadas.
- Evaluación de sondas lineales sobre features de DINOv3: usar el cabezal como referencia para medir cuánta información de profundidad contiene el espacio latente del backbone sin fine-tuning.
- Investigación en estimación de profundidad monocular: emplear la sonda como punto de partida o comparación frente a decodificadores más complejos.
- Docencia y experimentación: ejemplo mínimo de cómo adaptar un ViT congelado a una tarea densa con un cabezal de muy pocos parámetros.
- Validación de pipelines de evaluación: comprobar que el código de evaluación propio reproduce los valores de profundidad del probe en las imágenes de test indicadas.
- No es adecuado para producción: el repositorio no incluye el backbone, el dataset ni un pipeline de inferencia completo, y el autor desaconseja atribuir el RMSE medio al fichero individual.

## Benchmarks y rendimiento

Los únicos datos publicados son los RMSE medios de ocho rangos por semilla sobre NYUv2:

| Semilla | RMSE medio de ocho rangos (m) | Probe de rango 0 |
|---|---:|---|
| 0 | 0,576882 | seed-0.safetensors |
| 1 | 0,577834 | seed-1.safetensors |
| 2 | 0,576863 | seed-2.safetensors |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de visión.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende del backbone DINOv3 ViT-7B/16 (7B parámetros), que debe cargarse aparte y en fp16 requeriría del orden de 14 GB solo para pesos, más activaciones de features densas.
- GPU recomendadas: no especificadas por el autor; por tamaño del backbone, se requeriría una GPU de gama alta (A100, H100 o similar) para inferencia cómoda.
- GPU de consumo: no confirmado; un backbone de 7B en fp16 no cabe en GPUs de consumo de 8-12 GB sin cuantización, y el repositorio no documenta variantes cuantizadas.
- Opciones de despliegue: no documentadas; el autor solo describe la carga manual de safetensors con `strict=True` sobre el backbone congelado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este artefacto (gatheluck/dinov3-7b-nyuv2-linear-probe-rank0) | Sonda lineal sobre ViT congelado | Cabezal mínimo; backbone 7B aparte | No aplica | Profundidad monocular (NYUv2) | DINOv3 License | Hugging Face, 0 descargas |
| Depth Anything (variantes) | Modelo de profundidad monocular completo | No disponible en la información | No aplica | Profundidad monocular | No disponible en la información | No disponible en la información |
| MiDaS | Modelo de profundidad monocular completo | No disponible en la información | No aplica | Profundidad monocular | No disponible en la información | No disponible en la información |

No se dispone de datos comparativos verificados en la información proporcionada; la comparativa anterior es meramente categórica y no debe interpretarse como una evaluación de rendimiento.

## Limitaciones y advertencias

- El RMSE medio publicado corresponde a la media de ocho rangos; no puede atribuirse al fichero individual guardado (rango 0), tal como advierte el autor.
- Solo se guarda el componente de rango 0; no se distribuyen los otros siete rangos.
- La verificación de equivalencia cubre únicamente 3 de las 654 imágenes de test de NYUv2.
- El backbone DINOv3 ViT-7B/16 y el dataset NYUv2 deben obtenerse por separado; el repositorio no es autónomo.
- Licencia DINOv3 License (no open source estándar): revisar el fichero LICENSE y NOTICE antes de cualquier uso, especialmente comercial.
- Sin información sobre sesgos: no se documentan sesgos del cabezal ni del backbone en la información disponible.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de predicciones de profundidad erróneas en dominios distintos de NYUv2 (interiores).
- No hay datos de idioma, contexto ni cuantización porque no aplican a este artefacto.
- Uso en producción no recomendado: es un artefacto de investigación con 0 descargas y sin pipeline de inferencia documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-nyuv2-linear-probe-rank0
- Modelo base (DINOv3 ViT-7B/16): https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Revisión del backbone usada en el estudio: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m/tree/b80367753773648a6793235ab9c65cdbb029506f
- Estudio de baselines: https://gatheluck.github.io/VisionModelBaselines/
- Licencia DINOv3: https://huggingface.co/gatheluck/dinov3-7b-nyuv2-linear-probe-rank0/blob/main/LICENSE
- Aviso legal: https://huggingface.co/gatheluck/dinov3-7b-nyuv2-linear-probe-rank0/blob/main/NOTICE
