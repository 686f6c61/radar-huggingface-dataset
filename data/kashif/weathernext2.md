# kashif/weathernext2

## Resumen

WeatherNext 2 es un modelo global de predicción meteorológica a medio plazo desarrollado por Google DeepMind y Google Research. Un único pase hacia delante avanza el estado de la atmósfera 6 horas sobre una rejilla de 0,25° de latitud/longitud, prediciendo 13 niveles de presión de temperatura, geopotencial, viento y humedad, junto con campos de superficie, precipitación, vientos a 100 m y un conjunto de diagnósticos de ciclones tropicales.

A diferencia de los modelos meteorológicos generativos basados en difusión, WeatherNext 2 es una Functional Generative Network (FGN): en lugar de inyectar un campo de ruido en la entrada o ejecutar un muestreador de difusión, el modelo extrae un único vector de ruido de 32 dimensiones por miembro del ensemble y lo usa para modular la escala y el desplazamiento de cada capa de normalización. Una extracción produce una predicción autoconsistente, y un ensemble son simplemente varias extracciones, que aquí se corresponden con la dimensión de lote.

El checkpoint publicado en este repositorio (kashif/weathernext2) corresponde a la variante WeatherNext2 con 183,8M de parámetros según la model card, aunque el recuento real de safetensors indica 215,4M de parámetros totales. Está entrenado con datos hasta 2024 y ajustado para inicialización desde análisis operativos ECMWF HRES. Es relevante porque ofrece predicción probabilística global de alta resolución con un coste computacional muy inferior al de los ensembles numéricos tradicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Functional Generative Network (FGN) sobre grafo neuronal (graph-neural-network); no es un transformer de lenguaje |
| Parametros totales | 215.424.547 (según safetensors); 183,8M según la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana temporal de 2 marcos de análisis HRES separados 6 horas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

WeatherNext 2 es una Functional Generative Network que opera sobre una malla de grafo con 40.962 nodos que cubre la rejilla global de 0,25° (721×1440 celdas). El modelo procesa dos marcos cronológicos de análisis HRES separados 6 horas como condición inicial y genera el estado atmosférico 6 horas después. La innovación central es el mecanismo generativo: cada miembro del ensemble recibe un vector de ruido de 32 dimensiones que modula la escala y el desplazamiento de todas las capas de normalización, en lugar de emplear difusión o inyección de ruido en la entrada. Esto permite generar ensembles de forma trivial, ya que cada miembro es simplemente una fila adicional del lote.

El checkpoint corresponde al entrenamiento `model1` (de cuatro ejecuciones independientes: model1, model2, model3 y model4), entrenado con datos hasta 2024 y ajustado para inicialización desde análisis operativos ECMWF HRES. La model card no detalla el número exacto de tokens ni la composición completa del dataset de entrenamiento. El modelo predice campos normalizados y requiere el `WeatherNext2FeatureExtractor` para la normalización, los forzamientos de reloj y la conversión a unidades físicas. Requiere Transformers 5.26.0 o superior.

## Capacidades

