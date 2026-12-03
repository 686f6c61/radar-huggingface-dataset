# JobSeekers/rc-policy-weights-pptilt-fastempty3

## Resumen

`rc-policy-weights-pptilt-fastempty3` es un conjunto de pesos de percepción para robótica publicado por el usuario JobSeekers bajo el identificador interno `perception-fixture-v1`. No es un modelo de lenguaje: es una red de detección de keypoints basada en ResNet-18 con un cuello FPN y una cabeza DSNT (soft-argmax) que localiza 10 puntos clave en la parte superior de una pieza de fijación (fixture) a partir de una imagen de muñeca de 480x270 píxeles. El modelo forma parte del pipeline `policy/perception/learned_fixture.py` de un entorno de competición robótica (rc_engine) y se usa para estimar la pose rígida 2D de la pieza tras proyectar los keypoints sobre el plano superior de 115 mm.

La relevancia de esta ficha es acotada: se trata de un artefacto muy especializado, entrenado sobre renders sintéticos del propio simulador del autor, con una validación interna que reporta una tasa de detección del 100% sobre 930 muestras de semillas de entrenamiento retenidas y un error mediano de 0,19 mm en XY y 0,02° en yaw. Su interés práctico es como ejemplo de integración de percepción aprendida en un stack de manipulación robótica, no como modelo generalista.

El repositorio es pequeño (0,2 GB) y el recuento de parámetros reportado por safetensors es de 49, un valor anómalo que probablemente refleja solo tensores de cabecera o metadatos, no el total de la red. La model card no documenta idiomas, contexto ni benchmarks estándar, por lo que muchos campos de esta ficha quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 + FPN con cabeza de keypoints DSNT (soft-argmax) |
| Parametros totales | 49 (según safetensors; valor anómalo, no representativo de la red completa) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 480x270) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La red combina un backbone ResNet-18 inicializado con pesos ImageNet de torchvision (BSD-3-Clause) con un cuello FPN y una cabeza de regresión de keypoints basada en DSNT, que sustituye el argmax discreto por un soft-argmax diferenciable para obtener coordenadas subpíxel. La entrada es una imagen de muñeca de 480x270 y la salida son 10 keypoints: 3 centros de taladro, 3 centros de bolsillo hexagonal y 4 esquinas de bloque. Posteriormente, el código del pipeline retroproyecta esos puntos sobre el plano superior de 115 mm y ajusta una pose rígida 2D.

El entrenamiento se realizó sobre datos renderizados por el motor rc_engine (pack de concursante a4979fcf) con `record_gt` de la versión B35, cubriendo 31 tareas públicas más tareas extra, cuatro habitaciones, perfiles de evaluación públicos y ampliados, e incluyendo el perfil `real_cell`. La model card indica que el checkpoint corresponde a la época 28. No se documentan número de tokens, composición detallada del dataset, ni uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Detección de 10 keypoints sobre la cara superior de una pieza de fijación en imágenes de muñeca de 480x270.
- Estimación de pose rígida 2D (traslación XY y rotación yaw) mediante retroproyección y ajuste sobre un plano de 115 mm.
- Salida de confianza implícita vía soft-argmax; la validación reporta cero casos "confidently_wrong".
- Integración con el pipeline de política robótica del entorno rc_engine a través de `LearnedFixtureEstimator`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Localización de piezas en celda de manipulación: el modelo entrega la pose de la fijación en la imagen de muñeca para que el planificador calcule la aproximación del efector; su error mediano de 0,19 mm en XY es adecuado para tareas de inserción de precisión media.
- Alineación previa a ensamblaje: la estimación de yaw con error p95 de 0,16° permite corregir la orientación de la pieza antes de un agarre o atornillado.
- Verificación de presencia y estado de la pieza: la tasa de detección reportada del 100% sobre 930 muestras permite usar el modelo como comprobación de que la fijación está correctamente colocada en la celda.
- Simulación a realidad (sim-to-real): al haberse entrenado con renders que incluyen el perfil `real_cell`, sirve como punto de partida para validar la transferencia de percepción sintética a una celda física.
- Benchmark interno de percepción: el conjunto de validación con métricas de error XY y yaw permite comparar variantes de backbone o de cabeza DSNT dentro del mismo pipeline.
- Docencia e investigación en robótica: el repositorio, pequeño y con licencia CC BY 4.0, es reutilizable como ejemplo reproducible de percepción basada en keypoints con soft-argmax en un stack de competición.

## Benchmarks y rendimiento

Los únicos datos disponibles son la validación interna sobre semillas de entrenamiento retenidas (n = 930), no benchmarks estándar:

| Metrica | Valor |
|---|---|
| Muestras | 930 |
| Tasa de deteccion | 1,0 (930/930) |
| Error XY mediano | 0,1884 mm |
| Error XY p95 | 0,5697 mm |
| Error XY maximo | 0,8947 mm |
| Error yaw mediano | 0,0217° |
| Error yaw p95 | 0,1582° |
| Error yaw maximo | 0,2082° |
| Casos "confidently_wrong" | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para una ResNet-18 con FPN y cabeza DSNT a 480x270; el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090 o A100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: inferencia directa con PyTorch/torchvision; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de visión.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del backbone se espera latencia de milisegundos en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de detección de keypoints para fixtures robóticos, y las alternativas genéricas (por ejemplo, detectores de keypoints tipo HRNet o SuperPoint) no son directamente comparables sin datos de evaluación comunes.

## Limitaciones y advertencias

- Modelo altamente específico: solo detecta los 10 keypoints de una fixture concreta en un plano de 115 mm; no generaliza a otras piezas sin reentrenamiento.
- Entrenado exclusivamente sobre renders sintéticos del motor rc_engine; el rendimiento en celdas físicas reales no está validado más allá de la inclusión del perfil `real_cell` en los datos.
- El recuento de parámetros reportado (49) es inconsistente con la arquitectura descrita; no debe usarse para estimar coste computacional.
- No hay información sobre sesgos, alucinación o robustez frente a oclusiones, cambios de iluminación o desenfoque.
- Licencia CC BY 4.0: permite uso comercial con atribución; es obligatorio citar el trabajo de projectsim (SimReady Hardware) y los pesos ImageNet de torchvision (BSD-3-Clause) según la model card.
- No apto para producción fuera del pipeline rc_engine sin una evaluación propia sobre la celda objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JobSeekers/rc-policy-weights-pptilt-fastempty3
- Dataset de assets SimReady Hardware: https://huggingface.co/datasets/projectsim/simready-hardware
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
