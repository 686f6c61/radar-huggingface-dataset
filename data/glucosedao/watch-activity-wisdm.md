# GlucoseDao/watch-activity-wisdm

## Resumen

Watch activity es un clasificador de series temporales muy compacto (130 KB, 32.550 pesos) desarrollado por GlucoseDAO dentro de su proyecto glucosuite-ml para la aplicación GlucoWatch. El modelo recibe una ventana de 10 segundos de datos brutos de acelerómetro y giroscopio de un smartwatch (200 muestras a 20 Hz, 6 ejes) y devuelve una distribución de probabilidad sobre seis clases de actividad: comer, beber, estar sentado, estar de pie, caminar u otra. Su función práctica es alimentar recordatorios contextuales, como sugerir registrar una comida tras varios minutos de ventanas clasificadas como "eating".

Arquitectura puramente convolucional 1-D (tres capas de 32, 64 y 64 canales con pooling global y una capa lineal final), sin mecanismos de atención ni contexto lingüístico. Está entrenado sobre la parte de smartwatch del dataset WISDM 2019 (51 personas, 18 actividades, LG G Watch con Android Wear) y distribuido en formato ONNX para ejecución en dispositivo, tanto en Android vía onnxruntime-android como en Python. No es un modelo de lenguaje ni procesa texto: es un clasificador de actividad física pensado para inferencia local de bajísimo coste.

Su relevancia radica en el nicho: modelos de este tamaño que caben en un reloj o un teléfono y permiten reconocimiento de actividad sin enviar datos de sensores a la nube. No obstante, las métricas publicadas provienen de bloques guionizados de 3 minutos y el propio autor advierte que el rendimiento en vida diaria real está por validar. La licencia CC BY 4.0 y el código Apache-2.0 facilitan su reutilización con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1-D (3 capas convolucionales de 32, 64 y 64 canales, global average pooling, capa lineal) |
| Parametros totales | 32.550 pesos |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de entrada de 200 muestras × 6 ejes (10 s a 20 Hz) |
| Tipos de cuantizacion | no disponible (solo se distribuye el ONNX en float32) |
| Idiomas soportados | no disponible (modelo no lingüístico; etiquetas en inglés) |
| Licencia | CC BY 4.0 (modelo); Apache-2.0 (código) |
| Formato de pesos | ONNX (`activity.onnx`); `classes.json` con el orden de clases |

## Arquitectura y entrenamiento

El modelo es una red convolucional 1-D de tres capas (32, 64 y 64 canales) seguida de global average pooling y una única capa lineal que produce 6 logits, uno por clase. La entrada es un tensor float32 de forma `[N, 200, 6]`, donde cada muestra contiene `ax, ay, az` (acelerómetro en m/s², gravedad incluida, tipo Android `TYPE_ACCELEROMETER`) y `gx, gy, gz` (giroscopio en rad/s, tipo `TYPE_GYROSCOPE`). El escalado se aplica dentro del modelo, por lo que se alimentan los valores brutos del sensor. Si el reloj muestrea a más de 20 Hz, hay que diezmar tomando cada k-ésima muestra o promediando grupos de k.

El entrenamiento usó la parte de smartwatch del dataset WISDM (Weiss, 2019; UCI, CC BY 4.0): 51 personas, 18 actividades, 3 minutos por actividad, capturados con un LG G Watch. Las clases se agrupan así: eating = sopa, patatas fritas, pasta y sándwich; drinking; sitting; standing; walking; y other = las 11 actividades restantes. Se entrenó con AdamW durante 25 épocas, pérdida balanceada por clase y aumentación de datos consistente en volteos aleatorios de signo de los ejes x e y para simular cualquiera de las dos muñecas. El script de entrenamiento es `scripts/rm12_activity_model.py` en el repositorio glucosuite-ml, y el ONNX exportado coincide con el modelo PyTorch con un error de 5e-7.

## Capacidades

- Clasificación de actividad humana en seis clases a partir de 10 segundos de sensores inerciales: eating, drinking, sitting, standing, walking y other.
- Entrada multimodal de sensores: acelerómetro (incluyendo gravedad) y giroscopio, en el mismo marco de referencia y unidades que Wear OS actual.
- Inferencia en dispositivo: 130 KB y 32.550 pesos, ejecutable en teléfono o reloj mediante onnxruntime-android o onnxruntime en Python.
- Salida probabilística calibrada por clase (`probs`, forma `[N, 6]`), lo que permite aplicar umbrales y agregación temporal en la capa de aplicación.
- Procesamiento por lotes de N ventanas simultáneas gracias a la dimensión batch de la entrada.
- Tolerancia a muestreo distinto de 20 Hz mediante diezmado o promediado previo en la app.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, visión, audio ni capacidades multilingües.

## Casos de uso