- Predicción meteorológica global a medio plazo con paso temporal de 6 horas sobre rejilla de 0,25°.
- Predicción de 13 niveles de presión de temperatura, geopotencial, viento y humedad.
- Predicción de campos de superficie, precipitación y vientos a 100 m.
- Diagnósticos de ciclones tropicales (variante WeatherNextCyclones sin vientos a 100 m).
- Generación de ensembles probabilísticos mediante ruido independiente por miembro (dimensión de lote).
- Rollout autorregresivo multi-paso mediante `generate()`, con muestreo de ruido fresco en cada paso de 6 horas.
- Ensembles multi-modelo combinando los cuatro checkpoints entrenados de forma independiente (model1 a model4).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Predicción operativa a medio plazo: el modelo genera un pase de 6 horas sobre rejilla global de 0,25°, adecuado para producir pronósticos de temperatura, viento y precipitación con resolución suficiente para servicios meteorológicos regionales.
- Generación de ensembles probabilísticos: con `generate(num_members=8)` se obtienen 8 predicciones autoconsistentes compartiendo pesos pero con ruido independiente, lo que permite estimar la incertidumbre del pronóstico a coste de una sola pasada por miembro.
- Rollout de 5 días: con `num_steps=20` el modelo avanza el estado atmosférico 20 pasos de 6 horas, útil para pronósticos extendidos con muestreo de ruido en cada paso.
- Diagnóstico de ciclones tropicales: la variante WeatherNextCyclones proporciona diagnósticos específicos de ciclones, adecuada para seguimiento de trayectorias e intensidad.
- Investigación climática y meteorológica: la licencia CC-BY-4.0 y la integración en Transformers facilitan la reproducibilidad y la comparación con modelos numéricos como ECMWF HRES.
- Ensembles multi-modelo: combinando model1 a model4 se agrupan las incertidumbres de ejecuciones independientes, útil para sistemas de predicción por conjuntos de mayor cobertura.
- Evaluación de modelos generativos meteorológicos: la arquitectura FGN permite estudiar el efecto de la modulación de normalización por ruido frente a enfoques de difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint tiene 215,4M de parámetros; en precisión nativa (probablemente fp32) ocuparía aproximadamente 0,86 GB de pesos, más las activaciones de la malla de 40.962 nodos y la rejilla de 721×1440. El tamaño del repo es de 34,0 GB, lo que sugiere pesos en fp32 junto con artefactos adicionales.
- GPU recomendadas: una GPU consumer con 8-16 GB de VRAM debería ser suficiente para inferencia de un miembro; para ensembles de 8 miembros o rollouts largos se recomienda 24 GB o más (RTX 3090/4090, A100, H100).
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB o superiores para un solo miembro; el tamaño del repo (34 GB) requiere espacio en disco suficiente.
- Opciones de despliegue: transformers (>=5.26.0) con `WeatherNext2ForWeatherForecasting` y `WeatherNext2FeatureExtractor`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeatherNext 2 (este) | 215,4M (safetensors) | 0,25° (721×1440) | 2 marcos HRES a 6 h | cc-by-4.0 | Hugging Face (kashif/weathernext2) |
| WeatherNextCyclones | 183,8M | 0,25° (721×1440) | 2 marcos HRES a 6 h | no disponible | Hugging Face (weathernext-community/weathernext-cyclones) |
| WeatherNext2 (original) | 183,8M | 0,25° (721×1440) | 2 marcos HRES a 6 h | no disponible | Hugging Face (weathernext-community/weathernext2) |

No se dispone de datos de benchmarks comparativos con modelos numéricos como ECMWF HRES ni con otros modelos generativos meteorológicos en la información proporcionada.

## Limitaciones y advertencias

- El modelo predice campos normalizados; es imprescindible usar `WeatherNext2FeatureExtractor` para normalización, forzamientos de reloj y conversión a unidades físicas.
- Requiere dos marcos cronológicos de análisis HRES separados 6 horas con latitud ascendente, los niveles de presión del checkpoint y todos los campos de entrada configurados, incluidos campos estáticos.
- Este checkpoint requiere entradas de viento a 100 m, que no están presentes en los conjuntos de datos de muestra publicados.
- El ruido lo muestrea el procesador, no el forward del modelo; no debe pasarse un segundo argumento `noise` ni repetir la máscara de atención sobre los miembros del ensemble.
- En `generate()`, `seconds_since_epoch` es el tiempo válido del primer pronóstico, no el del último marco de condicionamiento.
- Para múltiples condiciones iniciales, el miembro m de la condición i es la fila i * num_members + m.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se han publicado datos de sesgos, riesgo de alucinación ni limitaciones idiomáticas en la información disponible.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero debe verificarse el cumplimiento de los términos de los datos HRES de ECMWF empleados en la inicialización.
- El recuento de parámetros difiere entre la model card (183,8M) y los safetensors (215,4M); conviene verificar la variante exacta antes de producción.
- El tamaño del repo (34,0 GB) implica requisitos de almacenamiento y transferencia considerables.

## Enlaces

- Hugging Face: https://huggingface.co/kashif/weathernext2
- WeatherNext2 original: https://huggingface.co/weathernext-community/weathernext2
- WeatherNextCyclones: https://huggingface.co/weathernext-community/weathernext-cyclones
- WeatherNext2 model2: https://huggingface.co/weathernext-community/weathernext2-model2
- WeatherNext2 model3: https://huggingface.co/weathernext-community/weathernext2-model3
- WeatherNext2 model4: https://huggingface.co/weathernext-community/weathernext2-model4
- Demo oficial: https://github.com/google-deepmind/weathernext/blob/main/docs/weathernext2/wn2_demo.ipynb
- Documentación del modelo en Transformers: https://huggingface.co/docs/transformers/main/en/model_doc/weathernext2
- Paper: https://arxiv.org/abs/2506.10772
