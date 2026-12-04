# DeepLense/flowlensing

## Resumen

FlowLensing es un modelo generativo de imágenes desarrollado por el equipo DeepLense (Sayed, Reddy, Toomey y Gleyzer) para simular lentes gravitacionales fuertes mediante flow matching. Sustituye la simulación tradicional por ray-tracing, mucho más costosa computacionalmente, por un Diffusion Transformer (DiT) de aproximadamente 30 millones de parámetros que aprende la distribución de imágenes de lentes gravitacionales directamente a partir de datos de simulación. El modelo se publica como material complementario del artículo *FlowLensing: Simulating Gravitational Lensing with Flow Matching*.

Se distribuyen dos variantes: una condicionada por clase (tres clases: CDM, no_sub y axion, con 29,81M parámetros) y otra condicionada por parámetros físicos (30,07M parámetros). Ambas se entrenan con flow matching sobre un transformer de difusión, una formulación que permite generar muestras en menos pasos de integración que la difusión clásica. El modelo es relevante para la comunidad de astrofísica y cosmología porque permite generar grandes volúmenes de imágenes sintéticas de lentes gravitacionales para inferencia de parámetros y estudios de materia oscura a una fracción del coste de los simuladores numéricos.

La licencia es MIT y el repositorio ocupa aproximadamente 0,5 GB, incluyendo checkpoints, código de entrenamiento, scripts de evaluación y clasificadores auxiliares (ResNet-34 y un regresor de imágenes). No es un modelo de lenguaje: no procesa texto ni tiene capacidades conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT), variante NanoDiT, entrenado con flow matching |
| Parametros totales | 29,81M (modelo condicionado por clase); 30,07M (modelo condicionado por parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pth` (checkpoints); datos en `.npy` |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer (DiT) de tipo NanoDiT con dos configuraciones: una condicionada por clase, que requiere la librería `timm`, y otra condicionada por parámetros físicos. El entrenamiento emplea flow matching, una formulación de modelos generativos continuos que aprende un campo de velocidad entre la distribución de ruido y la de datos, lo que permite muestrear con integradores ODE y un número configurable de pasos (`--ode-steps`). La generación se controla además con un factor de clasificador libre de guía (`--cfg-scale`) y una semilla (`--seed`).

Los datos de entrenamiento provienen de simulaciones de lentes gravitacionales en unidades físicas de brillo (rango aproximado de 1e-12 a 4). El pipeline de normalización aplica primero un reescalado por imagen a [0, 1] mediante mínimo y máximo (`minmax_to_unit`) y después un reajuste a [-1, 1] con `Normalize((0.5,), (0.5,))`. Esta normalización es idempotente pero no invertible, ya que no se almacenan los mínimos y máximos originales por imagen; por tanto, las imágenes generadas conservan el brillo relativo, no el flujo físico. El conjunto de datos de referencia para la variante condicionada por parámetros es `cdm_regress_multi_param`, y para la variante de tres clases se usa el dataset Model_II. No se especifica en la información disponible el número de tokens ni la composición exacta del dataset de entrenamiento, ni si se aplicaron técnicas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Generación incondicional de imágenes de lentes gravitacionales fuertes (pipeline `unconditional-image-generation`).
- Generación condicionada por clase cosmológica: CDM, no_sub y axion (modelo de tres clases).
- Generación condicionada por parámetros físicos de la lente (modelo paramétrico).
- Muestreo controlado mediante integración ODE con número de pasos ajustable.
- Guiado por clasificador libre (classifier-free guidance) con escala configurable.
- Evaluación integrada de recuperación de parámetros (MSE, MAE, RMSE, R²) mediante un regresor de imágenes.
- Evaluación de clasificación con exactitud, AUC por clase y matriz de confusión mediante un clasificador ResNet-34.
- Cálculo de FID entre imágenes reales y generadas.
- Cálculo de PSNR y SSIM sobre pares de imágenes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Generación de datasets sintéticos para astrofísica: el modelo produce imágenes de lentes gravitacionales a partir de ruido, lo que permite crear grandes volúmenes de datos de entrenamiento para clasificadores y regresores sin ejecutar simulaciones de ray-tracing.
- Inferencia de parámetros cosmológicos: la variante condicionada por parámetros permite muestrear imágenes para valores concretos de los parámetros de la lente y comparar con observaciones reales mediante el regresor incluido.
- Estudio de materia oscura: la variante de tres clases (CDM, no_sub, axion) permite generar y clasificar morfologías asociadas a distintos modelos de materia oscura, útil para analizar subestructuras en lentes.
- Aceleración de pipelines de simulación: sustituir el simulador numérico por el modelo generativo reduce el coste computacional en la producción de imágenes para estudios de población.
- Validación de modelos de visión por computador: las imágenes generadas y los scripts de FID, PSNR y SSIM permiten evaluar la fidelidad de generadores y clasificadores en un dominio científico concreto.
- Docencia e investigación reproducible: el repositorio incluye código de entrenamiento, evaluación y checkpoints, lo que facilita reproducir experimentos de flow matching aplicados a imágenes científicas.
- Pruebas de estrés de clasificadores astronómicos: generar imágenes condicionadas por clase permite construir conjuntos balanceados y medir la robustez de clasificadores ante distintas morfologías.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye scripts para calcular FID, PSNR, SSIM, exactitud, AUC, matriz de confusión y métricas de regresión (MSE, MAE, RMSE, R²), pero la model card no reporta valores numéricos obtenidos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con ~30M parámetros, el checkpoint en precisión completa ocupa del orden de 120 MB por modelo, por lo que la inferencia es viable en GPUs de consumo.
- GPU recomendadas: no especificadas; el código selecciona dispositivo automáticamente (`auto`: CUDA, luego MPS, luego CPU), lo que indica soporte para Apple Silicon y CPU además de GPU NVIDIA.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con varios GB de VRAM, dado el tamaño reducido del modelo.
- Opciones de despliegue: scripts propios en PyTorch (`evals/`, `code/latency.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: el repositorio incluye `code/latency.py` para medir tiempos de muestreo, pero no se publican cifras en la información disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos generativos de lentes gravitacionales ni con DiT de propósito general.

## Limitaciones y advertencias

- Las imágenes generadas conservan brillo relativo, no flujo físico, porque la normalización min-max por imagen no es invertible y no se guardan los mínimos y máximos originales.
- El modelo está especializado exclusivamente en imágenes de lentes gravitacionales; no es un modelo de propósito general ni procesa texto.
- No se reportan métricas de calidad (FID, PSNR, SSIM) en la model card, por lo que la fidelidad de las muestras no está cuantificada en la información disponible.
- El sesgo del modelo está determinado por los datos de simulación empleados (Model_II y `cdm_regress_multi_param`); no se documentan análisis de sesgo ni de cobertura de la distribución.
- Riesgo de alucinación en sentido generativo: puede producir morfologías plausibles pero no presentes en los datos de simulación, lo que exige validación con el regresor y el clasificador incluidos.
- El modelo condicionado por clase requiere la dependencia `timm`; el resto del código no.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda citar el artículo asociado.
- No se especifican requisitos de versión de PyTorch ni de CUDA; la compatibilidad con MPS y CPU depende de la implementación de los scripts.

## Enlaces

- Hugging Face: https://huggingface.co/DeepLense/flowlensing
- Artículo asociado: *FlowLensing: Simulating Gravitational Lensing with Flow Matching* (Sayed, Reddy, Toomey, Gleyzer); no se proporciona URL en la información disponible.