- Recordatorio de registro de comidas en una app de diabetes: tras varios minutos consecutivos de ventanas clasificadas como eating con probabilidad alta, la app muestra el aviso "¿registrar comida?". El modelo es adecuado porque la inferencia es local y de coste despreciable, y el autor recomienda explícitamente agregar varias ventanas antes de disparar el recordatorio.
- Detección de ingesta para estudios observacionales: registrar episodios de eating y drinking con marca temporal en el propio dispositivo, sin subir datos de sensores a servidores, lo que simplifica el cumplimiento de privacidad.
- Monitorización de sedentarismo: contar ventanas de sitting y standing a lo largo del día y generar avisos de pausa activa cuando se acumulan largos periodos sentado, usando la salida probabilística para filtrar falsos positivos.
- Seguimiento de actividad física básica: identificar walking frente a otras actividades para etiquetar automáticamente tramos de movimiento en una app de bienestar, con la ventaja de que el modelo cabe en el propio reloj.
- Contexto para recomendaciones de glucosa: combinar la clase de actividad con lecturas de glucosa para ajustar mensajes o estimaciones de gasto energético relativo, aprovechando que sitting, standing y walking se distinguen con AUROC entre 0,912 y 0,962.
- Prototipado rápido en Android: integrar el ONNX con onnxruntime-android en una app Wear OS usando el snippet de la model card, útil para validar ideas de investigación sin entrenar un modelo propio.
- Investigación reproducible: servir como línea base ligera para comparar contra modelos propios de reconocimiento de actividad, dado que el código de entrenamiento y los datos WISDM son públicos.

## Benchmarks y rendimiento

Evaluación sobre personas no vistas (validación cruzada por grupos de personas, 5 folds, WISDM, 51 personas, 17.032 ventanas, intervalo del 95 % sobre personas):

| Clase | AUROC |
|---|---|
| eating | 0,948 [0,926, 0,965] |
| drinking | 0,956 [0,937, 0,971] |
| sitting | 0,912 [0,862, 0,953] |
| standing | 0,945 [0,909, 0,974] |
| walking | 0,962 [0,935, 0,982] |
| other | 0,948 [0,915, 0,973] |

La precisión balanceada (clase más probable correcta, promediada sobre las seis clases) es del 75 %. El error más frecuente es confundir eating con drinking, sitting o standing. No se han publicado resultados en otros datasets ni en condiciones de vida diaria.

## Requisitos de hardware

- VRAM: no aplica; el modelo pesa 130 KB y puede ejecutarse en CPU. En memoria, el tensor de entrada por ventana ocupa 200 × 6 × 4 bytes = 4,8 KB.
- GPU recomendadas: ninguna necesaria; funciona en CPU de teléfono o reloj. Cualquier GPU sirve si se procesan lotes grandes, pero no aporta ventaja práctica.
- Cabe en cualquier dispositivo con onnxruntime: smartwatch Wear OS, Android, Raspberry Pi, portátil básico.
- Opciones de despliegue: onnxruntime (Python), onnxruntime-android (Kotlin/Java), y cualquier runtime compatible con ONNX (por ejemplo, ONNX Runtime Mobile). No se proporcionan pesos GGUF ni versiones para llama.cpp, Ollama, vLLM o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (32.550 pesos) se espera inferencia en el orden de microsegundos a pocos milisegundos por ventana en CPU móvil, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Watch activity (GlucoseDAO) | 32.550 | 200 × 6 (10 s a 20 Hz) | AUROC 0,912–0,962 por clase; precisión balanceada 75 % en WISDM | CC BY 4.0 (modelo), Apache-2.0 (código) | Hugging Face, ONNX |
| Alternativas de reconocimiento de actividad en WISDM | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables concretos con parámetros, contexto y métricas verificables; se indica "no disponible" en lugar de inventar cifras.

## Limitaciones y advertencias

- Los datos de entrenamiento son bloques guionizados de 3 minutos; en vida real las personas pasan horas sentadas, por lo que una ventana aislada marcada como eating suele ser errónea. Es imprescindible agregar varias ventanas antes de actuar.
- No se ha evaluado en ningún dataset distinto de WISDM; ExtraSensory y Capture-24 están pendientes según el autor.
- El modelo se entrenó con la mano dominante; aunque se aplicó aumentación para aceptar cualquiera de las dos muñecas, esto no se ha validado experimentalmente.
- Confusión documentada entre eating, drinking, sitting y standing, lo que limita su uso para detección fiable de ingesta sin post-procesado temporal.
- No es un dispositivo médico; es código de investigación y no debe usarse para decisiones clínicas.
- No procesa texto ni lenguaje, por lo que no tiene capacidades de razonamiento, código, matemáticas ni tool calling.
- Licencia CC BY 4.0: el uso comercial está permitido con atribución; es obligatorio citar WISDM (Weiss, 2019) y respetar la licencia del código (Apache-2.0).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validación por parte de la comunidad.
- El modelo asume exactamente 20 Hz y 6 ejes; cualquier desviación en el muestreo o en las unidades requiere preprocesado manual en la app.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlucoseDao/watch-activity-wisdm
- Repositorio de código glucosuite-ml: https://github.com/GlucoseDAO/glucosuite-ml
- Dataset WISDM en UCI: https://archive.ics.uci.edu/dataset/507/wisdm+smartphone+and+smartwatch+activity+and+biometrics+dataset
- Referencia de cita: G. M. Weiss, *WISDM Smartphone and Smartwatch Activity and Biometrics Dataset*, UCI Machine Learning Repository, 2019.
