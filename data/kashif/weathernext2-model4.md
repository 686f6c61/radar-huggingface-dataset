# kashif/weathernext2-model4

## Resumen

WeatherNext 2 es un modelo global de predicción meteorológica a medio plazo desarrollado por Google DeepMind y Google Research. Cada paso hacia delante avanza el estado de la atmósfera 6 horas sobre una rejilla de 0,25° de latitud/longitud, prediciendo 13 niveles de presión de temperatura, geopotencial, viento y humedad, junto con campos de superficie, precipitación, vientos a 100 m y un conjunto de diagnósticos de ciclones tropicales.

El modelo se describe como una Functional Generative Network (FGN): en lugar de inyectar un campo de ruido en la entrada o ejecutar un muestreador de difusión, extrae un único vector de ruido de 32 dimensiones por miembro del ensemble y lo utiliza para modular la escala y el desplazamiento de cada capa de normalización. Una extracción produce una predicción autoconsistente y un ensemble es simplemente varias extracciones, lo que en la práctica se reduce a la dimensión de batch.

Este repositorio corresponde a la variante `model4` de la familia WeatherNext 2, con 215,4 millones de parámetros y pesos en formato safetensors. Los pesos se entrenaron con datos hasta 2024 y se ajustaron finamente para la inicialización a partir del análisis operativo ECMWF HRES. Es relevante porque ofrece predicción meteorológica global de alta resolución con generación estocástica eficiente, sin necesidad de un muestreador de difusión iterativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Functional Generative Network (FGN) con graph neural network sobre malla esférica |
| Parametros totales | 215.424.547 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de condicionamiento de 2 marcos HRES separados 6 horas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de predicción numérica, no de lenguaje) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

WeatherNext 2 es una Functional Generative Network que opera sobre una malla de 40.962 nodos a resolución de 0,25° (rejilla de 721×1.440). En lugar de un esquema de difusión, el modelo condiciona cada capa de normalización mediante un vector de ruido de 32 dimensiones por miembro, lo que permite generar ensembles de forma trivial a través de la dimensión de batch. Un único paso hacia delante avanza 6 horas el estado atmosférico y predice 13 niveles de presión más campos de superficie, precipitación, vientos a 100 m y diagnósticos de ciclones tropicales.

Los pesos de este repositorio corresponden al entrenamiento `WeatherNext2_<2025_model4`, con datos hasta 2024 y ajuste fino para inicialización desde el análisis operativo ECMWF HRES. El modelo requiere Transformers 5.26.0 o superior y un `WeatherNext2FeatureExtractor` que gestiona la normalización, los forzamientos de reloj y la conversión a unidades físicas. La generación autorregresiva se realiza mediante `generate()`, que avanza cada miembro con su propio estado predicho y muestrea ruido nuevo en cada paso de 6 horas. Existen cuatro checkpoints entrenados de forma independiente (model1 a model4) que pueden combinarse en un ensemble multi-modelo.

## Capacidades

- Predicción meteorológica global a medio plazo con paso temporal de 6 horas sobre rejilla de 0,25°.
- Predicción de 13 niveles de presión de temperatura, geopotencial, viento y humedad.
- Predicción de campos de superficie, precipitación y vientos a 100 m.
- Diagnósticos de ciclones tropicales.
- Generación de ensembles mediante ruido estocástico por miembro (dimensión de batch).
- Rollout autorregresivo multi-paso (por ejemplo, 20 pasos equivalen a 5 días).
- Ensemble multi-modelo combinando los checkpoints model1 a model4.
- No soporta tool calling, agentes ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Predicción operativa a medio plazo: el modelo genera un pronóstico global cada 6 horas a partir de dos marcos HRES separados 6 horas, adecuado para sustituir o complementar pipelines de predicción numérica tradicionales.
- Generación de ensembles probabilísticos: con `num_members=8` se obtienen 8 pronósticos autoconsistentes por condición inicial, útil para estimar incertidumbre en predicción de temperatura y precipitación.
- Predicción de vientos a 100 m para energía eólica: el modelo predice directamente vientos a 100 m, lo que permite alimentar sistemas de estimación de producción en parques eólicos.
- Diagnóstico de ciclones tropicales: los diagnósticos incluidos permiten el seguimiento de trayectorias y estructura de ciclones en un contexto global.
- Investigación climática y meteorológica: el ajuste fino desde análisis HRES y la disponibilidad de cuatro checkpoints independientes facilitan estudios de sensibilidad y comparación de ensembles.
- Rollout de varios días: mediante `generate(num_steps=20)` se obtiene una predicción de 5 días con estados internos actualizados en cada paso, útil para análisis de evolución sinóptica.
- Evaluación de incertidumbre multi-modelo: combinando los cuatro checkpoints se obtiene un ensemble que captura tanto la incertidumbre de ruido como la de inicialización del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 215,4 millones de parámetros en safetensors (aproximadamente 0,86 GB en fp32), el modelo cabe holgadamente en GPUs de consumo; el tamaño del repo es de 2,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en precisión completa; A100 o H100 para lotes grandes y ensembles de muchos miembros.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4070 o RTX 4090, especialmente con `device_map="auto"`.
- Opciones de despliegue: Transformers 5.26.0 o superior con PyTorch y Accelerate; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeatherNext 2 (model4) | 215,4 M | 0,25° (721×1.440) | 2 marcos HRES (6 h) | cc-by-4.0 | Hugging Face |
| WeatherNext 2 (model1, default) | 183,8 M | 0,25° (721×1.440) | 2 marcos HRES (6 h) | cc-by-4.0 | Hugging Face |
| WeatherNextCyclones | 183,8 M | 0,25° (721×1.440) | 2 marcos HRES (6 h) | cc-by-4.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint requiere entradas de viento a 100 m que no están presentes en los conjuntos de datos de muestra publicados.
- Requiere Transformers 5.26.0 o superior, lo que puede limitar la compatibilidad con entornos existentes.
- El ruido lo muestrea el procesador, no el forward del modelo; pasar un segundo argumento `noise` o repetir la máscara por miembro provoca errores.
- La inicialización requiere dos marcos cronológicos de análisis HRES separados 6 horas, con latitud ascendente, los niveles de presión del checkpoint y todos los campos de entrada configurados, incluidos los estáticos.
- Riesgo de alucinación no aplica en el sentido de lenguaje, pero sí existe incertidumbre en las predicciones que debe gestionarse mediante ensembles.
- No se han publicado benchmarks en la información disponible, por lo que el rendimiento relativo frente a otros modelos meteorológicos no puede evaluarse con los datos proporcionados.
- Licencia cc-by-4.0: permite uso comercial con atribución, pero conviene verificar los términos completos para producción.

## Enlaces

- Hugging Face: https://huggingface.co/kashif/weathernext2-model4
- Modelo base (model1, default): https://huggingface.co/weathernext-community/weathernext2
- Modelo model2: https://huggingface.co/weathernext-community/weathernext2-model2
- Modelo model3: https://huggingface.co/weathernext-community/weathernext2-model3
- Modelo WeatherNextCyclones: https://huggingface.co/weathernext-community/weathernext-cyclones
- Demo oficial: https://github.com/google-deepmind/weathernext/blob/main/docs/weathernext2/wn2_demo.ipynb
- Documentación del modelo en Transformers: https://huggingface.co/docs/transformers/main/en/model_doc/weathernext2
- Paper (arXiv:2506.10772): https://arxiv.org/abs/2506.10772
