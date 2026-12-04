# cyttic/exp42-crnn-real-pinkasadapt-seed43

## Resumen

exp42-crnn-real-pinkasadapt-seed43 es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, *handwritten text recognition*) publicado por el usuario cyttic en Hugging Face. Se trata de un modelo CRNN (red convolucional recurrente) con decodificación CTC entrenado para leer líneas de texto manuscrito del denominado *Pinkas Dataset*, un corpus de documentos históricos hebreos. El modelo forma parte de una serie de experimentos denominada "Pinkas pilot" y corresponde a la ejecución `crnn_real_s43`, con semilla 43 y ajuste fino desde cero sobre 564 líneas reales de 18 páginas del conjunto adapt.

Con 5.329.926 parámetros (aproximadamente 5,3 millones), es un modelo compacto orientado a una tarea muy específica: la transcripción de líneas manuscritas. El autor reporta métricas de validación sobre 3 páginas de desarrollo (108 líneas, con estiramiento de contraste y decodificación greedy): CER de 0,1546 y WER de 0,4887. El modelo se distribuye en formato safetensors junto con un `results.json`, predicciones de desarrollo y el registro de entrenamiento.

Su relevancia radica en su carácter de experimento reproducible y abierto (licencia MIT) dentro de la investigación en HTR sobre documentos históricos, un ámbito donde los modelos genéricos de visión-lenguaje no rinden bien por la caligrafía, la baja calidad de escaneo y la especificidad paleográfica. No obstante, la información pública es mínima: no hay pipeline declarado, idiomas especificados ni benchmarks comparativos más allá de las métricas de desarrollo del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no generativo de contexto libre) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (por el dataset, presumiblemente hebreo manuscrito historico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, un esquema clásico en reconocimiento de texto manuscrito: capas convolucionales para extraer rasgos visuales de la imagen de línea, seguidas de capas recurrentes que modelan la secuencia temporal y una cabeza de salida CTC que alinea caracteres sin necesidad de segmentación explícita. El autor indica "finetune from scratch", lo que sugiere un entrenamiento desde inicialización aleatoria sobre el conjunto de datos, no un ajuste desde pesos preentrenados.

El entrenamiento se realizó sobre 564 líneas reales extraídas de 18 páginas del conjunto adapt del Pinkas Dataset. La validación se hizo sobre 3 páginas de desarrollo (108 líneas) con estiramiento de contraste y decodificación greedy. No se especifican en la información disponible el número de tokens (no aplica a un modelo de visión), la composición detallada del dataset, ni si se emplearon técnicas como aumento de datos o regularización más allá de lo implícito en el pipeline. El dataset de origen es el *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea sobre imágenes de documentos históricos.
- Transcripción de escritura manuscrita hebrea del corpus Pinkas (según el dataset de entrenamiento).
- Decodificación CTC greedy para convertir la salida de la red en secuencias de caracteres.
- Funcionamiento sobre imágenes con estiramiento de contraste aplicado en preprocesado.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión general, audio ni generación de texto libre.
- Capacidades multilingües: no disponibles; el modelo está especializado en el dominio del corpus de entrenamiento.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo puede transcribir líneas manuscritas de documentos tipo Pinkas, facilitando la creación de índices y textos buscables en colecciones digitalizadas.
- Investigación en paleografía y humanidades digitales: permite generar transcripciones preliminares que los investigadores corrigen manualmente, reduciendo el tiempo de catalogación.
- Transcripción asistida de registros comunitarios: adecuado para documentos con estructura de línea similar al corpus de entrenamiento, donde el CER de 0,1546 en desarrollo es un punto de partida razonable.
- Evaluación de pipelines de HTR: sirve como modelo base reproducible (semilla fija, log de entrenamiento y predicciones de desarrollo publicadas) para comparar preprocesados, como el estiramiento de contraste.
- Prototipado de sistemas de lectura de líneas en entornos con recursos limitados: con 5,3 millones de parámetros, puede ejecutarse en CPU o GPU de gama baja para pruebas de concepto.
- Generación de datos de entrenamiento: sus predicciones sobre nuevas páginas pueden servir para preetiquetar y acelerar la anotación de corpus adicionales.
- Despliegue en pipelines de digitalización masiva: al ser un modelo pequeño y con licencia MIT, puede integrarse en servicios de procesamiento por lotes sin costes de licencia.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1546 | 3 paginas de desarrollo, 108 lineas, contraste estirado, greedy |
| WER | 0,4887 | 3 paginas de desarrollo, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de estas metricas de desarrollo del propio autor. No hay comparacion con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado el tamaño de 5,3 millones de parámetros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; una GTX 1650, RTX 3060 o superior es más que suficiente. También puede ejecutarse en CPU para inferencia por lotes de líneas.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 2 GB de VRAM; incluso en iGPU y CPU.
- Opciones de despliegue: al ser un modelo CRNN con pesos safetensors, requiere cargarlo con PyTorch u otro framework compatible; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (HTR sobre documentos históricos) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado sobre 564 líneas de 18 páginas del Pinkas Dataset; su generalización a otros manuscritos, escribanos o dominios es incierta y probablemente limitada.
- WER de 0,4887 en desarrollo: casi la mitad de las palabras presentan errores, lo que exige revisión humana en cualquier uso productivo.
- Métricas calculadas sobre solo 108 líneas de 3 páginas: alta varianza y escasa representatividad estadística.
- Dependencia del preprocesado: los resultados reportados usan estiramiento de contraste; sin ese preprocesado el rendimiento puede degradarse.
- Sesgos conocidos: no documentados; al entrenarse sobre un corpus histórico concreto, puede heredar sesgos paleográficos y de estilo del escribano.
- Riesgo de alucinación: en el sentido de sustituciones y omisiones de caracteres propias de la decodificación CTC; no genera texto libre, pero puede producir transcripciones incorrectas con apariencia plausible.
- Limitaciones de contexto e idioma: no es un modelo generativo con ventana de contexto; está restringido a líneas de imagen y al alfabeto del corpus de entrenamiento.
- Licencia MIT: permite uso comercial y modificación, pero el dataset de origen (Pinkas Dataset, CC-BY-4.0) impone obligaciones de atribución sobre los datos, no sobre los pesos.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por terceros.
- Fecha de creación indicada como 2026-12-01, posterior a la fecha habitual de consulta; conviene verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-pinkasadapt-seed43
- Pinkas Dataset (Zenodo, 2019): https://zenodo.org/records/3235213 (referencia citada en la model card; el identificador exacto no se detalla en la información proporcionada)
