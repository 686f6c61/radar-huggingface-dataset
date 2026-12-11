# JJ-773/cyclone-intensity-nio

## Resumen

Cyclone-intensity-nio es un modelo de regresion multimodal desarrollado por Junaid Jameel (JJ-773) en el marco de un proyecto de curso de la NED University of Engineering and Technology. Estima la velocidad maxima sostenida del viento (en nudos) de ciclones tropicales en el oceano Indico norte a partir de una secuencia de cuatro fotogramas de satelite infrarrojo centrados en la tormenta y separados por doce horas, combinados con variables tabulares de posicion y movimiento.

La arquitectura combina una CNN con cuatro bloques residuales (pesos compartidos entre fotogramas), una LSTM de una capa con 256 unidades ocultas, atencion cruzada multi-cabeza sobre los 256 parches espacio-temporales y una MLP tabular con fusion tardia. El modelo completo tiene solo 2,1 millones de parametros, lo que lo hace extremadamente ligero y apto para experimentacion en hardware modesto.

Su relevancia actual es metodologica: demuestra que el preentrenamiento en otras cuencas y el ajuste fino posterior reducen el RMSE de 22,79 a 12,15 nudos en tormentas no vistas, y que congelar el backbone transferido no degrada significativamente el resultado. El autor advierte explicitamente que no es apto para uso operativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual + LSTM + atencion cruzada multi-cabeza + MLP tabular con fusion tardia |
| Parametros totales | 2,1 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencia fija de 4 fotogramas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt, checkpoints de 8,4 MB) |

## Arquitectura y entrenamiento

La red procesa cuatro imagenes infrarrojas de 128x128 pixeles (canal unico, escaladas de 180-310 K a [0, 1]) mediante un backbone CNN con cuatro bloques residuales que reduce la resolucion de 128x128 a 8x8 con 256 canales, compartiendo pesos entre los cuatro fotogramas. Las representaciones pooled alimentan una LSTM de una capa con estado oculto de 256 unidades; el estado de la LSTM actua como query en un mecanismo de atencion cruzada multi-cabeza sobre los 4 x 8 x 8 = 256 parches espacio-temporales, generando un vector de contexto y un mapa de atencion interpretable de forma (B, 4, 8, 8). En paralelo, una MLP procesa siete variables tabulares (latitud, longitud, mes codificado como seno/coseno, vector de movimiento y velocidad de traslacion) que se fusionan tardialmente con el contexto visual.

El entrenamiento usa una MSE ponderada que escala de 1x a 3x alrededor del umbral de categoria 3 (96 kt), junto con muestreo balanceado por intensidad. El preentrenamiento empleo 14.302 fotogramas de 264 tormentas de otras cuencas; el ajuste fino uso 2.341 fotogramas etiquetados de 48 tormentas del Indico norte entre 2000 y 2015. Las etiquetas provienen de IBTrACS v04r01 y las imagenes de HURSAT-B1 v06, ambas de NOAA NCEI y de dominio publico. La particion es disjunta por tormenta para evitar fuga de informacion entre fotogramas consecutivos (separados tres horas y visualmente casi identicos), y el conjunto de preentrenamiento se audito por identificador de tormenta, nombre y temporada, y posicion geografica, confirmando cero fotogramas dentro del bounding box del Indico norte.

## Capacidades

