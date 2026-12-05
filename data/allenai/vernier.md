# allenai/vernier

## Resumen

Vernier es un modelo de reducción de escala (downscaling) meteorológico desarrollado por Ai2 (Allen Institute for AI) con la colaboración de Philipp Hess (Potsdam Institute for Climate Impact Research), John Chuang (UC Berkeley) y Sherrie Wang (MIT). Su función es transformar las predicciones del modelo numérico HRRR de NOAA, con resolución de 3 km, en mapas de 100 m de temperatura a 2 m, punto de rocío a 2 m y viento a 10 m, para horizontes de predicción de 1 a 48 horas sobre el dominio HRRR (EE. UU. continental y partes adyacentes de Canadá y México).

El modelo se presenta en dos variantes: Vernier-Det (129 millones de parámetros), que produce una predicción determinista, y Vernier-Prob (142 millones de parámetros), afinado a partir de Vernier-Det, que genera un ensemble del que se puede estimar incertidumbre. Ambos se entrenaron desde cero (el determinista) o por ajuste fino (el probabilístico) usando observaciones de estaciones meteorológicas como supervisión, con una arquitectura transformer que corrige y reduce de escala la predicción numérica de partida.

La relevancia del modelo radica en que aborda un problema clásico de la meteorología aplicada: obtener predicciones de superficie a escala fina (100 m) a partir de modelos globales o regionales de menor resolución, sin recurrir a métodos de downscaling dinámico costosos computacionalmente. Ai2 publica seis checkpoints, un conjunto de datos de entrenamiento de 525 GB, código de entrenamiento y evaluación, y una demo interactiva, lo que lo convierte en una referencia reproducible para investigación en downscaling meteorológico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer para corrección y downscaling de predicciones meteorológicas en rejilla |
| Parámetros totales | 129 M (Vernier-Det) / 142 M (Vernier-Prob) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa teselas de 14,4 km × 14,4 km; no es un modelo de texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica: no procesa texto, solo datos meteorológicos en rejilla |
| Licencia | OlmoEarth Artifact License (uso de investigación y educativo) |
| Formato de pesos | PyTorch (checkpoints `.pt`) |

## Arquitectura y entrenamiento

Vernier es un transformer supervisado que recibe como entrada datos en rejilla del pronóstico HRRR de NOAA (temperatura y punto de rocío a 2 m, viento a 10 m, cobertura de nubes, temperatura de piel, presión superficial y humedad del suelo), junto con datos de terreno a 100 m y embeddings de superficie terrestre de OlmoEarth, todo ello sobre una tesela de 14,4 km × 14,4 km. La salida son mapas a 100 m de temperatura a 2 m, punto de rocío a 2 m y viento a 10 m. El modelo se entrena con observaciones dispersas de estaciones meteorológicas como supervisión, lo que le permite corregir sesgos del HRRR y añadir detalle espacial fino.

Vernier-Det se entrenó desde cero y produce una única predicción. Vernier-Prob se obtuvo por ajuste fino de los pesos de Vernier-Det y genera un ensemble de predicciones (hasta 64 miembros en la herramienta Searchlight) para estimar incertidumbre. El entrenamiento se realizó sobre el dominio HRRR entre 2017 y 2025, con una hora de pronóstico como entrada. El tamaño de lote del artículo requiere GPUs NVIDIA con 80 GB de memoria. No se especifican en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset, aunque se publica el conjunto `allenai/vernier-training` (525 GB en formato Zarr). No se menciona el uso de RLHF ni DPO, al tratarse de un modelo de regresión supervisada sobre datos meteorológicos.

## Capacidades

- Downscaling de pronósticos meteorológicos: convierte HRRR a 3 km en mapas a 100 m de temperatura, punto de rocío y viento.
- Predicción determinista (Vernier-Det) y probabilística mediante ensemble (Vernier-Prob) para estimación de incertidumbre.
- Horizontes de predicción de 1 a 48 horas.
- Procesamiento de regiones de cualquier tamaño mediante la herramienta Searchlight, que descarga el HRRR, lee terreno y embeddings y escribe los campos a 100 m.
- Integración con embeddings de superficie terrestre de OlmoEarth y datos de terreno a 100 m.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión, audio o texto.

