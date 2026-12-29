# DiffSynth-Studio/ImageMetrics

## Resumen

DiffSynth-Studio/ImageMetrics es un repositorio de pesos que agrupa varios modelos de evaluacion de calidad de imagen, no un modelo generativo. Lo publica el proyecto DiffSynth-Studio, un framework de codigo abierto para inferencia y entrenamiento de modelos de difusion, e integra los pesos dentro de su API de metricas (`diffsynth.metrics`). El problema que resuelve es la evaluacion sistematica de imagenes generadas: reune en un unico lugar metricas de preferencia humana (PickScore, ImageReward, HPSv2, HPSv3), alineacion texto-imagen (CLIP Score), estetica pura (Aesthetic), recompensa multidimensional (UnifiedReward) y distancia de distribucion (FID).

Es relevante porque, al empaquetar pesos heterogeneos en un solo repositorio con un patron de carga uniforme (`ModelConfig` + `from_pretrained`), evita que los equipos tengan que rastrear implementaciones dispersas para comparar modelos de difusion o ajustar pipelines de RLHF/RLAIF sobre imagenes. El repositorio ocupa 67,7 GB con pesos en formato safetensors, aunque la model card no desglosa el tamano ni la arquitectura de cada submodelo. No se publica informacion de parametros, contexto, cuantizacion ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (conjunto de modelos evaluadores: codificadores tipo CLIP y modelos de recompensa, segun los nombres de las metricas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (metricas con entrada prompt + imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar segun la model card) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia no estandar; no se detallan condiciones en la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de cada componente; solo enumera los conjuntos de pesos incluidos y su interfaz (`PickScore/model.safetensors`, `Aesthetic/model.safetensors`, etc.). Por los nombres de las metricas, el repositorio encadena modelos de recompensa basados en codificadores vision-lenguaje (familia CLIP) para las puntuaciones de preferencia y alineacion, un regresor estetico independiente sobre la imagen, y un calculo de FID sobre directorios de imagenes de referencia y generadas. No se proporcionan datos de entrenamiento, numero de tokens, composicion del dataset ni si se empleo RLHF o DPO en ninguna de las areas anteriores.

El diseno destacable es de integracion, no de arquitectura: todas las metricas se exponen mediante clases (`PickScoreMetric`, `AestheticMetric`) que se instancian con `ModelConfig(model_id="DiffSynth-Studio/ImageMetrics", origin_file_pattern="<ruta>/model.safetensors")` y se ejecutan con `compute(prompt, image)` o `compute(image)` sobre tensores en CUDA. Esto permite evaluar un mismo lote de imagenes con varias metricas sin cambiar el pipeline.

## Capacidades

- Evaluacion de preferencia humana: PickScore, ImageReward, HPSv2 y HPSv3, cada uno como puntuacion escalar para prompt + imagen.
- Alineacion semantica texto-imagen: CLIP Score entre prompt e imagen.
- Evaluacion estetica sobre imagen sin prompt: metrica Aesthetic.
- Recompensa multidimensional: UnifiedReward devuelve una estructura de puntuaciones separadas (`alignment`, `coherence`, `style`, en el ejemplo de la card).
- Distancia de distribucion: FID comparando un directorio de imagenes de referencia con un directorio de imagenes generadas.
- Integracion directa con DiffSynth-Studio mediante `diffsynth.metrics` y descarga de pesos desde ModelScope.
- No se documentan capacidades de generacion de texto, codigo, vision general, tool calling ni agentes.

## Casos de uso

- Seleccion automatica de imagenes generadas: evaluar un lote de candidatos con PickScore o ImageReward y quedarse con la puntuacion mas alta, como ilustra la propia card con dos imagenes para el prompt "A cat is sitting on a stone" (PickScore 22.958 frente a 23.321).
- Ajuste de prompts en produccion: comparar variaciones de un prompt mediant CLIP Score y puntuaciones de preferencia para detectar si una redaccion pierde fidelidad semantica frente a calidad percibida.
- Filtrado de datasets de entrenamiento: aplicar Aesthetic para descartar imagenes de baja calidad y UnifiedReward para imponer umbrales minimos de alineacion y coherencia antes de entrenar un modelo de difusion.
- Evaluacion comparativa de modelos de difusion: correr el mismo conjunto de imagenes de varios modelos con HPSv2/HPSv3 y CLIP Score y tabular los resultados; el ejemplo de la card muestra exactamente esta comparativa sobre dos imagenes.
- Monitorizacion de regresiones en pipelines de generacion: incorporar FID y las metricas escalares a un proceso de CI que compare la salida de una version nueva frente a un directorio de referencia.
- Investigacion en RLAIF sobre imagen: usar los modelos de recompensa (PickScore, HPS, UnifiedReward) como senal de recompensa para refinar uno o varios modelos de difusion dentro de DiffSynth-Studio.
- Analisis cualitativo de estetica: puntuar imagenes sin prompt cuando solo interesa la calidad perceptual (por ejemplo, salidas de modelos text-to-image sin texto asociado).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una tabla de ejemplo con los valores que producen las metricas sobre dos imagenes concretas para el prompt "A cat is sitting on a stone":

| Metrica | Imagen 1 | Imagen 2 |
|---|---|---|
| PickScore | 22.958 | 23.321 |
| ImageReward | 1.419 | 1.786 |
| HPSv2 | 30.169 | 30.528 |
| HPSv3 | 12.287 | 12.969 |
| CLIP Score | 40.271 | 39.065 |
| Aesthetic | 5.096 | 5.848 |
| UnifiedReward | alignment 4.5, coherence 4.0, style 3.5 | alignment 4.0, coherence 4.0, style 3.5 |

Estos valores son ilustrativos de la ejecucion, no un benchmark comparativo frente a otros sistemas.

## Requisitos de hardware

- VRAM estimada: no disponible por submodelo. El repositorio completo ocupa 67,7 GB en safetensors, aunque cada metrica se carga de forma individual con `origin_file_pattern`, por lo que en inferencia solo se materializa el submodelo solicitado.
- GPU recomendadas: la model card usa `device="cuda"` en los ejemplos; no especifica modelos de GPU concretos.
- GPU de consumo: no se confirma que quepa en tarjetas consumer; no hay datos de VRAM por metrica.
- Opciones de despliegue: la via documentada es DiffSynth-Studio (`pip install -e .` sobre el repositorio de GitHub) con descarga desde ModelScope; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de modelos comparables ni metricas comparativas entre implementaciones.

## Limitaciones y advertencias

- Agregado heterogeneo, no un modelo: cada puntuacion proviene de un submodelo distinto con su propia calibracion; los valores de PickScore, ImageReward, HPSv2 y HPSv3 no son intercambiables ni directamente comparables en escala.
- La model card esta en chino y no documenta parametros, contexto, dataset de entrenamiento ni evaluacion formal de cada metrica.
- Licencia "other": no se detallan los terminos, por lo que el uso comercial exige revisar las condiciones de cada submodelo incluido antes de desplegarlo.
- Riesgo de sesgo y de alucinacion heredado de los modelos de recompensa subyacentes: no hay informacion sobre sesgos en la card.
- Idiomas soportados no disponibles: no se puede asumir un comportamiento multilingue con los prompts.
- El ejemplo de codigo descarga un dataset externo de ModelScope; sin acceso a ese repositorio no se puede ejecutar la demo tal cual.
- FID requiere directorios completos de imagenes de referencia y generadas, lo que implica almacenamiento y tiempo de computo adicionales frente a las metricas por imagen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DiffSynth-Studio/ImageMetrics
- DiffSynth-Studio en GitHub: https://github.com/modelscope/DiffSynth-Studio
- Documentacion de metricas de calidad de imagen: https://github.com/modelscope/DiffSynth-Studio/blob/main/docs/zh/Model_Details/Image-Quality-Metrics.md
- Dataset de ejemplo: `DiffSynth-Studio/diffsynth_example_dataset` (en ModelScope)
