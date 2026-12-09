# fodorad/personalitylinmult-fi-models

## Resumen

PersonalityLinMulT es un conjunto de checkpoints entrenados para la regresión de personalidad aparente (Big Five) a partir de clips audiovisuales cortos, desarrollado por fodorad sobre el dataset First Impressions V2 (FI) de ChaLearn. No es un modelo generativo ni un LLM: es un modelo multimodal de predicción afectiva que estima cinco rasgos de personalidad (apertura, responsabilidad, extraversión, amabilidad y estabilidad emocional) tal y como los percibe un panel de anotadores humanos.

El repositorio contiene únicamente pesos "campeones", es decir, la mejor ejecución actual para cada combinación de características, promovidos de forma deliberada a través del registro de modelos de MLflow del proyecto y replicados en Hugging Face para que puedan cargarse con `pip install personalitylinmult` sin necesidad de clonar el repositorio ni de disponer de MLflow. El checkpoint documentado con más detalle es `wavlm_best-ccc`, un modelo de una sola modalidad (audio WavLM) con arquitectura LinT.

La relevancia actual es acotada y muy específica: sirve como infraestructura reproducible para investigación en computación afectiva y análisis de primera impresión, con soporte opcional de ONNX Runtime para inferencia sin PyTorch. El tamaño del repositorio (4,1 GB) corresponde a los pesos de los distintos checkpoints y a las exportaciones ONNX de los extractores de características.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LinT (una sola modalidad) y LinMulT (fusión multimodal); transformer multimodal sobre características preextraídas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre clips cortos; longitud exacta no especificada) |
| Tipos de cuantizacion | no disponible; exportación ONNX disponible como alternativa a PyTorch |
| Idiomas soportados | no disponible (los extractores incluyen WavLM y texto, pero no se declaran idiomas) |
| Licencia | chalearn-fi-derived (derivada de los términos del dataset ChaLearn First Impressions V2) |
| Formato de pesos | checkpoints PyTorch (`.ckpt` de Lightning) y exportaciones ONNX (p. ej. `wavlm-base-plus.onnx`) |

## Arquitectura y entrenamiento

La familia se construye sobre LinMulT, un marco de fusión multimodal basado en atención entre modalidades, y LinT, su variante de una sola modalidad. Cada checkpoint es autocontenido: `PersonalityModel.from_pretrained(...)` lee del propio fichero descargado qué arquitectura y qué características de entrada necesita, expuestas en `model.feature_names`. Las modalidades posibles son audio (WavLM, emotion2vec), visual y texto; el checkpoint `avt_best-ccc` usaría las siete características de audio, vídeo y texto, aunque la model card indica que todavía no se ha promovido ningún campeón multimodal completo.

El entrenamiento se realiza sobre First Impressions V2, un dataset de clips cortos anotados por múltiples evaluadores con los cinco rasgos Big Five. La pérdida preferida es CCC (concordancia de Lin) en lugar de MAE o MSE, porque las pérdidas elemento a elemento colapsan la varianza de las predicciones hacia la media del entrenamiento; el checkpoint `wavlm_best-ccc` se entrenó con pérdida CCC y `batch_size=256`, tamaño que resuelve el ruido estadístico por lote de CCC. No se documentan en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO (no aplica a una tarea de regresión).

## Capacidades

- Regresión de personalidad aparente Big Five: devuelve cinco puntuaciones en el rango [0, 1], una por rasgo, en el orden `openness`, `conscientiousness`, `extraversion`, `agreeableness`, `emotional_stability`.
- Procesamiento de audio: extracción de características con WavLM y, en checkpoints multimodales, con emotion2vec.
- Fusión multimodal: combinación de características de audio, vídeo y texto mediante atención cruzada en la variante LinMulT.
- Inferencia sin PyTorch: clase `PersonalityModelONNX` que acepta audio o vídeo en bruto (`predict_from_audio`) usando solo `onnxruntime` y `ffmpeg`.
- Autodescripción de checkpoints: la arquitectura y las entradas requeridas se leen del propio fichero, sin configuración manual.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso; no es un modelo de lenguaje.

## Casos de uso

