# AngeloCurti22/NStral

## Resumen
NStral es un codificador de series temporales para datos de sensores orientado a "physical AI", desarrollado por AngeloCurti22. Convierte una grabación de cualquier sistema físico —cualquier número de sensores, cualquier longitud y con huecos permitidos— en un vector de 224 dimensiones por sensor. La red permanece congelada y sobre esos vectores se entrenan modelos lineales o de vecinos más cercanos para clasificar grabaciones, detectar anomalías o predecir eventos.

El modelo tiene 9,4 millones de parámetros y reutiliza los bloques Transformer de Timestral (Mistral AI), a los que añade una entrada y una lectura diseñadas específicamente para señales de sensores. Se entrenó desde pesos aleatorios en tareas pequeñas que imitan el uso posterior; no emplea ningún peso publicado de Timestral. Su relevancia radica en que lidera el benchmark CAFE de codificadores congelados para IA física con 75,27 puntos, por delante de Kabosu-0,6M (74,82) y Saturn-20M (74,33).

La licencia es Apache-2.0, el repositorio ocupa 0,1 GB y la inferencia se realiza en PyTorch con pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 4 bloques, anchura 384 y 6 cabezas de atención |
| Parametros totales | 9.410.272 (9,4 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; procesa grabaciones de longitud arbitraria por parches de 16 muestras |
| Tipos de cuantizacion | No disponible (pesos publicados en precisión estándar de safetensors) |
| Idiomas soportados | No aplica: entrada numérica de sensores, no texto |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento
Cada sensor se normaliza y se divide en parches de 16 muestras; 32 filtros aprendidos miden la respuesta de cada parche. Además, un segundo camino de entrada incorpora el nivel del sensor en unidades crudas (media, dispersión, último valor, mínimo y máximo), de modo que un motor a 80 °C no se confunde con uno a 20 °C tras la normalización. Cuatro bloques Transformer de anchura 384 y 6 cabezas procesan los parches: cada parche atiende a todos los parches de su sensor, anteriores y posteriores, y en el cuarto bloque también a los demás sensores. La lectura es un mapa lineal del último bloque que agrega, por sensor, la media sobre el tiempo (96 números), el máximo (96) y el último parche (32), sumando los 224 valores por sensor.

El entrenamiento consistió en 24.000 pasos de 32.768 parches, 67 minutos en una A100. Cuatro de cada diez pasos usan grabaciones sintéticas generadas al vuelo, cuatro usan ventanas de series públicas y dos usan grabaciones públicas etiquetadas. En cada lote se ajusta un modelo pequeño similar a los del benchmark dentro del propio paso, y su error constituye la pérdida (qué clase, qué grabación tiene una avería, si ocurrirá un evento). Objetivos auxiliares mantienen cerca dos copias alteradas de una grabación, separan grabaciones distintas y hacen legibles estadísticas simples y el futuro próximo. Las fuentes de datos incluyen LOTSA (20 subconjuntos), FactoryNet (4 archivos), UCI 235 y 791, TSB-AD-U (7 fuentes), MONSTER (8 datasets) y 129 datasets de los archivos UCR/UEA; ninguna pertenece a CAFE.

## Capacidades
- Extracción de características congeladas: genera 224 números por sensor para cualquier grabación.
- Clasificación de grabaciones mediante modelos lineales o de vecinos más cercanos sobre los vectores.
- Detección de anomalías en señales de sensores.
- Predicción de eventos a partir de series temporales.
- Entrada flexible: cualquier número de sensores, cualquier longitud y valores ausentes marcados como NaN.
- Normalización interna por sensor y lectura separada del nivel en unidades crudas.
- Atención entre sensores en el cuarto bloque (modelado de relaciones cruzadas).
- Integración con el benchmark y el código de CAFE mediante `cafe score --encoder encoder.py`.
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso
- Monitorización de maquinaria industrial: alimentar lecturas de temperatura, vibración y corriente de un motor para clasificar estados de funcionamiento con un modelo lineal sobre los vectores de NStral; la lectura explícita del nivel evita que la normalización oculte valores absolutos críticos como 80 °C.
- Detección de anomalías en robótica: usar grabaciones de un brazo robótico de laboratorio (tipo FactoryNet) para detectar movimientos anómalos mediante vecinos más cercanos sobre los vectores, sin reentrenar el codificador.
- Predicción de eventos en redes eléctricas: aplicar el modelo a series de potencia y energía de LOTSA para anticipar eventos operativos, aprovechando los objetivos auxiliares de legibilidad del futuro próximo.
- Análisis de calidad del aire y meteorología: procesar ventanas de series de sensores ambientales con huecos (NaN) para clasificar episodios o detectar desviaciones.
- Clasificación de señales biomédicas y de actividad: usar datasets MONSTER (EEG, actividad, insectos, dígitos hablados) para extraer características congeladas y entrenar clasificadores ligeros.
- Investigación en representación de series temporales: servir como codificador congelado de referencia en experimentos comparativos, dado que el código de entrenamiento y evaluación está publicado.
- Clasificación de múltiples dominios con el mismo codificador: cubrir los 129 datasets de UCR/UEA sin ajuste del codificador, solo con modelos lineales por tarea.

## Benchmarks y rendimiento
Resultados en CAFE (46 datasets, tres tareas; 50 es azar, 100 perfecto), publicados el 28 de diciembre de 2026, con intervalos de confianza del 95 %:

| Modelo | Parámetros | CAFE | Clasificación | Anomalías | Eventos |
|---|---|---|---|---|---|
| NStral | 9,4 M | 75,27 [74,69; 75,73] | 84,62 | 67,09 | 74,09 |
| NStral, segundo entrenamiento (semilla seed-1) | 9,4 M | 75,14 [74,59; 75,58] | 84,48 | 66,73 | 74,20 |
| Kabosu-0,6M (mejor puntuación publicada) | 0,62 M | 74,82 [74,30; 75,29] | 84,00 | 67,15 | 73,30 |
| Saturn-20M (Forgis) | 20,8 M | 74,33 [73,80; 74,82] | 84,08 | 65,92 | 72,99 |
| Timestral-28M | 27,8 M | 69,59 [69,14; 70,04] | 82,31 | 61,49 | 64,98 |

Advertencia: las puntuaciones de NStral son autodeclaradas; provienen del código propio de CAFE con dos pasos lentos movidos a GPU, y siete datasets se volvieron a puntuar con el programa sin modificar. Forgis no ha revisado el modelo, por lo que no figura en la tabla de clasificación del benchmark. La ventaja sobre Kabosu es de +0,45 puntos, con intervalo del 95 % [+0,03; +0,78]; en el segundo entrenamiento, +0,32 con intervalo [−0,07; +0,65]. Timestral es un modelo de pronóstico y no se diseñó para esta tarea.

## Requisitos de hardware
- VRAM para inferencia: con 9,4 M de parámetros, el peso de los pesos en fp32 ronda los 38 MB; la memoria dominada por las activaciones depende de la longitud de las secuencias y del número de sensores.
- GPU recomendadas: cualquier GPU moderna es suficiente; el propio entrenamiento se completó en una A100, pero la inferencia no requiere GPU de centro de datos.
- GPU de consumo: cabe con holgura en tarjetas de consumo como RTX 3060, RTX 4090 o incluso CPU para lotes pequeños.
- Opciones de despliegue: PyTorch nativo mediante `PhysEncoder.from_pretrained`; también se puede ejecutar desde un único archivo con CAFE (`cafe score --encoder encoder.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles. El único dato temporal es el del entrenamiento (24.000 pasos en 67 minutos en una A100).

## Comparativa con modelos similares

| Modelo | Parámetros | CAFE | Licencia | Disponibilidad |
|---|---|---|---|---|
| NStral | 9,4 M | 75,27 | Apache-2.0 | Hugging Face y GitHub (autodeclarado, sin revisión de Forgis) |
| Kabosu-0,6M | 0,62 M | 74,82 | Apache-2.0 | Repositorio PhysFM en GitHub |
| Saturn-20M | 20,8 M | 74,33 | Apache-2.0 | Repositorio Forgis-Labs/Saturn |
| Timestral-28M | 27,8 M | 69,59 | Apache-2.0 | Mistral AI, repositorio timestral; orientado a pronóstico |

NStral lidera en CAFE con 9,4 M de parámetros; Kabosu es más pequeño (0,62 M) y queda a 0,45 puntos; Saturn es más del doble de grande y queda 0,94 puntos por debajo. La diferencia con Kabosu es estadísticamente significativa solo en el primer entrenamiento.

## Limitaciones y advertencias
- Puntuaciones autodeclaradas: pendientes de revisión por Forgis; no hay entrada en la tabla de clasificación de CAFE.
- La ventaja sobre Kabosu-0,6M es pequeña y, en el segundo entrenamiento, el intervalo del 95 % incluye el cero.
- El rendimiento en la tarea de anomalías (67,09) es inferior al de Kabosu (67,15) y muy por debajo de clasificación y eventos.
- Riesgo de sobreajuste a los datos CAFE: el entrenamiento usa fuentes públicas evitando explícitamente datasets de CAFE, pero la proximidad de dominio puede influir.
- Repositorio con 0 descargas y 0 likes: ecosistema de pruebas limitado y soporte comunitario nulo.
- Idiomas y soporte textual no aplicables; solo procesa señales numéricas.
- Uso comercial permitido por Apache-2.0, pero algunas fuentes de entrenamiento (archivos UCR/UEA) no declaran licencia explícita, lo que puede afectar a la reproducibilidad legal del entrenamiento, no al uso de los pesos.
- Advertencia sobre etiquetas think: no aplica; el modelo no es de lenguaje.
- No se documentan cuantizaciones ni despliegues optimizados (ONNX, TensorRT); solo PyTorch.

## Enlaces
- Hugging Face: https://huggingface.co/AngeloCurti22/NStral
- Código y figuras: https://github.com/angelocurti/NStral
- Explicación paso a paso: https://github.com/angelocurti/NStral/blob/main/doc.md
- Benchmark CAFE: https://github.com/Forgis-Labs/CAFE
- Timestral (Mistral AI): https://github.com/mistralai/timestral
- Kabosu-0,6M (PhysFM): https://github.com/Gruzver/PhysFM
- Saturn: https://github.com/Forgis-Labs/Saturn
- Mantis (paper): https://arxiv.org/abs/2502.15637
- Paper adicional citado: https://arxiv.org/abs/1805.08136
- LOTSA: https://huggingface.co/datasets/Salesforce/lotsa_data
- FactoryNet: https://huggingface.co/datasets/Forgis/FactoryNet
- UCI 235: https://archive.ics.uci.edu/dataset/235
- UCI 791: https://archive.ics.uci.edu/dataset/791
- TSB-AD-U: https://www.thedatum.org/datasets/TSB-AD-U.zip
- MONSTER: https://huggingface.co/monster-monash
- UCR/UEA: https://www.timeseriesclassification.com