## Casos de uso

- Investigación en downscaling meteorológico: usar los checkpoints tal cual para reproducir el artículo o comparar métodos de downscaling sobre el benchmark fijado incluido en la release.
- Estudios de incendios forestales: obtener campos de temperatura, humedad (punto de rocío) y viento a 100 m para alimentar modelos de propagación de fuego en zonas con topografía compleja.
- Agricultura de precisión: generar pronósticos de temperatura y viento a escala de parcela para planificar riego, protección contra heladas o aplicaciones fitosanitarias.
- Estudios de isla de calor urbana: emplear las salidas a 100 m para analizar patrones térmicos finos en áreas urbanas, donde el HRRR a 3 km no resuelve la variabilidad local.
- Ajuste fino sobre más datos o más pasos: partir de un checkpoint liberado con `init_weights` y entrenar con el código de Vernier sobre el dataset de 525 GB para adaptar el modelo a un periodo o región concretos.
- Integración en sistemas de investigación más amplios: usar Searchlight para ejecutar un checkpoint sobre una región definida por un GeoJSON y producir campos a 100 m para un evento meteorológico concreto.
- Evaluación comparativa de métodos: utilizar el benchmark fijo y el código de evaluación publicados para contrastar aproximaciones de downscaling estadístico frente a dinámico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; los checkpoints son de 129 M y 142 M de parámetros, por lo que la inferencia es ligera en comparación con modelos de lenguaje, pero el consumo depende del tamaño de la región procesada por Searchlight.
- GPU recomendadas: el entrenamiento al tamaño de lote del artículo requiere GPUs NVIDIA con 80 GB de memoria (por ejemplo, A100 80 GB o H100 80 GB).
- GPU de consumo: no se especifica si cabe en GPUs de consumo; el tamaño de los pesos (repo de 6,6 GB con seis checkpoints) sugiere que la inferencia podría ejecutarse en GPUs consumer con VRAM suficiente, pero no se confirma en la información disponible.
- Opciones de despliegue: código oficial en PyTorch (`vernier.train`, herramienta Searchlight); no se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de downscaling meteorológico con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No apto para decisiones críticas de seguridad ni operativas (aviación, incendios forestales, respuesta a emergencias, energía) sin validación independiente; no sustituye a los pronósticos y avisos oficiales.
- Solo válido dentro del dominio HRRR y con el HRRR como única entrada; no debe usarse fuera de esa región ni con otros pronósticos de entrada.
- Vientos muy fuertes y temperaturas extremas son raros en los datos de entrenamiento, y los errores son mayores en esos casos (los vientos fuertes se subestiman).
- Los patrones de escala fina pueden copiar en parte características de superficie de las entradas de superficie terrestre.
- La precisión puede ser menor donde hay pocas estaciones meteorológicas.
- Entrenado solo en el dominio HRRR, de 2017 a 2025, con una hora de pronóstico como entrada; hereda los errores del HRRR que no puede corregir.
- Licencia OlmoEarth Artifact License: destinada a investigación y uso educativo conforme a las guías de uso responsable de Ai2; el uso comercial puede estar restringido y debe verificarse en el texto de la licencia.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí existe riesgo de generar detalles espurios a escala fina no respaldados por las observaciones.

## Enlaces

- Hugging Face: https://huggingface.co/allenai/vernier
- Repositorio GitHub: https://github.com/allenai/Vernier
- Artículo (arXiv): https://arxiv.org/abs/2611.39922
- Demo interactiva: https://vernier.allen.ai
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/vernier-training
- Licencia: https://huggingface.co/allenai/vernier/blob/main/LICENSE
- Guías de uso responsable de Ai2: https://allenai.org/responsible-use