- Investigación en computación afectiva: evaluación reproducible de rasgos de personalidad aparente sobre FI con checkpoints versionados y trazabilidad completa vía MLflow (experimento, run_id y SHA de Git documentados).
- Análisis de primera impresión en estudios de comunicación no verbal: estimación de cómo un panel de anotadores percibiría a un hablante a partir de un clip corto, útil para comparar condiciones experimentales.
- Prototipado de sistemas de análisis de entrevistas: puntuación automática de clips de candidatos para estudiar sesgos de percepción, siempre como señal de percepción y no como evaluación objetiva.
- Despliegue ligero en entornos sin GPU ni PyTorch: la ruta ONNX permite ejecutar la inferencia con `onnxruntime` y `ffmpeg`, reduciendo dependencias en servicios de análisis por lotes.
- Benchmarking de extracción de características: comparación de WavLM frente a emotion2vec y frente a combinaciones audiovisuales usando la misma interfaz y las mismas métricas (MAE, CCC, Pearson, std_ratio).
- Reproducción de experimentos: el comando `make train-fi-wavlm` con los parámetros documentados permite replicar el campeón de audio y verificar la estabilidad de las métricas.
- Filtrado o enriquecimiento de datasets audiovisuales: anotación automática de rasgos percibidos para preetiquetar grandes colecciones de clips antes de una revisión humana.

## Benchmarks y rendimiento

Resultados publicados para el checkpoint `wavlm_best-ccc` (conjunto de test):

| Metrica | Valor |
|---|---|
| mean(1 - MAE) | 0.8918 |
| mean CCC | 0.5604 |
| mean Pearson r | 0.5609 |
| mean std_ratio | 1.0013 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible. La model card menciona un benchmark de precisión y velocidad para la ruta ONNX en `docs/experiments.md` (bloques 5-6), con una deriva de predicción medida de aproximadamente 0,001-0,004 por rasgo atribuida al remuestreo con `ffmpeg`, pero no se incluyen las cifras concretas.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; al tratarse de un transformer pequeño sobre características preextraídas, la inferencia del cabezal es ligera, pero el extractor WavLM (base-plus) domina el coste.
- GPU recomendadas: no especificadas. Cualquier GPU con suficiente memoria para WavLM base (del orden de pocos GB) debería bastar; no se documentan requisitos oficiales.
- GPU de consumo: probablemente viable en tarjetas consumer recientes, aunque no hay confirmación en la información proporcionada.
- Opciones de despliegue: paquete `personalitylinmult` (PyTorch/Lightning) y `personalitylinmult[onnx]` con `onnxruntime`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; la model card remite a `docs/experiments.md` para el benchmark de velocidad ONNX.

## Comparativa con modelos similares

| Modelo | Tipo | Modalidades | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PersonalityLinMulT (este) | Regresión Big Five | Audio, vídeo, texto | no disponible | chalearn-fi-derived | Hugging Face + PyPI |
| Modelos FI de referencia (ChaLearn) | Regresión Big Five | Audio, vídeo, texto | no disponible | según competición | no disponible en esta ficha |
| LLMs multimodales de propósito general | Generación | Audio, vídeo, texto | miles de tokens | variable | amplia |

No se dispone de datos comparativos de rendimiento frente a otras propuestas sobre First Impressions V2 en la información proporcionada; la comparación con LLMs multimodales no es directa porque la tarea es de regresión supervisada, no de generación.

## Limitaciones y advertencias

- Modelo de percepción, no de verdad: predice cómo un panel de anotadores valoró a una persona en un clip, no rasgos reales de personalidad. La model card lo advierte explícitamente.
- Riesgo de sesgo: al aprender de anotaciones humanas, puede reproducir sesgos demográficos, culturales y de apariencia presentes en las valoraciones del panel.
- Varianza de predicción: las pérdidas elemento a elemento colapsan la varianza hacia la media; por eso se selecciona por CCC y se monitoriza `std_ratio`, que en el campeón es 1,0013.
- Contexto limitado a clips cortos de primera impresión; no está diseñado para grabaciones largas ni para análisis longitudinal.
- Idiomas no declarados; el comportamiento multilingüe no está garantizado ni documentado.
- Licencia restrictiva: los pesos derivan del dataset ChaLearn First Impressions V2 y quedan sujetos a sus términos; es necesario revisar el enlace oficial antes de cualquier uso comercial.
- Solo hay un campeón documentado en detalle (audio WavLM); los checkpoints multimodales completos aún no se han promovido, según la model card.
- Deriva menor en la ruta ONNX (0,001-0,004 por rasgo) por el remuestreo con `ffmpeg`; a tener en cuenta si se compara con la ruta PyTorch.
- Sin métricas de calibración por subgrupo ni auditorías de equidad publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/fodorad/personalitylinmult-fi-models
- Repositorio del proyecto: https://github.com/fodorad/PersonalityLinMulT
- Licencia y descripción del dataset ChaLearn LAP: https://chalearnlap.cvc.uab.cat/dataset/24/description/
- Documentación de experimentos del proyecto: `docs/experiments.md` (referenciada en la model card, sin URL directa disponible)