- Regresion de intensidad de ciclones tropicales en nudos a partir de secuencias de imagenes infrarrojas.
- Procesamiento de secuencias temporales de cuatro fotogramas con dependencias a lo largo de doce horas.
- Fusion multimodal de imagenes de satelite con variables tabulares geoespaciales y temporales.
- Generacion de mapas de atencion interpretables sobre los parches espacio-temporales, utiles para inspeccion visual.
- Transferencia entre cuencas: el backbone preentrenado en otras cuencas se puede reutilizar o congelar.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Investigacion academica sobre estimacion de intensidad ciclonica: sirve como linea base reproducible y ligera para comparar tecnicas de transferencia entre cuencas, con codigo publicado en GitHub.
- Docencia en vision por computador y aprendizaje multimodal: su tamano de 2,1 M de parametros permite entrenarlo y evaluarlo en una GPU de consumo en minutos, ideal para practicas de CNN + LSTM + atencion.
- Punto de partida para transferencia a otras cuencas: el checkpoint pretrained.pt (14.302 fotogramas de 264 tormentas) se puede ajustar finamente con datos de otra region para obtener un estimador especifico.
- Analisis de interpretabilidad de modelos meteorologicos: el mapa de atencion de forma (4, 8, 8) se puede sobremuestrear y superponer a los fotogramas de entrada para estudiar que regiones de la tormenta influyen en la prediccion.
- Prototipado de pipelines de teledeteccion: integrable en flujos que descarguen imagenes HURSAT-B1 o similares y generen estimaciones de viento para analisis retrospectivo de tormentas historicas (2000-2015).
- Estudio de sensibilidad al desbalance de clases: el muestreo balanceado por intensidad y la MSE ponderada sirven como referencia para abordar el escaso 4,5% de observaciones de categoria 3 o superior.
- Experimentacion congelando el backbone: util para investigar si la firma visual de la intensidad es independiente de la cuenca, dado que el resultado con backbone congelado (12,36 kt) no difiere significativamente del ajuste fino (12,15 kt).

## Benchmarks y rendimiento

Evaluacion sobre tormentas no vistas con particion disjunta por tormenta, media ± desviacion estandar sobre cinco semillas:

| Configuracion | RMSE test (kt) | RMSE cat. 3+ (kt) | Sesgo cat. 3+ (kt) |
|---|---|---|---|
| Baseline predict-the-mean | 35,65 | no disponible | no disponible |
| Entrenado solo localmente | 22,79 ± 1,19 | 46,91 ± 3,36 | −42,52 |
| Preentrenado + ajuste fino | 12,15 ± 0,50 | 14,09 ± 1,93 | −7,17 |
| Preentrenado + backbone congelado | 12,36 ± 0,41 | no disponible | no disponible |

La mejora por transferencia es de 10,64 kt con p = 4,8 x 10^-6 (test t de Welch). La diferencia entre congelar el backbone y ajustarlo finamente no es significativa (p = 0,49).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 2,1 M de parametros y los checkpoints pesan 8,4 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en CPU sin problema para inferencia puntual.
- Cabe holgadamente en GPU de consumo: GTX 1050, RTX 2060, RTX 3060, RTX 4090, e incluso en Raspberry Pi para inferencia en CPU.
- Opciones de despliegue: PyTorch nativo (el codigo de ejemplo carga el checkpoint con torch.load y ejecuta model.eval()); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de texto.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera inferencia en milisegundos en GPU y decenas de milisegundos en CPU, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La model card solo compara contra el baseline predict-the-mean (RMSE 35,65 kt) y contra la variante entrenada solo localmente (22,79 kt). No se han identificado en la informacion disponible alternativas publicas de estimacion de intensidad ciclonica con las que establecer una comparativa de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Las etiquetas no son ground truth independiente: USA_WIND de IBTrACS en esta cuenca deriva en gran medida de la tecnica Dvorak, por lo que el modelo aprende en parte a reproducir Dvorak.
- Cobertura temporal limitada: HURSAT-B1 termina en 2015, de modo que tormentas recientes quedan fuera del rango de entrenamiento y evaluacion.
- Muestra pequena de tormentas severas: las observaciones de categoria 3 o superior son el 4,5% del registro de la cuenca, y persiste un sesgo negativo residual de aproximadamente −5 kt en tormentas severas.
- No anticipa la intensificacion rapida: una ventana de doce horas no puede prever un cambio que acaba de comenzar.
- Calibracion especifica de cuenca: el ajuste fino es para el Indico norte; otras cuencas requeririan su propia etapa de ajuste.
- No apto para uso operativo: es un proyecto de curso no validado contra requisitos de prediccion operativa y no debe informar decisiones reales de alerta o evacuacion.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de extrapolacion erronea fuera del dominio de entrenamiento (cuencas, epocas o condiciones no representadas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JJ-773/cyclone-intensity-nio
- Codigo en GitHub: https://github.com/Junaidjameel773/cyclone-intensity-nio
- IBTrACS v04r01 (NOAA NCEI): https://www.ncei.noaa.gov/products/international-best-track-archive
- HURSAT-B1 v06 (NOAA NCEI): https://www.ncei.noaa.gov/products/hurricane-satellite
