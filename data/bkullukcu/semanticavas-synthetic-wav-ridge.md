# bkullukcu/SemanticAVAS-Synthetic-WAV-Ridge

## Resumen

SemanticAVAS-Synthetic-WAV-Ridge es un modelo de regresion ridge multi-salida publicado por Berkay Kullukcu bajo el paraguas del proyecto de investigacion SemanticAVAS. No es un modelo de lenguaje ni una red neuronal: es un ajuste lineal (ridge regression) que mapea diez descriptores digitales extraidos de ficheros WAV a dos puntuaciones semanticas sinteticas, `truck_like` y `annoying`, en una escala de 0 a 100. El checkpoint se distribuye como un archivo NumPy NPZ sin pickle, compatible a nivel de esquema con el formato version 1 de SemanticAVAS.

El modelo se presenta explicitamente como un demostrador de flujo de trabajo, no como un predictor validado de percepcion humana, molestia acustica, seguridad vial o cumplimiento normativo. Se entreno sobre 16 WAV armonicos y de ruido generados sinteticamente a 16 kHz, de 0,65 segundos cada uno, agrupados en cuatro bloques de parametros sinteticos, con cinco valoraciones simuladas por sonido generadas mediante formulas explicitas en funcion de la frecuencia fundamental y la mezcla de ruido.

Su relevancia es limitada y de caracter educativo: ilustra de forma transparente y reproducible un pipeline completo de extraccion de caracteristicas acusticas (Welch PSD, promediado por canales), estandarizacion y ajuste con validacion cruzada anidada. No debe confundirse con un modelo de audio de proposito general ni con una herramienta de evaluacion psicoacustica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion ridge multi-salida (modelo lineal), no neuronal |
| Parametros totales | no disponible (coeficientes de regresion ridge; el NPZ contiene coeficientes, scaler, soporte de features y metadatos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada limitada a los primeros 5 segundos de audio por defecto |
| Tipos de cuantizacion | no disponible (no aplica a un modelo lineal en coma flotante) |
| Idiomas soportados | no disponible (no procesa texto; etiquetas de salida en ingles: `truck_like`, `annoying`) |
| Licencia | MIT |
| Formato de pesos | NumPy NPZ (`semantic_model.npz`), cargable con `numpy.load(..., allow_pickle=False)` |

## Arquitectura y entrenamiento

El modelo es una regresion ridge multi-salida sobre diez descriptores digitales de WAV. La extraccion de caracteristicas emplea promediado por canales, Welch PSD con 4096 muestras, ventana Hann y 50 por ciento de solapamiento, sobre una region espectral de 20 Hz a min(10 kHz, Nyquist). El pipeline estandariza las entradas y estima ambas salidas mediante ridge regression, con un conjunto de valores candidatos de alpha de 0,1, 1, 10, 100 y 1000.

El entrenamiento usa 16 WAV sinteticos a 16 kHz de 0,65 segundos, organizados en cuatro bloques de parametros sinteticos que comparten generador y no constituyen familias de fuentes reales independientes. Las etiquetas se generaron por formulas explicitas a partir de la frecuencia fundamental y la mezcla de ruido, con cinco valoraciones simuladas por sonido promediadas. La evaluacion externa deja fuera un bloque sintetico completo y el ajuste interno tambien retiene bloques; el preprocesamiento se ajusta dentro de cada fold. El alpha final seleccionado es 0,1, reajustado sobre los 16 sonidos tras la validacion cruzada. No hay participantes humanos ni WAV medidos en esta version. El dataset separado SemanticAVAS-Synthetic-Ratings no se uso para entrenar este checkpoint.

## Capacidades

- Prediccion de dos puntuaciones sinteticas (`truck_like`, `annoying`) en escala 0-100 a partir de un fichero WAV.
- Extraccion de diez descriptores digitales de audio mediante Welch PSD y promediado por canales.
- Inferencia local reproducible mediante `reproduce.py` con `--predict` sobre un WAV no visto.
- Regeneracion completa del pipeline sintetico (sintesis, extraccion, entrenamiento y evaluacion) con `--output-dir`.
- Carga segura del checkpoint sin pickle (`allow_pickle=False`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio generativo ni capacidades multilingues.

## Casos de uso

- Docencia sobre pipelines de machine learning acustico: sirve para mostrar de principio a fin extraccion de caracteristicas, estandarizacion, validacion cruzada anidada y ajuste ridge con un ejemplo completamente reproducible.
- Verificacion de reproducibilidad: `reproduce.py --output-dir regenerated` permite regenerar los datos sinteticos, reentrenar y comparar resultados contra `validation.json` y `heldout_predictions.csv`.
- Prueba de integracion de esquemas: util para validar cargadores que esperan el formato NPZ version 1 de SemanticAVAS, aunque la compatibilidad con el loader upstream no se ha probado en integracion.
- Ejemplo de inferencia sobre audio no visto: `unseen_example.wav` y `example_prediction.json` ilustran el contrato de entrada y salida para desarrolladores que quieran replicar la interfaz.
- Referencia metodologica para auditoria de modelos: el caracter explicito de las reglas de etiquetado sintetico lo convierte en un caso de estudio sobre por que un MAE bajo no implica validez perceptual.
- Prototipado de herramientas internas de analisis de WAV: como marcador de posicion en un pipeline de evaluacion acustica antes de sustituirlo por un modelo empiricamente validado.

## Benchmarks y rendimiento

Resultados de validacion cruzada anidada sintetica (MAE en puntos de valoracion), segun la model card:

| Metrica | Ridge | Baseline de media de entrenamiento |
|---|---:|---:|
| Truck-like | 1,3871 | 15,3600 |
| Annoying | 1,7916 | 3,2288 |
| Media de ambas escalas | 1,5894 | 9,2944 |

Estas cifras son predicciones out-of-fold, no un test prospectivo independiente del modelo final ajustado. Los errores bajos reflejan las reglas de etiquetado sintetico y no establecen validez perceptual. Los errores del percentil 90 de la validacion cruzada son descriptivos, no intervalos de prediccion calibrados. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo es un conjunto de coeficientes lineales y el coste dominante es la extraccion de features (Welch PSD sobre hasta 5 segundos de audio).
- GPU recomendadas: no requiere GPU; la ejecucion en CPU es suficiente.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: script Python local (`reproduce.py`) con NumPy; no se proporciona widget de inferencia alojado ni integracion con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de modelos comparables en la informacion proporcionada. Se trata de un ajuste ridge sobre datos sinteticos con un alcance de demostracion muy acotado, por lo que no existe una categoria estandar de comparacion (parametros, contexto, rendimiento, licencia y disponibilidad) frente a alternativas publicadas.

## Limitaciones y advertencias

- Las puntuaciones estan en escalas simuladas arbitrarias; no son metricas psicoacusticas, SPL calibrado ni evaluaciones de seguridad.
- No debe desplegarse para tomar decisiones sobre cumplimiento de AVAS, seguridad de peatones o molestia real de oyentes.
- Entrenado exclusivamente con 16 WAV sinteticos a 16 kHz; los cuatro bloques comparten generador y no son familias de fuentes reales independientes.
- No hay participantes humanos ni WAV medidos; la validez perceptual no esta establecida.
- Los errores de validacion cruzada bajos no constituyen intervalos de prediccion calibrados ni garantizan generalizacion; los diagnosticos de rango de features y distancia al vecino de entrenamiento mas cercano no aseguran extrapolacion.
- Soporte de entrada restringido: WAV, frecuencia de muestreo de al menos 8 kHz, al menos 4096 muestras analizadas, audio no silencioso; por defecto se usan como maximo los primeros cinco segundos.
- Solo se represento el dominio sintetico de 16 kHz en el entrenamiento.
- La compatibilidad con el loader upstream de SemanticAVAS no se ha probado en integracion; el paquete Python upstream no se instalo ni ejecuto para esta version.
- No se proporciona widget de inferencia alojado.
- Licencia MIT propuesta para el modelo generado, los datos sinteticos y el codigo; no incluye datos experimentales de terceros ni restringidos.
- El DOI citado identifica el archivo de software SemanticAVAS (v0.9.1), no este checkpoint; deben citarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bkullukcu/SemanticAVAS-Synthetic-WAV-Ridge
- Dataset sintetico de valoraciones: https://huggingface.co/datasets/bkullukcu/SemanticAVAS-Synthetic-Ratings
- Codigo upstream: https://github.com/bkullukcu/SemanticAVAS
- Tutorial de prediccion (demo): https://github.com/bkullukcu/SemanticAVAS/blob/main/examples/prediction_demo.py
- Documentacion de evaluacion de prediccion: https://github.com/bkullukcu/SemanticAVAS/blob/main/docs/PREDICTION_EVALUATION.md
- Space interactivo: https://huggingface.co/spaces/bkullukcu/SemanticAVAS
- DOI del software: https://doi.org/10.5281/zenodo.24449522
